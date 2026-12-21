"""Code-drawn diagrams for Science L5 units: particle zoo, quantum, unfinished theories, waves of matter, nucleus.
python3 app/build/drawings_py/l45_h337.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PUR = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b59b6'
NIGHT = '#1f2440'
PZ, QU, UN, WM, NU = 'sci.the-very-small.particle-zoo.L5', 'sci.the-very-small.quantum.L5', 'sci.the-very-small.unfinished-theories.L5', 'sci.the-very-small.waves-of-matter.L5', 'sci.the-very-small.nucleus.L5'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=4): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def wv(x0, x1, y, amp, wlen, ph=0, col=BLUE, w=5): return wl(sine(x0, y, x1 - x0, amp, wlen, ph), col, w)
def ball(x, y, r, f, lab='', c='s'): return circ(x, y, r, f) + (T(x, y + 7, lab, c) if lab else '')
def arr(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); h = 8 + w * 2.2; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = f'{x2},{y2} {bx + h*.55*math.sin(a):.1f},{by - h*.55*math.cos(a):.1f} {bx - h*.55*math.sin(a):.1f},{by + h*.55*math.cos(a):.1f}'
    return f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{p}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def dots(cx, cy, r, n, f=INK, seed=1, rr=4):
    import random; R = random.Random(seed); b = ''
    for _ in range(n):
        a = R.random() * 6.283; d = r * math.sqrt(R.random()); b += dot(round(cx + d * math.cos(a)), round(cy + d * math.sin(a)), rr, f)
    return b
def tri(cx, cy, d): return [(cx, cy - d * .8), (cx - d * .75, cy + d * .5), (cx + d * .75, cy + d * .5)]
def quarks3(cx, cy, d, labs, r=22, joined=False):
    p = tri(cx, cy, d); b = ''
    if joined: b += thin(*p[0], *p[1], INK, 4) + thin(*p[1], *p[2], INK, 4) + thin(*p[0], *p[2], INK, 4)
    for (x, y), l in zip(p, labs): b += ball(x, y, r, RED if l[:1] == 'u' else (BLUE if l[:1] == 'd' else YEL), l)
    return b
def proton(cx, cy, R, labs=('u', 'u', 'd'), r=None):
    return circ(cx, cy, R, '#ffe3d0') + quarks3(cx, cy + R * .06, R * .55, labs, r or R * .26)
def atom(cx, cy, s=1, n=2, nuc=8):
    b = ''
    for k in range(n): b += f'<ellipse cx="{cx}" cy="{cy}" rx="{110*s}" ry="{42*s}" transform="rotate({k*180//n+20} {cx} {cy})" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'
    b += circ(cx, cy, nuc * s + 2, RED)
    for k in range(n):
        a = math.radians(k * 180 / n + 20); x = 110 * s * math.cos(1.3 + 3 * k); y = 42 * s * math.sin(1.3 + 3 * k)
        b += circ(round(cx + x * math.cos(a) - y * math.sin(a)), round(cy + x * math.sin(a) + y * math.cos(a)), 9 * s + 2, BLUE)
    return b
def spring(x0, x1, y, amp=18, n=7, w=7, col=ORG):
    return wl([(x0 + (x1 - x0) * i / (n * 8), y + amp * math.sin(i * math.pi / 4) * (1 if True else 0)) for i in range(n * 8 + 1)], col, w)
def wavy(x0, y0, x1, y1, n=4, amp=9, col=GREEN, w=5):
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; px, py = -uy, ux
    return wl([(x0 + ux * L * i / 60 + px * amp * math.sin(2 * math.pi * n * i / 60), y0 + uy * L * i / 60 + py * amp * math.sin(2 * math.pi * n * i / 60)) for i in range(61)], col, w)
def tile(x, y, w, h, f, lab, c='s', r=8): return rect(x, y, w, h, f, r) + T(x + w / 2, y + h / 2 + 7, lab, c)
def pan_balance(tilt, lx, rx_, lw=0):
    pass
def scale(cx, cy, d, lcol=None):
    """balance: d = how far left pan is lower (px). returns (svg, leftpan(x,y), rightpan(x,y))"""
    b = f'<path class="o" d="M{cx-60},{cy+190} L{cx+60},{cy+190} L{cx},{cy+20}Z" fill="#c9b17a"/>'
    lx, ly, rx, ry = cx - 220, cy + d, cx + 220, cy - d
    b += thin(lx, ly, rx, ry, INK, 9) + circ(cx, cy, 10, INK)
    for x, y in ((lx, ly), (rx, ry)):
        b += thin(x, y, x - 70, y + 80, INK, 3) + thin(x, y, x + 70, y + 80, INK, 3) + f'<path class="o" d="M{x-85},{y+80} L{x+85},{y+80} Q{x+60},{y+112} {x},{y+112} Q{x-60},{y+112} {x-85},{y+80}Z" fill="#e0b84a"/>'
    return b, (lx, ly + 80), (rx, ry + 80)
def cloud(x, y, s=1): return g(f'<path class="o" d="M-60,20 Q-80,20 -78,0 Q-76,-20 -50,-18 Q-45,-48 -10,-42 Q15,-62 40,-38 Q76,-40 74,-6 Q86,14 60,20Z" fill="#e6eef5"/>', x, y, s)
def star(x, y, r=6, f='#fff3b8'): return f'<polygon points="{x},{y-r*2} {x+r*.6},{y-r*.6} {x+r*2},{y} {x+r*.6},{y+r*.6} {x},{y+r*2} {x-r*.6},{y+r*.6} {x-r*2},{y} {x-r*.6},{y-r*.6}" fill="{f}"/>'
def zoom_ring(x, y, r, body, lab=''):
    return circ(x, y, r, '#fff') + body + (T(x, y + r + 28, lab, 's') if lab else '')
def qmark(x, y, s=1, col=RED): return g(f'<text class="t" x="0" y="0" text-anchor="middle" style="font-size:60px;fill:{col}">?</text>', x, y, s)
def galaxy(x, y, s=1, col='#f6e8b8'):
    b = el(x, y, 150 * s, 38 * s, col, -15) + el(x, y, 60 * s, 18 * s, '#ffd84a', -15)
    return b + el(x, y, 105 * s, 24 * s, 'none', -15, 'style="stroke-width:2.5"')
def mango(x, y, s=1): return g('<path class="o" d="M0,-34 C34,-34 44,2 28,28 C14,48 -20,46 -34,22 C-46,0 -30,-34 0,-34Z" fill="#f6a623"/><path class="o" d="M0,-34 C-8,-50 8,-56 14,-46" fill="#5fae4a"/>', x, y, s)
def earth(x, y, r=40): return circ(x, y, r, BLUE) + path(f'M{x-r*.5},{y-r*.2} q{r*.3},-{r*.5} {r*.6},-{r*.1} q{r*.2},{r*.4} -{r*.3},{r*.6} q-{r*.4},-{r*.1} -{r*.3},-{r*.3}Z', '#5fae4a', 3)
def sunc(x, y, r=60): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r, '#ffd84a')
def slits_wall(x, ys, h=520, w=36): 
    b = ''; edges = [60] + [v for y in ys for v in (y - 16, y + 16)] + [60 + h]
    for i in range(0, len(edges), 2): b += rect(x, edges[i], w, edges[i + 1] - edges[i], '#6b6b78', 3)
    return b
def stripe_screen(x, y0, y1, w=34, n=7, A=1):
    b = rect(x, y0, w, y1 - y0, '#fff', 3)
    for k in range(n):
        yc = (y0 + y1) / 2 + (k - (n - 1) / 2) * (y1 - y0) / n; b += f'<rect x="{x+3}" y="{yc-(y1-y0)/n*.28:.0f}" width="{w-6}" height="{(y1-y0)/n*.56:.0f}" fill="{NIGHT}" opacity="{.9}"/>'
    return b

def field(cx, cy, w=560, h=240, rings=3, rc=INK, f='#7fc4d9', rcx=None, rcy=None, sc_=1):
    rcx = rcx if rcx is not None else cx; rcy = rcy if rcy is not None else cy
    b = poly([(cx - w / 2 + h * .35, cy - h / 2), (cx + w / 2 + h * .35, cy - h / 2), (cx + w / 2 - h * .35, cy + h / 2), (cx - w / 2 - h * .35, cy + h / 2)], f)
    for k in range(1, 4): b += thin(cx - w / 2 + h * (.35 - .7 * k / 4 * 0) - 0 + k * w / 4 + h * .35 * (1 - 2 * 0), cy - h / 2, cx - w / 2 + k * w / 4 - h * .35, cy + h / 2, '#ffffff', 2)
    for k in range(rings): b += f'<ellipse cx="{rcx}" cy="{rcy}" rx="{(24 + k * 30) * sc_}" ry="{(9 + k * 11) * sc_}" fill="none" stroke="{rc}" stroke-width="4"/>'
    return b
# ---------------------------------------------------------------- particle zoo
b, lp, rp = scale(400, 280, 70)
put(PZ, 'summary', title('Quarks alone are only a sliver') + b + proton(lp[0], lp[1] - 62, 56) + ball(rp[0] - 40, rp[1] - 14, 13, RED, '') + ball(rp[0], rp[1] - 14, 13, RED) + ball(rp[0] + 40, rp[1] - 14, 13, BLUE) + T(lp[0], 560, 'a proton', 's') + T(rp[0], 560, 'its 3 quarks, alone', 's'))
glass = '<path class="o" d="M120,200 L330,200 L300,470 Q298,490 280,490 L170,490 Q152,490 150,470Z" fill="#dff1fb"/><path d="M128,262 L322,262 L301,470 Q298,484 280,484 L170,484 Q154,484 152,470Z" fill="#8fd0f0"/>'
put(PZ, 'term.0', title('Zooming into water') + glass + zoom_ring(560, 300, 150, atom(560, 300, .85, 2), 'one atom') + thin(300, 340, 420, 300, INK, 3) + dashed([(330, 300), (415, 290)], INK, 3))
put(PZ, 'term.1', title('An atom is mostly empty') + atom(400, 310, 1.8, 3, 7) + T(400, 520, 'tiny dense centre, far electrons', 's'))
put(PZ, 'term.2', title('A proton') + proton(400, 320, 180) + T(400, 560, 'up  up  down', 't'))
put(PZ, 'term.3', title('A neutron') + circ(400, 320, 180, '#e3e3ec') + quarks3(400, 340, 100, ('u', 'd', 'd'), 40).replace('r="40"', 'r="40"') + T(400, 560, 'up  down  down', 't'))
put(PZ, 'term.4', title('The electron') + circ(400, 320, 30, RED) + circ(400, 320, 170, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="9 8"') + ball(400 + 170 * math.cos(-.9), 320 + 170 * math.sin(-.9), 30, BLUE, '-1') + T(400, 550, 'charge minus 1', 's'))
put(PZ, 'term.5', title('Three quarks, one clump') + quarks3(400, 330, 160, ('q', 'q', 'q'), 42, True))
put(PZ, 'term.6', title('Up quark') + ball(400, 320, 140, RED) + T(400, 335, '+2/3', 't').replace('class="t"', 'class="t" style="font-size:60px"'))
put(PZ, 'term.7', title('Down quark') + ball(400, 320, 140, BLUE) + T(400, 335, '-1/3', 't').replace('class="t"', 'class="t" style="font-size:60px"'))
put(PZ, 'term.8', title('Charge pulls paper bits') + rect(220, 150, 360, 60, '#f6c744', 10) + ''.join(thin(238 + k * 20, 210, 238 + k * 20, 262, INK, 5) for k in range(18)) + ''.join(rect(x, y, 26, 18, '#fff', 3) for x, y in ((236, 266), (316, 264), (456, 266), (392, 330), (500, 300))) + ''.join(rect(x, 448, 30, 20, '#fff', 3) for x in (200, 280, 560, 640)) + rect(120, 468, 560, 26, '#c9b17a', 4) + T(400, 560, 'a rubbed comb lifts paper', 's'))
put(PZ, 'term.9', title('Quarks held by a strong pull') + ball(160, 320, 50, RED, 'q') + ball(640, 320, 50, BLUE, 'q') + spring(210, 590, 320, 20, 9, 9))
put(PZ, 'term.10', title('Gluons hold quarks') + wavy(400, 140, 220, 440, 5, 10) + wavy(400, 140, 580, 440, 5, 10) + wavy(220, 440, 580, 440, 6, 10) + ball(400, 140, 48, RED, 'q') + ball(220, 440, 48, BLUE, 'q') + ball(580, 440, 48, BLUE, 'q') + T(400, 330, 'gluon', 't') + T(400, 560, 'q = quark', 's'))
b, lp, rp = scale(400, 250, 40)
put(PZ, 'term.11', title('Rice and a spoon, weighed') + b + rect(lp[0] - 38, lp[1] - 80, 76, 80, '#fff', 6) + T(lp[0], lp[1] - 32, 'rice', 's') + path(f'M{rp[0]-50},{rp[1]-18} q50,-30 100,0 q-50,22 -100,0Z', STEEL, 4) + thin(rp[0] + 50, rp[1] - 18, rp[0] + 90, rp[1] - 60, INK, 8))
put(PZ, 'term.12', title('How fast, how much?') + ball(300, 340, 70, ORG) + ''.join(thin(130, 300 + k * 40, 200 - k * 6, 300 + k * 40, INK, 5) for k in range(3)) + arr(400, 340, 640, 340, INK, 6) + qmark(300, 190, 1.4))
put(PZ, 'term.13', title('Weighing one proton') + scale(400, 280, 12)[0] + proton(180, 340, 46) + T(400, 545, '1.7 x 10^-27 kg'.replace('10^-27', '10⁻²⁷'), 't') + T(400, 580, 'the mass of one proton', 's'))
house = poly([(250, 450), (550, 450), (550, 330), (400, 230), (250, 330)], '#e8c9a0')
put(PZ, 'term.15', title('One thin track from the sky') + cloud(540, 175, 1.3) + house + poly([(230, 340), (400, 210), (570, 340), (400, 315)], '#c0503b') + thin(500, 215, 440, 455, '#6b4aff', 5) + rect(230, 450, 340, 40, '#8fbf5a', 4) + rect(360, 380, 80, 70, '#fff', 4))
cols = [(150, 'gen 1', 14), (400, 'gen 2', 26), (650, 'gen 3', 38)]
put(PZ, 'term.16', title('Three families, heavier each') + ''.join(T(x, 112, l, 't') + ball(x, 175, r + 4, RED) + ball(x, 285, r + 4, BLUE) + ball(x, 395, r, YEL) + ball(x, 505, r - 4, PINK) for x, l, r in cols))
put(PZ, 'term.17', title('Leptons: six, with the electron') + ''.join(ball(110 + k * 116, 320, 44, BLUE if k == 0 else (YEL if k in (1, 2) else '#d9d9e3'), ['e', 'mu', 'tau', 'ν', 'ν', 'ν'][k]) for k in range(6)) + arr(110, 220, 110, 270, INK, 4) + T(110, 200, 'electron', 's'))
put(PZ, 'term.18', title('Rays from space make a shower') + ''.join(arr(160 + k * 120, 90, 230 + k * 70 + 50 * (k % 2), 250, '#6b4aff', 5) for k in range(4)) + ''.join(dot(130 + (k * 83) % 560, 270 + (k * 47) % 280, 5, ORG) for k in range(46)) + rect(0, 560, 800, 40, '#8fbf5a', 0) + T(700, 160, 'air', 's'))
put(PZ, 'term.19', title('A photographic plate') + rect(200, 130, 400, 360, '#e3dccb', 10) + thin(260, 190, 540, 440, NIGHT, 5) + T(400, 545, 'one thin dark line', 's'))
put(PZ, 'term.21', title('A beam of equal particles') + rect(60, 280, 100, 80, STEEL, 6) + ''.join(ball(190 + k * 62, 320, 13, RED) for k in range(10)))
put(PZ, 'term.22', title('Down turns into up') + ball(190, 320, 80, BLUE, 'down') + ball(610, 320, 80, RED, 'up') + arr(290, 320, 510, 320, INK, 6))
put(PZ, 'term.23', title('The heavy three') + ball(150, 320, 90, PUR, 'W+', 't') + ball(400, 320, 90, PUR, 'W-', 't') + ball(650, 320, 90, PUR, 'Z', 't') + T(400, 500, 'the weak-force carriers', 's'))
put(PZ, 'term.24', title('Can crowd together') + dots(400, 320, 90, 36, RED, 4, 9) + circ(400, 320, 125, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="9 8"') + T(400, 520, 'many in one place', 's'))
put(PZ, 'term.25', title('Each takes its own place') + ''.join(thin(250, 120 + k * 70, 550, 120 + k * 70, STEEL, 10) + ball(330 + (k % 2) * 140, 120 + k * 70, 22, BLUE) for k in range(6)) + thin(250, 100, 250, 520, INK, 6) + thin(550, 100, 550, 520, INK, 6))
sheet = f'<path class="o" d="M60,260 Q400,200 740,330 L740,500 Q400,400 60,440Z" fill="#7fc4d9"/>'
put(PZ, 'term.26', title('A ripple travelling on cloth') + field(400, 320, 560, 280, 3, INK, '#7fc4d9', 340, 330) + arr(460, 330, 620, 330, INK, 5) + T(400, 560, 'a field, with a ripple', 's'))
put(PZ, 'term.27', title('One bump along a rope') + wl([(x, 330 - 90 * math.exp(-((x - 300) / 45) ** 2)) for x in range(60, 741, 5)], BROWN, 12) + arr(400, 220, 560, 220, INK, 5) + rect(30, 300, 30, 70, STEEL, 4))
lab17 = ['u', 'c', 't', 'd', 's', 'b', 'e', 'mu', 'tau', 'v1', 'v2', 'v3', 'g', 'γ', 'W', 'Z', 'H']
cs = [RED] * 6 + [BLUE] * 6 + [GREEN] * 4 + [YEL]
put(PZ, 'term.28', title('The 17 known particles') + ''.join(tile(110 + (k % 6) * 100, 100 + (k // 6) * 130, 86, 100, cs[k], ['u', 'c', 't', 'd', 's', 'b', 'e', 'μ', 'τ', 'νe', 'νμ', 'ντ', 'g', 'γ', 'W', 'Z', 'H'][k], 't') for k in range(17)))
put(PZ, 'term.29', title('Moving through faint dots') + ''.join(dot(70 + (k * 89) % 660, 100 + (k * 53) % 420, 4, '#c9b17a') for k in range(150)) + ball(220, 330, 24, BLUE, '') + arr(260, 330, 520, 330, INK, 6) + T(220, 380, 'electron', 's') + T(400, 520, 'the Higgs field', 's'))
put(PZ, 'term.30', title('One ripple in a flat field') + field(400, 320, 560, 280, 3, INK, '#7fc4d9') + T(400, 560, 'a particle is a ripple', 's'))
ring = lambda cx, cy, r: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{STEEL}" stroke-width="14"/>'
put(PZ, 'term.31', title('A collider ring') + ring(400, 320, 200) + ''.join(dot(400 + 200 * math.cos(a), 320 + 200 * math.sin(a), 0) for a in (0,)) + ''.join(dot(400 - 170 + k * 28, 320, 6, RED) for k in range(5)) + ''.join(dot(400 + 170 - k * 28, 320, 6, BLUE) for k in range(5)) + star(400, 320, 14, '#ffd84a'))
put(PZ, 'term.32', title('A detector around the crash') + ''.join(circ(400, 320, r, f).replace('class="o"', 'class="o" style="stroke-width:3"') for r, f in ((230, '#c9ced8'), (175, '#7fc4d9'), (120, '#f6c744'), (70, '#9fd48a'))) + star(400, 320, 14, RED) + ''.join(thin(400, 320, 400 + 120 * math.cos(a), 320 + 120 * math.sin(a), INK, 3) for a in (0.5, 2, 3.7, 5.2)))
put(PZ, 'term.33', title('Wavelength') + wv(80, 720, 320, 80, 320, 0, BLUE, 7) + thin(240, 190, 240, 215, INK, 3) + thin(560, 190, 560, 215, INK, 3) + thin(240, 200, 560, 200, INK, 5) + T(400, 175, 'crest to crest', 's'))
put(PZ, 'term.34', title('Far above the noise') + thin(90, 500, 720, 500, INK, 5) + thin(90, 500, 90, 110, INK, 5) + ''.join(rect(110 + k * 34, 500 - h, 28, h, '#bbb', 2) for k, h in enumerate((30, 45, 28, 40, 35, 50, 30, 44, 38, 33, 47, 36, 29, 42, 31))) + rect(342, 140, 28, 360, RED, 2) + T(500, 160, 'a real signal', 's') + T(260, 560, 'noise', 's'))
put(PZ, 'term.35', title('Something unseen holds it') + galaxy(400, 320, 1.4) + circ(400, 320, 260, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="9 8"') + qmark(660, 140, 1.2))
put(PZ, 'term.36', title('Tiny and huge') + path('M450,490 L600,230 L700,490Z', '#8d7a63', 4) + path('M560,330 L600,230 L630,300Z', '#fff', 3) + circ(180, 470, 20, '#d9a43a') + T(180, 535, 'mustard seed', 's') + T(580, 535, 'mountain', 's') + dashed([(210, 462), (450, 450)], INK, 4))
put(PZ, 'term.37', title('Three balls, one molecule') + thin(400, 250, 270, 410, INK, 8) + thin(400, 250, 530, 410, INK, 8) + ball(400, 250, 80, RED, 'O', 't') + ball(270, 410, 46, '#fff', 'H', 't') + ball(530, 410, 46, '#fff', 'H', 't'))
put(PZ, 'term.38', title('A mango falls') + mango(400, 250, 1.6) + arr(400, 330, 400, 480, INK, 7) + rect(0, 520, 800, 80, '#8fbf5a', 0))
put(PZ, 'term.39', title('Earth and Sun, far apart') + sunc(130, 320, 70) + earth(670, 320, 30) + dashed([(240, 320), (620, 320)], INK, 4) + qmark(430, 290, 1.2) + T(400, 460, 'what pulls across the gap?', 's'))
put(PZ, 'term.40', title('A mirror pair') + thin(400, 100, 400, 500, GREY, 4) + ball(250, 320, 70, BLUE) + T(250, 345, '−', 't').replace('class="t"','class="t" style="font-size:80px;fill:#fff"') + ball(550, 320, 70, RED) + T(550, 345, '+', 't').replace('class="t"','class="t" style="font-size:80px;fill:#fff"') + T(250, 440, 'electron', 's') + T(550, 440, 'positron', 's'))
# explanations
put(PZ, 'expl.0', title('Zooming in: rice to quark') + ''.join(circ(115 + k * 190, 300, 80, '#fff') for k in range(4)) + el(115, 300, 38, 18, '#f1e6c6', 20) + atom(305, 300, .3, 2, 8) + dots(495, 300, 30, 6, RED, 3, 12) + dots(495, 300, 30, 5, BLUE, 5, 12) + proton(685, 300, 70) + ''.join(arr(200 + k * 190, 300, 232 + k * 190, 300, INK, 3) for k in range(3)) + ''.join(T(115 + k * 190, 430, l, 's') for k, l in enumerate(('rice grain', 'atom', 'nucleus', 'proton'))) + T(685, 470, 'with 3 quarks', 's'))
put(PZ, 'expl.1', title('Quark cards add up to a proton') + tile(110, 120, 150, 190, RED, '+2/3', 't') + T(185, 160, 'up', 's') + tile(325, 120, 150, 190, RED, '+2/3', 't') + T(400, 160, 'up', 's') + tile(540, 120, 150, 190, BLUE, '-1/3', 't') + T(615, 160, 'down', 's') + T(400, 400, '2/3 + 2/3 - 1/3 = +1', 't') + T(400, 470, '= a proton', 't'))
put(PZ, 'expl.2', title('Pull a quark pair apart') + ball(190, 160, 38, RED, 'q') + ball(610, 160, 38, BLUE, 'q') + spring(228, 572, 160, 14, 14, 12) + T(400, 110, 'stretched band', 's')
    + ball(110, 400, 38, RED, 'q') + ball(300, 400, 38, BLUE, 'q') + spring(148, 262, 400, 10, 4, 8) + ball(500, 400, 38, RED, 'q') + ball(690, 400, 38, BLUE, 'q') + spring(538, 652, 400, 10, 4, 8) + thin(400, 360, 400, 440, INK, 3) + T(400, 500, 'snaps into two short bands', 's') + arr(400, 220, 400, 300, INK, 4))
sq = ''.join(f'<rect x="{60+(k%25)*28}" y="{250+(k//25)*28}" width="26" height="26" fill="{ORG if k == 0 else "#bfe3f5"}" stroke="{INK}" stroke-width="1.5"/>' for k in range(100))
put(PZ, 'expl.3', title('A proton\'s mass, in 100 squares') + sq + T(60, 215, '1 square: the quarks', 's', 'start') + T(60, 400, '99 squares: energy of motion and the gluon force', 's', 'start').replace('start">', 'start" style="font-size:18px">') + arr(110, 225, 74, 255, INK, 3))
put(PZ, 'expl.5', title('Deep mine, one line from the sky') + rect(0, 70, 800, 60, '#8fbf5a', 0) + rect(0, 130, 800, 470, '#a9794a', 0) + rect(340, 130, 120, 360, '#4a3b30', 0) + rect(360, 470, 80, 50, STEEL, 6) + thin(380, 90, 410, 470, '#6b4aff', 4) + T(560, 330, 'rock', 's') + T(400, 570, 'detector at the bottom', 's') + cloud(130, 105, .7))
sc4 = lambda x, body, lab, sub: circ(x, 300, 88, '#fff') + body + T(x, 440, lab, 's') + T(x, 470, sub, 's')
put(PZ, 'expl.8', title('Four forces, four carriers') + ''.join(circ(100 + k * 200, 250, 88, '#fff') for k in range(4))
    + mango(100, 235, .9) + arr(100, 290, 100, 320, INK, 3) + rect(262, 190, 76, 36, RED, 4) + rect(262, 226, 76, 36, BLUE, 4) + thin(300, 270, 300, 330, INK, 5) + rect(290, 330, 20, 8, STEEL, 2) + quarks3(500, 258, 54, ('', '', ''), 14, True) + ball(670, 235, 24, '#e3e3ec') + arr(700, 235, 740, 235, INK, 3) + ball(700, 290, 24, RED)
    + T(100, 400, 'gravity', 's') + T(100, 430, '?', 't') + T(300, 400, 'magnetism', 's') + T(300, 430, 'photon', 's') + T(500, 400, 'strong', 's') + T(500, 430, 'gluon', 's') + T(700, 400, 'weak', 's') + T(700, 430, 'W, Z', 's'))
put(PZ, 'expl.10', title('A neutron decays') + circ(210, 320, 150, '#e3e3ec') + quarks3(210, 340, 85, ('u', 'd', 'd→u'), 34) + wavy(250, 350, 460, 420, 3, 12, PUR, 5) + T(400, 460, 'W', 't') + ball(470, 430, 20, BLUE) + arr(490, 430, 600, 330, INK, 3) + arr(490, 440, 640, 450, INK, 3) + T(660, 320, 'electron', 's') + T(670, 485, 'neutrino', 's'))
put(PZ, 'expl.11', title('Particles are ripples') + field(400, 190, 520, 190, 2, INK, '#7fc4d9', 400, 190, .6) + T(400, 330, 'an electron', 's') + field(400, 440, 520, 190, 3, ORG, '#c8e6a8', 400, 440, .7) + T(400, 570, 'a photon: another kind of ripple', 's'))
order = [RED] * 6 + [BLUE] * 6 + [GREEN] * 4
put(PZ, 'expl.12', title('17 tiles, four colours') + ''.join(tile(80 + (k % 6) * 110, 100 + (k // 6) * 125, 96, 100, order[k], ['u', 'c', 't', 'd', 's', 'b', 'e', 'μ', 'τ', 'νe', 'νμ', 'ντ', 'g', 'γ', 'W', 'Z'][k], 't') for k in range(16)).replace('class="t"', 'class="t"') + tile(640, 350, 96, 100, YEL, 'H', 't') + ''.join(circ(110 + k * 170, 548, 13, c) + T(130 + k * 170, 556, l, 's', 'start') for k, (c, l) in enumerate(((RED, 'quarks'), (BLUE, 'leptons'), (GREEN, 'forces'), (YEL, 'Higgs')))))
put(PZ, 'expl.13', title('Light slips through, W drags') + rect(40, 100, 720, 430, '#e8eef8', 14) + ''.join(dot(70 + (k * 97) % 660, 130 + (k * 61) % 390, 5, '#c8d3ea') for k in range(70)) + arr(70, 220, 700, 220, YEL, 8) + T(400, 190, 'photon: fast, light', 's') + ball(220, 400, 52, PUR, 'W') + arr(280, 400, 400, 400, INK, 3) + T(480, 410, 'slow, heavy', 's'))
put(PZ, 'expl.14', title('A ring hidden under the fields') + rect(0, 80, 800, 520, '#9ccb6a', 0) + ''.join(rect(40 + (k % 4) * 190, 110 + (k // 4) * 200, 160, 90, c, 4, 'opacity=".55"') for k, c in enumerate(('#e8d57a', '#7fae4f', '#d9c28a', '#b8d98a', '#e8d57a', '#d9c28a', '#7fae4f', '#b8d98a'))) + circ(400, 340, 200, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="14 9" style="stroke-width:7"') + arr(220, 250, 300, 190, RED, 5) + arr(580, 430, 500, 490, BLUE, 5) + star(400, 340, 14, '#ffd84a') + T(400, 575, 'a tunnel far below the ground', 's'))
put(PZ, 'expl.15', title('Finer waves show finer detail') + ''.join(circ(135 + k * 265, 260, 22, '#6b6b78') for k in (0, 1, 2)).replace('135', '135') + wv(30, 260, 210, 50, 220, 0, BLUE, 5) + T(145, 400, 'wide wave:', 's') + T(145, 430, 'sees nothing', 's') + wv(300, 520, 210, 22, 110, 0, GREEN, 5) + T(410, 400, 'medium:', 's') + T(410, 430, 'the outline', 's') + wv(560, 780, 210, 10, 40, 0, RED, 4) + T(670, 400, 'very fine:', 's') + T(670, 430, 'the bumps', 's'))
put(PZ, 'expl.16', title('Rings of detector, a small bump') + ''.join(circ(230, 320, r, f) for r, f in ((210, '#c9ced8'), (160, '#7fc4d9'), (110, '#f6c744'), (60, '#9fd48a'))) + ''.join(path(f'M230,320 Q{230+60*math.cos(a)*1.6},{320+60*math.sin(a)*1.6} {230+180*math.cos(a+.25)},{320+180*math.sin(a+.25)}', 'none', 3) for a in (0, 1.1, 2.3, 3.5, 4.4, 5.4)) + thin(230, 320, 230 + 240 * math.cos(-.7), 320 + 240 * math.sin(-.7), GREEN, 9) + thin(230, 320, 230 + 240 * math.cos(2.4), 320 + 240 * math.sin(2.4), GREEN, 9)
    + thin(500, 480, 760, 480, INK, 4) + thin(500, 480, 500, 150, INK, 4) + wl([(500 + i, 470 - 8 * math.sin(i) - (140 * math.exp(-((i - 150) / 18) ** 2))) for i in range(0, 255, 3)], RED, 4) + T(630, 530, 'a small bump', 's'))
put(PZ, 'expl.18', title('Still missing') + ''.join(tile(40 + (k % 6) * 78, 100 + (k // 6) * 100, 68, 80, order[k] if k < 16 else YEL, '', 't') for k in range(17)) + ''.join(rect(560, 110 + k * 110, 200, 90, 'none', 10, 'stroke-dasharray="9 7"') for k in range(4)) + ''.join(T(660, 163 + k * 110, l, 's') for k, l in enumerate(('gravity?', 'dark matter?', 'neutrino mass?', 'why these?'))))
put(PZ, 'expl.19', title('Steps down into the very small') + ''.join(rect(60 + k * 120, 130 + k * 70, 130, 70 * (5 - k) + 20, c, 0) + T(125 + k * 120, 175 + k * 70, l, 's') for k, (l, c) in enumerate((('grain', '#e8d57a'), ('atom', SKY), ('nucleus', '#f6c4c0'), ('proton', '#f9d9a0'), ('quark', RED)))) + ''.join(circ(700 + k * 6, 460 + k * 40, 30 - k * 6, '#d9dcec').replace('class="o"', 'class="o" opacity=".%d"' % (6 - k * 2)) for k in range(2)) + qmark(715, 425, .9, GREY))
put(PZ, 'story.3', title('A plate with a wandering line') + circ(400, 320, 240, '#e3dccb') + wl([(260 + 50 * math.sin(k * 1.3) + k * 18, 140 + k * 32 + 20 * math.cos(k * 2.1)) for k in range(12)], NIGHT, 3) + ''.join(dot(260 + 50 * math.sin(k * 1.3) + k * 18, 140 + k * 32 + 20 * math.cos(k * 2.1), 6, NIGHT) for k in range(12)) + T(400, 580, 'seen through a microscope', 's'))

# ---------------------------------------------------------------- shared small pieces
def cricket(x, y, r=40): return circ(x, y, r, RED) + f'<path d="M{x-r*.7},{y-r*.7} Q{x},{y} {x-r*.7},{y+r*.7} M{x+r*.7},{y-r*.7} Q{x},{y} {x+r*.7},{y+r*.7}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="5 4"/>'
def sandheap(x, y, w=200): return path(f'M{x-w/2},{y} Q{x-w*.2},{y} {x},{y-w*.4} Q{x+w*.2},{y} {x+w/2},{y}Z', '#e8d08a', 4) + ''.join(dot(x - w * .3 + k * w * .09, y - 6 - (k % 3) * 8, 3, '#b89a50') for k in range(7))
def beam(x0, x1, y, h=26, col='#ffe680'): return f'<rect x="{x0}" y="{y-h/2}" width="{x1-x0}" height="{h}" fill="{col}" opacity=".85" stroke="{INK}" stroke-width="3" rx="6"/>'
def book(x, y, w=120, h=90, col='#c0503b'): return rect(x, y, w, h, col, 6) + rect(x + 10, y + 8, w - 20, h - 16, '#fff6e0', 3) + thin(x + w / 2, y + 8, x + w / 2, y + h - 8, INK, 3)
def clock(x, y, r=60): return circ(x, y, r, '#fff') + thin(x, y, x, y - r * .65, INK, 5) + thin(x, y, x + r * .45, y + r * .1, INK, 5) + ''.join(thin(x + r * .82 * math.sin(a * math.pi / 6), y - r * .82 * math.cos(a * math.pi / 6), x + r * .92 * math.sin(a * math.pi / 6), y - r * .92 * math.cos(a * math.pi / 6), INK, 3) for a in range(12))
def crystal(x, y, s=1): return g(poly([(-40, 30), (-24, -34), (30, -34), (46, 30)], '#d8b8f0') + thin(-24, -34, -10, 30, '#fff', 3), x, y, s)
def lens(x, y, h=150): return f'<path class="o" d="M{x},{y-h/2} Q{x+34},{y} {x},{y+h/2} Q{x-34},{y} {x},{y-h/2}Z" fill="#cfe9f7"/>'
def detector(x, y, s=1): return g(rect(-34, -30, 68, 60, STEEL, 8) + circ(0, 0, 14, '#ffd84a'), x, y, s)
def photon_arrow(x, y, ang, L=110, col=YEL): return g(arr(0, 0, L, 0, INK, 4).replace('stroke="#1f2440"', f'stroke="{INK}"'), x, y, 1, ang)
def tick(x, y, ok=True): return (f'<polyline points="{x-10},{y} {x-3},{y+9} {x+12},{y-10}" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' if ok else f'<path d="M{x-10},{y-10} L{x+10},{y+10} M{x+10},{y-10} L{x-10},{y+10}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>')
def tube_h(x, y, w, h=70): return rect(x, y - h / 2, w, h, '#eef6fa', h / 2)
def table_num(x, y, w=240, h=150):
    b = rect(x, y, w, h, '#fff', 8)
    for k in range(1, 4): b += thin(x, y + k * h / 4, x + w, y + k * h / 4, GREY, 2)
    b += thin(x + w / 2, y, x + w / 2, y + h, GREY, 2)
    for k, v in enumerate(('0.71', '0.29', '0.50', '0.50', '0.10', '0.90', '0.64', '0.36')): b += T(x + w * (.25 + .5 * (k % 2)), y + h / 4 * (k // 2) + h / 8 + 7, v, 's')
    return b
def arrow_down_up(x, y): return ''
def pendulum(): return ''

# ---------------------------------------------------------------- quantum
put(QU, 'summary', title('Far apart, still matching') + rect(30, 250, 220, 260, '#e8eef8', 12) + T(140, 290, 'lab A', 't') + detector(140, 360) + ''.join(tick(80 + k * 30, 455, k % 2 == 0) for k in range(5)) + rect(550, 250, 220, 260, '#e8eef8', 12) + T(660, 290, 'lab B', 't') + detector(660, 360) + ''.join(tick(590 + k * 30, 455, k % 2 == 0) for k in range(5)) + crystal(400, 150, 1.2) + dashed([(360, 170), (250, 330)], PUR, 4) + dashed([(440, 170), (550, 330)], PUR, 4) + ball(300, 255, 11, YEL) + ball(500, 255, 11, YEL) + T(400, 560, 'one pair, two far labs, same ticks', 's'))
put(QU, 'roots.0', title('A net of jewels') + rect(0, 0, 800, 600, NIGHT, 0) + ''.join(star(40 + (k * 131) % 740, 90 + (k * 71) % 500, 3, '#fff3b8') for k in range(25)) + ''.join(thin(100 + k * 100, 120, 100 + k * 100, 540, '#8aa0d8', 3) + thin(60, 140 + k * 70, 740, 140 + k * 70, '#8aa0d8', 3) for k in range(7)).replace('range(7)', '') + ''.join(circ(100 + i * 100, 140 + j * 70, 9, '#4aa3df') for i in range(7) for j in range(6) if (i, j) not in ((1, 2), (5, 3))) + circ(200, 280, 15, '#ffd84a') + circ(600, 350, 15, '#ffd84a') + T(400, 580, 'two jewels, far apart, one glow', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'), NIGHT)
put(QU, 'term.3', title('A very small step') + ''.join(rect(380 + k * 70, 480 - k * 70, 70, 70 + k * 70, '#d9a43a', 0) for k in range(5)) + rect(140, 480, 30, 5, RED, 1) + T(155, 450, 'one tiny step', 's') + T(155, 530, '6.6 x 10^-34'.replace('^-34', '⁻³⁴'), 's') + T(600, 580, 'a giant staircase', 's') + arr(155, 470, 155, 486, RED, 2))
put(QU, 'term.4', title('An electron around a centre') + circ(400, 320, 48, RED) + circ(400, 320, 170, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="9 8"') + ball(400 + 170 * math.cos(-.8), 320 + 170 * math.sin(-.8), 20, BLUE) + T(560, 180, 'electron', 's') + T(400, 400, 'centre', 's'))
def polar(x, y, ang, f, hatch):
    b = f'<clipPath id="c{ang}{x}"><circle cx="{x}" cy="{y}" r="110"/></clipPath>' + circ(x, y, 110, f)
    for k in range(-6, 7): b += thin(x - 110 + 0, y + k * 18, x + 110, y + k * 18, INK, 3) if hatch == 'h' else thin(x + k * 18, y - 110, x + k * 18, y + 110, INK, 3)
    return f'<g clip-path="url(#c{ang}{x})">' + b[b.index('<circle'):].replace('<circle class="o"', '<circle class="o" style="stroke:none"', 1) + '</g>' + f'<circle cx="{x}" cy="{y}" r="110" fill="none" stroke="{INK}" stroke-width="4"/>'
put(QU, 'term.6', title('Two polarising lenses') + circ(330, 310, 110, '#e8eef8') + ''.join(thin(330 + k * 18, 215 + abs(k) ** 2 * .05, 330 + k * 18, 405 - abs(k) ** 2 * .05, INK, 2) for k in range(-5, 6)) + circ(470, 310, 110, '#f8eee0').replace('class="o"', 'class="o" fill-opacity=".6"') + ''.join(thin(375 + 0, 220 + k * 18, 565, 220 + k * 18, INK, 2) for k in range(0, 10) if 220 + k * 18 < 400) + f'<clipPath id="ov"><circle cx="330" cy="310" r="110"/></clipPath><circle cx="470" cy="310" r="110" fill="#1f2440" opacity=".75" clip-path="url(#ov)"/>' + T(400, 520, 'turned a quarter turn:', 's') + T(400, 550, 'dark where they cross', 's'))
put(QU, 'term.8', title('A photon with two parts') + dot(400, 310, 12, YEL) + arr(400, 310, 400, 120, BLUE, 6).replace('<line', '<line opacity=".55"').replace('<polygon', '<polygon opacity=".55"') + arr(400, 310, 600, 310, RED, 6).replace('<line', '<line opacity=".55"').replace('<polygon', '<polygon opacity=".55"') + T(400, 100, 'upright', 's') + T(640, 335, 'sideways', 's') + ball(400, 310, 22, '#fff3b8'))
put(QU, 'term.9', title('Light on, or light off?') + arr(80, 300, 330, 300, INK, 6) + ball(110, 300, 20, YEL) + rect(340, 200, 200, 200, STEEL, 12) + circ(440, 300, 50, '#ffd84a') + T(440, 440, 'on or off', 's') + T(200, 270, 'a photon', 's'))
put(QU, 'term.11', title('One pixel lights up') + ''.join(rect(180 + (k % 8) * 55, 120 + (k // 8) * 55, 55, 55, '#ffd84a' if k == 21 else '#e3e3ec', 0) for k in range(48)) + arr(660, 130, 580, 240, INK, 5) + T(650, 110, 'a photon', 's'))
for key, lab in (('term.15', ''), ('expl.12', 1)):
    views = [('Copenhagen', 'cloud'), ('pilot wave', 'pilot'), ('many worlds', 'worlds'), ('collapse', 'collapse')]
    body = title('One table of results') if key == 'expl.12' else title('One result, many pictures')
    body += table_num(280, 215, 240, 160)
    pos = [(110, 120), (690, 120), (110, 480), (690, 480)]
    for (x, y), (nm, ic) in zip(pos, views):
        body += circ(x, y, 70, '#fff') + arr(*((272, 222) if x < 400 and y < 300 else (528, 222) if y < 300 else (272, 368) if x < 400 else (528, 368)), x + (62 if x < 400 else -62), y + (50 if y < 300 else -50), INK, 3)
        if ic == 'cloud': body += dots(x, y, 36, 22, BLUE, 3, 4)
        elif ic == 'pilot': body += wv(x - 50, x + 50, y, 14, 50, 0, BLUE, 3) + ball(x, y, 9, RED)
        elif ic == 'worlds': body += path(f'M{x-50},{y} L{x},{y} L{x+50},{y-30} M{x},{y} L{x+50},{y+30}', 'none', 4)
        else: body += wv(x - 50, x, y, 14, 50, 0, BLUE, 3) + dot(x + 28, y, 9, RED)
        if key == 'expl.12': body += T(x, y + 100, nm, 's')
    put(QU, key, body)
put(QU, 'term.19', title('A photon and a cricket ball') + tube_h(40, 200, 330, 100) + dot(120, 200, 9, YEL) + wv(140, 350, 200, 26, 120, 0, BLUE, 3) + cricket(560, 300, 48) + dots(560, 300, 130, 40, GREY, 3, 4).replace('4"', '4"') + T(200, 300, 'one photon, calm', 's') + T(560, 450, 'ball, hit by a swarm', 's').replace('560', '580'))
put(QU, 'term.21', title('A very cold machine') + ''.join(rect(220 + k * 20, 100 + k * 90, 360 - k * 40, 22, STEEL, 4) + thin(260 + k * 20, 122 + k * 90, 260 + k * 20, 190 + k * 90, '#b58a3a', 6) + thin(540 - k * 20, 122 + k * 90, 540 - k * 20, 190 + k * 90, '#b58a3a', 6) for k in range(4)) + rect(380, 460, 40, 24, '#2a2f45', 3) + T(620, 520, 'tiny chip', 's') + arr(580, 505, 430, 478, INK, 3) + T(190, 160, 'cold metal', 's', 'end'))
put(QU, 'term.22', title('Identical particles, one by one') + rect(60, 270, 120, 100, STEEL, 8) + ''.join(ball(215 + k * 55, 320, 14, BLUE) for k in range(10)))
put(QU, 'term.23', title('Atoms keep time') + clock(200, 300, 100) + atom(560, 300, 1.1, 2, 9) + wv(600, 740, 300, 20, 54, 0, RED, 4) + T(200, 450, 'clock', 's') + T(560, 450, 'atom with a wave', 's'))
prot = path('M140,330 C100,230 220,150 320,190 C410,70 540,110 520,220 C650,230 680,350 580,400 C560,500 420,520 360,450 C260,520 150,450 140,330Z', '#f0b0c0', 4)
put(QU, 'term.24', title('A molecule fits a groove') + prot + path('M330,230 L380,330 L440,260Z', CREAM, 4) + poly([(370, 280), (400, 330), (430, 290)], YEL) + ball(520, 560, 0, YEL) + T(400, 560, 'big protein, small molecule', 's'))
banana = path('M190,300 Q230,500 520,430 Q640,390 650,300 L625,300 Q600,370 510,385 Q300,430 240,280Z', '#f6d75a', 4)
put(QU, 'term.28', title('Potassium sends out a +') + banana + T(400, 365, 'K', 't') + ball(660, 180, 22, RED, '+') + arr(520, 340, 630, 215, INK, 4) + T(380, 560, 'a banana holds potassium', 's'))
put(QU, 'term.30', title('Wave and particle') + circ(400, 310, 190, '#fff') + f'<clipPath id="h1"><rect x="210" y="120" width="190" height="380"/></clipPath><clipPath id="h2"><rect x="400" y="120" width="190" height="380"/></clipPath><g clip-path="url(#h1)">' + ''.join(f'<circle cx="400" cy="310" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for r in (40, 80, 120, 160)) + '</g><g clip-path="url(#h2)">' + dots(500, 310, 90, 18, RED, 5, 8) + '</g>' + thin(400, 120, 400, 500, INK, 3) + T(300, 550, 'ripples', 's') + T(500, 550, 'dots', 's'))
put(QU, 'term.31', title('A torch gives out energy') + circ(250, 280, 80, '#fff3b8') + rect(220, 355, 60, 60, STEEL, 6) + ''.join(thin(250 + 100 * math.cos(a), 280 + 100 * math.sin(a), 250 + 130 * math.cos(a), 280 + 130 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 5 - 2.5 for k in range(6)]) + ''.join(dot(420 + k * 30, 220 + (k % 3) * 40, 6, YEL) for k in range(7)) + thin(660, 130, 660, 500, INK, 4) + ''.join(thin(645, 500 - k * 37, 675, 500 - k * 37, INK, 3) for k in range(11)) + T(660, 540, 'joules', 's'))
put(QU, 'term.32', title('Sand and light') + sandheap(200, 470, 300) + beam(420, 760, 360) + qmark(400, 320, 1.3) + T(200, 530, 'sand', 's') + T(590, 410, 'light', 's'))
put(QU, 'term.33', title('An eraser on a cloth ramp') + poly([(100, 480), (660, 480), (660, 220)], '#7fae9a') + wl([(100 + k * 50, 482 - k * 24 + 10 * math.sin(k * 2)) for k in range(12)], '#fff', 3) + g(rect(-45, -22, 90, 40, '#f4a6b8', 6) + rect(-45, -22, 30, 40, '#6b8fe0', 6), 440, 330, 1, -26) + thin(100, 482, 700, 482, INK, 4))
put(QU, 'term.36', title('Spin up, spin down') + circ(250, 310, 100, '#fff') + arr(250, 400, 250, 230, RED, 8) + circ(550, 310, 100, '#fff') + arr(550, 220, 550, 390, BLUE, 8) + T(250, 480, 'up', 's') + T(550, 480, 'down', 's'))
put(QU, 'term.37', title('A far star and a lab lens') + rect(0, 0, 800, 600, NIGHT, 0) + star(130, 120, 14, '#ffd84a') + lens(640, 460, 110) + thin(640, 440, 640, 540, INK, 0) + dashed([(140, 130), (630, 450)], '#fff3b8', 3) + ''.join(star((k * 211) % 780 + 20, (k * 97) % 560 + 20, 3) for k in range(1, 14)) + T(220, 80, 'a far star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(640, 570, 'lab lens', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'), NIGHT)
# explanations
def rings(x, y, R=75, lab=''):
    return circ(x, y, R, '#fff') + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{NIGHT}" stroke-width="5" stroke-dasharray="3 8" stroke-linecap="round"/>' for r in (R * .3, R * .6, R * .88))
def cluster(x, y): return ''.join(ball(x + dx, y + dy, 14, ORG) for dx, dy in ((0, 0), (28, 0), (-28, 0), (14, 24), (-14, 24), (14, -24), (-14, -24), (0, 48), (0, -48)))
put(QU, 'expl.3', title('Electrons and big molecules make rings') + rect(30, 120, 90, 70, STEEL, 8) + T(75, 220, 'electron gun', 's') + ''.join(ball(150 + k * 30, 155, 8, BLUE) for k in range(3)) + poly([(250, 125), (300, 125), (310, 190), (240, 190)], '#d8b8f0') + T(275, 220, 'thin crystal', 's') + arr(320, 155, 440, 155, INK, 3) + rings(580, 155, 85) + T(580, 275, 'rings of dots', 's')
    + cluster(75, 410) + T(75, 505, 'big molecule', 's') + arr(130, 410, 230, 410, INK, 3) + poly([(250, 380), (300, 380), (310, 445), (240, 445)], '#d8b8f0') + arr(320, 410, 440, 410, INK, 3) + rings(580, 410, 85) + T(580, 530, 'the same rings', 's'))
put(QU, 'expl.4', title('Half pass, half stop') + g(arr(0, 0, 130, 0, INK, 6), 90, 330, 1, -45).replace('transform="translate(90 330) rotate(-45)', 'transform="translate(90 400) rotate(-45)') + ball(90, 400, 14, YEL) + T(140, 500, 'photon at 45°', 's').replace('140', '150')
    + lens(420, 330, 270) + ''.join(thin(420 + k * 0, 210 + k * 28, 420, 214 + k * 28, INK, 0) for k in range(1)) + ''.join(thin(404, 200 + k * 26, 436, 200 + k * 26, INK, 4) for k in range(1, 9)) + dashed([(160, 330), (700, 200)], BLUE, 4) + T(600, 170, 'passes: 1 in 2', 's') + dashed([(160, 330), (700, 470)], RED, 4) + T(600, 510, 'stopped: 1 in 2', 's'))
put(QU, 'expl.5', title('Hidden coin, or a mix?') + path('M80,300 L280,300 L260,480 L100,480Z', STEEL, 4).replace('<path class="o"', '<path class="o" ') + T(180, 280, 'steel tumbler', 's') + circ(180, 440, 26, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 5"') + T(180, 560, 'already heads or tails', 's') + thin(400, 100, 400, 560, GREY, 3) + dot(580, 340, 12, YEL) + arr(580, 340, 580, 190, BLUE, 6).replace('<line', '<line opacity=".5"').replace('<polygon', '<polygon opacity=".5"') + arr(580, 340, 720, 340, RED, 6).replace('<line', '<line opacity=".5"').replace('<polygon', '<polygon opacity=".5"') + T(580, 420, 'a mix that', 's') + T(580, 448, 'can add and cancel', 's'))
bub = lambda x, y, lab, body: path(f'M{x-85},{y-60} Q{x-85},{y-85} {x-55},{y-85} L{x+55},{y-85} Q{x+85},{y-85} {x+85},{y-60} L{x+85},{y+40} Q{x+85},{y+65} {x+55},{y+65} L{x+10},{y+65} L{x-15},{y+95} L{x-20},{y+65} L{x-55},{y+65} Q{x-85},{y+65} {x-85},{y+40}Z', '#fff', 3) + body + T(x, y + 135, lab, 's')
put(QU, 'expl.6', title('Four stories for one click') + detector(400, 520, .9) + arr(180, 520, 350, 520, YEL, 4) + ''.join(thin(400, 480, 400, 470, INK, 0) for _ in range(1))
    + bub(120, 200, 'Copenhagen', wl(sine(60, 200, 120, 14, 50), BLUE, 4) + dot(150, 210, 5, RED)) + bub(320, 200, 'pilot wave', wv(260, 380, 210, 12, 60, 0, BLUE, 3) + ball(320, 210, 9, RED)) + bub(520, 200, 'many worlds', path('M460,210 L520,210 L575,175 M520,210 L575,245', 'none', 4)) + bub(700, 200, 'collapse', wv(660, 700, 210, 12, 40, 0, BLUE, 3) + dot(715, 210, 9, RED)) + T(400, 440, 'what really happened?', 's'))
put(QU, 'expl.7', title('One crystal, two linked photons') + rect(30, 280, 90, 50, '#e3524a', 8) + beam(120, 330, 305, 10, '#ff6a6a') + crystal(370, 305, 1.1) + arr(400, 290, 515, 175, PUR, 4) + arr(400, 320, 515, 435, PUR, 4) + arr(565, 160, 640, 160, PUR, 3) + arr(565, 450, 640, 450, PUR, 3) + lens(540, 160, 90) + lens(540, 450, 90) + detector(680, 160, .8) + detector(680, 450, .8) + ''.join(tick(610 + k * 30, 100, k % 2 == 0) for k in range(4)).replace('610', '610') + ''.join(tick(610 + k * 30, 520, k % 2 == 0) for k in range(4)) + T(75, 360, 'laser', 's'))
labs = [('1972', 'first test'), ('1982', 'better test'), ('1998', 'far apart'), ('2015', 'no loopholes')]
put(QU, 'expl.10', title('Testing it, again and again') + thin(60, 270, 740, 270, INK, 5) + ''.join(circ(120 + k * 190, 270, 14, ORG) + T(120 + k * 190, 235, y, 't') + rect(70 + k * 190, 300, 100, 70, STEEL, 8) + circ(120 + k * 190, 335, 16, '#ffd84a') + T(120 + k * 190, 410, l, 's') for k, (y, l) in enumerate(labs)) + circ(400, 490, 40, '#e0b84a') + T(400, 497, '2022', 's') + T(400, 565, 'Nobel medal', 's'))
put(QU, 'expl.14', title('Energy levels at work') + ''.join(circ(400, 300, 0, 'none') for _ in range(1)) + rect(305, 270, 190, 60, '#fff', 10) + T(400, 308, 'energy levels', 't')
    + rect(70, 90, 80, 140, '#2a2f45', 14) + rect(80, 105, 60, 100, '#7fc4d9', 4) + T(110, 255, 'phone', 's') + thin(160, 160, 300, 285, INK, 3)
    + circ(660, 150, 55, '#fff3b8') + rect(635, 205, 50, 40, STEEL, 4) + T(660, 275, 'LED bulb', 's') + thin(610, 190, 500, 285, INK, 3)
    + rect(60, 400, 170, 120, '#e3e3ec', 20) + circ(145, 460, 34, '#2a2f45') + T(145, 560, 'MRI scanner', 's') + thin(180, 400, 320, 330, INK, 3)
    + clock(650, 450, 60) + T(650, 545, 'wall clock', 's') + thin(610, 410, 490, 330, INK, 3))
put(QU, 'expl.16', title('One equation, two answers') + rect(240, 90, 320, 130, '#2f4a3a', 8) + T(400, 165, '(iγ∂ − m) ψ = 0', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + arr(330, 235, 190, 380, INK, 4) + arr(470, 235, 610, 380, INK, 4) + ball(190, 440, 55, BLUE) + T(190, 455, '−', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#fff"') + T(190, 540, 'electron', 's') + ball(610, 440, 55, RED) + T(610, 455, '+', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#fff"') + T(610, 540, 'positron', 's'))
sh = lambda x, y, pts: wl([(x + a, y + b) for a, b in pts], BROWN, 6)
put(QU, 'expl.17', title('A string, three shapes, which one?') + thin(60, 140, 740, 140, INK, 3) + thin(60, 330, 740, 330, INK, 3) + thin(60, 520, 740, 520, INK, 3)
    + wv(80, 720, 140, 40, 640, 0, BROWN, 7).replace('stroke="#a9794a"', 'stroke="#a9794a"').replace('', '') + T(400, 205, 'electron?', 's')
    + wl([(80 + i, 330 - 40 * math.sin(2 * math.pi * i / 320)) for i in range(0, 641, 4)], BROWN, 7) + T(400, 395, 'photon?', 's')
    + wl([(80 + i, 520 - 40 * math.sin(3 * math.pi * i / 320 * 1.5) * math.sin(math.pi * i / 640) * 1.0) for i in range(0, 641, 4)], BROWN, 7) + T(400, 585, 'quark?', 's') + qmark(740, 80, .8))
put(QU, 'expl.18', title('Same readings') + rect(40, 400, 720, 30, '#c9b17a', 4) + rect(150, 250, 70, 150, '#7fc4d9', 12) + rect(165, 210, 40, 40, '#9fb0c8', 4) + rect(155, 300, 60, 50, '#fff', 3) + T(185, 332, 'Q', 's') + T(185, 200, 'quantum water', 's') + path('M520,290 L620,290 L605,400 L535,400Z', '#dff1fb', 4) + T(570, 270, 'tap water', 's') + rect(130, 470, 110, 70, '#fff', 6) + T(185, 515, 'pH 7.0', 's') + rect(515, 470, 110, 70, '#fff', 6) + T(570, 515, 'pH 7.0', 's') + T(400, 575, 'tests show nothing different', 's'))
put(QU, 'expl.19', title('How big is the error?') + rect(30, 130, 740, 50, '#f6d75a', 4) + ''.join(thin(50 + k * 30, 130, 50 + k * 30, 130 + (24 if k % 5 == 0 else 14), INK, 3) for k in range(24)) + T(400, 215, 'a ruler as long as India', 's') + rect(750, 130, 6, 50, RED, 0) + arr(715, 260, 752, 190, RED, 4) + T(710, 290, 'the error', 's') + ''.join(rect(70 + k * 240, 380, 220, 170, '#fff', 12) + qmark(180 + k * 240, 490, 1.2) + T(180 + k * 240, 420, l, 's') for k, l in enumerate(('particle?', 'wave?', 'measurement?'))))


def reuse(a, ka, b, kb): out[f'{b}__{kb}'] = out[f'{a}__{ka}']
def telescope(x, y, ang=-35, s=1):
    return thin(x, y, x - 50 * s, y + 130 * s, INK, 6) + thin(x, y, x + 50 * s, y + 130 * s, INK, 6) + thin(x, y, x, y + 130 * s, INK, 6) + g(rect(-20, -170 * s / 2 * 0 - 25, 220 * s, 50, '#6b8fe0', 8) + rect(190 * s, -32, 40, 64, STEEL, 6), x - 20, y - 20, 1, ang)
def pair_star(x, y): return ''
# ---------------------------------------------------------------- unfinished theories
put(UN, 'term.3', title('A chip and its energy steps') + rect(110, 260, 190, 130, '#2a7a5a', 10) + ''.join(rect(125 + k * 40, 285, 30, 30, '#d9a43a', 3) + thin(140 + k * 40, 390, 140 + k * 40, 420, INK, 5) + thin(140 + k * 40, 260, 140 + k * 40, 235, INK, 5) for k in range(4)) + ''.join(rect(400 + k * 80, 480 - k * 80, 80, 80 + k * 80, '#d9a43a', 0) for k in range(4)) + T(210, 480, 'chip', 's') + T(560, 588, 'energy steps', 's'))
put(UN, 'term.4', title('Time and space on one pitch') + el(400, 320, 330, 200, '#9ccb6a') + el(400, 320, 330, 200, 'none') + rect(230, 260, 340, 120, '#e8d08a', 6) + thin(230, 410, 570, 410, RED, 6) + ''.join(thin(230 + k * 34, 400, 230 + k * 34, 420, RED, 3) for k in range(11)) + T(400, 450, 'tape measure', 's') + clock(400, 320, 52) + T(400, 165, 'a stadium', 's'))
put(UN, 'term.6', title('A bright dot as big as Earth') + earth(250, 320, 100) + T(250, 470, 'Earth', 's') + circ(560, 320, 100, '#fff') + ''.join(thin(560 + math.cos(a) * 112, 320 + math.sin(a) * 112, 560 + math.cos(a) * 132, 320 + math.sin(a) * 132, '#f2a516', 4) for a in [k * math.pi / 6 for k in range(12)]) + T(560, 470, 'a dead star', 's'))
bb, lp, rp = scale(400, 260, 30)
put(UN, 'term.7', title('A dead star tips the scale') + bb + circ(lp[0], lp[1] - 38, 28, '#fff') + T(lp[0], 560, 'dead star', 's') + sunc(rp[0], rp[1] - 55, 34) + circ(rp[0] + 60, rp[1] - 26, 14, '#ffd84a') + T(rp[0], 560, '1.4 Suns', 's'))
put(UN, 'term.9', title('A ball marked +1 at the centre') + atom(400, 310, 1.8, 3, 7).replace('r="16"', 'r="16"') + ball(400, 310, 34, RED, '+1') + T(400, 540, 'the proton', 's'))
put(UN, 'term.10', title('A point, an arrow, infinity') + dot(250, 320, 12) + arr(250, 320, 250, 180, RED, 6) + T(520, 350, '∞', 't').replace('class="t"', 'class="t" style="font-size:150px"') + T(250, 400, 'a point', 's') + T(520, 400, 'infinite', 's'))
put(UN, 'term.11', title('Infinity shrunk to a number') + T(400, 190, '∞', 't').replace('class="t"', 'class="t" style="font-size:140px"') + arr(400, 220, 400, 360, INK, 6) + T(400, 440, '0.00116', 't') + T(400, 500, 'small, and it matches', 's'))
put(UN, 'term.12', title('Tiny against a proton') + circ(400, 320, 220, '#ffe3d0') + quarks3(400, 340, 120, ('u', 'u', 'd'), 50) + dot(640, 450, 3, INK) + circ(640, 450, 12, 'none') + arr(690, 520, 650, 460, INK, 3) + T(690, 560, 'Planck length', 's').replace('690', '640') + T(250, 560, 'a proton', 's'))
reuse(PZ, 'term.31', UN, 'term.13')
put(UN, 'term.14', title('A gravity packet?') + wv(60, 740, 330, 50, 200, 0, GREEN, 6) + ball(330, 288, 22, YEL, '') + qmark(330, 220, 1) + T(400, 460, 'gravity: a wave', 's') + T(400, 500, 'but is there a packet?', 's'))
put(UN, 'term.17', title('A plucked string, blurred') + thin(60, 330, 60, 330, INK, 1) + ''.join(wl([(80 + i, 330 - a * math.sin(math.pi * i / 640)) for i in range(0, 641, 8)], BROWN, 8).replace('<polyline', f'<polyline opacity="{o}"') for a, o in ((110, .25), (60, .3), (0, .35), (-60, .3), (-110, .25))) + circ(80, 330, 10, STEEL) + circ(720, 330, 10, STEEL))
put(UN, 'term.22', title('Does every particle have a partner?') + ''.join(ball(150 + k * 250, 380, 50, [BLUE, RED, GREEN][k]) + circ(150 + k * 250, 200, 50, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="8 7"') + qmark(150 + k * 250, 225, 1.1, GREY) for k in range(3)))
reuse(PZ, 'term.25', UN, 'term.23'); reuse(PZ, 'term.24', UN, 'term.24')
put(UN, 'term.25', title('A faint cloud round a galaxy') + circ(400, 320, 250, '#e6eef5').replace('class="o"', 'class="o" fill-opacity=".5" stroke-dasharray="9 8"') + galaxy(400, 320, 1.2))
put(UN, 'term.26', title('Galaxy flying outward, faster') + galaxy(400, 320, .8) + ''.join(arr(400 + dx * 90, 320 + dy * 90, 400 + dx * (90 + L), 320 + dy * (90 + L), RED, 5) for dx, dy, L in ((1, 0, 40), (-1, 0, 40), (0, -1, 30), (0, 1, 30), (.7, -.7, 70), (-.7, .7, 70), (.7, .7, 50), (-.7, -.7, 50))))
put(UN, 'term.27', title('A book into smoke, letters kept') + book(120, 380, 200, 130) + ''.join(wl([(220 + 20 * math.sin(k + i / 20), 370 - i) for i in range(0, 250, 6)], '#9aa0ab', 6).replace('<polyline', '<polyline opacity=".6"') for k in (0, 1, 2)) + ''.join(T(190 + 70 * k + 12 * math.sin(k * 2), 270 - 45 * k - 40, l, 't') for k, l in enumerate('ABC')) + ''.join(T(430 + 110 * k, 200 - 30 * (k % 2), l, 't') for k, l in enumerate('DEF')))
put(UN, 'term.28', title('Telescope aimed at one spot') + rect(0, 0, 800, 600, NIGHT, 0) + ''.join(star(random.Random(k).randint(20, 780), random.Random(k + 99).randint(30, 380), 3) for k in range(24)) + circ(560, 150, 44, 'none').replace('fill="none"', 'fill="none" stroke="#ffd84a" stroke-dasharray="8 6"').replace('class="o"', 'class="o" style="stroke:#ffd84a"') + star(560, 150, 7, '#ffd84a') + telescope(250, 470, -46, 1) + rect(0, 570, 800, 30, '#1b1f38', 0), NIGHT)
put(UN, 'term.29', title('Look, write, tick or cross') + telescope(190, 400, -30, .9) + rect(470, 150, 240, 320, '#fff', 10) + ''.join(thin(490, 210 + k * 70, 690, 210 + k * 70, GREY, 2) for k in range(4)) + tick(520, 190, True) + tick(520, 260, False) + tick(520, 330, True) + T(610, 195, 'seen', 's') + T(610, 265, 'not seen', 's').replace('610', '620') + T(610, 335, 'seen', 's'))
reuse(PZ, 'term.28', UN, 'term.30'); reuse(PZ, 'term.30', UN, 'term.31'); reuse(PZ, 'term.12', UN, 'term.33'); reuse(QU, 'term.32', UN, 'term.34'); reuse(PZ, 'term.8', UN, 'term.36')
put(UN, 'term.38', title('Zero and plus one') + ball(250, 320, 110, '#e3e3ec', '0', 't').replace('<text class="t"', '<text class="t" style="font-size:70px"') + ball(550, 320, 110, RED, '+1', 't').replace('<text class="t"', '<text class="t" style="font-size:70px"') + T(250, 500, 'neutron', 's') + T(550, 500, 'proton', 's'))
put(UN, 'expl.0', title('Two theories, two halves of the ladder') + rect(80, 80, 640, 215, '#f8d9a0', 12) + rect(80, 295, 640, 215, '#bfe3f5', 12) + galaxy(250, 150, .55) + circ(400, 190, 22, BLUE) + el(560, 170, 40, 15, '#ffd84a', -10) + T(420, 270, 'general relativity', 't') + atom(250, 400, .6, 2, 8) + proton(430, 410, 38) + ball(570, 410, 8, RED) + T(420, 490, 'quantum theory', 't') + T(60, 120, 'huge', 's', 'end').replace('60', '70') + T(70, 480, 'tiny', 's', 'end').replace('60', '70'))
put(UN, 'expl.2', title('Steps, and a cloud of chances') + ''.join(rect(50 + k * 60, 470 - k * 60, 60, 60 + k * 60, '#d9a43a', 0) for k in range(5)) + ball(80, 440, 20, BLUE).replace('80', '80') + T(200, 560, 'rests only on steps', 's') + circ(570, 300, 160, '#fff') + dots(570, 300, 120, 55, BLUE, 8, 6) + circ(570, 300, 14, RED) + T(570, 500, 'where one electron may be found', 's'))
put(UN, 'expl.6', title('Where the sums give infinity') + ''.join(path(f'M{x-120},120 Q{x-70},320 {x-3},{440} L{x+3},{440} Q{x+70},320 {x+120},120Z', '#d8b8f0', 4) + dot(x, 440, 6, RED) + T(x, 490, lab, 's') + T(x, 520, 'sums: infinity', 's') for x, lab in ((220, 'inside a black hole'), (580, 'start of the universe'))))
put(UN, 'expl.8', title('One small magnet, the whole Earth') + earth(570, 380, 140) + rect(120, 330, 160, 70, '#6b6b78', 6) + rect(120, 330, 80, 70, RED, 6) + rect(200, 330, 80, 70, BLUE, 6) + thin(200, 400, 200, 460, INK, 6) + rect(190, 460, 20, 8, STEEL, 2) + arr(330, 380, 330, 300, GREEN, 6) + T(330, 280, 'tiny: one small magnet', 's').replace('330', '260') + arr(450, 270, 450, 350, RED, 8) + T(540, 190, 'the whole Earth', 's') + T(200, 545, 'a fridge magnet holds a pin', 's'))
put(UN, 'expl.12', title('Smooth cloth, or threads?') + rect(40, 140, 320, 240, '#e3b0c0', 12) + ''.join(thin(40, 140 + k * 15, 360, 140 + k * 15, '#e3b0c0', 1) for k in range(1)) + circ(200, 260, 90, '#fff') + ''.join(thin(130 + k * 28, 200, 130 + k * 28, 320, '#c0503b', 6) + thin(130, 215 + k * 25, 270, 215 + k * 25, '#2a6fb0', 6) for k in range(1, 5)) + T(200, 440, 'looks smooth, is threads', 's')
    + rect(440, 140, 320, 240, '#e8eef8', 12) + circ(600, 260, 90, '#fff') + ''.join(circ(560 + (k % 3) * 40, 230 + (k // 3) * 40, 17, 'none') for k in range(6)) + qmark(740, 170, .6) + T(600, 440, 'looks smooth, maybe loops?', 's'))
put(UN, 'expl.13', title('Two diamonds falling, each a double image') + rect(150, 90, 500, 380, '#eef6fa', 28) + ''.join(poly([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)], '#8fd0f0') for x, y in ((310, 240), (490, 240))) + ''.join(poly([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)], '#8fd0f0').replace('class="o"', 'class="o" opacity=".35"') for x, y in ((345, 260), (525, 260))) + arr(400, 330, 400, 410, INK, 5) + rect(90, 480, 620, 30, '#c9b17a', 4) + T(400, 560, 'inside a vacuum can', 's'))
put(UN, 'expl.16', title('A book into a black disc') + circ(560, 310, 80, NIGHT) + ''.join(wl([(560 + 80 * math.cos(a) + 40 * k * math.cos(a), 310 + 80 * math.sin(a) + 40 * k * math.sin(a) + 0) for k in (0, 1, 2)], '#9aa0ab', 3).replace('<polyline', '<polyline opacity=".5"') for a in (-1.2, -.6, 0, .6, 1.2)) + g(book(0, 0, 90, 70), 130, 300, 1, 20) + arr(240, 330, 460, 310, INK, 5) + dots(680, 200, 70, 25, '#bbb', 3, 4) + T(680, 120, 'is it in the mist?', 's') + T(400, 520, 'are the words in the mist?', 's'))
put(UN, 'expl.17', title('A temperature, and one molecule') + rect(70, 270, 160, 180, '#f6c744', 10) + el(150, 270, 80, 18, '#8a5a2b') + rect(250, 330, 14, 120, '#fff', 6) + rect(255, 400, 4, 50, RED, 0) + rect(180, 220, 14, 50, STEEL, 3) + T(150, 500, 'tea: 70 degrees', 's') + circ(400, 330, 90, '#fff') + ball(370, 320, 14, BLUE) + T(400, 460, 'one molecule: no temperature', 's').replace('class="s"', 'class="s" style="font-size:18px"') + circ(640, 330, 90, '#fff') + qmark(640, 355, 1.2) + T(640, 460, 'space: ?', 's'))
# ---------------------------------------------------------------- waves of matter
def band(x, n, seed):
    R2 = random.Random(seed); b = ''
    for _ in range(n):
        while True:
            y = R2.uniform(-1, 1) * 240
            if R2.random() < math.cos(y / 240 * 3 * math.pi) ** 2 * math.exp(-(y / 220) ** 2): break
        b += dot(round(x + R2.uniform(2, 30)), round(300 + y), 3, NIGHT)
    return b
put(WM, 'summary', title('Dots add up to stripes') + rect(40, 250, 90, 100, STEEL, 8) + ''.join(dot(150 + k * 25, 300, 5, BLUE) for k in range(4)) + slits_wall(300, (250, 350), 480, 24).replace('0 560', '0 560') + rect(600, 60, 40, 480, '#fff', 3) + band(602, 800, 4) + T(310, 570, 'two slits', 's') + T(620, 575, 'screen', 's'))
def gap_panel(x0, gap, streak_h, lab, lab2):
    c = 140 + 0; b = circ(x0 + 20, 300, 14, YEL) + rect(x0 + 120, 120, 24, 300 - gap / 2 - 120, '#c0a060', 4) + rect(x0 + 120, 300 + gap / 2, 24, 480 - 300 - gap / 2, '#c0a060', 4)
    b += rect(x0 + 300, 120, 24, 360, '#fff', 3) + el(x0 + 312, 300, 10, streak_h, '#ffd84a') + T(x0 + 132, 520, lab, 's') + T(x0 + 312, 560, lab2, 's')
    return b + arr(x0 + 40, 300, x0 + 110, 300, YEL, 3)
put(WM, 'roots.0', title('The smaller the gap, the wider the spread') + gap_panel(20, 28, 150, 'narrow gap', 'wide streak') + gap_panel(420, 170, 28, 'wide gap', 'narrow streak') + thin(400, 100, 400, 540, GREY, 2))
put(WM, 'term.0', title('A few dots begin a picture') + rect(130, 100, 540, 420, NIGHT, 12) + ''.join(dot(random.Random(k).randint(240, 560), random.Random(k + 7).randint(170, 450), 7, '#ffd84a') for k in range(18)) + T(400, 565, 'a few bright dots, not yet a picture', 's'))
put(WM, 'term.1', title('An electron ring in an atom') + circ(400, 310, 200, '#fff') + circ(400, 310, 110, 'none').replace('fill="none"', 'fill="none" stroke="#4aa3df" stroke-width="12" opacity=".6"').replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:12;opacity:.6"') + circ(400, 310, 12, RED) + T(400, 560, 'tiny dot, wave in a ring', 's'))
put(WM, 'term.3', title('Rings in a tray, busy and calm') + rect(50, 110, 700, 380, '#bfe3f5', 24) + ''.join(f'<circle cx="260" cy="300" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/><circle cx="460" cy="300" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for r in (35, 70, 105, 140)) + T(360, 540, 'busy where they cross, calm in between', 's'))
put(WM, 'term.5', title('A tiny h beside a cricket ball') + cricket(250, 320, 100) + T(560, 340, 'h', 't').replace('class="t"', 'class="t" style="font-size:36px"') + T(560, 400, 'very, very small', 's') + T(250, 470, 'cricket ball', 's'))
put(WM, 'term.8', title('A hair and a nanometre ruler') + rect(60, 150, 680, 24, '#2a2f45', 12) + T(400, 130, 'a hair', 's') + rect(250, 330, 300, 60, '#f6d75a', 4) + ''.join(thin(262 + k * 20, 330, 262 + k * 20, 330 + (30 if k % 5 == 0 else 18), INK, 3) for k in range(15)) + T(400, 440, 'ruler marked in nanometres', 's') + dashed([(400, 180), (400, 320)], INK, 3))
def battery(x, y, lab): return rect(x, y, 180, 90, '#f2c744', 10) + rect(x + 180, y + 28, 18, 34, STEEL, 4) + rect(x, y, 70, 90, '#2a2f45', 10) + T(x + 125, y + 56, lab, 't')
put(WM, 'term.9', title('A battery has a number') + battery(210, 230, '1.5') + T(400, 400, 'its voltage', 's'))
put(WM, 'term.10', title('Voltage is counted in volts') + battery(210, 230, '1.5') + T(400, 400, 'volts', 't'))
put(WM, 'term.13', title('One grey dot among coloured ones') + circ(400, 320, 160, '#fff') + ''.join(ball(400 + dx, 320 + dy, 34, c) for dx, dy, c in ((-60, -50, RED), (60, -50, RED), (-60, 50, RED), (60, 50, GREY), (0, 0, RED), (0, 90, BLUE), (0, -90, BLUE))) + T(400, 540, 'the grey one has no charge', 's'))
put(WM, 'term.14', title('Three circles in a V') + thin(400, 220, 270, 400, INK, 8) + thin(400, 220, 530, 400, INK, 8) + ball(400, 220, 76, RED) + ball(270, 400, 44, '#fff') + ball(530, 400, 44, '#fff'))
put(WM, 'term.15', title('A box that clicks') + rect(250, 200, 300, 220, STEEL, 14) + rect(310, 240, 180, 110, '#dff1fb', 10) + dot(400, 290, 8, YEL) + T(400, 395, 'CLICK', 't') + arr(130, 150, 330, 250, YEL, 5))
put(WM, 'term.16', title('Recording, with nobody there') + rect(60, 80, 680, 440, '#f6e4c4', 14) + rect(340, 80, 24, 150, '#6b6b78', 3) + rect(340, 270, 24, 250, '#6b6b78', 3) + rect(350, 230, 4, 40, '#fff6e0', 0) + g(rect(-45, -30, 90, 60, '#2a2f45', 8) + circ(-45, 0, 22, STEEL) + circ(-45, 0, 10, '#7fc4d9'), 130, 330) + thin(130, 360, 100, 450, INK, 5) + thin(130, 360, 160, 450, INK, 5) + T(250, 560, 'camera on a slit', 's').replace('250', '200') + T(560, 560, 'empty room', 's'))
put(WM, 'term.17', title('Bumped from every side') + cricket(400, 320, 80) + ''.join(arr(400 + 230 * math.cos(a), 320 + 230 * math.sin(a), 400 + 120 * math.cos(a), 320 + 120 * math.sin(a), BLUE if k % 2 else ORG, 4) for k, a in enumerate([j * math.pi / 4 for j in range(8)])) + T(400, 580, 'air molecules and light', 's'))
put(WM, 'term.19', title('A wave equation') + rect(80, 190, 280, 200, '#fff', 14) + T(220, 310, 'ψ', 't').replace('class="t"', 'class="t" style="font-size:100px"') + wv(420, 740, 290, 70, 130, 0, BLUE, 7))
put(WM, 'term.20', title('A tiny middle') + atom(400, 310, 1.8, 3, 4) + T(400, 560, 'nucleus: a very small dot', 's'))
put(WM, 'term.21', title('Where it may be, by chance') + wl([(80 + i, 340 - 220 * math.exp(-((i - 140) / 80) ** 2) - 100 * math.exp(-((i - 440) / 80) ** 2)) for i in range(0, 641, 4)], BLUE, 7) + thin(60, 340, 740, 340, INK, 4) + rect(190, 360, 80, 150, RED, 3) + rect(490, 360, 80, 75, ORG, 3) + T(230, 540, 'likely', 's') + T(530, 540, 'less likely', 's'))
put(WM, 'term.29', title('A plus inside the nucleus') + circ(400, 310, 170, '#ffe3d0') + ball(400, 310, 60, RED, '+', 't') + T(400, 540, 'a proton', 's'))
put(WM, 'term.30', title('A helium balloon') + path('M400,80 C560,80 600,260 520,360 C480,410 450,430 400,440 C350,430 320,410 280,360 C200,260 240,80 400,80Z', '#e8593b') + T(400, 260, 'helium', 't') + path('M400,440 L385,470 L415,470Z', RED, 3) + wl([(400 + 15 * math.sin(i / 14), 470 + i) for i in range(0, 90, 4)], INK, 3))
put(WM, 'term.31', title('An atom gives out a small arrow') + atom(260, 320, 1.1, 2, 9) + arr(360, 300, 640, 230, RED, 6) + T(540, 190, 'a little light', 's'))
put(WM, 'term.32', title('A shape that fits') + path('M130,260 C130,160 260,130 330,200 C390,250 330,320 300,330 C260,340 250,420 200,430 C130,430 130,330 130,260Z', '#f0b0c0', 4) + path('M330,200 L360,260 L320,300Z', CREAM, 3) + poly([(530, 260), (580, 330), (520, 350)], YEL) + arr(500, 300, 372, 265, INK, 4) + T(240, 500, 'enzyme', 's') + T(550, 400, 'small molecule', 's'))
put(WM, 'term.33', title('A twisted ladder in a cell') + circ(400, 310, 240, '#e8f3d8') + ''.join(thin(400 + 90 * math.sin(k * .45), 120 + k * 22, 400 - 90 * math.sin(k * .45), 120 + k * 22, [RED, BLUE, GREEN, YEL][k % 4], 5) for k in range(18)) + wl([(400 + 90 * math.sin(k * .15), 120 + k * 22 / 3) for k in range(54)], INK, 6) + wl([(400 - 90 * math.sin(k * .15), 120 + k * 22 / 3) for k in range(54)], INK, 6) + T(400, 580, 'DNA inside a cell', 's'))
put(WM, 'term.34', title('Many bumps, one dot') + wl([(60 + i, 280 - 70 * math.sin(i / 14) * math.exp(-((i - 340) / 220) ** 2)) for i in range(0, 681, 3)], BLUE, 6) + dot(430, 460, 14, RED) + T(430, 520, 'where will it land?', 's') + qmark(560, 480, 1.1))
put(WM, 'term.35', title('Four signposts from one road') + thin(400, 600, 400, 330, '#8a8a95', 24) + thin(400, 330, 400, 300, INK, 0) + ''.join(rect(400 - 8, 200 + 0, 16, 140, BROWN, 3) for _ in range(1)) + ''.join(path(f'M{x},{y} L{x+d*150},{y} L{x+d*180},{y+20} L{x+d*150},{y+40} L{x},{y+40}Z', c, 3) for x, y, d, c in ((400, 120, 1, '#7fc4d9'), (400, 190, -1, '#f6c744'), (400, 260, 1, '#9fd48a'), (400, 330, -1, '#f4a6b8'))) + ''.join(T(400 + d * 75, y + 28, l, 's') for y, d, l in ((120, 1, 'way A'), (190, -1, 'way B'), (260, 1, 'way C'), (330, -1, 'way D'))))
put(WM, 'term.36', title('A book with a wave on its page') + rect(200, 140, 400, 320, '#c0503b', 14) + rect(220, 160, 170, 280, '#fff6e0', 4) + rect(410, 160, 170, 280, '#fff6e0', 4) + wv(230, 380, 300, 40, 70, 0, BLUE, 6) + ''.join(thin(430, 200 + k * 40, 560, 200 + k * 40, GREY, 3) for k in range(6)))
put(WM, 'term.40', title('A dot hidden in the box') + rect(220, 150, 360, 280, '#6b6b78', 14) + qmark(400, 340, 3, '#fff') + T(400, 490, 'a dot, hidden inside', 's') + dot(400, 450, 0))
put(WM, 'term.41', title('Waves spread from the Sun') + sunc(130, 300, 70) + ''.join(wl([(250 + i, 300 + dy + 16 * math.sin(i / 14)) for i in range(0, 481, 4)], ORG, 5) for dy in (-120, -60, 0, 60, 120)))
put(WM, 'term.43', title('A rolling marble meets a still one') + rect(60, 400, 680, 20, '#c9b17a', 4) + ball(160, 370, 30, BLUE) + arr(200, 330, 340, 330, INK, 5) + ball(500, 370, 30, RED) + T(500, 460, 'still', 's') + T(160, 460, 'rolling', 's'))
put(WM, 'term.45', title('Beyond the violet') + ''.join(f'<path d="M{80+k*15},470 A{300-k*15},{300-k*15} 0 0 1 {720-k*15},470" fill="none" stroke="{c}" stroke-width="16"/>' for k, c in enumerate(('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#4b3bb0', '#9b59b6'))) + f'<path d="M{80+7*15},470 A{300-7*15},{300-7*15} 0 0 1 {720-7*15},470" fill="none" stroke="#4a3a6a" stroke-width="26" opacity=".8"/>' + T(400, 540, 'dark band: ultraviolet, unseen', 's'))
put(WM, 'term.46', title('A dot of light on a phone chip') + rect(200, 130, 400, 340, '#2a7a5a', 16) + ''.join(thin(240 + k * 30, 130, 240 + k * 30, 100, INK, 5) + thin(240 + k * 30, 470, 240 + k * 30, 500, INK, 5) for k in range(0, 12, 1) if k < 12) + rect(290, 200, 220, 200, '#2a2f45', 8) + circ(400, 300, 9, '#ffd84a') + ''.join(thin(400 + 20 * math.cos(a), 300 + 20 * math.sin(a), 400 + 32 * math.cos(a), 300 + 32 * math.sin(a), '#ffd84a', 3) for a in [k * math.pi / 4 for k in range(8)]))
# explanations
put(WM, 'expl.2', title('Wavelength: atom-sized, or far smaller') + circ(180, 250, 75, '#fff') + atom(180, 250, .55, 2, 6) + wv(280, 400, 250, 18, 150, 0, BLUE, 5) + thin(105, 345, 255, 345, INK, 4) + T(180, 380, 'atom', 's') + T(180, 420, 'electron wave: about as wide', 's').replace('class="s"', 'class="s" style="font-size:18px"') + cricket(560, 250, 50) + thin(620, 250, 740, 250, BLUE, 5) + T(660, 320, '10⁻³⁴ m', 's') + T(560, 360, 'a ball: wave far too fine to see', 's').replace('class="s"', 'class="s" style="font-size:18px"'))
put(WM, 'expl.3', title('Electrons scatter off rows of atoms') + ''.join(circ(250 + (k % 5) * 50, 200 + (k // 5) * 50, 16, ORG) for k in range(15)) + ''.join(arr(70, 240 + k * 22, 190, 240 + k * 22, BLUE, 3) for k in range(3)) + arr(480, 260, 600, 160, BLUE, 4) + arr(480, 270, 640, 270, BLUE, 4) + arr(480, 280, 600, 380, BLUE, 4) + T(400, 360, 'a few strong directions', 's') + circ(620, 480, 70, '#fff') + ''.join(f'<circle cx="620" cy="480" r="{r}" fill="none" stroke="{NIGHT}" stroke-width="4" stroke-dasharray="3 7"/>' for r in (20, 40, 60)) + T(440, 500, 'plate shows rings', 's'))
put(WM, 'expl.9', title('Wave through both slits, one dot') + rect(40, 250, 70, 100, STEEL, 8) + slits_wall(330, (250, 350), 480, 24) + ''.join(f'<path d="M{330+r},{250 if 0 else 300} " />' for r in (0,)) + ''.join(f'<path d="M{360},{y} A{r},{r} 0 0 1 {360},{y + 0}" />' for y, r in ((250, 1),)) + ''.join(f'<path d="M{360 + d},{y - d*1.1:.0f} Q{360 + d*1.3},{y} {360 + d},{y + d*1.1:.0f}" fill="none" stroke="{BLUE}" stroke-width="4" opacity=".6"/>' for y in (250, 350) for d in (35, 70, 105, 140)) + rect(620, 60, 40, 480, '#fff', 3) + dot(640, 270, 8, NIGHT) + T(470, 570, 'sum of two parts', 's') + T(640, 575, 'one dot', 's'))
put(WM, 'expl.10', title('Two pictures of one electron') + circ(200, 280, 14, BLUE) + ''.join(arr(200, 280, 200 + L * math.cos(a), 280 + L * math.sin(a), RED, 4) for L, a in ((90, 0), (140, 1), (60, 2.3), (110, 3.4), (150, 4.4), (80, 5.4))) + T(200, 480, 'sharp place,', 's') + T(200, 510, 'many motions', 's') + circ(600, 280, 100, BLUE).replace('class="o"', 'class="o" opacity=".28"') + arr(520, 280, 710, 280, RED, 6) + T(600, 480, 'blurred place,', 's') + T(600, 510, 'one clear motion', 's'))
put(WM, 'expl.11', title('Sharp place or sharp wavelength') + wl([(60 + i, 160 - 80 * math.sin(i / 7) * math.exp(-((i - 320) / 30) ** 2)) for i in range(0, 681, 2)], BLUE, 5) + T(400, 250, 'clear place, many wavelengths', 's') + wv(60, 740, 430, 55, 100, 0, GREEN, 5) + T(400, 530, 'clear wavelength, no single place', 's'))
put(WM, 'expl.12', title('Squeeze it, and it costs energy') + circ(400, 300, 12, RED) + circ(400, 300, 130, 'none').replace('fill="none"', 'fill="none" stroke-width="8" opacity=".6"').replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:8;opacity:.8"') + arr(660, 300, 545, 300, GREEN, 5) + T(640, 270, 'attraction', 's') + arr(160, 300, 270, 300, RED, 5) + T(170, 270, 'cost of', 's').replace('170', '150') + T(150, 296, 'squeezing', 's').replace('class="s"', 'class="s" style="font-size:20px"').replace('x="150" y="296"', 'x="150" y="300"') + circ(400, 300, 30, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="5 5" opacity=".6"') + f'<path d="M370,270 L430,330 M430,270 L370,330" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>' + T(400, 520, 'the wave settles at its natural size', 's'))
put(WM, 'expl.14', title('Passing through the hill') + sunc(670, 120, 40) + path('M250,420 Q400,100 550,420Z', '#d9a43a', 4) + T(400, 395, 'repulsion hill', 's') + ball(140, 400, 28, RED, '+') + ball(660, 400, 28, RED, '+') + wv(60, 400, 330, 18, 80, 0, BLUE, 4).replace('<polyline', '<polyline opacity=".7"') + ball(700, 400, 0, RED) + T(400, 520, 'the wave leaks through', 's'))
put(WM, 'expl.17', title('From wave to dot: unexplained') + wl([(30 + i, 330 + 70 * math.sin(i / 20) * math.exp(-((i - 100) / 110) ** 2)) for i in range(0, 241, 3)], BLUE, 6) + rect(300, 100, 140, 400, '#7a2e3a', 8) + qmark(370, 330, 2.2, '#fff') + dot(620, 330, 16, RED) + T(150, 430, 'a smooth wave', 's') + T(620, 380, 'a single dot', 's'))
put(WM, 'expl.20', title('Riding the wave through one slit') + rect(40, 250, 70, 100, STEEL, 8) + slits_wall(330, (250, 350), 480, 24) + ''.join(f'<path d="M{360 + d},{y - d*1.1:.0f} Q{360 + d*1.3},{y} {360 + d},{y + d*1.1:.0f}" fill="none" stroke="{BLUE}" stroke-width="4" opacity=".55"/>' for y in (250, 350) for d in (35, 70, 105, 140)) + rect(620, 60, 40, 480, '#fff', 3) + path('M330,250 Q480,200 640,170', 'none', 4, None, 'stroke-dasharray="3 9"') + ball(330, 250, 10, RED) + ball(640, 170, 8, RED) + T(400, 578, 'the dot follows a curving track', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

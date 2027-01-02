"""Pictures for sci.body.how-bodies-build-themselves.L5: cards, steps, flashcards and story.
python3 app/build/drawings_py/rw_how_bodies_build_l5.py <out dir>   writes <slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, arrow, circ, curve, dot, el, g, line, poly, wrap
from l45_h4 import dashed, path, rect, thin, tube
from l5_two_strands import big

EC, ME, EN = '#6db4ea', '#e8705f', '#f6c744'
SKIN, PINK, PALE, SIG, WOOD, PAPER, GREEN, GREY = '#c98f66', '#f3b6c4', '#fbe3ea', '#7a3fb0', '#dcb57c', '#fffdf5', '#57a845', '#c9cdd6'
ADDR = ['#e8593b', '#f6a02c', '#f6c744', '#7ab648', '#4aa3df', '#8a5bb5']
B = lambda x, y, s, z=26, c=INK, a='middle': big(x, y, s, z, c, a)
L = lambda x, y, s, z=26, c=INK: big(x, y, s, z, c, 'start')
head = lambda s: B(400, 50, s, 32)
lead = lambda *p: thin(*p, INK, 3)
def sa(x1, y1, x2, y2, w=5, z=15, col=INK):
    """a small arrow, for narrow gaps"""
    m = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / m, (y2 - y1) / m; a, c = x2 - u * z, y2 - v * z
    return thin(round(x1, 1), round(y1, 1), round(a, 1), round(c, 1), col, w) + f'<polygon points="{x2:.1f},{y2:.1f} {a - v * z * .62:.1f},{c + u * z * .62:.1f} {a + v * z * .62:.1f},{c - u * z * .62:.1f}" fill="{col}"/>'
def multi(x, y, rows, z=25, a='middle', c=INK): return ''.join(B(x, y + i * (z + 7), r, z, c, a) for i, r in enumerate(rows))

def strip(f, n, w, col, t0=0.0, t1=1.0, nuc=True):
    """a sheet of n cells along the curve f(t), w thick"""
    def side(t):
        x, y = f(t); a, b = f(t - 1e-3), f(t + 1e-3); dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        return (x - dy / m * w / 2, y + dx / m * w / 2), (x + dy / m * w / 2, y - dx / m * w / 2)
    b = ''
    for i in range(n):
        a, c = side(t0 + (t1 - t0) * i / n), side(t0 + (t1 - t0) * (i + 1) / n)
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (a[0], a[1], c[1], c[0]))}" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
        if nuc: x, y = f(t0 + (t1 - t0) * (i + .5) / n); b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{min(5, w / 5):.1f}" fill="{INK}" opacity=".45"/>'
    return b
def flat(x0, x1, y): return lambda t: (x0 + (x1 - x0) * t, y)
def ring(cx, cy, rx, ry=None, a0=0): return lambda t: (cx + rx * math.sin(2 * math.pi * t + a0), cy - (ry or rx) * math.cos(2 * math.pi * t + a0))
def dip(x0, x1, y, d, s=.02):  # flat with a groove in the middle
    return lambda t: (x0 + (x1 - x0) * t, y + d * math.exp(-((t - .5) ** 2) / s))

def ball(cx, cy, r, n):
    b = circ(cx, cy, r, '#f9d9a8')
    if n == 1: return circ(cx, cy, r, PINK) + dot(cx, cy, 11)
    if n == 2: c = [(-.47, 0), (.47, 0)]; q = .47
    elif n == 4: c = [(-.44, -.44), (.44, -.44), (-.44, .44), (.44, .44)]; q = .41
    elif n == 8: c = [(0, 0)] + [(.66 * math.cos(i * math.tau / 7), .66 * math.sin(i * math.tau / 7)) for i in range(7)]; q = .3
    else: c = [(.77 * math.cos(i * math.tau / 11), .77 * math.sin(i * math.tau / 11)) for i in range(11)] + [(.35 * math.cos(i * math.tau / 5), .35 * math.sin(i * math.tau / 5)) for i in range(5)]; q = .215
    return b + ''.join(f'<circle cx="{cx + r * x:.1f}" cy="{cy + r * y:.1f}" r="{r * q:.1f}" fill="{PINK}" stroke="{INK}" stroke-width="2.5"/>' + dot(round(cx + r * x, 1), round(cy + r * y, 1), max(3, r * q * .22)) for x, y in c)
def hollow(cx, cy, r):
    b = circ(cx, cy, r - 2, '#d8eefb') + strip(ring(cx, cy, r * .9), 24, r * .2, PINK)
    return b + ''.join(f'<circle cx="{cx + r * x}" cy="{cy + r * y}" r="{r * .15}" fill="#c9a0dc" stroke="{INK}" stroke-width="2.5"/>' for x, y in [(-.3, -.6), (0, -.66), (.3, -.6), (-.16, -.38), (.16, -.38)])
def embryo(x, y, s=1, arm=0, leg=0, toes=False, heart=True):
    """a curved body seen from the side, head at the top right, about 200 wide and 260 high"""
    d = 'M50,-70 C-40,-90 -90,-10 -50,60 C-20,110 40,110 58,70'
    b = tube(d, 62, PINK) + f'<path d="M58,70 C66,54 62,44 54,38" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M58,70 C66,54 62,44 54,38" fill="none" stroke="{PINK}" stroke-width="16" stroke-linecap="round"/>'
    b += el(42, -82, 52, 44, PINK, 15) + dot(64, -78, 7)
    if heart: b += el(6, -12, 15, 19, ME)
    for (px, py), n in (((-40, 8), arm), ((-4, 76), leg)):
        if n: b += tube(f'M{px},{py} l{n * .9},{n * .25}', 26, '#f7cdd6')
        if n and toes:
            b += ''.join(tube(f'M{px + n * .9 + 8},{py + n * .25 + k * 6} l20,{k * 5}', 5, '#f7cdd6') for k in (-2, -1, 0, 1, 2))
        elif n > 38: b += el(px + n * .9 + 10, py + n * .25 + 2, 20, 18, '#f7cdd6')
    return g(b, x, y, s)
def child(x, y, s=1, col=SKIN):
    b = ''.join(tube(d, 30, col) for d in ('M-26,70 L-34,170', 'M26,70 L34,170', 'M-38,-34 L-78,50', 'M38,-34 L78,50'))
    return g(b + rect(-44, -52, 88, 130, '#4aa3df', 24) + circ(0, -96, 40, col) + path('M-40,-100 Q-36,-146 0,-142 Q36,-146 40,-100 Q20,-122 -40,-100Z', '#33261f') + dot(-13, -94, 4) + dot(13, -94, 4) + path('M-12,-78 Q0,-68 12,-78', 'none', 4), x, y, s)
def hand(x, y, s=1, rods=False, mirror=False, col=SKIN):
    """little finger on the left, thumb on the right"""
    f = [(-62, -28, -96, -92), (-34, -44, -48, -136), (-2, -50, 0, -154), (30, -44, 44, -134), (52, 20, 108, -22)]
    b = ''.join(tube(f'M{a},{c} L{d},{e}', 30, col) for a, c, d, e in f) + rect(-76, -50, 142, 130, col, 34) + rect(-44, 60, 80, 90, col, 6)
    b += f'<path d="M-60,-30 L50,-30 L40,20 L-60,20Z M-40,70 L32,70 L32,40 L-40,40Z" fill="{col}"/>'
    return g(b, x, y, s)
def paddle(x, y, s=1, rods=0, col='#f2c9a8'):
    b = path('M-46,150 L-40,70 C-130,30 -130,-90 -60,-118 C-20,-136 40,-136 76,-112 C130,-76 110,40 40,70 L46,150', col)
    if rods: b += ''.join(f'<path d="M{a},{c} L{d},{e}" stroke="#fff" stroke-width="20" stroke-linecap="round"/><path d="M{a},{c} L{d},{e}" stroke="#8fb7d6" stroke-width="13" stroke-linecap="round"/>' for a, c, d, e in [(-42, 8, -82, -50), (-22, -10, -40, -92), (2, -14, 6, -104), (24, -8, 50, -88), (40, 14, 84, -36)])
    return g(b, x, y, s)
def fly(x, y, s=1, four=False, eyes=False):
    w = lambda a, cx, cy, l=86: f'<g transform="rotate({a} {cx} {cy})">' + el(cx, cy + l, 25, l, '#e6f3fa') + '</g>'
    b = ''.join(line([(0, yy), (k * 48, yy + dy), (k * 74, yy + dy + 26)]) for k in (-1, 1) for yy, dy in ((-44, -34), (-20, 0), (4, 30)))
    b += w(52, -18, -34) + w(-52, 18, -34)
    if four: b += w(28, -14, 0, 74) + w(-28, 14, 0, 74)
    else: b += ''.join(line([(k * 18, 2), (k * 42, 14)]) + circ(k * 47, 17, 9, '#f6a02c') for k in (-1, 1))
    b += el(0, 72, 30, 62, '#b98a4e') + el(0, -18, 30, 40, '#a0743c') + circ(0, -76, 27, '#a0743c') + el(-22, -78, 11, 17, '#d8362a') + el(22, -78, 11, 17, '#d8362a') + line([(-6, -102), (-14, -120)]) + line([(6, -102), (14, -120)])
    if eyes: b += circ(-96, 38, 13, '#d8362a') + circ(74, -52, 13, '#d8362a')
    return g(b, x, y, s)
def flyhead(x, y, legs):
    b = circ(0, 0, 84, '#a0743c') + el(-72, -10, 36, 56, '#d8362a') + el(72, -10, 36, 56, '#d8362a') + el(0, 54, 18, 14, '#7c552a')
    for k in (-1, 1):
        if legs: b += line([(k * 20, -70), (k * 54, -126), (k * 34, -174), (k * 62, -206)], 11) + ''.join(thin(k * a, c, k * (a + 14), c - 4, INK, 3) for a, c in ((36, -96), (48, -116), (44, -150), (52, -190))) + line([(k * 62, -206), (k * 74, -214)], 5) + line([(k * 62, -206), (k * 58, -220)], 5)
        else: b += el(k * 24, -84, 9, 17, '#c9a06a') + line([(k * 28, -98), (k * 48, -124)], 4)
    return g(b, x, y)
def leg(x, y, s=1, cut=3, regrow=0, bud=False, toes=True, w=46):
    """a front leg lying flat: shoulder left. cut = how many of 3 pieces are old, regrow = paler pieces after it"""
    b = ''; X = [0, 120, 230]
    def part(i, col):
        if i < 2: return rect(X[i], -w / 2, X[i + 1] - X[i] + 8, w, col, 14)
        return ''.join(tube(f'M{X[2] + 40},{k * 9} L{X[2] + 92},{k * 20}', 13, col) for k in (-1.5, -.5, .5, 1.5)) + rect(X[2], -w / 2 - 2, 54, w + 4, col, 16)
    for i in range(min(3, cut + regrow))[::-1] if False else range(min(3, cut + regrow)): b += part(i, PINK if i < cut else PALE)
    if bud: b += path(f'M{X[cut]},{-w / 2} Q{X[cut] + 60},{-8} {X[cut] + 62},0 Q{X[cut] + 60},8 {X[cut]},{w / 2}Z', '#f9a7b8')
    return g(b, x, y, s)
def coin(x, y, r=34, s='₹'): return circ(x, y, r, '#d6b35a') + f'<circle cx="{x}" cy="{y}" r="{r - 7}" fill="none" stroke="#8c6d22" stroke-width="2.5"/>' + B(x, y + 9, s, 25)
def boxes(n, x, y, w, h, labels=True, f=PAPER, first=1): return ''.join(rect(x + i * w, y, w, h, f, 2) + (B(x + i * w + w / 2, y + h - 14, str(first + i), 27) if labels else '') for i in range(n))
def page(x=60, y=70, w=680, h=470): return rect(x, y, w, h, PAPER, 10)
def pencil(x, y, rot=0, s=1, col='#f2b632'): return g(rect(-90, -11, 150, 22, col, 2) + poly([(60, -11), (92, 0), (60, 11)], '#f3dcb5') + poly([(82, -4), (92, 0), (82, 4)], INK) + rect(-106, -11, 18, 22, '#f08a9a', 4), x, y, s, rot)
def scissors(x, y, rot=0, s=1): return g(line([(-10, -8), (80, 30)], 9) + line([(-10, 8), (80, -30)], 9) + f'<circle cx="-34" cy="-20" r="20" fill="none" stroke="#e8593b" stroke-width="9"/><circle cx="-34" cy="20" r="20" fill="none" stroke="#e8593b" stroke-width="9"/>', x, y, s, rot)
def ruler(x, y, n, cm=40, rot=0, lab=True):
    b = rect(-8, 0, n * cm + 16, 50, '#f6e08a', 3)
    for i in range(n + 1): b += thin(i * cm, 2, i * cm, 20, INK, 3) + (B(i * cm, 44, str(i), 23) if lab and i % (1 if cm > 30 else 5) == 0 else '')
    return g(b, x, y, 1, rot)
def bowl(x, y, liquid, w=180): return el(x, y, w / 2, w * .3, GREY) + el(x, y - 4, w / 2 - 12, w * .3 - 9, liquid)
def straw3(x, y, l=100): return ''.join(f'<path d="M{x - l / 2},{y + k * 14} h{l}" stroke="{INK}" stroke-width="10"/><path d="M{x - l / 2},{y + k * 14} h{l}" stroke="{GREEN}" stroke-width="6"/>' for k in (-1, 0, 1))
def onion(x, y, s=1, rot=0): return g(''.join(tube(d, 15, GREEN) for d in ('M0,0 C60,-10 120,-50 190,-60', 'M0,0 C60,4 130,-10 200,-10', 'M0,0 C60,14 120,30 190,46')) + tube('M-90,0 L0,0', 22, '#f4f7e8') + el(-96, 0, 22, 17, '#fff') + ''.join(thin(-116, k * 4, -140, k * 9, '#8a7a5a', 3) for k in (-1, 0, 1)), x, y, s, rot)
def nail(x, y, s=1, mark=0, gap=False):
    """a thumb seen from the nail side; mark = how far the line is from the skin"""
    b = path('M-86,230 L-86,-60 C-86,-170 86,-170 86,-60 L86,230', SKIN) + path('M-54,40 L-54,-70 C-54,-142 54,-142 54,-70 L54,40 Q0,66 -54,40Z', '#f7d3c6')
    return g(b + f'<path d="M-52,{38 - mark} Q0,{62 - mark} 52,{38 - mark}" fill="none" stroke="#5b1840" stroke-width="10" stroke-linecap="round"/>', x, y, s)
def table(x, y, cols, rows, w, h=52, z=24):
    b = ''
    for j, r in enumerate([cols] + rows):
        X = x
        for i, c in enumerate(r): b += rect(X, y + j * h, w[i], h, '#e6eef7' if j == 0 else PAPER, 0) + (B(X + w[i] / 2, y + j * h + h * .66, c, z) if c else ''); X += w[i]
    return b
def adult(cx, cy, R):
    """a folded embryo cut across: blue outside, red between, yellow gut, neural tube on the back"""
    return circ(cx, cy, R, ME) + strip(ring(cx, cy, R), 40, 22, EC, nuc=False) + strip(ring(cx, cy + R * .18, R * .36), 16, 24, EN, nuc=False) + circ(cx, cy + R * .18, R * .36 - 13, PAPER) + strip(ring(cx, cy - R * .6, R * .16), 10, 18, EC, nuc=False) + circ(cx, cy - R * .6, max(4, R * .16 - 10), PAPER)
def bottle_cap(x, y): return rect(x - 24, y - 12, 48, 20, '#4aa3df', 4)
def rice(x, y): return ''.join(el(x + k * 15, y, 5, 11, '#fff', 20) for k in (-.6, .6))
def dal(x, y): return ''.join(circ(x + k * 15, y, 7, '#f09a2c') for k in (-.6, .6))
def card(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 10)
def brain(x, y, s=1): return g(path('M-50,20 C-70,-10 -50,-46 -18,-44 C0,-60 44,-50 50,-20 C68,0 50,32 20,28 C0,44 -36,40 -50,20Z', '#f4b6c6') + path('M-30,-20 Q-10,-30 -6,-8 M10,-36 Q24,-24 10,-10 M-34,10 Q-14,0 0,16 M22,2 Q40,-4 40,12', 'none', 3), x, y, s)
def bone(x, y, s=1, rot=0): return g(path('M-50,-10 C-76,-34 -92,-4 -72,0 C-92,6 -76,34 -50,10 L50,10 C76,34 92,6 72,0 C92,-4 76,-34 50,-10Z', '#fff8e6'), x, y, s, rot)
def muscle(x, y, s=1): return g(path('M-80,0 L-54,0 C-30,-38 30,-38 54,0 L80,0 L54,0 C30,38 -30,38 -54,0Z', '#d9534a') + path('M-36,-6 Q0,-20 36,-6 M-36,8 Q0,20 36,8', 'none', 2.5), x, y, s)
def heart(x, y, s=1, col=ME): return g(path('M0,48 C-62,8 -50,-44 -18,-38 C-6,-36 0,-26 0,-20 C2,-30 12,-38 24,-36 C54,-30 54,10 0,48Z', col) + tube('M-6,-34 L-8,-54', 10, col) + tube('M14,-36 L20,-54', 10, '#7fa8d8'), x, y, s)
def stomach(x, y, s=1, col=EN): return g(path('M-18,-60 L-2,-60 C2,-30 46,-40 48,0 C48,44 -4,56 -44,40 L-40,24 C-22,28 -4,18 -10,-10Z', col), x, y, s)
def liver(x, y, s=1, col=EN): return g(path('M-64,-12 C-50,-46 30,-40 66,-22 C50,2 16,8 -2,24 C-26,46 -66,36 -64,-12Z', col), x, y, s)
def lungs(x, y, s=1, col=EN): return g(tube('M0,-56 L0,-18', 9, PAPER) + path('M-8,-18 C-20,-50 -56,-20 -56,22 C-56,52 -14,40 -8,24Z', col) + path('M8,-18 C20,-50 56,-20 56,22 C56,52 14,40 8,24Z', col), x, y, s)
def fingernail(x, y, s=1): return g(path('M-26,60 L-26,-20 C-26,-56 26,-56 26,-20 L26,60', SKIN) + path('M-15,10 L-15,-22 C-15,-44 15,-44 15,-22 L15,10 Q0,18 -15,10Z', '#fbe3da'), x, y, s)
def hair(x, y, s=1): return g(''.join(path(f'M{k * 13},30 Q{k * 13 + 14},-10 {k * 13 + 4},-52', 'none', 5, '#33261f') for k in (-2, -1, 0, 1, 2)) + rect(-46, 28, 92, 20, SKIN, 4), x, y, s)
def three(x, y, w, dx=0): return strip(flat(x, x + w, y), 12, 30, EC) + strip(flat(x, x + w, y + 34), 12, 30, ME) + strip(flat(x, x + w, y + 68), 12, 30, EN)
def bends(cx, cy, r, op):  # the three sheets with the sides bent down by op (0 flat .. 1 round)
    def f(rad):
        def h(t):
            a = (t - .5) * math.tau * .86 * op
            return (cx + rad * math.sin(a), cy - rad * math.cos(a))
        return h
    return strip(f(r), 20, 22, EC, nuc=False) + strip(f(r - 24), 16, 22, ME, nuc=False) + strip(f(r - 48), 12, 22, EN, nuc=False)

def leafstrip(t, r=120, half=150, c=(400, 300)):  # an open curl, ends at the bottom
    a = math.radians(-half + 2 * half * t); return c[0] + r * math.sin(a), c[1] - r * math.cos(a)
def checks(cx, top, bot, w, n, cell, bad=None, offs=0):
    b = f'<clipPath id="p{cx}"><rect x="{cx - w / 2}" y="{top}" width="{w}" height="{bot - top}"/></clipPath><g clip-path="url(#p{cx})">' + f'<rect x="{cx - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="#fff"/>'
    step = w / n
    for j in range(int((bot - top) / cell) + 3):
        for i in range(-1, n + 1):
            x = cx - w / 2 + (i + .5 + (j % 2) * .5) * step; y = top + j * cell
            col = '#d0342c' if j % 2 == 0 or (i, j) in (bad or []) else '#fff'
            b += f'<polygon points="{x},{y - cell} {x + step / 2},{y} {x},{y + cell} {x - step / 2},{y}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
    return b + f'</g><rect x="{cx - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="none" stroke="{INK}" stroke-width="5"/>'

out = {}
# ---- opening
out['hook'] = circ(130, 300, 15, PINK) + dot(130, 300, 4) + B(130, 360, 'you, as one cell', 27) + B(130, 394, '0.1 millimetre across', 24) + B(130, 428, '(drawn much bigger)', 24) + arrow(260, 300, 470, 300) + B(365, 276, '?', 70) + child(620, 280, 1.25) + B(620, 570, 'you, now', 27)
s = ball(80, 250, 50, 1) + ball(230, 250, 50, 16) + three(325, 215, 116) + adult(548, 250, 58) + embryo(715, 250, .6, 30, 26)
out['summary'] = s + ''.join(sa(a, 250, a + 32, 250) for a in (139, 287, 447, 622)) + ''.join(multi(x, 360, r, 24) for x, r in ((80, ['one cell']), (230, ['a ball', 'of cells']), (385, ['three flat', 'sheets']), (548, ['folded', '(cut across)']), (715, ['arms and', 'legs begin']))) + B(400, 500, 'The sizes here are not the real ones.', 24)
# ---- cards
out['expl.0.0'] = ''.join(ball(110 + i * 193, 270, 74, n) for i, n in enumerate((1, 2, 4, 16))) + ''.join(sa(190 + i * 193, 270, 224 + i * 193, 270) for i in range(3)) + ''.join(B(110 + i * 193, 395, t, 28) + B(110 + i * 193, 430, u, 24) for i, (t, u) in enumerate((('1 cell', 'day 1'), ('2 cells', 'day 2'), ('4 cells', ''), ('about 16', 'day 4')))) + B(110 + 3 * 193, 462, 'the morula', 24)
out['expl.1.0'] = hollow(330, 310, 190) + lead(362, 200, 560, 150) + L(566, 150, 'clump of cells:') + L(566, 182, 'the body', 25) + lead(505, 320, 560, 320) + L(566, 318, 'outer wall:') + L(566, 350, 'helps make', 25) + L(566, 380, 'the placenta', 25) + B(330, 380, 'watery liquid', 26)
b = circ(330, 310, 200, EC) + line([(330, 505), (330, 320)], 20) + ''.join(arrow(330 + k * 130, y, 330 + k * 26, y) for k in (-1, 1) for y in (360, 410, 458))
out['expl.2.0'] = b + dashed([(95, 385), (565, 385)], INK, 4) + B(330, 90, 'head end', 28) + B(330, 550, 'tail end', 28) + lead(338, 322, 590, 250) + L(596, 246, 'the groove') + L(596, 278, '(primitive', 24) + L(596, 306, 'streak)', 24) + L(580, 394, 'cut here', 25) + B(330, 220, 'top sheet', 28) + L(596, 440, 'arrows: cells', 24) + L(596, 470, 'crawling', 24)
b = strip(flat(70, 350, 200), 12, 54, EC) + strip(flat(450, 730, 200), 12, 54, EC) + strip(flat(120, 350, 300), 9, 48, ME) + strip(flat(450, 680, 300), 9, 48, ME) + strip(flat(70, 730, 400), 26, 50, EN)
b += ''.join(circ(x, y, 15, EC) for x, y in ((376, 214), (424, 214), (400, 250))) + sa(392, 274, 360, 300) + sa(408, 274, 440, 300) + sa(400, 274, 400, 368) + sa(290, 156, 364, 156) + sa(510, 156, 436, 156)
out['expl.2.1'] = b + B(400, 120, 'groove', 28) + B(180, 130, 'top sheet', 27, '#1d6fa8') + L(20, 270, '', 20) + B(230, 348, 'middle sheet', 27, '#b03528') + B(400, 470, 'bottom sheet', 27, '#8a6500') + B(400, 530, 'Cells go down through the groove and spread out.', 25)
def rowof(y, col, nm, parts): return rect(20, y - 78, 760, 156, col, 12, 'fill-opacity=".38"') + L(38, y - 6, nm[0], 29) + L(38, y + 28, nm[1], 24) + parts
out['expl.3.0'] = rowof(110, EC, ('ectoderm', 'top sheet'), brain(330, 100, .85) + B(330, 172, 'brain', 24) + hair(470, 98, .85) + B(470, 172, 'hair', 24) + fingernail(600, 96, .85) + B(600, 172, 'nail', 24) + rect(672, 84, 84, 34, SKIN, 4) + B(714, 172, 'skin', 24)) + rowof(290, ME, ('mesoderm', 'middle sheet'), bone(345, 282, .75) + B(345, 352, 'bone', 24) + muscle(500, 282, .8) + B(500, 352, 'muscle', 24) + heart(650, 284, .85) + B(650, 352, 'heart', 24)) + rowof(470, EN, ('endoderm', 'bottom sheet'), stomach(345, 462, .8) + B(345, 533, 'food tube lining', 24) + liver(505, 462, .7) + B(505, 533, 'liver', 24) + lungs(660, 466, .8) + B(660, 533, 'lung lining', 24))
b = ''.join(path(f'M{80},{y0} Q400,{y0 - 50} 720,{y0} L720,{y1} Q400,{y1 - 50} 80,{y1}Z', c) for y0, y1, c in ((200, 340, ME), (340, 400, EN)))
b += path('M200,180 Q260,235 340,215 T480,250 T640,220', 'none', 9, '#2f7fc0') + path('M340,215 Q350,270 400,285', 'none', 7, '#2f7fc0')
out['expl.3.1'] = b + B(400, 120, 'outside of the stomach', 26) + B(210, 290, 'muscle', 28) + B(400, 354, 'lining', 28) + B(400, 470, 'inside of the stomach: your food is here', 26) + lead(600, 224, 650, 150) + L(630, 146, 'nerve', 28) + B(400, 540, 'red: middle sheet, yellow: bottom sheet, blue: top sheet', 24)
n = 7
def arcw(t): a = math.radians(-62 + 124 * t); return 400 + 175 * math.sin(a), 250 + 175 * math.cos(a)
b = strip(flat(190, 610, 130), n, 100, EC) + B(400, 62, 'bricks: the row is flat', 28)
def wed(i):
    q = lambda k, r: (400 + r * math.sin(math.radians(-62 + 124 * k / n)), 262 + r * math.cos(math.radians(-62 + 124 * k / n)))
    return poly([tuple(round(v, 1) for v in p) for p in (q(i, 110), q(i + 1, 110), q(i + 1, 220), q(i, 220))], EC) + (lambda c: dot(round(c[0], 1), round(c[1], 1), 7))(q(i + .5, 170))
out['expl.4.0'] = b + arrow(400, 200, 400, 262) + ''.join(wed(i) for i in range(n)) + B(400, 318, 'narrow tops', 26) + B(400, 540, 'wedges: the row has to curve', 28) + L(590, 480, 'wide bottoms', 26)
def cellr(x, tw, rx): return path(f'M{x - tw},190 L{x + tw},190 L{x + 90},450 L{x - 90},450Z', EC) + f'<ellipse cx="{x}" cy="222" rx="{rx}" ry="12" fill="none" stroke="#b03528" stroke-width="9"/>' + circ(x, 370, 26, '#d7ecfa')
out['expl.4.1'] = cellr(200, 90, 82) + cellr(600, 36, 36) + arrow(330, 320, 480, 320) + B(405, 296, 'ring', 26) + B(405, 360, 'tightens', 26) + lead(282, 216, 360, 150) + B(400, 140, 'ring of protein threads', 26, '#b03528') + lead(560, 210, 480, 150) + B(200, 500, 'top is wide', 28) + B(600, 500, 'top is narrow', 28) + B(200, 380, '', 20)
b = ''
for (r, w, c, k) in ((170, 84, '#dff0c4', 17), (118, 20, '#3f8f35', 26)): b += strip(lambda t, r=r: leafstrip(t, r, 140, (280, 330)), k, w, c, nuc=(r == 170))
out['expl.4.2'] = b + lead(430, 230, 530, 190) + multi(630, 160, ['soft cells, swollen', 'with water:', 'the longer face'], 26) + B(280, 320, 'shiny skin:', 25) + B(280, 352, 'shorter face', 25) + lead(230, 296, 200, 268)
def q4(x, f, n, lbl, extra=''): return f + multi(x, 420, lbl, 24) + extra
b = strip(flat(30, 190, 270), 10, 36, EC, nuc=False) + strip(dip(215, 385, 250, 85, .018), 16, 30, EC, nuc=False)
def om(t): a = math.radians(-165 + 330 * (1 - t)); return 490 + 50 * math.sin(a), 275 + 50 * math.cos(a)
b += strip(om, 14, 28, EC, nuc=False) + strip(flat(412, 478, 222), 4, 26, EC, nuc=False) + strip(flat(502, 568, 222), 4, 26, EC, nuc=False)
b += strip(flat(610, 780, 190), 10, 28, EC, nuc=False) + strip(ring(695, 285, 46), 12, 32, EC, nuc=False)
out['expl.5.0'] = b + head('The fold along the back') + multi(110, 420, ['flat', 'top sheet'], 25) + multi(300, 420, ['it sinks into', 'a groove'], 25) + multi(490, 420, ['the edges', 'meet'], 25) + multi(695, 420, ['the neural tube', 'is closed'], 25) + B(695, 156, 'skin of the back', 24) + ''.join(sa(a, 350, a + 40, 350) for a in (185, 380, 575))
b = three(20, 255, 190) + bends(378, 300, 100, .62) + adult(655, 290, 118)
out['expl.5.1'] = b + head('The fold along the belly') + ''.join(sa(*a) for a in ((224, 290, 262, 290), (488, 290, 522, 290), (280, 340, 300, 384), (476, 340, 456, 384))) + multi(130, 380, ['flat disc,', 'cut across'], 25) + multi(370, 430, ['the sides', 'bend down'], 25) + B(645, 440, 'the sides have met', 25) + B(655, 319, 'gut', 24) + lead(662, 212, 735, 128) + B(700, 118, 'neural tube', 25) + B(400, 510, 'blue: top sheet, red: middle sheet, yellow: bottom sheet', 25)
b = path('M400,90 C540,90 560,200 520,300 C560,400 540,520 400,530 C260,520 240,400 280,300 C240,200 260,90 400,90Z', PINK)
b += path('M372,110 C392,160 396,190 400,225 C404,190 408,160 428,110', '#7c2f47', 4) + path('M378,515 C394,470 396,430 400,395 C404,430 406,470 422,515', '#7c2f47', 4) + thin(400, 225, 400, 395, INK, 7)
out['expl.6.0'] = b + arrow(440, 250, 440, 180) + arrow(440, 370, 440, 440) + lead(430, 130, 580, 130) + L(588, 138, 'still open') + lead(424, 500, 580, 500) + L(588, 508, 'still open') + lead(404, 310, 590, 310) + L(598, 318, 'closed') + B(400, 66, 'head end', 27) + B(400, 575, 'tail end', 27)
b = tube('M60,190 L60,330', 20, ME) + tube('M110,190 L110,330', 20, ME) + tube('M270,180 L270,340', 34, ME) + tube('M440,180 C520,190 520,240 460,256 C400,270 400,330 480,344', 32, ME) + path('M690,345 C590,290 600,190 660,196 C680,198 690,210 690,220 C692,206 706,196 726,198 C786,206 786,290 690,345Z', ME) + thin(690, 222, 690, 340, INK, 5) + thin(614, 262, 772, 262, INK, 5)
out['expl.7.0'] = b + ''.join(arrow(a, 260, a + 46, 260) for a in (150, 324, 530)) + multi(85, 410, ['two tubes'], 25) + multi(270, 410, ['one tube,', 'beating from', 'about day 22'], 25) + multi(460, 410, ['bent into', 'a loop'], 25) + multi(690, 410, ['four', 'chambers'], 25)
out['expl.8.0'] = embryo(370, 300, 1.75, 30, 26) + lead(360, 322, 560, 260) + L(566, 258, 'arm bud') + lead(405, 446, 560, 400) + L(566, 408, 'leg bud') + lead(392, 276, 566, 190) + L(572, 190, 'heart') + lead(480, 150, 566, 120) + L(572, 126, 'eye') + arrow(150, 300, 150, 92) + arrow(150, 300, 150, 490) + multi(90, 270, ['4 milli-', 'metres'], 25)
out['expl.8.1'] = g(path('M-46,150 L-40,70 C-70,20 -60,-40 0,-46 C60,-40 70,20 40,70 L46,150', '#f2c9a8'), 90, 260, .8) + paddle(280, 260, .8) + paddle(490, 260, .8, 1) + hand(690, 280, .8, col='#f2c9a8') + ''.join(sa(a, 320, a + 36, 320) for a in (142, 368, 578)) + multi(90, 430, ['a bud'], 26) + multi(280, 430, ['flat, like', 'a paddle'], 26) + multi(490, 430, ['five rods', 'of cartilage'], 26) + multi(690, 430, ['separate', 'fingers'], 26)
def dnarow(x, y, on): return thin(x - 14, y + 20, x + 284, y + 20, INK, 5) + ''.join(rect(x + i * 56, y, 46, 40, '#ffd84a' if o else GREY, 6) for i, o in enumerate(on))
b = rect(40, 130, 340, 300, '#f4ead0', 40) + path('M460,150 C560,110 700,110 760,160 L770,400 C680,450 540,450 450,410Z', '#f2c9a8') + dnarow(72, 250, (1, 0, 0, 1, 0)) + dnarow(474, 250, (0, 1, 1, 0, 0))
out['expl.9.0'] = b + B(210, 190, 'bone cell', 30) + B(610, 190, 'skin cell', 30) + B(210, 350, 'genes for hard bone: on', 24) + B(610, 350, 'genes for skin: on', 24) + B(400, 510, 'The same five genes are in both cells.', 27)
b = thin(30, 440, 770, 440, INK, 6) + rect(50, 410, 130, 60, ADDR[5], 8) + B(115, 510, 'master switch', 25) + B(115, 540, 'gene', 25) + circ(230, 220, 40, '#b58ad8') + curve('M115,404 Q120,260 184,228') + B(230, 150, 'its protein', 27)
out['expl.9.1'] = b + ''.join(rect(290 + i * 120, 410, 96, 60, '#ffd84a', 8) + curve(f'M{262 + i * 6},{240 - i * 6} Q{330 + i * 110},{230} {338 + i * 120},400') for i in range(4)) + B(520, 510, 'four other genes: switched on', 26)
import random; rnd = random.Random(4)
b = paddle(400, 300, 1.75)
for k in range(260):
    x = -95 + 190 * rnd.random() ** 4.2; y = -95 + 120 * rnd.random()
    if (x + 5) ** 2 / 100 ** 2 + (y + 32) ** 2 / 82 ** 2 < .93: b += dot(round(400 + x * 1.75, 1), round(300 + y * 1.75, 1), 5, SIG)
b += ''.join(circ(228 + a, 268 + c, 14, '#f6a02c') for a, c in ((0, 0), (-4, 26), (22, 12), (4, 50), (26, 38)))
out['expl.10.0'] = b + lead(222, 300, 120, 380) + multi(110, 410, ['cells who', 'make the', 'signal'], 25) + B(130, 200, 'little-finger', 25) + B(130, 230, 'edge', 25) + B(680, 200, 'thumb', 25) + B(680, 230, 'edge', 25) + multi(680, 380, ['hardly any', 'signal here'], 25)
out['expl.10.1'] = hand(390, 250, 1.35) + poly([(250, 490), (560, 528), (250, 530)], SIG) + lead(252, 110, 190, 100) + B(120, 96, 'little finger', 25) + lead(536, 212, 590, 190) + L(596, 196, 'thumb', 25) + B(140, 500, 'a lot of', 25) + B(140, 530, 'signal', 25) + B(660, 500, 'almost', 25) + B(660, 530, 'none', 25)
def wing(x, two):
    b = g(path('M-70,110 L-70,40 C-90,-60 90,-60 70,40 L70,110', '#f6d98a'), x, 180) + circ(x + 66, 200, 15, '#f6a02c') + (circ(x - 66, 200, 15, '#f6a02c') if two else '')
    f = ['4', '3', '2', '2', '3', '4'] if two else ['2', '3', '4']
    b += arrow(x, 305, x, 350) + rect(x - 24 * len(f) - 4, 480, 48 * len(f) + 8, 44, '#f6d98a', 8)
    return b + ''.join(tube(f'M{x - 24 * len(f) + 24 + 48 * i},480 V{480 - {"2": 46, "3": 88, "4": 62}[n]}', 20, '#f6d98a') + B(x - 24 * len(f) + 24 + 48 * i, 512, n, 26) for i, n in enumerate(f))
out['expl.11.0'] = wing(200, False) + wing(590, True) + B(200, 90, 'signal cells at', 25) + B(200, 118, 'the back edge only', 25) + B(590, 90, 'signal cells', 25) + B(590, 118, 'at both edges', 25) + B(200, 565, 'three fingers', 26) + B(590, 565, 'a mirror picture', 26)
def spine(x, y, h, rows, w=40, ribs=()):
    b = ''; Y = y
    for i, c in enumerate(rows):
        if i in ribs: b += path(f'M{x + 14},{Y + h / 2} q{w * 1.6},{-h * .3} {w * 2.1},{h * 1.1}', 'none', 7, '#8a7a5a')
        b += rect(x - w / 2, Y, w, h - 3, c, 5); Y += h
    return b
cols = ['#6db4ea'] * 7 + ['#7ab648'] * 12 + ['#f6a02c'] * 5
out['expl.12.0'] = spine(330, 50, 21, cols, 50, set(range(7, 19))) + L(470, 130, 'address: neck', 27) + L(470, 162, '7 bones, no ribs', 25) + L(470, 330, 'address: chest', 27) + L(470, 362, '12 bones with ribs', 25) + L(470, 490, 'address: lower back', 27) + L(470, 522, '5 bones, no ribs', 25) + B(190, 70, 'head end', 26) + arrow(190, 90, 190, 520) + B(190, 556, 'tail end', 26)
m = ['#7ab648'] * 5 + ['#f6a02c'] * 6
out['expl.12.1'] = spine(190, 130, 34, m, 54, set(range(5))) + spine(560, 130, 34, m, 54, set(range(11))) + B(200, 60, 'ordinary mouse', 28) + B(570, 60, 'Hox10 genes off', 28) + B(400, 220, 'chest', 27) + B(400, 410, 'lower', 27) + B(400, 440, 'back', 27) + B(200, 556, 'no ribs here', 26) + B(590, 556, 'ribs here too', 26)
def mouse_emb():
    b = tube('M250,150 C330,60 520,70 580,180 C610,250 560,300 510,290', 86, PINK) + el(225, 190, 78, 62, PINK, -30) + dot(200, 196, 9) + tube('M510,290 C470,290 450,270 440,250', 18, PINK)
    return b
bx = [(300, 110), (364, 88), (430, 86), (494, 104), (548, 146), (576, 206)]
b = mouse_emb() + ''.join(f'<path d="M{x - 2},{y - 34} L{x + 2},{y + 30}" transform="rotate({a} {x} {y})" stroke="{c}" stroke-width="26" stroke-linecap="round"/>' for (x, y), c, a in zip(bx, ADDR, (-24, -8, 2, 22, 48, 78)))
out['expl.13.0'] = b + thin(120, 470, 680, 470, INK, 6) + ''.join(rect(145 + i * 88, 446, 72, 48, c, 6) for i, c in enumerate(ADDR)) + B(170, 90, 'neck', 27) + B(690, 220, 'tail', 27) + B(400, 540, 'six Hox genes in a row on the DNA', 27) + B(330, 380, 'a mouse embryo', 26)
out['expl.14.0'] = fly(205, 260, 1.05) + fly(595, 260, 1.05, True) + lead(156, 280, 90, 400) + multi(90, 428, ['tiny', 'knobs'], 25) + B(210, 530, 'two wings', 28) + B(590, 530, 'four wings', 28)
out['expl.14.1'] = flyhead(200, 330, False) + flyhead(600, 330, True) + B(200, 160, 'feelers', 27) + B(600, 90, 'legs', 27) + B(200, 490, 'ordinary fly', 27) + B(600, 490, 'Antennapedia is on', 27) + B(600, 522, 'in the head', 27)
def bands(pts, w=24): return ''.join(f'<path d="M{x},{y - h} L{x},{y + h}" transform="rotate({a} {x} {y})" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for (x, y, a, h), c in zip(pts, ADDR))
b = circ(130, 170, 30, '#a0743c') + el(122, 160, 11, 15, '#d8362a') + el(290, 170, 140, 40, '#c99a5a') + bands([(180 + i * 44, 170, 0, 18 + 8 * (i in (1, 2, 3, 4))) for i in range(6)], 22) + ''.join(line([(x, 206), (x - 12, 246)]) for x in (190, 226, 262))
b += g(embryo(0, 0, 1), 200, 420, .95) + g(bands([(-26, -62, -30, 16), (-50, -36, -50, 16), (-58, 0, -84, 16), (-48, 38, -115, 16), (-22, 72, -145, 16), (18, 86, 180, 14)], 15), 200, 420, .95)
gen = lambda y: thin(460, y, 775, y, INK, 5) + ''.join(rect(474 + i * 50, y - 20, 42, 40, c, 5) for i, c in enumerate(ADDR))
out['expl.15.0'] = b + gen(170) + gen(430) + B(270, 90, 'fruit fly', 28) + B(618, 230, "the fly's Hox genes", 25) + B(430, 320, 'human embryo', 28) + B(618, 490, "the human's Hox genes", 25)
b = tube('M300,500 q30,-26 60,0 t60,0 t60,0', 24, '#d99a8a') + dot(484, 494, 4) + line([(400, 450), (400, 390), (200, 290)], 7) + line([(400, 390), (600, 290)], 7) + fly(180, 160, .75) + child(620, 165, .62)
out['expl.15.1'] = b + B(400, 556, 'a small worm-like animal, over 500 million years ago', 26) + B(660, 420, 'already had', 25) + B(660, 450, 'Hox genes', 25) + lead(490, 484, 585, 440) + B(400, 330, '', 20)
out['expl.16.0'] = fly(400, 290, 1.75, eyes=True) + lead(226, 348, 130, 250) + multi(110, 200, ['extra eye', 'on a wing'], 26) + lead(540, 204, 640, 250) + multi(700, 262, ['extra eye', 'on a leg'], 26) + lead(440, 145, 560, 70) + L(566, 74, 'the usual eyes', 26)
w1 = lambda p, a, y0, k: [(60 + i * 5, y0 - a * math.exp(k * (math.cos(2 * math.pi * (i * 5 / 170 - .5)) - 1))) for i in range(137)]
pl = lambda pts, c, w: f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}"/>'
out['expl.17.0'] = pl(w1(0, 230, 420, 5), '#d0342c', 9) + pl(w1(0, 120, 420, .9), '#2f7fc0', 9) + line([(50, 440), (760, 440)]) + ''.join(B(145 + i * 170, 480, 'finger', 26) for i in range(4)) + ''.join(B(230 + i * 170, 510, 'gap', 26, '#2f7fc0') for i in range(3)) + B(400, 100, 'how much of each chemical there is', 27) + B(400, 570, 'from one edge of the hand to the other', 25)
out['expl.18.0'] = ''.join(leg(50 + (i % 2) * 390, 170 + (i // 2) * 260, .97, **k) + B(200 + (i % 2) * 380, 250 + (i // 2) * 260, t, 26) for i, (k, t) in enumerate((({'cut': 1}, '1. cut at the elbow'), ({'cut': 1}, '2. skin covers the cut'), ({'cut': 1, 'bud': True}, '3. a blastema, the bud'), ({'cut': 1, 'regrow': 2}, '4. the missing part is back')))) + thin(174, 146, 174, 194, '#d0342c', 9) + path('M562,148 Q588,170 562,192', 'none', 9, '#b5657a') + B(400, 60, 'stump on the left, toes on the right', 25)
b = leg(110, 170, 1.5, cut=2, regrow=1) + leg(110, 420, 1.5, cut=1, regrow=2) + dashed([(455, 110), (455, 230)], '#d0342c', 6) + dashed([(290, 360), (290, 480)], '#d0342c', 6)
out['expl.19.0'] = b + ''.join(B(x, 280, t, 25) for x, t in ((130, 'shoulder'), (290, 'elbow'), (455, 'wrist'), (600, 'toes'))) + B(455, 90, 'cut here', 25, '#d0342c') + B(290, 340, 'cut here', 25, '#d0342c') + B(650, 90, 'the hand grows back', 24) + B(590, 340, 'forearm and hand grow back', 24) + B(70, 560, '', 20)
b = leg(60, 160, 1.15, cut=2, regrow=1) + leg(60, 390, 1.15, cut=2) + leg(325, 390, 1.15, cut=0, regrow=3) + dashed([(324, 110), (324, 212)], '#d0342c', 6) + dashed([(324, 340), (324, 442)], '#d0342c', 6)
out['expl.20.0'] = b + B(324, 92, 'cut at the wrist', 25, '#d0342c') + L(500, 168, 'a hand', 27) + B(270, 260, 'without extra retinoic acid', 26) + ''.join(B(x, 480, t, 24) for x, t in ((95, 'shoulder'), (255, 'wrist'), (385, 'shoulder'), (595, 'wrist'))) + B(400, 540, 'with retinoic acid: a whole arm grows from the wrist', 26)
b = el(480, 300, 150, 100, '#7d9a4a') + dot(575, 262, 11) + dot(575, 338, 11) + path('M340,262 C280,270 260,285 250,300 C260,315 280,330 340,338', '#7d9a4a')
for a, c in ((-70, -60), (-100, -14), (-98, 34), (-60, 74)): b += line([(262, 300), (262 + a * .7, 300 + c * 1.1), (262 + a * 1.35, 300 + c * 1.3)], 11) + ''.join(thin(262 + a * 1.35, 300 + c * 1.3, 262 + a * 1.35 - 22, 300 + c * 1.3 + k * 12, INK, 4) for k in (-1, 0, 1))
out['expl.20.1'] = b + B(480, 308, 'tadpole', 28) + lead(190, 200, 210, 130) + B(230, 116, 'legs, where the tail had been', 26) + B(620, 440, 'head end', 26) + lead(590, 415, 590, 360)
b = rect(25, 130, 230, 250, '#dce9f7', 4) + line([(60, 330), (60, 230), (140, 170), (220, 230), (220, 330), (60, 330)], 4) + rect(120, 270, 40, 60, '#dce9f7', 0) + rect(75, 245, 34, 30, '#dce9f7', 0)
for i in range(9): y = 140 + i * 29; x = 46 * math.sin(i * .9); b += thin(400 - x, y, 400 + x, y, ADDR[i % 6], 7)
b += ''.join(f'<polyline points="{" ".join(f"{400 + k * 46 * math.sin(i * .09):.0f},{140 + i * 2.9:.0f}" for i in range(81))}" fill="none" stroke="{c}" stroke-width="9"/>' for k, c in ((1, '#2f7fc0'), (-1, '#d0342c')))
b += card(540, 130, 235, 250) + multi(657, 180, ['Dosa', '1. Soak', '2. Grind', '3. Wait', '4. Pour'], 25)
out['expl.22.0'] = b + multi(140, 425, ["a builder's drawing:", 'every door is in it'], 24) + B(400, 425, 'DNA', 30) + multi(657, 425, ['a recipe:', 'only the steps'], 24) + el(657, 530, 74, 24, '#e9b861') + B(657, 537, 'dosa', 24) + arrow(520, 250, 470, 250) + B(495, 228, 'closer', 23)
# ---- experiment 1
b = tube('M60,110 H440', 34, GREEN) + el(445, 110, 9, 18, '#2c6b25') + B(250, 70, 'hollow leaf', 26) + rect(60, 190, 390, 74, '#cfe8b0', 4) + thin(60, 190, 450, 190, '#3f8f35', 7) + thin(60, 264, 450, 264, '#3f8f35', 7) + B(255, 236, 'slit open, lying flat', 26) + ''.join(rect(100, 320 + i * 22, 400, 13, GREEN, 3) for i in range(9)) + ruler(100, 526, 10, 40)
out['setup.e1.0'] = b + L(530, 420, 'nine strips,') + L(530, 452, '10 cm long') + g(rect(0, -14, 150, 26, GREY, 4) + rect(150, -14, 76, 26, '#7c552a', 6), 520, 236, 1, -14) + B(630, 130, 'a grown-up cuts', 25)
places = lambda y=270, liq=('#bfe3f7', '#a8d4ee'): bowl(140, y, liq[0], 220) + bowl(400, y, liq[1], 220) + el(660, y, 112, 46, GREY) + el(660, y - 4, 82, 30, '#e8ebf0') + B(140, y + 110, 'plain water', 27) + B(400, y + 110, 'salt water', 27) + B(660, y + 110, 'dry plate', 27)
out['setup.e1.1'] = places() + g(el(0, 0, 32, 18, GREY) + el(0, -7, 24, 12, '#fff') + tube('M30,2 L110,20', 8, GREY), 380, 150) + B(400, 110, '2 heaped teaspoons of salt', 25) + arrow(392, 176, 396, 215)
out['setup.e1.2'] = places() + straw3(140, 268, 140) + straw3(400, 268, 140) + straw3(660, 266, 130) + B(400, 140, 'three strips in each place, at the same time', 27)
bow = lambda t: (200 + 400 * t, 300 - 130 * math.sin(math.pi * t))
out['setup.e1.3'] = el(400, 290, 340, 200, '#eef0f4') + strip(bow, 1 if 0 else 40, 16, GREEN, nuc=False) + ruler(200, 320, 10, 40) + dashed([(200, 296), (200, 322)]) + dashed([(600, 296), (600, 322)]) + B(400, 420, 'the gap: straight across', 28) + B(400, 60, 'one end', 0 or 20, 'none') + B(150, 270, 'end', 26) + B(650, 270, 'end', 26)
out['setup.e1.4'] = bowl(200, 290, '#bfe3f7', 260) + bowl(600, 290, '#a8d4ee', 260) + curve('M240,200 Q400,90 560,196') + curve('M560,395 Q400,500 240,396') + B(200, 420, '', 20) + B(130, 440, 'plain water', 27) + B(680, 440, 'salt water', 27) + B(400, 110, 'these strips go to the salt water', 26) + B(400, 510, 'rinse these, then fresh plain water', 26) + B(200, 300, '?', 50) + B(600, 300, '?', 50)
f1, f2 = (lambda t: leafstrip(t, 150, 110, (400, 330))), (lambda t: leafstrip(t, 122, 110, (400, 330)))
out['setup.e1.5'] = page() + pl([f1(i / 60) for i in range(61)], INK, 6) + pl([f2(i / 60) for i in range(61)], INK, 6) + lead(520, 240, 600, 200) + B(620, 180, 'one face', 26) + B(400, 300, 'the other', 26) + B(400, 332, 'face', 26) + B(400, 490, 'Which line is longer?', 28) + pencil(160, 440, -35)
# ---- experiment 2
out['setup.e2.0'] = nail(330, 290, 1.25) + g(line([(0, 0), (190, -60)], 9) + thin(0, 0, 190, -60, '#e9c48a', 4), 400, 340) + lead(300, 352, 130, 420) + B(110, 455, 'thin line', 26) + B(660, 260, 'toothpick', 26) + B(660, 420, 'skin', 26) + lead(630, 412, 400, 400)
out['setup.e2.1'] = nail(250, 290, 1.25, 42) + thin(250, 364, 560, 364, INK, 3) + thin(250, 311, 560, 311, INK, 3) + sa(530, 338, 530, 312) + sa(530, 338, 530, 363) + L(570, 345, 'the gap', 28) + L(570, 300, 'line', 26) + L(570, 392, 'edge of the skin', 26) + g(rect(0, 0, 44, 300, '#f6e08a', 3) + ''.join(thin(0, 10 + i * 14, 20 if i % 5 else 32, 10 + i * 14, INK, 2.5) for i in range(21)), 380, 120) + B(402, 100, 'ruler', 26)
T2 = lambda ex: table(70, 130, ['day', 'thumbnail', 'big toenail'], [['1', '0 mm', '0 mm']] + [[d, '', ''] for d in ex], [140, 260, 260], 66, 27)
out['setup.e2.2'] = T2(('8', '15', '22', '29')) + B(400, 80, 'gap from the skin to the line', 28)
out['setup.e2.3'] = T2(('8', '15', '22', '29')) + B(400, 80, 'gap from the skin to the line', 28) + B(340, 503, 'my guess: ?', 25, '#8a5bb5') + B(600, 503, 'my guess: ?', 25, '#8a5bb5')
b = line([(140, 90), (140, 460), (740, 460)], 5) + ''.join(thin(140, 460 - i * 80, 740, 460 - i * 80, '#c9d6e6', 2) + B(112, 468 - i * 80, str(i), 25) for i in range(5)) + ''.join(thin(160 + i * 140, 460, 160 + i * 140, 472, INK, 4) + B(160 + i * 140, 500, str(1 + 7 * i), 25) for i in range(5))
out['setup.e2.4'] = b + B(440, 545, 'day', 28) + L(40, 62, 'gap (millimetres)', 27)
# ---- activities
b = circ(400, 330, 210, SKIN) + path('M190,300 C190,80 610,80 610,300 C560,190 260,190 190,300Z', '#33261f') + el(320, 300, 20, 14, '#fff') + dot(320, 300, 10) + el(480, 300, 20, 14, '#fff') + dot(480, 300, 10) + path('M384,320 Q366,372 388,376 M416,320 Q434,372 412,376', 'none', 4) + thin(393, 390, 393, 416, '#8a5a38', 5) + thin(407, 390, 407, 416, '#8a5a38', 5) + path('M340,430 Q370,412 400,422 Q430,412 460,430 Q400,470 340,430Z', '#b85c50')
out['setup.a1.0'] = b + lead(412, 402, 640, 420) + L(646, 418, 'the groove') + L(646, 448, '', 20)
b = el(400, 300, 230, 220, '#7c2f33') + path('M220,200 C280,110 520,110 580,200 C540,260 260,260 220,200Z', '#f0a9a0') + ''.join(rect(286 + i * 38, 92, 36, 44, '#fff', 8) for i in range(6)) + path('M260,500 C250,350 320,320 400,320 C480,320 550,350 540,500Z', '#e58a86')
out['setup.a1.1'] = b + lead(520, 200, 650, 170) + L(652, 160, 'roof of', 25) + L(652, 190, 'the mouth', 25) + lead(510, 430, 650, 440) + L(656, 448, 'tongue', 26)
out['setup.a1.2'] = page(180, 40, 440, 530) + f'<g fill="none" stroke="{INK}" stroke-width="5"><circle cx="400" cy="130" r="56"/><path d="M374,184 L330,204 L270,350 L296,362 L340,270 L344,400 L330,530 L372,530 L400,420 L428,530 L470,530 L456,400 L460,270 L504,362 L530,350 L470,204 L426,184"/></g>' + pencil(690, 400, -60)
ov = lambda x, y, c, rx=170, ry=62: el(x, y + 12, rx, ry, c) + el(x, y, rx, ry, c)
out['setup.a2.0'] = ov(300, 430, EN) + ov(300, 300, '#8a5a3a') + ov(300, 170, '#f6e7c8') + L(500, 180, 'plain: on top') + L(500, 310, 'dark: in the middle') + L(500, 440, 'yellow: at the bottom') + arrow(70, 200, 70, 420)
def dough(x, y, w, d, s=.006): return strip(dip(x, x + w, y, d, s), 30, 26, '#f6e7c8', nuc=False).replace('stroke-width="2.5"', 'stroke-width="0"') + strip(dip(x, x + w, y + 28, d * .8, s), 30, 26, '#8a5a3a', nuc=False).replace('stroke-width="2.5"', 'stroke-width="0"') + strip(dip(x, x + w, y + 56, d * .5, s), 30, 26, EN, nuc=False).replace('stroke-width="2.5"', 'stroke-width="0"')
out['setup.a2.1'] = dough(30, 290, 330, 44) + circ(195, 302, 22, '#f2b632') + dot(195, 302, 6) + dough(440, 290, 330, 50) + arrow(545, 240, 588, 262) + arrow(665, 240, 622, 262) + B(195, 250, 'pencil, seen from its end', 25) + B(605, 220, 'pinch the edges together', 25) + B(195, 440, 'press', 28) + B(605, 440, 'then pinch', 28) + B(400, 520, 'The stack is cut across here, so you can see the sheets.', 25)
b = strip(flat(50, 350, 300), 1, 24, EN, nuc=False) + strip(flat(50, 350, 326), 1, 24, '#8a5a3a', nuc=False) + strip(flat(50, 350, 352), 1, 24, '#f6e7c8', nuc=False) + circ(200, 266, 20, '#f2b632') + dot(200, 266, 5) + curve('M50,280 Q50,190 150,200') + curve('M350,280 Q350,190 250,200')
out['setup.a2.2'] = b + B(200, 160, 'up and over', 26) + B(200, 430, 'yellow side up', 26) + B(200, 462, 'over a pencil', 26) + rect(450, 260, 310, 100, '#f6e7c8', 46) + path('M600,390 C560,360 570,260 640,190 M600,390 C640,360 650,270 560,190', 'none', 5, '#d0342c') + arrow(560, 190, 520, 160) + arrow(640, 190, 684, 160) + B(605, 130, 'pull both ends', 26) + B(605, 430, 'thread crossed over the roll', 25) + B(200, 90, '1', 30) + B(605, 70, '2', 30)
out['setup.a2.3'] = page() + B(400, 130, 'Which sheet is it?', 30) + ''.join(L(110, 220 + i * 76, t) + thin(470, 224 + i * 76, 690, 224 + i * 76, INK, 3) for i, t in enumerate(('all round the outside', 'around the big tube', 'in the small tube on top', 'in between')))
def bodyo(f): 
    b = f'<path d="M400,40 C470,40 470,150 426,160 L426,180 C520,190 540,230 560,420 L520,424 L490,280 L490,560 L310,560 L310,280 L280,424 L240,420 C260,230 280,190 374,180 L374,160 C330,150 330,40 400,40Z" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
    return b + brain(400, 90, .7).replace('#f4b6c6', f) + lungs(400, 260, .8, f) + heart(408, 300, .45, f) + liver(372, 366, .6, f) + stomach(440, 388, .6, f) + bone(262, 340, .35, 100).replace('#fff8e6', f) + muscle(536, 340, .4).replace('#d9534a', f) + path('M400,116 V470', 'none', 3)
out['setup.a3.0'] = page(190, 10, 420, 580) + bodyo('#fff') + ''.join(lead(*p) + B(tx, ty, t, 25) for p, tx, ty, t in (((440, 80, 640, 80), 700, 88, 'brain'), ((402, 180, 640, 150), 700, 156, 'nerve'), ((440, 260, 640, 222), 700, 228, 'lungs'), ((545, 336, 640, 320), 704, 326, 'muscle'), ((462, 390, 640, 410), 716, 416, 'stomach'), ((420, 306, 160, 250), 100, 256, 'heart'), ((262, 340, 160, 340), 100, 346, 'bone'), ((350, 370, 160, 430), 100, 436, 'liver')))
out['setup.a3.1'] = ''.join(pencil(200, 150 + i * 150, 0, 1.3, c) + L(370, 158 + i * 150, t, 30) for i, (c, t) in enumerate(((EC, 'outer sheet (ectoderm)'), (ME, 'middle sheet (mesoderm)'), (EN, 'inner sheet (endoderm)'))))
out['setup.a3.2'] = page() + path('M130,210 Q400,160 670,210 L670,350 Q400,300 130,350Z', '#fff') + path('M130,350 Q400,300 670,350 L670,410 Q400,360 130,410Z', '#fff') + path('M220,190 Q300,250 380,225 T600,240', 'none', 6) + B(260, 300, 'muscle', 27) + B(400, 364, 'lining', 27) + lead(560, 232, 600, 150) + B(600, 138, 'nerve', 27) + B(400, 470, 'food is on this side', 26)
bx5 = lambda y: boxes(5, 170, y, 100, 130)
out['setup.a4.0'] = bx5(230) + coin(110, 300) + ''.join(B(220 + i * 100, 270, f'{i + 1} step' + ('s' if i else ''), 23, '#8a5bb5') for i in range(5)) + arrow(110, 410, 660, 410) + B(390, 450, 'further from the coin, weaker signal', 26) + B(110, 190, 'signal', 25) + B(110, 220, 'cells', 25)
out['setup.a4.1'] = bx5(230) + coin(110, 300) + coin(730, 300) + B(110, 190, 'signal', 25) + B(110, 220, 'cells', 25) + B(725, 190, 'signal', 25) + B(725, 220, 'cells', 25) + B(420, 450, 'Count from the coin that is nearer.', 27)
out['ws.ws-stretch.2'] = out['setup.a4.1']
out['setup.a4.2'] = boxes(5, 150, 200, 100, 130, False) + B(400, 170, 'little finger here', 26) + arrow(400, 178, 400, 240) + coin(400, 440) + B(470, 450, '?', 50) + B(400, 520, 'Where does the coin go?', 28)
pa = lambda x, y, w, n, a=1: boxes(n, x, y, w, 76, True, PAPER, a)
out['setup.a5.0'] = pa(40, 230, 90, 8) + B(85, 210, 'shoulder', 25) + B(445, 210, 'wrist', 25) + B(700, 210, 'fingertips', 25) + dashed([(490, 190), (490, 350)], '#d0342c', 5) + scissors(490, 410, -90) + B(620, 420, 'cut here', 27)
def tp(y, t1, t2): return pa(40, y, 80, 5) + rect(440, y, 320, 76, '#fdf0c9', 2) + rect(424, y - 6, 34, 88, '#cfe3f0', 2, 'fill-opacity=".75"') + B(610, y + 48, 'blank strip', 26) + B(440, y - 24, 'tape', 25) + B(400, y + 150, t1, 29) + B(400, y + 188, t2, 27)
out['setup.a5.1'] = tp(210, 'Rule A: the cut remembers its number.', 'Which numbers will you write?')
out['setup.a5.2'] = tp(210, 'Rule B: the cut forgets and starts from 1.', 'Which numbers will you write?')
days = (1, 21, 28, 35, 42, 49, 56); mm = (0, 2, 4, 8, 12, 18, 30)
es = lambda y, ln: ''.join(rect(22 + i * 108, y, 108, 180, PAPER, 0) + B(76 + i * 108, y + 36, f'Day {d}', 25) + ((dot(76, y + 100, 4) if i == 0 else line([(76 + i * 108 - mm[i] * 1.6, y + 100), (76 + i * 108 + mm[i] * 1.6, y + 100)], 7)) + B(76 + i * 108, y + 154, f'{mm[i]} mm' if i else '0.1 mm', 25) if ln else '') for i, d in enumerate(days))
out['setup.a6.0'] = es(200, False) + B(400, 150, 'one strip, seven boxes of about 4 cm', 27)
out['setup.a6.1'] = es(200, True) + B(400, 150, 'one line in each box', 27)
b = ''
for i, (d, m, n) in enumerate(((28, 4, ['heart beats,', 'arm buds']), (42, 12, ['hands like', 'paddles']), (56, 30, ['separate fingers,', 'every main organ', 'has been started']))): x = 30 + i * 248; b += rect(x, 130, 244, 320, PAPER, 0) + B(x + 122, 175, f'Day {d}', 29) + line([(x + 122 - m * 3.4, 240), (x + 122 + m * 3.4, 240)], 9) + multi(x + 122, 320, n, 25)
out['setup.a6.2'] = b
# ---- project
pg = lambda i, body, n: rect(40 + (i % 3) * 248, 40 + (i // 3) * 270, 224, 240, PAPER, 6) + L(56 + (i % 3) * 248, 80 + (i // 3) * 270, str(n), 28) + g(body, 168 + (i % 3) * 248, 170 + (i // 3) * 270)
out['setup.p1.0'] = ''.join(pg(i, hollow(0, 0, 66) if i == 5 else ball(0, 0, 66, (1, 2, 4, 8, 16)[i]), i + 1) for i in range(6))
sm = lambda f, c, w=18, n=14: strip(f, n, w, c, nuc=False)
fl = [circ(0, 0, 66, EC), circ(0, 0, 66, EC) + line([(0, 64), (0, 2)], 12), sm(flat(-90, 90, -24), EC) + sm(flat(-90, 90, 0), ME) + sm(flat(-90, 90, 24), EN), sm(dip(-90, 90, -30, 44, .012), EC) + sm(flat(-90, 90, 32), ME) + sm(flat(-90, 90, 56), EN), adult(0, 0, 66), embryo(0, 0, .6)]
out['setup.p1.1'] = ''.join(pg(i, f, i + 7) for i, f in enumerate(fl))
pg4 = lambda i, body, n: rect(30 + i * 188, 60, 176, 230, PAPER, 6) + L(44 + i * 188, 100, str(n), 28) + g(body, 118 + i * 188, 185)
out['setup.p1.2'] = ''.join(pg4(i, embryo(0, 0, .58, a, l, t), 13 + i) for i, (a, l, t) in enumerate(((22, 20, False), (36, 32, False), (62, 52, False), (64, 54, True)))) + g(''.join(rect(-90 + k * 4, -60 - k * 4, 200, 130, PAPER, 4) for k in range(5)) + rect(-92, -20, 22, 50, '#e8593b', 4), 360, 470) + B(620, 450, 'clip the', 27) + B(620, 482, 'left edge', 27) + arrow(560, 465, 300, 465) * 0
# ---- challenges
tape = lambda x, y: circ(x, y, 46, '#f2c94c') + circ(x, y, 24, PAPER)
out['setup.c1.0'] = rect(70, 90, 400, 400, PAPER, 2) + poly([(470, 330), (470, 490), (310, 490)], '#fff6e0') + poly([(310, 490), (470, 330), (330, 350)], EN) + lead(370, 400, 560, 400) + L(566, 396, 'coloured face') + L(566, 428, 'underneath', 26) + tape(620, 160) + B(620, 240, 'tape', 26) + pencil(620, 290) + B(620, 340, 'pencil', 26)
sh = lambda f: pl([f(i / 60) for i in range(61)], INK, 22) + pl([f(i / 60) for i in range(61)], PAPER, 14)
def sidef(t, op=.5, r=150, c=(400, 330)): a = (t - .5) * math.tau * op; return c[0] + r * math.sin(a), c[1] - r * math.cos(a)
b = sh(sidef) + pl([sidef(i / 60, .5, 138) for i in range(61)], '#e0a800', 8)
out['setup.c1.1'] = b + curve('M575,350 Q575,440 490,490') + curve('M225,350 Q225,440 310,490') + B(400, 100, 'the sheet, seen from one end', 27) + B(400, 300, 'coloured face', 27) + B(400, 334, 'on this side', 27) + B(400, 530, 'the two sides go on until they meet', 27)
out['setup.c1.2'] = page() + B(400, 140, 'Test your own design', 31) + ''.join(rect(120, 196 + i * 76, 38, 38, PAPER, 4) + L(184, 226 + i * 76, t) for i, t in enumerate(('only one sheet, not cut', 'six small pieces of tape or fewer', 'tube open at both ends', 'a pencil goes right through'))) + ''
row = lambda y, r=28, x0=50, st=63.6, s='T': ''.join(coin(x0 + i * st, y, r, s) for i in range(12))
out['setup.c2.0'] = row(300) + B(400, 220, 'twelve coins in a row', 28) + B(400, 400, 'T means tails up', 27)
out['setup.c2.1'] = row(200) + rice(50, 148) + circ(50, 246, 10, '#e8a40c') + lead(56, 256, 110, 300) + L(116, 312, 'turmeric mark', 25) + L(84, 120, '2 grains of rice', 25) + card(110, 360, 580, 180) + multi(400, 408, ['If you get rice:', 'turn to heads, keep one grain,', 'pass the rest to the next coin.'], 29)
out['setup.c2.2'] = row(260) + rice(50, 208) + dal(750, 208) + L(30, 170, 'rice', 26) + B(750, 170, 'dal', 26) + B(400, 200, '?', 54) + ''.join(bottle_cap(300 + i * 66, 400) for i in range(4)) + B(400, 460, 'four bottle caps to use', 27)
# ---- games
def die(x, y, n, s=70): return rect(x - s / 2, y - s / 2, s, s, '#fff', 12) + ''.join(dot(x + a * s * .26, y + c * s * .26, s * .09) for a, c in {3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (0, 0), (1, 1), (1, -1), (-1, 1)]}[n])
ribc = lambda x, y: thin(x - 40, y - 26, x + 40, y - 26, INK, 7) + ''.join(path(f'M{x + k * 18},{y - 26} q-12,30 0,54', 'none', 5) for k in (-2, -1, 0, 1, 2))
out['setup.g1.0'] = card(50, 60, 230, 190) + B(165, 110, 'MOUSE', 30) + multi(165, 155, ['1: back of the head', '2: neck bones', '3: ribs, front legs'], 23) + ''.join(card(370 + k * 5, 70 - k * 5, 130, 180, '#8a5bb5') for k in range(5)) + B(460, 290, 'changed switch cards', 25) + die(650, 150, 5) + boxes(6, 70, 370, 110, 120) + B(125, 530, 'head end', 26) + B(675, 530, 'tail end', 26)
out['setup.g1.1'] = die(130, 150, 3, 100) + curve('M200,150 Q350,150 350,240') + boxes(6, 70, 270, 110, 130) + ribc(345, 330) + B(560, 150, 'address 3 in a mouse:', 26) + B(560, 184, 'ribs (and front legs)', 26) + B(125, 440, 'head end', 26) + B(675, 440, 'tail end', 26)
out['setup.g1.2'] = ''.join(boxes(6, 180, y, 96, 110) + f'<rect x="468" y="{y - 8}" width="96" height="126" rx="10" fill="none" stroke="#d0342c" stroke-width="7"/>' + B(516, y + 56, '?', 42) + B(95, y + 66, t, 29) for y, t in ((130, 'mouse'), (340, 'fly'))) + B(400, 520, 'The same changed switch. What did it do?', 27)
def signs(n):  # a hand with n fingers up, seen from the palm side
    b = ''.join(tube(f'M{-24 + k * 27},-20 V-{110 if k < n else 34}', 20, SKIN) for k in range(3))
    return b + rect(-44, -44, 96, 100, SKIN, 26) + tube('M-40,20 L16,10', 20, SKIN) + rect(-26, 46, 60, 70, SKIN, 6)
out['setup.g2.0'] = ''.join(g(signs(n), 140 + (n - 1) * 260, 270, 1.25) + B(145 + (n - 1) * 260, 470, t, 28) for n, t in ((1, 'regrows'), (2, 'half regrows'), (3, 'scar')))
out['setup.g2.1'] = ''.join(card(180 + k * 6, 130 - k * 6, 420, 270, '#e6eef7') for k in range(5)) + card(210, 100, 420, 270) + multi(420, 220, ['A crab loses a claw.', 'What happens next?'], 30) + B(400, 480, 'question side up', 27)
out['setup.g2.2'] = ''.join(rect(30 + i * 252, 300, 236, 190, '#f2e6cc', 12, 'stroke-dasharray="12 8"') + B(148 + i * 252, 540, t, 28) for i, t in enumerate(('regrows', 'half regrows', 'scar'))) + ''.join(g(card(-60, -40, 120, 80) + B(0, 10, '?', 36), 240 + i * 160, 130, 1, (-8, 3, 9)[i]) for i in range(3)) + arrow(400, 200, 400, 280)
# ---- what you need
mat = rect(20, 20, 760, 560, '#efd9ab', 24)
lab = lambda x, y, s: B(x, y, s, 25)
ballb = lambda x, y, c: circ(x, y, 50, c)
sheet = lambda x, y, w=130, h=170: rect(x - w / 2, y - h / 2, w, h, PAPER, 2)
out['flow.e1'] = mat + onion(190, 100, .8) + lab(190, 180, 'spring onions') + bowl(430, 110, '#e8ebf0', 130) + bowl(490, 140, '#e8ebf0', 130) + lab(460, 210, '2 bowls') + el(680, 120, 80, 36, '#e8ebf0') + el(680, 118, 56, 22, GREY) + lab(680, 210, 'plate') + g(path('M-40,70 L-46,-50 L46,-50 L40,70Z', '#bfe3f7'), 110, 310) + lab(110, 412, 'cold water') + g(el(0, 20, 50, 14, GREY) + path('M-36,16 Q0,-50 36,16Z', '#fff'), 280, 320) + lab(280, 412, 'salt') + g(rect(0, -12, 100, 24, GREY, 3) + rect(-70, -12, 74, 24, '#7c552a', 6), 440, 320) + lab(460, 412, 'knife') + g(el(0, 0, 24, 16, GREY) + tube('M22,0 L100,0', 7, GREY), 600, 320) + lab(640, 412, 'spoon') + ruler(70, 470, 10, 20) + lab(170, 560, 'ruler') + pencil(424, 490, 0, .9) + lab(424, 560, 'pencil') + rect(570, 440, 90, 90, '#4aa3df', 4) + rect(580, 446, 76, 78, PAPER, 2) + lab(615, 560, 'notebook') + circ(720, 490, 32, '#fff') + line([(720, 470), (720, 490), (734, 496)]) + lab(720, 560, 'clock')
out['flow.a2'] = mat + ''.join(ballb(160 + i * 130, 130, '#f6e7c8') for i in range(3)) + lab(290, 220, 'three balls of dough') + g(el(0, 20, 60, 18, GREY) + path('M-40,16 Q0,-50 40,16Z', '#e8a40c'), 600, 130) + lab(600, 220, 'turmeric') + g(el(0, 20, 60, 18, GREY) + path('M-40,16 Q0,-50 40,16Z', '#7a4a34'), 140, 340) + lab(140, 420, 'ragi flour') + g(rect(-90, -20, 180, 40, WOOD, 16) + rect(-120, -9, 34, 18, WOOD, 8) + rect(86, -9, 34, 18, WOOD, 8), 400, 340) + lab(400, 420, 'rolling pin') + pencil(650, 320, 0, .8) + pencil(650, 360, 0, .8) + lab(650, 420, 'two pencils') + path('M260,490 C320,450 360,540 420,490 S520,450 560,500', 'none', 5, '#d0342c') + lab(400, 556, 'thread, 30 cm')
out['flow.a3'] = mat + sheet(190, 270, 200, 270) + lab(190, 450, 'plain paper') + ''.join(pencil(530, 170 + i * 60, 0, 1.2, c) for i, c in enumerate((EC, ME, EN))) + lab(530, 350, 'three colours') + pencil(530, 420, 0, 1.2, '#8d8d8d') + lab(530, 480, 'pencil')
out['flow.a4'] = mat + sheet(190, 270, 200, 270) + lab(190, 450, 'paper') + pencil(430, 270) + lab(430, 450, 'pencil') + coin(610, 270, 44) + coin(706, 270, 44) + lab(658, 450, 'two coins')
out['flow.a5'] = mat + ''.join(rect(60, 70 + i * 50, 460, 36, PAPER, 2) for i in range(6)) + lab(290, 410, 'six strips, 24 cm long') + scissors(650, 130) + lab(650, 220, 'scissors') + tape(650, 300) + lab(650, 390, 'sticky tape') + pencil(400, 480) + lab(400, 540, 'pencil')
out['flow.a6'] = mat + rect(60, 110, 680, 90, PAPER, 2) + lab(400, 250, 'a strip of paper, 30 cm long and 5 cm wide') + ruler(110, 340, 10, 28) + lab(240, 450, 'ruler with millimetres') + pencil(600, 365) + lab(600, 450, 'sharp pencil')
out['flow.c2'] = mat + ''.join(coin(90 + (i % 6) * 70, 100 + (i // 6) * 76, 30) for i in range(12)) + lab(265, 250, 'twelve coins') + ''.join(bottle_cap(580 + (i % 2) * 90, 110 + (i // 2) * 60) for i in range(4)) + lab(625, 250, 'four bottle caps') + sheet(130, 390, 110, 140) + lab(130, 510, 'paper') + pencil(310, 390, -20) + lab(310, 510, 'pencil') + g(el(0, 20, 50, 14, GREY) + path('M-30,16 Q0,-26 30,16Z', '#e8a40c'), 470, 390) + lab(470, 510, 'turmeric') + rice(590, 390) + lab(590, 510, 'rice') + dal(700, 390) + lab(700, 510, 'dal')
# ---- flashcards
def fc(t, col, parts): return head(t) + el(130, 290, 105, 40, col) + el(130, 276, 105, 40, col) + arrow(246, 284, 290, 284) + ''.join(p + B(x, 400, n, 26) for p, x, n in parts) + B(130, 400, 'the sheet', 26)
out['term.5'] = fc('The top sheet becomes', EC, ((brain(370, 280), 370, 'brain'), (hair(540, 280), 540, 'hair'), (fingernail(690, 280), 690, 'nail')))
out['term.6'] = fc('The middle sheet becomes', ME, ((bone(390, 280, .85), 390, 'bone'), (heart(540, 284), 540, 'heart'), (muscle(690, 280), 690, 'muscle')))
out['term.7'] = fc('The bottom sheet becomes', EN, ((stomach(360, 284), 360, 'stomach lining'), (liver(545, 284), 545, 'liver'), (lungs(700, 284), 700, 'lung lining')))
# ---- worksheet
b = adult(380, 300, 200)
out['ws.ws-core.12'] = b + lead(570, 240, 690, 200) + B(714, 210, 'A', 40) + lead(440, 360, 690, 400) + B(714, 412, 'B', 40) + lead(260, 340, 110, 420) + B(84, 434, 'C', 40) + B(380, 348, 'gut', 27)
# ---- story
b = rect(-10, -10, 820, 620, '#e9cf9f', 0) + circ(400, 300, 26, '#8a5a3a')
for i in range(8):
    a = math.tau * i / 8 + .2; red = i % 2 == 0; x, y = 400 + 205 * math.cos(a), 300 + 205 * math.sin(a); c = '#d0342c' if red else '#fff'
    b += f'<path d="M{400 + 26 * math.cos(a):.0f},{300 + 26 * math.sin(a):.0f} L{x:.0f},{y:.0f}" stroke="{INK}" stroke-width="12"/><path d="M{400 + 26 * math.cos(a):.0f},{300 + 26 * math.sin(a):.0f} L{x:.0f},{y:.0f}" stroke="{c}" stroke-width="7"/>'
    k = 1 if red else -1; r2 = 250 if red else 278; q = [(400 + r2 * math.cos(a + k * (.06 + .04 * n)), 300 + r2 * math.sin(a + k * (.06 + .04 * n))) for n in range(9)]
    b += pl(q[:8], INK, 5) + sa(*q[7], *q[8], 5, 20)
    b += g(el(0, 0, 20, 36, ['#4aa3df', '#7ab648', '#f6a02c', '#8a5bb5'][i % 4]) + circ(0, 0, 19, '#33261f'), round(x, 1), round(y, 1), 1, round(math.degrees(a)))
out['story.4'] = b + L(16, 46, 'from above', 27) + lead(420, 318, 640, 540) + L(646, 556, 'pole', 26)
out['story.5'] = rect(-10, -10, 820, 620, '#f3dfb8', 0) + checks(400, -10, 440, 260, 4, 52, [(1, 5)]) + rect(330, 440, 140, 180, '#8a5a3a', 0) + f'<circle cx="424" cy="250" r="112" fill="none" stroke="#2f7fc0" stroke-width="7" stroke-dasharray="16 10"/>' + lead(536, 250, 590, 250) + multi(690, 240, ['the lump:', 'red beside red'], 26)
b = rect(-10, -10, 820, 620, '#1d2547', 0) + ''.join(dot((k * 173) % 800, (k * 97) % 300, 2, '#fff6e0') for k in range(40)) + rect(-10, 520, 820, 100, '#a9814f', 0) + checks(400, 60, 540, 150, 3, 50)
for k in (-1, 1): b += path(f'M400,60 Q{400 + k * 200},190 {400 + k * 390},130', 'none', 3, '#fff6e0') + ''.join(circ(round(400 + k * (40 + 58 * i)), round(60 + 2 * (i * .15 + .1) * (1 - i * .15 - .1) * 130 + (i * .15 + .1) ** 2 * 70 + 12), 11, ADDR[i % 6]) for i in range(6))
out['story.6'] = b
# ----
# ---- pictures on two cards of Regrow, Half Regrow or Scar? (kept in media/cards)
out['card.02'] = path('M-10,190 Q200,190 330,232 Q470,262 560,262 Q612,264 612,312 Q612,360 560,362 Q440,366 330,392 Q180,430 -10,430Z', SKIN) + path('M588,286 Q600,312 588,340', 'none', 4, '#9a6040') + lead(600, 200, 560, 262) + B(600, 180, 'the arm ends at the wrist', 28)
_lv = 'M90,230 C120,110 330,120 440,170 Q560,150 700,200 C690,290 560,310 440,330 C380,420 250,480 150,450 C80,420 70,320 90,230Z'
out['card.07'] = head('A liver') + path(_lv, '#a5583c') + f'<clipPath id="hv"><rect x="0" y="0" width="330" height="600"/></clipPath><g clip-path="url(#hv)">{path(_lv, "#e3b39c")}</g>' + dashed([(330, 110), (330, 470)], INK, 6) + B(205, 300, 'taken out', 28) + B(490, 262, 'left in', 28, '#fff') + B(400, 560, 'the surgeon removes half', 28)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))

"""The pictures of the electromagnets lesson (sci.magnets.electromagnets.L4): one for every step its cards and activities
describe. python3 app/build/drawings_py/l4_electromagnets.py <out dir>   writes <key>.svg (hook, expl.<card>.<n>,
setup.<id>.<n>, term.<n>, flow.<id>, card.needle); render with render_svg.js and add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly, el, INK
from l45_h4 import rect, path, magnet, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
COP, STL, RED, BLUE, GOLD, BAD, PALE, GREY = '#c9733a', '#b4bfce', '#e8593b', '#4aa3df', '#f2b632', '#b3261e', '#e6ebf3', '#6b7280'

def save(key, title, body, foot='', fy=572, fcol=TEAL):
    open(f'{O}/{key}.svg', 'w').write(wrap((big(400, 44, title, 31) if title else '') + body + (big(400, fy, foot, 26, fcol) if foot else '')))
def G(body, x=0, y=0, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def head(x, y, ang, w=6, col=INK, size=16):
    a = math.radians(ang); p = lambda d: (round(x - size * math.cos(a + d), 1), round(y - size * math.sin(a + d), 1))
    return line([p(.5), (x, y), p(-.5)], w, f'stroke="{col}"')
def arrow(x1, y1, x2, y2, w=6, col=INK, size=16):
    return line([(x1, y1), (x2, y2)], w, f'stroke="{col}"') + head(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), w, col, size)
def curve(d, w=6, col=INK): return path(d, 'none', w, col)
def wire(pts, w=6, col=COP):
    p = ' '.join(f'{x},{y}' for x, y in pts); st = 'fill="none" stroke-linejoin="round" stroke-linecap="round"'
    return f'<polyline points="{p}" {st} stroke="{INK}" stroke-width="{w + 5}"/><polyline points="{p}" {st} stroke="{col}" stroke-width="{w}"/>'
def seg(x1, y1, x2, y2, col=INK, w=4): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def ring(x, y, r, col=INK, w=3, dash='', f='none'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{col}" stroke-width="{w}" {f"stroke-dasharray=\'{dash}\'" if dash else ""}/>'
def tick(x, y, s=1): return G(f'<path d="M-26,2 L-8,22 L28,-24" fill="none" stroke="#2e8b57" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>', x, y, s)
def cross(x, y, s=1): return G(f'<path d="M-24,-24 L24,24 M24,-24 L-24,24" fill="none" stroke="{BAD}" stroke-width="13" stroke-linecap="round"/>', x, y, s)

def batt(cx, cy, w=120, h=42, plus='right', lab=True, f=GOLD):
    s = 1 if plus == 'right' else -1
    b = rect(cx + s * w / 2 - (2 if s > 0 else 9), cy - 9, 11, 18, '#c9c9d1', 3) + rect(cx - w / 2, cy - h / 2, w, h, f, 8)
    b += rect(cx + (w * .12 if s > 0 else -w / 2), cy - h / 2, w * .38, h, '#3b3f55', 8)
    if lab: b += big(cx + s * (w / 2 - 19), cy + 10, '+', 30, '#fff') + big(cx - s * (w / 2 - 19), cy + 11, '−', 32)
    return b
def bend(cx, w=120, plus='right'):  # x of the flat (minus) end and of the bump (plus) end
    s = 1 if plus == 'right' else -1
    return cx - s * w / 2, cx + s * (w / 2 + 9)
def nail(x, y, L, h=16, col=STL):
    return rect(x, y - h / 2 - 9, 9, h + 18, col, 3) + poly([(x + 9, y - h / 2), (x + L - 34, y - h / 2), (x + L, y), (x + L - 34, y + h / 2), (x + 9, y + h / 2)], col)
def pencil(x, y, L, h=18):
    return rect(x, y - h / 2, 22, h, '#f4a6b8', 4) + rect(x + 20, y - h / 2, L - 54, h, GOLD, 0) + poly([(x + L - 34, y - h / 2), (x + L, y), (x + L - 34, y + h / 2)], '#f0d9b5') + poly([(x + L - 11, y - 6), (x + L, y), (x + L - 11, y + 6)], INK)
def coil(xa, xb, y, h, n, w=5):
    xs = [xa + (xb - xa) * k / max(n - 1, 1) for k in range(n)]
    return ''.join(seg(x - 5, y + h / 2 + 7, x + 5, y - h / 2 - 7, INK, w + 4) for x in xs) + ''.join(seg(x - 5, y + h / 2 + 7, x + 5, y - h / 2 - 7, COP, w) for x in xs)
def pin(x, y, ang=90, L=50, col=RED):
    a = math.radians(ang); x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    return seg(x, y, x2, y2, INK, 4) + f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="7.5" fill="{col}" stroke="{INK}" stroke-width="3"/>'
def pins(x, y, n, L=50):
    return ''.join(pin(x - 3, y, 90 + (k - (n - 1) / 2) * 17, L + (k % 2) * 6) for k in range(n))
def heap(cx, cy, n=14, w=150, seed=3, plate=True):
    r = random.Random(seed)
    b = el(cx, cy + 12, w / 2 + 26, 15, '#d9dde6') if plate else ''
    return b + ''.join(pin(cx + r.uniform(-w / 2, w / 2), cy + r.uniform(-8, 6), r.uniform(150, 390), 34) for _ in range(n))
def compass(x, y, r, dx, dy, mark=''):
    m = math.hypot(dx, dy); dx, dy = dx / m, dy / m; L, wd = r * .78, r * .17; px, py = -dy * wd, dx * wd
    tri = lambda s, f: f'<polygon points="{x + s * dx * L:.1f},{y + s * dy * L:.1f} {x + px:.1f},{y + py:.1f} {x - px:.1f},{y - py:.1f}" fill="{f}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    b = circ(x, y, r, '#fff') + ring(x, y, r - 7, '#b7bfce', 2) + tri(1, RED) + tri(-1, '#fff') + f'<circle cx="{x}" cy="{y}" r="{max(3, r * .07):.1f}" fill="{INK}"/>'
    return b + (big(x, y - r - 10, mark, 26) if mark else '')
def marr(x, y, ang, L=30, col=INK, w=4):
    a = math.radians(ang); dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
    return arrow(x - dx, y - dy, x + dx, y + dy, w, col, 9)
def cutnail(x, y, L, H, angs, rows=1, humps=None, col=PALE, acol=INK, hd=True):
    b = (rect(x, y - H / 2 - 12, 12, H + 24, STL, 3) if hd else '') + poly([(x + 12, y - H / 2), (x + L - H, y - H / 2), (x + L, y), (x + L - H, y + H / 2), (x + 12, y + H / 2)], col)
    n = len(angs) // rows; x0, x1 = x + 40, x + L - H - 18
    for k, a in enumerate(angs):
        if a is None: continue
        r_, c = divmod(k, n)
        b += marr(x0 + (x1 - x0) * c / max(n - 1, 1), y + (r_ - (rows - 1) / 2) * (H / rows), a, min(30, H / rows - 8), acol)
    if humps:
        xa, xb, m = humps
        for k in range(m):
            xx = xa + (xb - xa) * k / (m - 1)
            for (ya, yb) in ((y - H / 2 + 2, y - H / 2 - 15), (y + H / 2 + 15, y + H / 2 - 2)):
                b += seg(xx - 4, ya, xx + 4, yb, INK, 9) + seg(xx - 4, ya, xx + 4, yb, COP, 5)
    return b
def jumble(n, seed=5): r = random.Random(seed); return [r.choice((20, 70, 115, 160, 200, 250, 290, 335)) for _ in range(n)]
def em(L=300, turns=14, npins=3, joined=True, core='nail', nb=1, span=None, by=120, fall=0, tape=False, swap=False, bw=110):
    """A nail (head left, tip right, along y=0 from x=0) with a coil near the tip and a battery under it."""
    span = span or turns * 7; xb = L - 64; xa = xb - span; h = 16
    b = (nail(0, 0, L, h) if core == 'nail' else pencil(0, 0, L, 18)) + coil(xa, xb, 0, h, turns)
    cx = (xa + xb) / 2; W = bw * nb - (nb - 1) * 8; lx, rx = cx - W / 2, cx + W / 2 + 9
    A = [(xa - 3, 12), (xa - 3, by)] if xa - 3 <= lx else [(xa - 3, 12), (xa - 3, 42), (lx - 26, 42), (lx - 26, by)]
    B = [(xb + 3, 12), (xb + 3, by)] if xb + 3 >= rx else [(xb + 3, 12), (xb + 3, 42), (rx + 26, 42), (rx + 26, by)]
    if swap: A, B = A[:-1] + [(A[-1][0], by + 44), (rx + 44, by + 44), (rx + 44, by), (rx, by)], B[:-1] + [(B[-1][0], by - 34), (lx - 0, by - 34)]
    else: A, B = A + [(lx, by)], (B + [(rx, by)] if joined else B[:-1] + [(B[-1][0], by - 40), (B[-1][0] + 16, by - 58)])
    b += wire(A) + wire(B)
    if swap: b += wire([(lx, by - 34), (lx - 16, by - 34), (lx - 16, by), (lx, by)])
    if tape: b += rect(xb - 6, 50, 18, 24, BLUE, 3) if not swap else rect(xb - 6, 50, 18, 24, BLUE, 3)
    for k in range(nb): b += batt(cx - W / 2 + bw / 2 + k * (bw - 8), by, bw, 38)
    b += pins(L, 5, npins)
    for k in range(fall): b += pin(L - 44 + k * 26, 50 + (k % 2) * 34 + k * 12, 60 + k * 47, 34)
    return b

# ---- the opening ---------------------------------------------------------------------------------------------------
b = ''
for k, (t1, t2) in enumerate((('A plain nail:', 'no pins'), ('Wire on battery:', 'pins hang'), ('Wire lifted off:', 'pins fall'))):
    x = 22 + k * 262
    b += rect(x, 80, 244, 440, '#fffaf0', 14) + big(x + 122, 122, t1, 25) + big(x + 122, 152, t2, 25)
    if k == 0: b += G(nail(0, 0, 190), x + 18, 250) + G(heap(0, 0, 12, 120), x + 122, 450)
    else: b += G(em(190, 14, 4 if k == 1 else 0, k == 1, span=104, by=110, fall=3 if k == 2 else 0, bw=92), x + 18, 250) + G(heap(0, 0, 9 if k == 1 else 12, 120), x + 122, 450)
save('hook', 'The same nail, three times', b, 'Where did the magnet come from, and where did it go?', 562)

# ---- 0 a compass and a magnet's field -------------------------------------------------------------------------------
save('expl.0.0', 'A compass', compass(400, 320, 170, 0, -1) + big(400, 118, 'N', 40) + big(400, 552, 'S', 34, GREY) + big(120, 332, 'W', 34, GREY, 'middle') + big(680, 332, 'E', 34, GREY)
     + big(640, 190, 'the red end', 26, BAD) + big(640, 222, 'points north', 26, BAD) + arrow(560, 196, 428, 210, 4, BAD, 12), '')
b = magnet(400, 300, 230, 70)
for (x, y) in ((400, 130), (400, 470), (190, 300), (610, 300), (235, 175), (565, 175), (235, 425), (565, 425)):
    fx = fy = 0
    for (px, s) in ((285, 1), (515, -1)):
        d = math.hypot(x - px, y - 300) ** 3; fx += s * (x - px) / d; fy += s * (y - 300) / d
    b += compass(x, y, 44, fx, fy)
save('expl.0.1', 'Eight compasses around a bar magnet', b + big(400, 560, 'Each red end points away from N and towards S', 26, TEAL))

# ---- 1 Oersted -------------------------------------------------------------------------------------------------------
def oersted(x, on):
    b = compass(x, 250, 105, *((0, -1) if not on else (-0.82, -0.57)))
    b += wire([(x, 112), (x, 392), (x - 96, 392), (x - 96, 470), (x - 74, 470)])
    b += wire([(x, 112), (x + 130, 112), (x + 130, 470), (x + 55, 470)] if on else [(x, 112), (x + 130, 112), (x + 130, 400), (x + 100, 428)])
    return b + batt(x - 5, 470, 120, 42, 'left')
save('expl.1.0', 'A wire lying over a compass', oersted(190, False) + oersted(570, True) + seg(400, 90, 400, 520, '#d8c9a3', 3)
     + big(215, 545, 'wire not joined', 26) + big(215, 578, 'needle points north', 26, TEAL) + big(595, 545, 'wire joined: a current', 26) + big(595, 578, 'needle swings aside', 26, BAD))

# ---- 2 circles around the wire ---------------------------------------------------------------------------------------
def rings(key, out, title, foot):
    b = rect(130, 80, 540, 440, '#fff', 10) + ring(400, 300, 150, GREY, 3, '9 9') + circ(400, 300, 26, COP)
    b += (f'<circle cx="400" cy="300" r="8" fill="{INK}"/>' if out else seg(388, 288, 412, 312, INK, 6) + seg(412, 288, 388, 312, INK, 6))
    for deg in (0, 90, 180, 270):
        t = math.radians(deg); s = 1 if out else -1
        b += compass(400 + 150 * math.cos(t), 300 + 150 * math.sin(t), 50, s * math.sin(t), -s * math.cos(t))
    save(key, title, b + big(400, 262, 'the wire', 24), foot, 560)
rings('expl.2.0', True, 'Looking down on the wire: current coming up', 'The red ends all point the same way around the ring')
rings('expl.2.1', False, 'Wires swapped: current going down', 'Every needle has turned to face the opposite way')

# ---- 3 a loop, and a coil --------------------------------------------------------------------------------------------
ell = lambda cx, cy, rx, ry, top, w, col: f'<path d="M{cx - rx},{cy} A{rx},{ry} 0 0 {1 if top else 0} {cx + rx},{cy}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
b = ell(400, 340, 230, 64, True, 17, INK) + ell(400, 340, 230, 64, True, 11, COP)
b += ''.join(arrow(x, 455, x, 200, 12, TEAL, 24) for x in (330, 400, 470))
b += ell(400, 340, 230, 64, False, 17, INK) + ell(400, 340, 230, 64, False, 11, COP) + head(408, 404, 0, 6, INK, 15) + head(392, 276, 180, 6, INK, 15)
for (x, s) in ((170, 1), (630, -1)):
    b += f'<ellipse cx="{x}" cy="340" rx="58" ry="92" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="11 8"/>' + head(x + s * 58, 322, -90, 6, INK, 15) + head(x - s * 58, 358, 90, 6, INK, 15)
b += big(400, 130, 'inside the ring they add up', 27, TEAL) + big(126, 186, 'the field around', 24) + big(126, 214, 'the wire here', 24) + big(676, 186, 'and around', 24) + big(676, 214, 'the wire here', 24)
b += big(400, 505, 'the current goes around the ring this way', 24) + arrow(330, 470, 385, 418, 4, INK, 11)
save('expl.3.0', 'One loop of wire with a current', b, 'Both small circles go up through the middle', 560)
def loops(cx, cy=300):
    b = ''
    for (dx, dy) in ((120, 105), (165, 185)):
        for s in (-1, 1):
            b += curve(f'M{cx - 96},{cy + s * 24} C{cx - dx - 60},{cy + s * dy} {cx + dx + 60},{cy + s * dy} {cx + 96},{cy + s * 24}', 4, GREY) + head(cx + 8, cy + s * dy * .77 + s * 6, 0, 4, GREY, 12)
    return b
def coilpic(cx, cy=300, n=8):
    b = ''
    for k in range(n): x = cx - 84 + k * 24; b += f'<ellipse cx="{x}" cy="{cy}" rx="13" ry="44" fill="none" stroke="{INK}" stroke-width="11"/><ellipse cx="{x}" cy="{cy}" rx="13" ry="44" fill="none" stroke="{COP}" stroke-width="6"/>'
    return b
b = loops(205) + arrow(290, 300, 124, 300, 4, GREY, 12) + coilpic(205) + big(84, 310, 'N', 32, BAD) + big(328, 310, 'S', 32, '#1f6fb5')
b += loops(595) + magnet(595, 300, 190, 56) + big(205, 520, 'a coil with a current', 26) + big(595, 520, 'a bar magnet', 26)
save('expl.3.1', 'The same shape of field', b, 'Out at the north end, around, and back in at the south end', 565)

# ---- 4 the iron core -------------------------------------------------------------------------------------------------
def bigem(on, npins):
    angs = [0] * 18 if on else jumble(18, 11)
    b = cutnail(90, 240, 600, 96, angs, 2, (330, 560, 12))
    if on: b += wire([(326, 306), (326, 450), (385, 450)]) + wire([(564, 306), (564, 450), (516, 450)]) + batt(445, 450, 124, 44) + pins(690, 246, npins, 46) + big(72, 180, 'S', 34, '#1f6fb5') + big(700, 180, 'N', 34, BAD)
    else: b += wire([(326, 306), (326, 400)]) + wire([(564, 306), (564, 400)]) + batt(445, 480, 124, 44) + big(445, 545, 'battery not joined', 25, GREY)
    return b
save('expl.4.0', 'Inside the nail: no current', bigem(False, 0) + big(400, 140, 'each small arrow is one tiny magnet', 26) , '')
save('expl.4.1', 'Inside the nail: current on', bigem(True, 4) + big(400, 140, 'now they point the same way', 26, TEAL), 'Their pulls add up, and the nail lifts pins', 560)

# ---- 5 three ways to make it stronger --------------------------------------------------------------------------------
def pair(key, title, la, lb, a, bb, foot):
    b = seg(400, 90, 400, 500, '#d8c9a3', 3) + G(a, 40, 250) + G(bb, 440, 250) + big(200, 130, la, 28) + big(600, 130, lb, 28)
    save(key, title, b, foot, 555)
pair('expl.5.0', 'More turns', '20 turns', '40 turns', em(320, 20, 3, span=130), em(320, 40, 5, span=250), 'More turns, more pins')
pair('expl.5.1', 'More current', 'one battery', 'two batteries in a line', em(320, 20, 3, span=215), em(320, 20, 5, span=215, nb=2, bw=104), 'More current makes a stronger pull, and a hotter wire')
pair('expl.5.2', 'An iron core', 'on a pencil', 'on a nail', em(320, 20, 0, span=130, core='pencil'), em(320, 20, 4, span=130), 'Only the iron has tiny magnets to line up')

# ---- 6 swapping the poles --------------------------------------------------------------------------------------------
def polepic(key, swap, title, foot):
    b = nail(50, 210, 450, 22) + coil(250, 440, 210, 22, 24, 6)
    if swap: b += wire([(247, 226), (247, 262), (205, 262), (205, 462), (480, 462), (480, 400), (429, 400)]) + wire([(443, 226), (443, 345), (256, 345), (256, 400), (270, 400)])
    else: b += wire([(247, 226), (247, 400), (270, 400)]) + wire([(443, 226), (443, 400), (429, 400)])
    b += rect(432, 270, 22, 30, BLUE, 3) + batt(345, 400, 150, 48) + compass(640, 210, 84, 1 if not swap else -1, 0) + big(520, 170, 'N' if not swap else 'S', 40, BAD if not swap else '#1f6fb5')
    b += big(640, 345, ('white' if not swap else 'red') + ' end points', 26) + big(640, 377, 'at the tip', 26) + big(338, 294, 'blue tape', 24, '#1f6fb5') + arrow(395, 286, 424, 286, 3, '#1f6fb5', 9)
    save(key, title, b, foot, 545)
polepic('expl.6.0', False, 'The wire with blue tape is on the bump', 'The tip of the nail is a north pole')
polepic('expl.6.1', True, 'Wires swapped: blue tape on the flat end', 'Now the tip of the nail is a south pole')

# ---- 7 the first electromagnets --------------------------------------------------------------------------------------
def shoe(cx, top, wdt, leg, th): return f'M{cx - wdt},{top + leg} L{cx - wdt},{top} A{wdt},{wdt} 0 0 1 {cx + wdt},{top} L{cx + wdt},{top + leg}'
sh = shoe(400, 230, 120, 190, 0)
b = f'<path d="{sh}" fill="none" stroke="{INK}" stroke-width="58"/><path d="{sh}" fill="none" stroke="{STL}" stroke-width="50"/>'
for s in (-1, 1):
    for k in range(9):
        y = 236 + k * 19; x = 400 + s * 120
        b += seg(x - 33, y + 6, x + 33, y - 6, INK, 9) + seg(x - 33, y + 6, x + 33, y - 6, COP, 5)
b += rect(240, 424, 320, 54, '#8e99ab', 6) + big(400, 461, 'iron', 26, '#fff') + big(130, 300, '9 turns', 26) + big(130, 332, 'on this leg', 26) + big(670, 300, '9 turns', 26) + big(670, 332, 'on this leg', 26)
save('expl.7.0', 'Sturgeon, about 1824: bare wire', b, '18 turns, kept apart so that they never touch', 545)
b = f'<path d="{sh}" fill="none" stroke="{INK}" stroke-width="58"/><path d="{sh}" fill="none" stroke="{STL}" stroke-width="50"/>'
for s in (-1, 1):
    x = 400 + s * 120; b += rect(x - 52, 226, 104, 176, COP, 10) + ''.join(seg(x - 50, y, x + 50, y - 5, '#8a4a1f', 3) for y in range(238, 400, 8))
b += rect(170, 424, 460, 96, '#8e99ab', 6) + big(400, 482, 'a much heavier piece of iron', 26, '#fff')
save('expl.7.1', 'Henry, about 1831: wire wrapped in silk', b + big(118, 290, 'hundreds', 26) + big(118, 322, 'of turns,', 26) + big(118, 354, 'in layers', 26), 'The turns can touch, because each is covered', 565)

# ---- 8 stroking a needle ---------------------------------------------------------------------------------------------
def needle(x, y, L, h=10): return poly([(x, y - h / 2), (x + L - 40, y - h / 2), (x + L, y), (x + L - 40, y + h / 2), (x, y + h / 2)], STL) + f'<ellipse cx="{x + 18}" cy="{y}" rx="9" ry="2.6" fill="#fff6e0" stroke="{INK}" stroke-width="2"/>'
b = needle(120, 450, 560, 14) + G(magnet(0, 0, 170, 62, 0, '', ''), 200, 355, 1, 90) + big(200, 322, 'N', 28, '#fff') + big(200, 408, 'S', 28, '#fff')
b += arrow(262, 412, 600, 412, 7, TEAL, 18) + big(430, 392, 'slide along, eye to point', 26, TEAL)
b += curve('M640,380 C640,120 260,60 205,240', 6, BAD) + head(205, 240, 100, 6, BAD, 16) + big(400, 262, 'lift it away and carry it', 26, BAD) + big(400, 294, 'back through the air', 26, BAD)
b += big(138, 500, 'eye', 26) + big(662, 500, 'point', 26)
save('expl.8.0', 'Stroking a needle with a magnet', b, 'Always the same way, about 40 times', 560)
save('card.needle', '', b)  # the same drawing, without words above and below, for the sorting-game card
def cutneedle(y, angs): return cutnail(110, y, 580, 56, [None] + angs, 1, hd=False) + f'<ellipse cx="146" cy="{y}" rx="17" ry="7" fill="#fff6e0" stroke="{INK}" stroke-width="4"/>'
save('expl.8.1', 'Inside the needle', big(400, 120, 'before: the tiny magnets point every way', 26) + cutneedle(185, jumble(11, 4)) + big(400, 345, 'after 40 strokes: most point along the needle', 26, TEAL) + cutneedle(410, [0, 0, 0, 20, 0, 0, 0, 0, 335, 0, 0]),
     'Now the needle is a magnet', 545)

# ---- 9 switch off ----------------------------------------------------------------------------------------------------
def offpic(x, on):
    b = cutnail(x, 230, 330, 52, [0] * 7 if on else jumble(7, 8), 1, (x + 150, x + 262, 8))
    cx = x + 206
    if on: b += wire([(x + 147, 270), (x + 147, 400), (cx - 55, 400)]) + wire([(x + 265, 270), (x + 265, 400), (cx + 64, 400)]) + pins(x + 330, 236, 4)
    else: b += wire([(x + 147, 270), (x + 147, 400), (cx - 55, 400)]) + wire([(x + 265, 270), (x + 265, 318), (x + 300, 300)]) + pins(x + 330, 236, 1) + ''.join(pin(x + 305 + k * 24, 292 + k * 50, 40 + k * 65, 34) for k in range(3))
    return b + batt(cx, 400, 110, 38)
save('expl.9.0', 'Current on, and current off', offpic(30, True) + offpic(430, False) + seg(400, 90, 400, 520, '#d8c9a3', 3) + big(200, 130, 'wire on the battery', 26) + big(600, 130, 'wire lifted off', 26)
     + big(200, 490, 'held in line', 26, TEAL) + big(600, 490, 'swung back: pins fall', 26, BAD), '')
save('expl.9.1', 'The stroked needle, a day later', cutneedle(270, [0, 0, 0, 20, 0, 0, 0, 0, 335, 0, 0]) + pins(690, 276, 1, 50) + big(400, 170, 'no magnet near, no coil, no battery', 26),
     'In hard steel the tiny magnets stay lined up', 500)

# ---- 10 the limit ----------------------------------------------------------------------------------------------------
b = ''
for k, (lab, n) in enumerate((('small current', 3), ('bigger current', 7), ('very big current', 10))):
    r = random.Random(20 + k); angs = [0] * 10; y = 165 + k * 150
    for i in r.sample(range(10), 10 - n): angs[i] = r.choice((70, 115, 160, 200, 250, 290))
    b += big(400, y - 52, f'{lab}: {n} of 10 lined up' if n < 10 else f'{lab}: all 10 lined up', 26, TEAL if n == 10 else INK) + cutnail(150, y, 500, 50, angs, 1, (400, 560, 9))
save('expl.10.0', 'The same nail, with more and more current', b, 'None left to turn: the iron is full', 572)
b = arrow(130, 480, 130, 110, 5) + arrow(130, 480, 720, 480, 5) + curve('M130,480 C200,230 330,180 690,168', 8, BAD)
b += big(425, 530, 'current in the coil: bigger this way', 25) + G(big(0, 0, 'how strong the magnet is', 25), 92, 300, 1, -90)
b += big(330, 390, 'more current,', 25, TEAL) + big(330, 420, 'much stronger', 25, TEAL) + arrow(240, 395, 196, 350, 4, TEAL, 11) + big(560, 235, 'the iron is full', 25, BAD) + arrow(560, 210, 560, 180, 4, BAD, 11)
save('expl.10.1', 'Stronger at first, then hardly at all', b)

# ---- 11 magnets at home ----------------------------------------------------------------------------------------------
def fridge(x, y): return rect(x - 34, y - 62, 68, 124, '#dfe6ef', 8) + seg(x - 34, y - 14, x + 34, y - 14, INK, 4) + seg(x + 22, y - 44, x + 22, y - 28, INK, 5) + seg(x + 22, y + 2, x + 22, y + 30, INK, 5)
def fan(x, y): return ''.join(G(el(0, -44, 15, 34, '#c9a06a'), x, y, 1, a) for a in (0, 120, 240)) + circ(x, y, 18, '#8e99ab')
def mixer(x, y): return poly([(x - 30, y - 56), (x + 30, y - 56), (x + 22, y + 6), (x - 22, y + 6)], '#cfe9f2') + rect(x - 34, y + 6, 68, 50, '#e8593b', 8) + circ(x, y + 31, 8, '#fff') + rect(x - 36, y - 68, 72, 14, '#8e99ab', 5)
def bell(x, y): return circ(x + 10, y, 38, GOLD) + circ(x + 10, y, 8, '#8e99ab') + seg(x - 58, y + 38, x - 34, y + 14, INK, 7) + circ(x - 30, y + 10, 10, '#8e99ab')
def speaker(x, y): return rect(x - 42, y - 58, 84, 116, '#6b4a3a', 8) + circ(x, y + 16, 28, '#3b3f55') + circ(x, y + 16, 10, '#8e99ab') + circ(x, y - 32, 11, '#3b3f55')
def earphone(x, y): return circ(x, y, 22, '#3b3f55') + circ(x, y, 9, '#8e99ab') + curve(f'M{x + 14},{y + 18} C{x + 40},{y + 60} {x - 10},{y + 70} {x + 6},{y + 104}', 5, INK)
def catch(x, y): return rect(x - 44, y - 16, 40, 32, '#8e99ab', 4) + rect(x + 6, y - 22, 40, 44, '#dfe6ef', 4) + rect(x + 6, y - 10, 12, 20, RED, 2)
b = ''.join(rect(x, 86, 252, 470, '#fffaf0', 14) for x in (14, 274, 534))
b += big(140, 124, 'permanent', 27, TEAL) + big(140, 154, 'magnet', 27, TEAL) + big(400, 139, 'electromagnet', 27, TEAL) + big(660, 139, 'both', 27, TEAL)
b += fridge(80, 252) + big(184, 250, 'fridge', 24) + big(184, 278, 'door strip', 24) + catch(66, 392) + big(190, 388, 'cupboard', 24) + big(190, 416, 'catch', 24) + compass(80, 496, 34, .4, -1) + big(184, 504, 'compass', 24)
b += G(fan(0, 0), 344, 262, .8) + big(446, 262, 'ceiling', 24) + big(446, 290, 'fan', 24) + mixer(338, 392) + big(446, 400, 'mixer', 24) + bell(352, 496) + big(456, 496, 'electric', 24) + big(456, 524, 'bell', 24)
b += speaker(606, 290) + big(716, 298, 'loud-', 24) + big(716, 326, 'speaker', 24) + earphone(606, 424) + big(712, 458, 'earphone', 24)
save('expl.11.0', 'Which kind of magnet is inside?', b)

# ---- 12 a moving magnet makes a current ------------------------------------------------------------------------------
def meter(x, y, ang):
    a = math.radians(ang - 90)
    return circ(x, y, 74, '#fff') + f'<path d="M{x - 52},{y - 14} A54,54 0 0 1 {x + 52},{y - 14}" fill="none" stroke="{GREY}" stroke-width="4"/>' + big(x, y - 44, '0', 24) + seg(x, y + 30, x + 66 * math.cos(a), y + 30 + 66 * math.sin(a), BAD, 6) + f'<circle cx="{x}" cy="{y + 30}" r="7" fill="{INK}"/>'
def induce(key, mx, move, ang, title, foot, col):
    L = 200 if move else 320
    b = wire([(316, 344), (316, 500), (560, 500), (560, 470)]) + wire([(484, 344), (484, 440), (600, 440), (600, 456)])
    b += magnet(mx, 300, L, 52, 0, '', '') + big(mx - L / 2 + 34, 311, 'N', 30, '#fff') + big(mx + L / 2 - 34, 311, 'S', 30, '#fff') + coilpic(400, 300, 8) + meter(580, 410, ang)
    if move: b += arrow(mx - 60 * move, 215, mx + 60 * move, 215, 8, TEAL, 20) + big(mx, 190, 'pushed in' if move > 0 else 'pulled out', 26, TEAL)
    else: b += big(mx, 215, 'lying still', 26, GREY)
    save(key, title, b + big(690, 330, 'meter', 24), foot, 565, col)
induce('expl.12.0', 225, 1, 38, 'The magnet is moving into the coil', 'The pointer swings right: a current is going', TEAL)
induce('expl.12.1', 400, 0, 0, 'The magnet is lying still in the coil', 'The pointer is at zero: no current', BAD)
induce('expl.12.2', 225, -1, -38, 'The magnet is moving out of the coil', 'The pointer swings left: the current goes the opposite way', TEAL)

# ---- 13 what is in the gap -------------------------------------------------------------------------------------------
b = G(nail(0, 0, 270, 30) + coil(110, 215, 0, 30, 12, 6), 30, 300, 1.35) + big(500, 350, '?', 150, BAD) + G(pin(0, 0, 0, 90), 610, 300, 1.5) + arrow(720, 240, 630, 240, 6, TEAL, 16) + big(680, 215, 'pulled', 26, TEAL)
b += big(205, 400, 'the tip of the nail', 26) + big(670, 400, 'a steel pin', 26)
save('expl.13.0', 'The pin is pulled before anything touches it', b, 'What is in the gap?', 520, BAD)

# ---- 14 safe and not safe --------------------------------------------------------------------------------------------
b = rect(20, 80, 300, 470, '#eef7ee', 14) + rect(340, 80, 440, 470, '#fbeceb', 14) + tick(170, 130) + cross(560, 130)
b += G(batt(0, 0, 200, 66), 170, 250) + big(170, 335, 'one ordinary', 25) + big(170, 365, 'AA battery', 25) + big(170, 430, 'with a grown-up,', 23, TEAL) + big(170, 460, 'for a few seconds,', 23, TEAL) + big(170, 490, 'and then a rest', 23, TEAL)
b += G(batt(0, 0, 112, 38, 'right', True, '#6fbf73'), 415, 235) + big(415, 290, 'rechargeable', 22) + big(415, 316, 'battery', 22)
b += circ(560, 235, 30, '#c9c9d1') + ring(560, 235, 22, GREY, 2) + big(560, 245, '+', 28) + big(560, 290, 'button', 22) + big(560, 316, 'battery', 22)
b += rect(660, 190, 90, 90, '#fff', 12) + ''.join(circ(x, y, 8, INK) for x, y in ((705, 214), (686, 252), (724, 252))) + big(705, 316, 'wall socket', 22)
b += rect(360, 395, 110, 70, '#3b3f55', 8) + rect(374, 380, 20, 17, '#c9c9d1', 3) + rect(436, 380, 20, 17, '#c9c9d1', 3) + big(415, 500, 'car or scooter', 21) + big(415, 526, 'battery', 21)
b += rect(527, 375, 66, 96, '#8e99ab', 12) + circ(560, 398, 7, '#fff') + big(560, 500, 'phone', 22) + rect(650, 400, 110, 60, '#4aa3df', 12) + rect(756, 421, 12, 18, '#c9c9d1', 2) + big(705, 500, 'power bank', 22)
save('expl.14.0', 'What to use, and what never to use', b)

# ---- 15 the bell -----------------------------------------------------------------------------------------------------
def bellpic(key, pulled, title, foot, col):
    tilt = 6 if pulled else 0
    b = wire([(189, 480), (265, 480)]) + wire([(300, 400), (300, 460)]) + wire([(276, 262), (150, 262), (150, 222)])
    b += wire([(430, 120), (430, 92), (752, 92), (752, 578), (36, 578), (36, 480), (60, 480)])
    b += batt(120, 480, 120, 42) + rect(265, 468, 70, 24, '#8e99ab', 5) + rect(283, 446, 34, 22, RED, 5)
    b += rect(278, 232, 44, 170, STL, 4) + ''.join(seg(268, y + 5, 332, y - 5, INK, 10) + seg(268, y + 5, 332, y - 5, COP, 6) for y in range(262, 392, 15))
    b += rect(130, 180, 40, 42, '#8e99ab', 4) + G(rect(0, -9, 392, 18, '#dfe3ea', 4) + circ(410, 0, 22, '#8e99ab'), 170, 200, 1, tilt)
    b += rect(419, 120, 22, 62, '#8e99ab', 3) + poly([(419, 182), (441, 182), (430, 191)], '#8e99ab') + circ(640, 300, 60, GOLD) + circ(640, 300, 11, '#8e99ab')
    b += big(120, 440, 'battery', 24) + big(350, 489, 'button', 24, INK, 'start') + big(190, 330, 'coil on', 24) + big(190, 358, 'iron core', 24) + big(240, 172, 'iron arm', 24) + big(96, 166, 'spring', 24)
    b += big(405, 140, 'contact', 24, INK, 'end') + big(690, 206, 'hammer', 24) + big(640, 396, 'gong', 24)
    if pulled: b += big(545, 150, 'a gap here now', 24, BAD) + arrow(478, 164, 446, 198, 4, BAD, 10)
    else: b += big(520, 160, '(touching)', 24, TEAL)
    save(key, title, b, foot, 548, col)
bellpic('expl.15.0', False, 'The button is pressed: the loop is complete', 'The current can go all the way around', TEAL)
bellpic('expl.15.1', True, 'The arm is pulled down and the hammer hits', 'The arm has left the contact, so the current stops', BAD)

# ---- 16 telegraph and relay ------------------------------------------------------------------------------------------
def vcoil(x, y, h=110, w=44): return rect(x - w / 2 + 8, y - h / 2 - 16, w - 16, h + 32, STL, 4) + ''.join(seg(x - w / 2, yy + 5, x + w / 2, yy - 5, INK, 10) + seg(x - w / 2, yy + 5, x + w / 2, yy - 5, COP, 6) for yy in range(int(y - h / 2) + 8, int(y + h / 2), 14))
b = wire([(219, 470), (250, 470), (250, 352), (268, 352)]) + wire([(350, 352), (380, 352), (380, 200), (430, 200)]) + dashed([(430, 200), (500, 200)], COP, 7)
b += wire([(500, 200), (585, 200), (585, 315), (628, 315)]) + wire([(628, 395), (585, 395), (585, 530), (520, 530)]) + dashed([(520, 530), (330, 530)], COP, 7) + wire([(330, 530), (56, 530), (56, 470), (90, 470)])
b += batt(150, 470, 120, 42) + rect(262, 344, 100, 16, '#6b4a3a', 4) + G(rect(0, -7, 104, 14, '#8e99ab', 4) + circ(92, -16, 13, '#3b3f55'), 262, 334, 1, 2)
b += vcoil(650, 355) + rect(738, 250, 16, 190, '#6b4a3a', 3) + G(rect(-140, -8, 140, 16, '#dfe3ea', 4), 746, 268, 1, -4) + big(650, 236, 'click!', 28, BAD)
b += big(200, 130, 'this city', 28, TEAL) + big(640, 130, 'another city', 28, TEAL) + big(465, 176, 'a very long wire', 24) + big(306, 296, 'key', 24) + big(150, 432, 'battery', 24) + big(602, 478, 'electromagnet', 24, INK, 'start')
save('expl.16.0', 'A telegraph', b, 'Press the key here, and the arm clicks over there', 582)
b = wire([(199, 500), (265, 500)]) + wire([(335, 500), (420, 500), (420, 460), (448, 460)]) + wire([(492, 395), (530, 395), (530, 562), (40, 562), (40, 500), (70, 500)])
b += batt(130, 500, 120, 40) + rect(265, 488, 70, 24, '#8e99ab', 5) + rect(283, 466, 34, 22, RED, 5) + vcoil(470, 428, 96)
b += rect(306, 300, 26, 44, '#8e99ab', 4) + G(rect(0, -8, 290, 16, '#dfe3ea', 4), 330, 322, 1, 4.5)
b += wire([(720, 336), (760, 336), (760, 150), (686, 150)]) + wire([(594, 150), (539, 150)]) + wire([(370, 150), (250, 150), (250, 92), (785, 92), (785, 372), (720, 372)])
b += seg(720, 336, 622, 353, INK, 12) + seg(720, 336, 622, 353, '#c9c9d1', 7) + seg(720, 372, 622, 365, INK, 12) + seg(720, 372, 622, 365, '#c9c9d1', 7)
b += batt(450, 150, 160, 56) + circ(640, 150, 46, '#cfe9f2') + big(640, 159, 'motor', 23)
b += big(450, 240, 'second loop: big current', 25, BAD) + big(215, 440, 'first loop: small current', 25, TEAL) + big(440, 296, 'iron arm', 24) + big(548, 470, 'coil', 24, INK, 'start') + big(680, 418, 'two metal', 23) + big(680, 444, 'pieces', 23)
save('expl.16.1', 'A relay', b, '')

# ---- 17 the motor ----------------------------------------------------------------------------------------------------
def motor(key, ang, rn, title, foot, extra=''):
    """ang: the way the rotor's right-hand end points, in degrees clockwise from level. rn: is that end the north pole?"""
    b = rect(40, 190, 110, 220, RED, 10) + big(95, 312, 'N', 40, '#fff') + rect(650, 190, 110, 220, BLUE, 10) + big(705, 312, 'S', 40, '#fff')
    c1, c2 = (RED, BLUE) if rn else (BLUE, RED)
    b += G(rect(0, -26, 170, 52, c1, 6) + rect(-170, -26, 170, 52, c2, 6) + ''.join(seg(x, 24, x + 8, -24, COP, 5) for x in range(-60, 61, 15)), 400, 300, 1, ang)
    a = math.radians(ang)
    b += big(400 + 128 * math.cos(a), 300 + 128 * math.sin(a) + 12, 'N' if rn else 'S', 32, '#fff') + big(400 - 128 * math.cos(a), 300 - 128 * math.sin(a) + 12, 'S' if rn else 'N', 32, '#fff') + circ(400, 300, 12, '#3b3f55')
    save(key, title, b + extra + big(95, 170, 'fixed magnet', 24) + big(705, 170, 'fixed magnet', 24), foot, 555)
turn = curve('M470,130 A190,190 0 0 1 590,240', 7, TEAL) + head(590, 240, 70, 7, TEAL, 18)
motor('expl.17.0', -55, True, 'Current on: it starts to turn', 'Its north end is pulled towards the fixed south pole', turn + big(400, 520, 'the electromagnet, on its shaft', 24))
motor('expl.17.1', 0, False, 'Here the current is swapped', 'Each end is now pushed away from the pole next to it',
      big(400, 120, 'a moment ago this end was N', 24) + arrow(520, 134, 548, 262, 4, INK, 11) + arrow(600, 390, 560, 440, 7, TEAL, 18) + arrow(200, 210, 240, 160, 7, TEAL, 18))
motor('expl.17.2', 40, False, 'Pushed on, it keeps turning the same way', 'Half a turn later the poles are swapped again', curve('M560,455 A190,190 0 0 1 440,500', 7, TEAL) + head(440, 500, 170, 7, TEAL, 18))

# ---- 18 the wave -----------------------------------------------------------------------------------------------------
EC, MC = '#f7d9c9', '#cfe2f7'
def fbox(x, y, l1, l2, f, l0=''): return rect(x - 92, y - 52, 184, 104, f, 12) + (big(x, y - 22, l0, 24) + big(x, y + 6, l1, 24) + big(x, y + 34, l2, 24) if l0 else big(x, y - 4, l1, 25) + big(x, y + 26, l2, 25))
b = ''.join(arrow(x1, y1, x2, y2, 6, INK, 15) for x1, y1, x2, y2 in ((165, 262, 215, 318), (330, 318, 370, 262), (440, 262, 490, 318), (600, 318, 640, 262)))
b += fbox(120, 205, 'electric', 'field', EC, 'changing') + fbox(265, 375, 'magnetic', 'field', MC) + fbox(400, 205, 'electric', 'field', EC) + fbox(535, 375, 'magnetic', 'field', MC) + fbox(680, 205, 'electric', 'field', EC)
b += arrow(120, 490, 680, 490, 8, TEAL, 20) + big(400, 535, 'the wave travels this way', 26, TEAL) + big(400, 110, 'each arrow means "makes"', 26)
save('expl.18.0', 'Each field makes the other, a little further on', b)
b = ''
for k, (nm, wlen, col) in enumerate((('radio waves', 220, '#7a5cc9'), ('microwaves', 90, '#2e8b57'), ('light', 34, '#e8a317'), ('X-rays', 12, '#1f6fb5'))):
    y = 150 + k * 100; pts = ' '.join(f'{250 + i},{y + 26 * math.sin(2 * math.pi * i / wlen):.1f}' for i in range(0, 501, 2))
    b += big(130, y + 9, nm, 27) + f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
save('expl.18.1', 'The same kind of wave, long and short', b, 'Not to scale: the real differences are far bigger', 550)

# ---- 19 magnetic for one, electric for the other ---------------------------------------------------------------------
def kid(x, y, c='#2e8b57'): return circ(x, y - 58, 22, '#c98f63') + rect(x - 24, y - 34, 48, 62, c, 12) + seg(x - 12, y + 28, x - 14, y + 62, INK, 8) + seg(x + 12, y + 28, x + 14, y + 62, INK, 8)
def speck(x, y): return circ(x, y, 20, '#ffd84a') + big(x, y + 10, '+', 30)
wr = wire([(40, 140), (760, 140)], 12)
b = wr + arrow(560, 104, 700, 104, 6, COP, 15) + big(480, 112, 'current', 25) + speck(380, 300) + arrow(408, 300, 520, 300, 7, INK, 16) + big(585, 309, 'flying', 25) + arrow(380, 274, 380, 186, 7, BAD, 16) + big(310, 236, 'push', 25, BAD)
b += kid(150, 440) + seg(40, 506, 760, 506, '#c9b17a', 8) + big(480, 430, '"The speck is moving,', 26) + big(480, 464, 'so it\'s a magnetic push."', 26)
save('expl.19.0', 'Standing still and watching', b + big(240, 300, 'speck', 25), 'For this person the push is magnetic', 560)
b = wr + ''.join(big(x, 128, '−', 30, '#1f6fb5') for x in range(120, 720, 75)) + big(400, 92, 'for the rider, the wire has a little extra minus charge', 24, '#1f6fb5')
b += speck(380, 300) + big(480, 309, 'not moving', 25, GREY) + arrow(380, 274, 380, 186, 7, BAD, 16) + big(310, 236, 'push', 25, BAD)
b += kid(250, 356, '#7a5cc9') + rect(196, 420, 112, 20, '#8e99ab', 6) + circ(218, 452, 13, '#3b3f55') + circ(286, 452, 13, '#3b3f55') + arrow(120, 400, 170, 400, 5, GREY, 13) + big(110, 376, 'riding along', 23, GREY)
b += seg(40, 470, 760, 470, '#c9b17a', 8) + big(545, 400, '"The speck is still,', 26) + big(545, 434, 'so it\'s an electric push."', 26)
save('expl.19.1', 'Riding along beside the speck', b, 'For this person the same push is electric', 545)

# ---- 20 inside a permanent magnet ------------------------------------------------------------------------------------
UP = lambda x, y, L=40, col=BAD, w=5: arrow(x, y + L / 2, x, y - L / 2, w, col, 11)
b = magnet(120, 290, 170, 56) + big(120, 370, 'a magnet', 25) + arrow(220, 290, 262, 290, 6, GREY, 14) + rect(280, 175, 250, 230, '#fffaf0', 10)
b += ''.join(circ(322 + c * 56, 216 + r * 74, 24, '#cfe9f2') + UP(322 + c * 56, 216 + r * 74, 34) for r in range(3) for c in range(4)) + big(405, 445, 'one tiny region:', 25) + big(405, 475, '12 atoms, all the same way', 25)
b += arrow(540, 290, 582, 290, 6, GREY, 14) + circ(680, 290, 60, '#ffd84a') + UP(680, 290, 84, BAD, 8) + big(680, 222, 'N', 26) + big(680, 382, 'S', 26) + big(680, 445, 'one electron:', 25) + big(680, 475, 'a tiny magnet', 25)
save('expl.20.0', 'Zooming in on a magnet', b, 'Not to scale: a real region holds crores of crores of atoms', 550)
b = big(110, 190, 'copper', 28) + big(110, 410, 'iron', 28)
for k in range(5):
    x = 270 + k * 105
    b += circ(x, 180, 44, '#f7d9c9') + UP(x - 14, 180, 44, BAD) + arrow(x + 14, 158, x + 14, 202, 5, '#1f6fb5', 11) + circ(x, 400, 44, '#cfe9f2') + UP(x, 400, 50, BAD, 7)
b += big(480, 270, 'pairs that point opposite ways: they cancel', 25, GREY) + big(480, 490, 'electrons without a partner, all the same way', 25, TEAL)
save('expl.20.1', 'Why copper is not a magnet and iron can be', b)

# ---- 21 the Earth ----------------------------------------------------------------------------------------------------
R = 235; cx, cy = 300, 315
b = circ(cx, cy, R, '#c98f63') + circ(cx, cy, R * .545, '#f6a43a') + circ(cx, cy, R * .19, '#ffe27a')
for a0 in (20, 140, 260):
    a1, a2 = math.radians(a0), math.radians(a0 + 80); r = R * .37
    b += curve(f'M{cx + r * math.cos(a1):.0f},{cy + r * math.sin(a1):.0f} A{r:.0f},{r:.0f} 0 0 1 {cx + r * math.cos(a2):.0f},{cy + r * math.sin(a2):.0f}', 5, INK) + head(cx + r * math.cos(a2), cy + r * math.sin(a2), a0 + 80 + 90, 5, INK, 12)
b += seg(cx, cy - R, cx, cy - R * .545, INK, 4) + seg(cx - 12, cy - R, cx + 12, cy - R, INK, 4) + seg(cx - 12, cy - R * .545, cx + 12, cy - R * .545, INK, 4) + big(cx + 20, cy - R * .80 + 8, 'about', 24, INK, 'start') + big(cx + 20, cy - R * .80 + 36, '2,900 km', 24, INK, 'start')
lab = lambda y, s1, s2, tx, ty: seg(560, y, tx, ty, INK, 3) + big(570, y + 2, s1, 25, INK, 'start') + (big(570, y + 32, s2, 25, INK, 'start') if s2 else '')
b += lab(190, 'rock (we live', 'on top of it)', 490, 250) + lab(300, 'outer core:', 'liquid iron', 410, 300) + lab(430, 'inner core:', 'solid', 322, 332)
save('expl.21.0', 'The Earth cut open', b, 'The arrows show the liquid iron moving', 580)
cx, cy = 400, 320
b = ''
for Lr in (190, 280):
    for s in (-1, 1):
        ts = [math.radians(t) for t in range(0, 181, 3)]; pts = [(cx + s * Lr * math.sin(t) ** 3, cy - Lr * math.sin(t) ** 2 * math.cos(t)) for t in ts]
        b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{GREY}" stroke-width="4"/>' + head(cx + s * Lr, cy - 8, -90, 4, GREY, 13)
b += circ(cx, cy, 120, '#7cc4ee') + el(cx - 30, cy - 20, 50, 34, '#7ab648', 20) + el(cx + 45, cy + 40, 36, 24, '#7ab648', -30) + compass(cx + 120, cy, 30, 0, -1)
b += big(cx, 175, 'north', 28) + big(cx, 485, 'south', 28) + big(650, 110, 'a compass: its red', 24) + big(650, 140, 'end points north', 24) + arrow(640, 154, 532, 292, 3, INK, 10)
save('expl.21.1', "The Earth's magnetic field from outside", b, 'The lines show which way a compass needle points', 560)

# ---- 22 the heart ----------------------------------------------------------------------------------------------------
b = circ(300, 150, 62, '#c98f63') + f'<path class="o" d="M150,560 L150,330 Q150,240 240,232 L360,232 Q450,240 450,330 L450,560Z" fill="#7a5cc9"/>'
for k in range(1, 4): b += f'<ellipse cx="{330 + k * 44}" cy="350" rx="{40 + k * 52}" ry="{26 + k * 34}" fill="none" stroke="{BAD}" stroke-width="3" stroke-dasharray="10 8"/>'
b += f'<path class="o" d="M330,378 C280,340 296,304 330,326 C364,304 380,340 330,378Z" fill="{RED}"/>' + rect(610, 320, 90, 60, '#8e99ab', 8) + seg(655, 380, 655, 560, INK, 8) + big(740, 440, 'sensor', 25)
b += big(560, 150, "the heart's", 25, BAD) + big(560, 180, 'magnetic field', 25, BAD) + arrow(540, 196, 500, 262, 3, BAD, 10)
save('expl.22.0', 'Your heart has a magnetic field around it', b.replace('</path>', ''), 'Drawn far stronger than it really is', 588)

# ---- 23 the tesla ladder ---------------------------------------------------------------------------------------------
rows = (('a laboratory magnet in Florida', 'about 45'), ('the Large Hadron Collider', 'about 8'), ('an MRI scanner', '1.5 to 3'), ('the most that iron can give', 'about 2'), ('a fridge magnet', '0.005'), ('the Earth', '0.00005'))
b = seg(70, 100, 70, 520, INK, 8) + seg(730, 100, 730, 520, INK, 8) + big(600, 96, 'teslas', 26, TEAL)
for k, (nm, v) in enumerate(rows):
    y = 150 + k * 68; b += seg(70, y + 14, 730, y + 14, INK, 6) + big(95, y, nm, 26, INK, 'start') + big(705, y, v, 26, BAD, 'end')
b += arrow(40, 520, 40, 110, 5, TEAL, 14) + G(big(0, 0, 'stronger', 24, TEAL), 28, 320, 1, -90)
save('expl.23.0', 'Magnetic fields, from weak to strong', b, 'Not to scale: the steps are not equal', 565)

# ---- 24 superconducting coils ----------------------------------------------------------------------------------------
b = rect(430, 200, 330, 250, '#cfe9f7', 14) + big(595, 240, 'very cold', 26, '#1f6fb5') + coilpic(215, 330, 8) + coilpic(595, 340, 8)
b += ''.join(f'<path d="M{150 + k * 44},250 q-12,-18 0,-36 t0,-36" fill="none" stroke="{BAD}" stroke-width="6" stroke-linecap="round"/>' for k in range(4))
b += big(215, 130, 'copper coil', 28) + big(595, 130, 'superconducting coil', 28) + big(215, 430, 'huge current', 25) + big(595, 430, 'the same huge current', 25) + big(215, 490, 'gets very hot', 27, BAD) + big(595, 490, 'no heat at all', 27, TEAL)
save('expl.24.0', 'The same current in two coils', b)


# ==== the steps of the activities: one picture for each step ==========================================================
SKIN = '#e0a77c'
def finger(x, y, ang=0, L=90): return G(rect(-L, -17, L, 34, SKIN, 17) + f'<path d="M-16,-10 q10,10 0,20" fill="none" stroke="{INK}" stroke-width="3"/>', x, y, 1, ang)
def plate(cx, cy, w=240): return el(cx, cy, w / 2, 20, '#e3e7ee')
def tape(x, y, w=40, h=26, col='#f6e58d', rot=0): return G(rect(-w / 2, -h / 2, w, h, col, 3), x, y, 1, rot)
def nailcoil(x, y, L, turns, span, h=20): return nail(x, y, L, h) + coil(x + L - 60 - span, x + L - 60, y, h, turns, 5)
def table(x, y, cols, rows, cw, rh, first=200):
    W_ = first + cw * (len(cols) - 1); b = rect(x, y, W_, rh * (len(rows) + 1), '#fff', 6)
    for r in range(1, len(rows) + 1): b += seg(x, y + r * rh, x + W_, y + r * rh, INK, 3)
    xs = [x + first + cw * k for k in range(len(cols) - 1)]
    for xx in xs: b += seg(xx, y, xx, y + rh * (len(rows) + 1), INK, 3)
    b += big(x + first / 2, y + rh / 2 + 9, cols[0], 23)
    for k, c in enumerate(cols[1:]): b += big(xs[k] + cw / 2, y + rh / 2 + 9, c, 23)
    for r, nm in enumerate(rows): b += big(x + first / 2, y + (r + 1.5) * rh + 9, nm, 23)
    return b

# ---- e1 the Nail Magnet Test -----------------------------------------------------------------------------------------
b = nail(60, 150, 300, 20) + big(210, 205, 'iron nail', 25)
b += ''.join(ring(560, 150, r, COP, 6) for r in (34, 44, 54)) + wire([(612, 160), (700, 190)]) + big(575, 245, 'wire, about 2 metres', 25)
b += batt(150, 330, 150, 50) + big(150, 395, 'AA battery', 25) + pencil(300, 330, 260, 20) + big(430, 395, 'pencil', 25)
b += ring(680, 330, 44, INK, 4, '', '#f6e58d') + ring(680, 330, 20, INK, 4, '', '#fff6e0') + big(680, 412, 'tape', 25)
b += plate(280, 500, 280) + heap(280, 492, 16, 190, 7, False) + big(560, 510, 'a plate of steel pins', 25)
save('setup.e1.0', 'Everything you need', b)
def wend(x1, x2, y, left):
    a, c = (x1, x1 + 110) if left else (x2 - 110, x2)
    return wire([(x1, y), (x2, y)], 16) + f'<line x1="{a}" y1="{y}" x2="{c}" y2="{y}" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><line x1="{a}" y1="{y}" x2="{c}" y2="{y}" stroke="#ffd98a" stroke-width="9" stroke-linecap="round"/>'
b = wend(90, 390, 200, True) + wend(410, 710, 200, False) + big(400, 140, 'the two ends of the wire', 26)
b += seg(90, 250, 200, 250, INK, 3) + seg(90, 240, 90, 260, INK, 3) + seg(200, 240, 200, 260, INK, 3) + big(145, 290, '2 cm', 25) + seg(600, 250, 710, 250, INK, 3) + seg(600, 240, 600, 260, INK, 3) + seg(710, 240, 710, 260, INK, 3) + big(655, 290, '2 cm', 25)
b += big(400, 290, 'coat left on', 25, GREY) + G(rect(-90, -50, 180, 100, '#c9a06a', 6) + ''.join(circ(-70 + (k % 8) * 20, -34 + (k // 8) * 22, 2.5, '#8a6a3a') for k in range(32)), 400, 420, 1, -8) + big(400, 520, 'sandpaper', 25)
save('setup.e1.1', 'Scrape both ends bare', b, 'A grown-up scrapes till the metal shines', 568)
def e1rig(joined, npins, turns=20, span=120, core='nail', y=230, by=175):
    L = 420; xb = 80 + L - 60; xa = xb - span
    b = (nailcoil(80, y, L, turns, span) if core == 'nail' else pencil(80, y, L, 22) + coil(xa, xb, y, 22, turns, 5))
    cx = 300; lx, rx = cx - 75, cx + 84
    b += wire([(xa - 3, y + 14), (xa - 3, y + by), (lx, y + by)] if xa - 3 < lx else [(xa - 3, y + 14), (xa - 3, y + 60), (lx - 40, y + 60), (lx - 40, y + by), (lx, y + by)])
    b += wire([(xb + 3, y + 14), (xb + 3, y + by), (rx, y + by)] if joined else [(xb + 3, y + 14), (xb + 3, y + by - 70), (xb + 50, y + by - 100)])
    b += batt(cx, y + by, 150, 50) + tape(lx + 4, y + by, 34, 64) + pins(80 + L, y + 6, npins)
    return b
b = e1rig(False, 0) + big(380, 170, '20 turns, all the same way', 25) + big(150, 470, 'taped to', 24) + big(150, 498, 'the flat end', 24) + arrow(196, 450, 222, 425, 3, INK, 10) + big(630, 330, 'all the rest of the', 24) + big(630, 358, 'wire stays free here', 24)
save('setup.e1.2', 'Wind 20 turns and tape one end', b)
b = e1rig(True, 4) + finger(470, 405, 180, 80) + big(660, 300, 'hold it on the bump', 24) + big(660, 328, 'and count to 5', 24) + plate(560, 520, 240) + heap(560, 512, 10, 160, 9, False) + big(620, 170, 'count the pins', 25, TEAL) + arrow(600, 182, 520, 250, 3, TEAL, 10)
save('setup.e1.3', 'Join the wire and lift the pins', b)
b = ''
for k, (t, sp) in enumerate(((20, 90), (40, 180), (60, 270))):
    y = 140 + k * 140; b += nailcoil(150, y, 430, t, sp) + big(690, y + 10, f'{t} turns', 28) + big(80, y + 10, ('first', 'then', 'then')[k], 25, GREY)
save('setup.e1.4', 'The same nail, with more turns each time', b, 'Test each one three times', 550)
b = e1rig(True, 0, 40, 200, 'pencil') + plate(560, 520, 240) + heap(560, 512, 12, 160, 9, False) + big(380, 170, '40 turns on a pencil', 25) + big(640, 300, 'no pins', 25, BAD) + big(640, 330, 'on the tip?', 25, BAD)
save('setup.e1.5', 'The same coil with no iron inside', b)
b = nail(120, 250, 420, 20) + big(590, 278, '?', 80, BAD) + plate(520, 470, 260) + heap(520, 462, 12, 170, 5, False) + big(330, 190, 'the bare nail: no coil, no current', 26)
save('setup.e1.6', 'Is the nail still a magnet?', b, 'Dip it in the pins. Does any pin hang on?', 560)
b = table(60, 120, ('coil', 'try 1', 'try 2', 'try 3', 'middle'), ('20 turns', '40 turns', '60 turns', 'pencil, 40 turns'), 115, 74, 220) + ring(677, 231, 34, BAD, 4, '8 6')
save('setup.e1.7', 'Your table of pins lifted', b + big(400, 540, 'circle the middle count in each row', 25, BAD), '')

# ---- e2 swapping the wires -------------------------------------------------------------------------------------------
def poles2(key, state, title, foot):
    """state 0: nothing joined yet. 1: marked wire on the flat end, the other on the bump. 2: swapped. The needle is
    never drawn swung: which end turns to the tip is what the child finds out."""
    b = nail(50, 210, 450, 22) + coil(250, 440, 210, 22, 24, 6)
    if state == 2: b += wire([(247, 226), (247, 262), (205, 262), (205, 462), (480, 462), (480, 400), (429, 400)]) + wire([(443, 226), (443, 345), (256, 345), (256, 400), (270, 400)])
    else: b += wire([(247, 226), (247, 400), (270, 400)]) + (wire([(443, 226), (443, 400), (429, 400)]) if state else wire([(443, 226), (443, 330), (490, 352)]))
    tx = 194 if state == 2 else 236
    b += rect(tx, 280, 22, 30, BLUE, 3) + batt(345, 400, 150, 48) + big(tx - 10, 304, 'marked wire', 24, '#1f6fb5', 'end')
    if state == 0:
        b += compass(640, 210, 84, 0, -1) + big(640, 112, 'north', 24) + seg(500, 250, 556, 250, INK, 3) + seg(500, 240, 500, 260, INK, 3) + seg(556, 240, 556, 260, INK, 3) + big(528, 288, '2 cm', 25)
        b += big(655, 335, 'the nail lies across', 24) + big(655, 363, 'the needle', 24) + big(620, 440, 'the other wire', 24) + big(620, 468, 'is still free', 24)
    else: b += circ(640, 210, 84, '#fff') + ring(640, 210, 77, '#b7bfce', 2) + big(640, 242, '?', 96, BAD)
    save(key, title, b, foot, 545)
save('setup.e2.0', 'Find the painted end of the needle', compass(400, 310, 160, 0, -1) + big(640, 180, 'the painted end', 26, BAD) + arrow(560, 190, 430, 215, 4, BAD, 12) + big(640, 430, 'the plain end', 26) + arrow(560, 424, 425, 400, 4, INK, 12))
poles2('setup.e2.1', 0, 'The nail comes in from the side', 'The marked wire is taped to the flat end')
poles2('setup.e2.2', 1, 'The other wire held on the bump', 'Which end of the needle points at the tip?')
poles2('setup.e2.3', 2, 'Swapped: the marked wire is on the bump', 'Which end points at the tip this time?')
b = table(60, 170, ('marked wire on', 'needle end at tip', 'pins lifted'), ('the flat end', 'the bump'), 220, 90, 240)
save('setup.e2.4', 'Compare your two rows', b)

# ---- g1 the sorting game ---------------------------------------------------------------------------------------------
def sheet(x, y, t1, t2='', w=170, h=200, f='#fff'): return rect(x, y, w, h, f, 6) + big(x + w / 2, y + 40, t1, 23, TEAL) + (big(x + w / 2, y + 68, t2, 23, TEAL) if t2 else '')
def card(x, y, t1='', t2='', rot=0, w=120, h=84): return G(rect(-w / 2, -h / 2, w, h, '#ffe9a8', 8) + (big(0, -4 if t2 else 8, t1, 21) if t1 else '') + (big(0, 22, t2, 21) if t2 else ''), x, y, 1, rot)
four = sheet(20, 110, 'Permanent', 'magnet') + sheet(210, 110, 'Electro-', 'magnet') + sheet(400, 110, 'Both') + sheet(590, 110, 'Not a', 'magnet')
b = four + card(392, 440, rot=-4) + card(398, 434, rot=3) + card(400, 430) + big(400, 520, '30 cards, face down', 25)
save('setup.g1.0', 'Four sheets and a pile of cards', b)
b = four + card(295, 240, 'Ceiling fan', 'motor', -5) + big(400, 400, '"It needs a current to work,', 26) + big(400, 434, 'so I think it is an electromagnet."', 26)
save('setup.g1.1', 'Put the card on a sheet and say why', b, 'The next player turns it over and reads the back', 540)
b = four + rect(270, 370, 260, 150, '#fbeceb', 10) + big(400, 400, 'tricky pile', 24, BAD) + card(385, 462, rot=-6) + card(410, 466, rot=5)
save('setup.g1.2', 'Wrong cards go to the tricky pile', b, 'Read them together at the end', 565)
b = table(70, 130, ('player', 'right cards', 'good reasons', 'points'), ('player 1', 'player 2', 'player 3', 'tricky pile'), 165, 72, 165)
save('setup.g1.3', 'Add up the points', b, '1 point for the right sheet, 1 more for a good reason', 548)

# ---- a1 stroking a needle -------------------------------------------------------------------------------------------
b = G(needle(0, 0, 360, 14), 180, 250, 1, 20) + plate(480, 440, 260) + heap(480, 432, 12, 170, 4, False) + big(300, 170, 'a plain steel needle', 26) + big(560, 330, 'no pin hangs on', 25, BAD)
save('setup.a1.0', 'Test the plain needle first', b)
open(f'{O}/setup.a1.1.svg', 'w').write(open(f'{O}/expl.8.0.svg').read())
b = G(needle(0, 0, 360, 14), 150, 230, 1, 20) + plate(450, 430, 260) + heap(450, 422, 12, 170, 4, False) + big(545, 372, '?', 70, BAD) + compass(670, 250, 80, 0, -1)
b += big(270, 170, 'the stroked needle', 26) + big(450, 510, 'does it lift a pin now?', 25, BAD) + big(650, 120, 'and does it turn', 24, BAD) + big(650, 148, 'the compass needle?', 24, BAD)
save('setup.a1.2', 'Test the needle again', b)
b = el(300, 360, 230, 110, '#cfe9f7') + el(300, 360, 70, 34, '#7ab648', -90) + G(needle(-70, 0, 140, 8), 300, 360, 1, -90) + compass(640, 360, 86, 0, -1)
b += big(300, 215, 'north', 25) + big(300, 520, 'south', 25) + big(640, 235, 'north', 25) + big(120, 180, 'a leaf on water', 25) + arrow(170, 196, 262, 318, 3, INK, 10)
save('setup.a1.3', 'Float the needle on a leaf', b, 'It turns till it lies north and south, like the compass needle', 572)

# ---- a2 the magnet hunt ---------------------------------------------------------------------------------------------
def clip(x, y, rot=0): return G(f'<path d="M0,0 L0,70 a12,12 0 0 0 24,0 L24,14 a8,8 0 0 0 -16,0 L8,58" fill="none" stroke="#6b7280" stroke-width="5" stroke-linecap="round"/>', x, y, 1, rot)
b = seg(400, 90, 400, 520, '#d8c9a3', 3) + magnet(110, 300, 130, 50) + seg(250, 170, 250, 200, INK, 3) + clip(238, 200, 28) + arrow(236, 330, 196, 316, 5, TEAL, 12) + big(200, 430, 'near a magnet:', 25) + big(200, 462, 'the clip is pulled', 25, TEAL)
b += el(520, 300, 34, 22, '#c9c9d1') + rect(548, 294, 90, 12, '#c9c9d1', 6) + seg(700, 170, 700, 200, INK, 3) + clip(688, 200) + big(600, 430, 'near a steel spoon:', 25) + big(600, 462, 'will it be pulled?', 25, BAD)
save('setup.a2.0', 'What pulls a paper clip?', b)
b = rect(70, 100, 180, 400, '#dfe6ef', 10) + poly([(250, 100), (370, 130), (370, 470), (250, 500)], '#eef2f7') + path('M262,112 L262,488', 'none', 9, '#3b3f55') + clip(300, 270, 60) + big(470, 180, 'the strip inside', 24, INK, 'start') + big(470, 208, 'the fridge door', 24, INK, 'start') + arrow(462, 190, 274, 220, 3, INK, 10)
b += table(430, 300, ('thing', 'pulled?'), ('door strip', 'steel spoon'), 110, 60, 200) + tick(684, 390, .6)
save('setup.a2.1', 'Test the outside of ten things', b, 'Tick the ones that pull the clip', 560)
b = rect(20, 90, 370, 440, '#fffaf0', 14) + rect(410, 90, 370, 440, '#fffaf0', 14) + big(205, 128, 'pulled the clip:', 25, TEAL) + big(205, 158, 'permanent magnet', 25, TEAL) + big(595, 128, 'has a motor or a bell:', 25, TEAL) + big(595, 158, 'electromagnet', 25, TEAL)
b += G(fridge(0, 0), 90, 260, .8) + big(240, 268, 'fridge door strip', 23) + catch(90, 380) + big(240, 388, 'cupboard catch', 23) + rect(56, 450, 70, 40, '#f4a6b8', 6) + big(240, 478, 'pencil box clasp', 23)
b += G(fan(0, 0), 480, 260, .7) + big(640, 268, 'ceiling fan', 23) + G(mixer(0, 0), 480, 380, .7) + big(640, 388, 'mixer', 23) + G(bell(0, 0), 480, 476, .7) + big(640, 484, 'doorbell', 23)
save('setup.a2.2', 'Sort your list into two groups', b)

# ---- a3 Oersted's test ----------------------------------------------------------------------------------------------
def scissors(x, y): return seg(x - 40, y - 30, x + 40, y + 30, '#8e99ab', 8) + seg(x - 40, y + 30, x + 40, y - 30, '#8e99ab', 8) + ring(x - 52, y - 40, 15, INK, 5) + ring(x - 52, y + 40, 15, INK, 5)
b = compass(300, 310, 150, 0, -1) + big(300, 130, 'north', 26) + scissors(650, 300) + cross(650, 300, 1.5) + big(650, 420, 'nothing made of', 24) + big(650, 448, 'steel near it', 24)
save('setup.a3.0', 'The compass, flat on the table', b)
def oer(state):
    """0: five turns, ends free. 1: joined. 2: joined with the ends swapped. 3: taken off again."""
    d = (0, -1); cx, cy = 400, 270  # never drawn swung: the child finds out which way it goes
    b = compass(cx, cy, 120, *d) + ''.join(wire([(cx - 28 + k * 14, cy - 150), (cx - 28 + k * 14, cy + 150)], 4) for k in range(5))
    m = math.hypot(*d); dx, dy = d[0] / m, d[1] / m; px, py = -dy * 16, dx * 16
    b += f'<polygon points="{cx + dx * 94:.0f},{cy + dy * 94:.0f} {cx + px:.0f},{cy + py:.0f} {cx - px:.0f},{cy - py:.0f}" fill="{RED}" stroke="{INK}" stroke-width="2.5"/><polygon points="{cx - dx * 94:.0f},{cy - dy * 94:.0f} {cx + px:.0f},{cy + py:.0f} {cx - px:.0f},{cy - py:.0f}" fill="#fff" stroke="{INK}" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
    A0, B0 = (cx - 28, cy + 150), (cx + 28, cy + 150); lx, rx = 325, 484
    if state in (0, 3): b += wire([A0, (cx - 28, 470), (250, 470), (230, 500)], 4) + wire([B0, (cx + 28, 470), (560, 470), (580, 500)], 4) + batt(400, 530, 150, 46)
    elif state == 1: b += wire([A0, (cx - 28, 460), (290, 460), (290, 520), (lx, 520)], 4) + wire([B0, (cx + 28, 460), (520, 460), (520, 520), (rx, 520)], 4) + batt(400, 520, 150, 46)
    else: b += wire([A0, (cx - 28, 445), (545, 445), (545, 520), (rx, 520)], 4) + wire([B0, (cx + 28, 470), (290, 470), (290, 520), (lx, 520)], 4) + batt(400, 520, 150, 46)
    if state in (1, 2): b += ''.join(curve(f'M{cx + s * 40},{cy - 100} Q{cx + s * 92},{cy - 92} {cx + s * 112},{cy - 40}', 5, BAD) + head(cx + s * 112, cy - 40, 90 - s * 20, 5, BAD, 13) + big(cx + s * 128, cy - 84, '?', 44, BAD) for s in (-1, 1))
    return b
save('setup.a3.1', 'Five turns of wire around the compass', oer(0) + big(150, 250, 'the turns lie', 24) + big(150, 278, 'along the needle', 24) + big(660, 250, 'over the top and', 24) + big(660, 278, 'back underneath', 24) + big(660, 520, 'both ends free', 24))
save('setup.a3.2', 'Hold the ends on the battery for 2 seconds', oer(1) + big(140, 300, 'which way does', 25, BAD) + big(140, 330, 'the needle swing?', 25, BAD))
save('setup.a3.3', 'Swap the two ends on the battery', oer(2) + big(670, 300, 'and which way', 25, BAD) + big(670, 330, 'this time?', 25, BAD))
save('setup.a3.4', 'Take the wire off the battery', oer(3) + big(150, 250, 'the needle goes', 25, TEAL) + big(150, 280, 'back to north', 25, TEAL))

# ---- a4 iron filings ------------------------------------------------------------------------------------------------
b = rect(90, 380, 620, 130, '#c9b17a', 14) + magnet(400, 420, 220, 50) + G(rect(-230, -120, 460, 240, '#fff', 4), 400, 250, 1, -6) + arrow(400, 300, 400, 372, 6, TEAL, 16) + big(400, 180, 'a sheet of thin paper', 26) + big(400, 550, 'the magnet, on a tray', 26)
save('setup.a4.0', 'Cover the magnet with paper', b)
r_ = random.Random(2); b = sheet_ = rect(80, 110, 640, 400, '#fff', 6) + f'<rect x="290" y="285" width="220" height="50" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>'
def dash(x, y, ang):
    if 90 < x < 710 and 120 < y < 500 and not (284 < x < 516 and 279 < y < 341): return seg(x - 6 * math.cos(ang) + r_.uniform(-2, 2), y - 6 * math.sin(ang) + r_.uniform(-2, 2), x + 6 * math.cos(ang), y + 6 * math.sin(ang), '#3b3f55', 3)
    return ''
for hh in (50, 95, 150, 230):
    Rr = (110 ** 2 + hh ** 2) / (2 * hh); span = math.pi / 2 + math.atan2(Rr - hh, 110); n = int(2 * span * Rr / 19)
    for s_ in (-1, 1):
        for k in range(n + 1):
            a = -math.pi / 2 + (2 * k / n - 1) * span
            b += dash(400 + Rr * math.cos(a), 310 + s_ * (Rr - hh + Rr * math.sin(a)), s_ * (a + math.pi / 2) if s_ > 0 else -(a + math.pi / 2))
for s_ in (-1, 1): b += ''.join(dash(400 + s_ * (130 + k * 19), 310, 0) for k in range(10)) + ''.join(circ(400 + s_ * (118 + r_.uniform(0, 22)), 310 + r_.uniform(-24, 24), 2.5, '#3b3f55') for _ in range(40))
pat = b
b = sheet_ + big(610, 350, '?', 120, BAD) + finger(716, 474, 220, 80) + big(400, 98, 'dotted box: the magnet, under the paper', 22, GREY) + finger(250, 150, 250, 90)
b += ''.join(circ(215 + r_.uniform(-26, 26), 185 + k * 9 + r_.uniform(-4, 4), 2.5, '#3b3f55') for k in range(16)) + big(330, 175, 'sprinkle thinly', 24, INK, 'start') + big(560, 470, 'then tap here', 24)
save('setup.a4.1', 'Sprinkle the filings and tap the paper', b, 'What do the filings do?', 560, BAD)
chute = poly([(170, 170), (470, 110), (520, 330), (250, 400)], '#fff') + seg(320, 140, 385, 365, GREY, 3) + ''.join(circ(390 + k * 9 + (k % 3) * 4, 330 + k * 9, 3, '#3b3f55') for k in range(9)) + poly([(440, 420), (580, 420), (566, 540), (454, 540)], '#c9a06a')
b = G(pat, 10, 40, .62) + G(chute, 440, 130, .58) + big(265, 400, 'the filings lie in curved lines,', 24, TEAL) + big(265, 430, 'thickest near the two ends', 24, TEAL) + big(640, 480, 'then fold the paper and', 24) + big(640, 510, 'tip the filings back', 24)
save('setup.a4.2', 'The pattern, and putting the filings away', b, 'Then wash your hands', 575)

# ---- p1 three days of magnets ---------------------------------------------------------------------------------------
def threeday(key, title, day2):
    b = ''.join(rect(x, 100, 244, 420, '#fffaf0', 14) for x in (22, 278, 534))
    b += big(144, 140, 'stroked needle', 25) + needle(50, 230, 180, 10) + pins(230, 233, 1) + big(144, 470, 'lifts a pin', 24, TEAL)
    b += big(400, 140, 'plain needle', 25) + needle(306, 230, 180, 10) + big(400, 470, 'lifts nothing', 24, GREY)
    b += big(656, 140, 'nail in a coil', 25) + G(em(190, 14, 0 if day2 else 4, not day2, span=104, by=110, bw=92), 546, 230) + big(656, 440, 'wire off the battery:' if day2 else 'wire on the battery:', 23) + big(656, 470, 'lifts nothing' if day2 else 'lifts pins', 24, GREY if day2 else TEAL)
    save(key, title, b, 'Write down every count', 560)
threeday('setup.p1.0', 'Day 1: make them and test them', False)
threeday('setup.p1.1', 'Day 2: test all three again', True)
b = rect(270, 230, 260, 150, '#cfe9f2', 14) + rect(262, 214, 276, 28, '#8e99ab', 8) + G(needle(-90, 0, 180, 10), 400, 315, 1, -12)
for s in (-1, 1): b += ''.join(curve(f'M{400 + s * (160 + k * 28)},{250} q{s * 18},{55} 0,{110}', 6, TEAL) for k in range(3))
b += big(400, 170, 'the stroked needle, in a closed box', 26) + big(400, 470, '100 shakes', 34, BAD)
save('setup.p1.2', 'Day 3: shake the needle', b, 'Then test it on the pins again', 545)

# ---- ch1 the crane --------------------------------------------------------------------------------------------------
b = plate(230, 330, 380) + plate(620, 330, 260) + big(230, 150, 'the yard', 28, TEAL) + big(620, 150, 'the lorry (empty)', 28, TEAL)
b += heap(140, 300, 6, 70, 3, False) + ''.join(rect(215 + (k % 2) * 34, 280 + (k // 2) * 22, 26, 16, '#dfe3ea', 2) for k in range(4)) + ''.join(rect(300 + (k % 2) * 30, 285 + (k // 2) * 24, 20, 20, '#4aa3df', 4) for k in range(4)) + ''.join(seg(120 + k * 40, 345, 146 + k * 40, 352, COP, 6) for k in range(4))
b += big(110, 420, 'steel pins', 23) + big(235, 420, 'foil', 23) + big(330, 420, 'plastic', 23) + big(200, 470, 'copper wire', 23) + arrow(180, 450, 180, 366, 3, INK, 9) + arrow(110, 398, 130, 322, 3, INK, 9) + arrow(235, 398, 240, 330, 3, INK, 9) + arrow(330, 398, 322, 338, 3, INK, 9)
save('setup.ch1.0', 'The heap and the lorry', b, '10 of each kind in the heap', 545)
def crane(x, y, npins, joined=True, thick=14, s=1):
    b = G(rect(-300, -20, 330, 40, '#f2d98a', 4) + ''.join(seg(-290 + k * 30, -20, -290 + k * 30, -6, INK, 2) for k in range(11)), 0, 0, 1, 0)
    b += nail(-40, 40, 230, thick) + coil(70, 150, 40, thick, 16, 5) + tape(-10, 22, 46, 80) + tape(40, 22, 46, 80)
    b += wire([(67, 52), (67, 110), (-160, 110), (-160, 60), (-140, 60)]) + (wire([(153, 52), (153, 130), (-210, 130), (-210, 60), (-250, 60)]) if False else '')
    b += wire([(153, 52), (153, 84), (-10, 84), (-10, 60), (-31, 60)] if joined else [(153, 52), (153, 84), (60, 84), (40, 100)]) + batt(-90, 60, 110, 38) + pins(190, 45, npins)
    return G(b, x, y, s)
b = crane(400, 250, 0, False, 14, 1.25) + big(110, 190, 'ruler', 25) + big(640, 250, 'the tip sticks out', 24) + big(570, 440, '40 turns', 24) + arrow(560, 416, 540, 340, 3, INK, 9) + big(240, 450, 'one end taped to', 24) + big(240, 478, 'the flat end', 24)
save('setup.ch1.1', 'Make the crane', b)
b = seg(400, 90, 400, 470, '#d8c9a3', 3) + crane(250, 200, 3, True, 14, .62) + crane(650, 200, 0, False, 14, .62) + plate(300, 470, 180) + plate(690, 470, 180) + ''.join(pin(700 + k * 14, 320 + k * 34, 50 + k * 50, 30) for k in range(3))
b += big(200, 130, 'wire on: it carries the pins', 24, TEAL) + big(600, 130, 'wire off: they drop', 24, BAD) + big(300, 530, 'the lorry plate', 24) + big(690, 530, 'the lorry plate', 24)
save('setup.ch1.2', 'Carry the pins over and drop them', b)
b = seg(400, 90, 400, 500, '#d8c9a3', 3) + crane(250, 220, 3, True, 14, .62) + crane(650, 220, 5, True, 26, .62) + big(200, 140, 'a thin nail', 26) + big(600, 140, 'a thick bolt', 26) + big(200, 430, 'pins lifted: ____', 26) + big(600, 430, 'pins lifted: ____', 26)
save('setup.ch1.3', 'Change one thing and test again', b, 'Compare the counts', 540)

# ==== the opening picture and seven flashcards =======================================================================
def bulb(x, y, lit=True): return (''.join(seg(x + 46 * math.cos(a), y - 14 + 46 * math.sin(a), x + 64 * math.cos(a), y - 14 + 64 * math.sin(a), GOLD, 5) for a in [math.radians(t) for t in range(180, 361, 30)]) if lit else '') + circ(x, y - 14, 32, '#ffe27a' if lit else '#fff') + rect(x - 15, y + 14, 30, 24, '#8e99ab', 4)
b = seg(400, 100, 400, 500, '#d8c9a3', 3) + G(magnet(0, 0, 230, 64), 200, 250) + pins(316, 270, 3) + pins(84, 270, 2) + big(200, 420, 'a magnet pulls', 26) + big(200, 452, 'steel pins', 26)
b += wire([(685, 330), (720, 330), (720, 200), (600, 200), (600, 216)]) + wire([(525, 330), (480, 330), (480, 270), (600, 270), (600, 250)]) + batt(600, 330, 150, 50) + bulb(600, 212) + big(600, 420, 'a battery lights', 26) + big(600, 452, 'a torch bulb', 26)
save('intro', 'Two things that look quite different', b)
b = wire([(285, 400), (150, 400), (150, 180), (330, 180)]) + wire([(450, 180), (650, 180), (650, 400), (600, 400), (444, 400)]) + batt(360, 400, 150, 50) + rect(330, 170, 120, 20, '#8e99ab', 6) + bulb(650, 290) + big(390, 150, 'switch (closed)', 24) + big(360, 470, 'battery', 24) + big(560, 300, 'bulb', 24)
b += ''.join(head(x, y, a, 6, TEAL, 18) for x, y, a in ((240, 180, 180), (560, 180, 180), (540, 400, 0), (150, 300, 90)))
save('term.3', 'A circuit', b, 'A complete loop that the current can go around', 545)
b = batt(400, 300, 420, 140, 'right', False) + big(560, 318, '+', 60, '#fff') + big(260, 320, '−', 64) + big(650, 180, 'the bump: plus', 27) + arrow(650, 196, 614, 262, 4, INK, 11) + big(170, 180, 'the flat end: minus', 27) + arrow(170, 196, 188, 240, 4, INK, 11)
save('term.4', 'An AA battery', b, 'The kind in a TV remote or a wall clock', 500)
save('term.15', 'The electrical method', G(em(420, 26, 4, span=190, by=170, bw=140), 170, 230, 1.0) + big(330, 170, 'iron inside a coil with a current', 26), 'The coil makes the nail a magnet', 540)
b = batt(400, 380, 260, 80) + wire([(270, 380), (200, 380), (200, 220), (600, 220), (600, 380), (539, 380)], 9) + ''.join(f'<path d="M{260 + k * 70},195 q-12,-18 0,-36 t0,-36" fill="none" stroke="{BAD}" stroke-width="6" stroke-linecap="round"/>' for k in range(5)) + big(400, 300, 'only wire in the loop', 24)
save('term.25', 'A short circuit', b, 'A very big current, and the wire gets hot', 520, BAD)
b = seg(400, 100, 400, 480, '#d8c9a3', 3) + batt(200, 270, 170, 58) + big(200, 380, '1.5 volts', 34, TEAL) + batt(520, 270, 150, 52) + batt(662, 270, 150, 52) + big(600, 380, '3 volts', 34, TEAL) + big(200, 170, 'one battery', 26) + big(600, 170, 'two in a line', 26)
save('term.26', 'Volts: how hard a battery pushes', b)
b = rect(60, 180, 200, 250, '#fffaf0', 12) + rect(300, 180, 200, 250, '#fffaf0', 12) + rect(540, 180, 200, 250, '#fffaf0', 12) + big(400, 130, 'electromagnetism', 36, TEAL)
b += G(nailcoil(0, 0, 150, 8, 44, 12) + pins(150, 4, 2, 36), 84, 270) + big(160, 400, 'a magnet', 25) + f'<polygon points="410,210 370,300 400,300 380,370 440,280 408,280 430,210" fill="{GOLD}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + big(400, 400, 'a spark', 25)
b += circ(640, 280, 34, '#ffe27a') + ''.join(seg(640 + 46 * math.cos(math.radians(t)), 280 + 46 * math.sin(math.radians(t)), 640 + 66 * math.cos(math.radians(t)), 280 + 66 * math.sin(math.radians(t)), GOLD, 5) for t in range(0, 360, 45)) + big(640, 400, 'light', 25)
save('term.33', '', b, 'All three belong to one force', 500)
b = batt(140, 290, 170, 56) + arrow(250, 290, 310, 290, 7, TEAL, 16) + wire([(340, 290), (470, 290)], 10) + ''.join(f'<path d="M{365 + k * 40},265 q-10,-14 0,-28 t0,-28" fill="none" stroke="{BAD}" stroke-width="5" stroke-linecap="round"/>' for k in range(3)) + arrow(500, 290, 560, 290, 7, TEAL, 16) + G(nailcoil(0, 0, 150, 8, 44, 12) + pins(150, 4, 3, 40), 600, 280)
b += big(140, 380, 'stored in', 25) + big(140, 410, 'the battery', 25) + big(405, 380, 'warms', 25) + big(405, 410, 'the wire', 25) + big(680, 380, 'lifts', 25) + big(680, 410, 'the pins', 25)
save('term.45', 'Energy', b, 'We can work out how much there is, but not what it is', 510)

# ---- the cover of the crane challenge (the old one called the battery a cell) ----------------------------------------
b = nail(60, 170, 200, 16) + big(160, 225, 'iron nail', 24) + ''.join(ring(400, 165, r, COP, 6) for r in (30, 40, 50)) + big(400, 252, 'wire, 2 metres', 24) + batt(650, 170, 150, 50) + big(650, 235, 'AA battery', 24)
b += rect(40, 330, 230, 40, '#f2d98a', 4) + ''.join(seg(52 + k * 21, 330, 52 + k * 21, 346, INK, 2) for k in range(11)) + big(155, 410, 'ruler', 24) + ring(360, 352, 40, INK, 4, '', '#f6e58d') + ring(360, 352, 18, INK, 4, '', '#fff6e0') + big(360, 430, 'tape', 24)
b += plate(600, 360, 240) + heap(600, 352, 12, 160, 3, False) + big(600, 430, 'steel pins or clips', 24) + plate(250, 510, 200) + plate(520, 510, 200) + big(385, 560, 'two plates', 24)
save('flow.ch1', 'The scrap-yard crane: what you need', b)

# ==== flashcards and covers redrawn after the check ==================================================================
for new, old in (('term.14', 'expl.8.0'), ('term.28', 'expl.16.0'), ('term.30', 'expl.12.0')): open(f'{O}/{new}.svg', 'w').write(open(f'{O}/{old}.svg').read())
b = wire([(494, 430), (640, 430), (640, 200), (430, 200)]) + wire([(370, 200), (160, 200), (160, 430), (315, 430)]) + batt(400, 430, 170, 56) + bulb(400, 190) + big(400, 500, 'battery', 24) + big(490, 160, 'bulb', 24)
b += ''.join(head(x, y, a, 6, TEAL, 18) for x, y, a in ((640, 310, -90), (540, 200, 180), (260, 200, 180), (160, 320, 90)))
save('term.1', 'A current goes around the loop', b, 'We say it goes from the plus end to the minus end', 560)
save('term.7', 'Wire wound around a nail', G(nailcoil(0, 0, 420, 16, 170, 22), 130, 280, 1.3), 'Neat turns, side by side: a coil', 460)
b = G(nailcoil(0, 0, 420, 16, 170, 22), 130, 250, 1.3) + arrow(250, 400, 250, 282, 4, INK, 12) + big(250, 436, 'the core:', 26) + big(250, 468, 'the iron nail inside', 26) + big(560, 180, 'the coil', 26) + arrow(560, 192, 540, 226, 4, INK, 12)
save('term.12', 'A coil around an iron core', b)
# a bicycle dynamo, of the kind that rubs on the tyre
b = ring(300, 350, 170, INK, 16) + ring(300, 350, 158, '#8e99ab', 4) + ''.join(seg(300, 350, 300 + 156 * math.cos(math.radians(t)), 350 + 156 * math.sin(math.radians(t)), '#8e99ab', 2) for t in range(0, 360, 20)) + circ(300, 350, 14, '#8e99ab')
b += G(rect(-22, -70, 44, 84, '#8e99ab', 8) + rect(-8, 14, 16, 12, '#3b3f55', 2) + circ(0, 36, 16, '#3b3f55'), 452, 196, 1, 38) + wire([(470, 150), (520, 120), (640, 120), (640, 170)], 4)
b += poly([(612, 170), (668, 170), (690, 230), (590, 230)], '#ffe27a') + ''.join(seg(600 + k * 26, 240, 592 + k * 30, 276, GOLD, 5) for k in range(4))
b += big(640, 330, 'lamp', 25) + big(610, 420, 'the dynamo: its small', 24) + big(610, 448, 'wheel rubs on the tyre', 24) + arrow(560, 396, 478, 240, 3, INK, 10)
save('term.32', 'A bicycle dynamo lights the lamp', b, 'Inside it a magnet spins next to a coil', 572)
# electric and magnetic rise and fall together
W = lambda amp, col: '<polyline points="' + ' '.join(f'{100 + i},{300 - amp * math.sin(2 * math.pi * i / 200):.1f}' for i in range(0, 601, 3)) + f'" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
b = seg(100, 300, 700, 300, GREY, 3) + W(110, RED) + W(55, '#1f6fb5') + big(150, 150, 'electric field', 25, BAD) + arrow(150, 162, 150, 200, 3, BAD, 9) + big(340, 452, 'magnetic field', 25, '#1f6fb5') + arrow(320, 424, 266, 356, 3, '#1f6fb5', 9)
b += arrow(250, 500, 550, 500, 7, TEAL, 18) + big(400, 540, 'the wave travels this way', 25, TEAL)
save('term.34', 'An electromagnetic wave', b, 'The two fields rise and fall together', 585)
# the atom and the electron: a cloud, as on the quantum card, never a small ball on a ring
def cloud(cx, cy, r, gid, col='#4aa3df'): return f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity=".95"/><stop offset=".55" stop-color="{col}" stop-opacity=".45"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>'
b = cloud(400, 300, 190, 'ca') + circ(400, 300, 9, RED) + big(150, 190, 'the nucleus,', 25) + big(150, 220, 'in the middle', 25) + arrow(200, 236, 386, 294, 3, INK, 10) + big(650, 170, 'a cloud: the electrons', 25) + big(650, 200, 'are somewhere in it', 25) + arrow(620, 214, 520, 260, 3, INK, 10)
save('term.35', 'An atom', b, 'Not to scale: the real nucleus is far smaller than this dot', 550)
b = cloud(400, 290, 170, 'ce') + big(400, 312, '−', 80) + big(400, 500, 'a cloud of where it may be, not a ball', 25)
save('term.36', 'An electron', b, 'It carries a minus charge, and it is a tiny magnet too', 548)
b = magnet(400, 310, 170, 56)
for gx in range(8):
    for gy in range(6):
        x, y = 85 + gx * 90, 110 + gy * 80
        if abs(x - 400) < 120 and abs(y - 310) < 50: continue
        fx = fy = 0
        for (px, sg) in ((315, 1), (485, -1)):
            dd = math.hypot(x - px, y - 310) ** 3; fx += sg * (x - px) / dd; fy += sg * (y - 310) / dd
        b += marr(x, y, math.degrees(math.atan2(fy, fx)), 44, INK, 5)
save('term.44', 'A field has a direction at every point', b, 'Each arrow shows the way a compass needle would point there', 572)
# covers: what you need
bowl = lambda x, y: f'<path d="M{x - 80},{y} a80,62 0 0 0 160,0 Z" fill="#dfe3ea" stroke="{INK}" stroke-width="4"/>' + el(x, y, 80, 14, '#9fd3f0')
b = needle(60, 170, 220, 10) + big(170, 225, 'steel needle', 24) + magnet(400, 170, 170, 52) + big(400, 235, 'one large bar magnet', 24) + bowl(650, 150) + big(650, 250, 'bowl of water', 24)
b += el(160, 380, 62, 26, '#b98a4b', -15) + seg(108, 394, 212, 366, INK, 2) + big(160, 450, 'a small dry leaf', 24) + plate(400, 380, 220) + heap(400, 372, 10, 140, 3, False) + big(400, 450, 'steel pins', 24) + compass(650, 380, 60, 0, -1) + big(650, 480, 'compass', 24)
save('flow.a1', 'Stroke a needle into a magnet: what you need', b)
r2 = random.Random(7)
b = magnet(200, 180, 200, 56) + big(200, 250, 'one large bar magnet', 24) + plate(580, 190, 200) + ''.join(seg(x, y, x + r2.uniform(-7, 7), y + r2.uniform(-5, 5), '#3b3f55', 3) for x, y in ((580 + r2.gauss(0, 32), 184 + r2.gauss(0, 7)) for _ in range(120))) + big(580, 250, 'iron filings', 24)
b += G(rect(-110, -70, 220, 140, '#fff', 4), 200, 400, 1, -5) + big(200, 510, 'a sheet of thin paper', 24) + rect(450, 340, 270, 120, '#c9b17a', 14) + rect(466, 354, 238, 92, '#dcc893', 8) + big(585, 510, 'a tray or a large plate', 24)
save('flow.a4', 'See a magnetic field: what you need', b)
b = G(nailcoil(0, 0, 300, 20, 130, 18), 50, 170) + big(200, 230, 'the nail, with 40 turns of wire', 24) + batt(620, 170, 170, 56) + big(620, 235, 'one ordinary AA battery', 24)
b += compass(150, 400, 64, 0, -1) + big(150, 500, 'compass', 24) + ring(400, 400, 44, INK, 4, '', '#f6e58d') + ring(400, 400, 20, INK, 4, '', '#fff6e0') + big(400, 500, 'sticky tape', 24) + plate(640, 410, 220) + heap(640, 402, 10, 140, 5, False) + big(640, 500, 'steel pins', 24)
save('flow.e2', 'Swap the wires: what you need', b)

"""The pictures of the lesson sci.electricity.circuits.L4 (batteries and bulbs in a loop): the cards, every step, some flashcards.
python3 app/build/drawings_py/l4_battery_loops.py <out dir>   writes <slot key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Blue dots are electrons, and every arrow beside them shows the way they go: out at minus, in at plus."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly, INK
from l45_h4 import rect, path, thin, dashed
from l5_two_strands import big, TEAL

BLUE, RED, GREY, FOIL, COPPER, GREEN = '#2f6fb5', '#b3261e', '#c9c9d1', '#dfe4ee', '#c8763a', '#2e8b57'
LOOK = {  # glass, filament, halo, how far the halo and the rays reach, rays
    'dark': ('#e8ecf2', '#7b8294', None, 0, 0), 'faint': ('#eadcd8', '#a3271a', None, 0, 0), 'dull': ('#f9b66a', '#b93a0c', '#f8d3a2', 10, 14),
    'medium': ('#ffd45e', '#d9760b', '#ffe59a', 16, 22), 'bright': ('#fffbd0', '#f0a400', '#ffe14a', 24, 34), 'burnt': ('#cfd3dc', '#4b5162', None, 0, 0)}

# ---------- small things ----------
def g(body, x=0, y=0, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def lab(x, y, s, size=28, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.2, t, size, col, a) for i, t in enumerate(s.split('|')))
def head(s): return lab(400, 50, s, 34)
def foot(s, col=INK): return lab(400, 572, s, 28, col)
def tri(x, y, ang, col=INK, r=13): return f'<polygon points="{r},0 {-r * .8:.1f},{-r * .85:.1f} {-r * .8:.1f},{r * .85:.1f}" fill="{col}" transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"/>'
def arrow(x1, y1, x2, y2, col=INK, w=7, r=17):
    a = math.atan2(y2 - y1, x2 - x1)
    return thin(x1, y1, x2 - r * math.cos(a), y2 - r * math.sin(a), col, w) + tri(x2 - r * .8 * math.cos(a), y2 - r * .8 * math.sin(a), math.degrees(a), col, r)
def point(x1, y1, x2, y2): return arrow(x1, y1, x2, y2, INK, 4, 11)  # from a label to the thing it names
def eline(pts, col=INK, w=8): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def along(pts, dist):  # the place and the angle at a distance along a bent line
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = math.hypot(x2 - x1, y2 - y1)
        if dist <= n: return x1 + (x2 - x1) * dist / n, y1 + (y2 - y1) * dist / n, math.degrees(math.atan2(y2 - y1, x2 - x1))
        dist -= n
    return (*pts[-1], 0)
def length(pts): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
def electron(x, y, r=7): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>'
def minus(x, y, r=15): return circ(x, y, r, '#8fc1ee') + thin(x - r * .5, y, x + r * .5, y, INK, 4)
def plus(x, y, r=15): return circ(x, y, r, '#f5a59b') + thin(x - r * .5, y, x + r * .5, y, INK, 4) + thin(x, y - r * .5, x, y + r * .5, INK, 4)
def dots(pts, gap=24): return ''.join(electron(*along(pts, d)[:2]) for d in [gap / 2 + i * gap for i in range(int(length(pts) // gap))])
def wire(pts, col=COPPER, w=10): return eline(pts, INK, w + 5) + eline(pts, col, w)
def foil(pts): return eline(pts, '#6d7486', 17) + eline(pts, FOIL, 11)
def cross(x, y, r): return thin(x - r, y - r, x + r, y + r, RED, 16) + thin(x + r, y - r, x - r, y + r, RED, 16)
def heat(x, y): return path(f'M{x},{y} q-12,-14 0,-28 q12,-14 0,-28', w=6, col=RED)
def box(x, y, w, h, f='#fffdf6'): return rect(x, y, w, h, f, 16)
def meter(x, y, s=None, r=27): return circ(x, y, r, '#fff') + lab(x, y + 10, 'A', 30) + (lab(x, y + r + 32, s, 28, TEAL) if s else '')

# ---------- a battery lying down, plus on the right (d = 1) or on the left (d = -1); its middle is at x, y ----------
def bat(x, y, d=1, L=112, H=48, volt=None):
    b = rect(x + (L / 2 - 2 if d > 0 else -L / 2 - 9), y - H * .22, 11, H * .44, GREY, 2) + rect(x - L / 2, y - H / 2, L, H, '#7cc8bb', 7)
    b += f'<rect x="{x - d * L / 2 + (2 if d > 0 else -14)}" y="{y - H / 2 + 2}" width="12" height="{H - 4}" fill="#4b5162" rx="3"/>'
    s = min(9, L * .105); p = x + d * (L / 2 - 8 - s); m = x - d * (L / 2 - 20 - s)
    b += thin(p - s, y, p + s, y, INK, 5) + thin(p, y - s, p, y + s, INK, 5) + thin(m - s, y, m + s, y, INK, 5)
    return b + (lab(x + d * 5, y + 9, volt, 24) if volt else '')
def row(x, y, ds, L=112, H=48, volt=None, push=False, over=40):  # batteries touching end to end; x is the left end. Gives the drawing and the right end
    b = ''; cx = x + (9 if ds[0] < 0 else 0)
    for d in ds:
        if d < 0 and cx > x + 9: cx += 9
        b += bat(cx + L / 2, y, d, L, H, volt)
        if push: b += arrow(cx + L / 2 + d * 34, y - H / 2 - over / 2, cx + L / 2 - d * 34, y - H / 2 - over / 2, BLUE if d > 0 else RED, 7, 15)
        cx += L + (9 if d > 0 else 0)
    return b, cx
def rowlen(ds, L=112): return row(0, 0, ds, L)[1]

# ---------- a torch bulb standing up. Its wires: the metal side at (x - 17, y + 50), the tip at (x, y + 72) ----------
def bulb(x, y, look='dark', r=36):
    gl, fi, halo, far, ray = LOOK[look]
    b = f'<circle cx="{x}" cy="{y}" r="{r + far}" fill="{halo}"/>' if halo else ''
    if ray: b += ''.join(line([(x + (r + far + 4) * math.cos(a), y + (r + far + 4) * math.sin(a)), (x + (r + far + 4 + ray * .7) * math.cos(a), y + (r + far + 4 + ray * .7) * math.sin(a))], 5, 'stroke="#e8a317"') for a in (math.pi * k / 6 for k in range(6, 13)))
    b += rect(x - 5, y + 58, 10, 14, GREY, 2) + rect(x - 11, y + 54, 22, 8, '#4b5162', 2) + rect(x - 17, y + 30, 34, 26, GREY, 4) + thin(x - 15, y + 40, x + 15, y + 40, '#7b8294', 2) + thin(x - 15, y + 48, x + 15, y + 48, '#7b8294', 2) + circ(x, y, r, gl)
    b += thin(x - 10, y + r - 3, x - 14, y, '#4b5162', 3) + thin(x + 10, y + r - 3, x + 14, y, '#4b5162', 3)
    if look == 'burnt': return b + eline([(x - 14, y), (x - 8, y - 9), (x - 4, y - 2)], fi, 3.5) + eline([(x + 5, y - 9), (x + 9, y - 1), (x + 14, y)], fi, 3.5)
    return b + eline([(x - 14, y), (x - 9, y - 11), (x - 3, y + 1), (x + 3, y - 11), (x + 9, y + 1), (x + 14, y)], fi, 4.5)

# ---------- a loop with wires: bulbs standing above, batteries below. x, y is the middle of the top ----------
def loop(x, y, ds, looks, W=300, H=190, el=True, push=True, gap=None, L=100, meters=None, arrows=True):
    """ds: the batteries, 1 faces right, -1 faces left. looks: one for each bulb. gap: leave the right wire open. meters: readings before, between and after."""
    n = len(looks); xs = [x + (i - (n - 1) / 2) * (W / (n + .15) if n > 1 else 0) for i in range(n)]
    lx, rx, by, wy = x - W / 2, x + W / 2, y + H, y + 50
    w = rowlen(ds, L); bx = x - w / 2; body, ex = row(bx, by, ds, L, 46, push=push)
    paths = [[(bx, by), (lx, by), (lx, wy), (xs[0] - 17, wy)]]
    for a, b_ in zip(xs, xs[1:]): m = (a + b_) / 2; paths.append([(a, y + 72), (a, y + 88), (m, y + 88), (m, wy), (b_ - 17, wy)])
    last = [(xs[-1], y + 72), (xs[-1], y + 88), (rx, y + 88), (rx, by), (ex, by)]
    if gap: paths += [last[:3] + [(rx, y + 105)], [(rx, y + 155), (rx, by), (ex, by)]]
    else: paths.append(last)
    b = ''.join(wire(p) for p in paths)
    if el: b += ''.join(dots(p) for p in paths)
    b += ''.join(bulb(a, y, k) for a, k in zip(xs, looks)) + body
    if el and arrows and not gap: b += arrow(lx - 26, by - 20, lx - 26, by - 85, INK, 6, 15) + arrow(rx + 26, by - 85, rx + 26, by - 20, INK, 6, 15)
    if meters:
        b += meter(lx, (by + wy) / 2) + lab(lx - 36, (by + wy) / 2 + 10, meters, 28, TEAL, 'end') + meter(rx, (by + wy) / 2 + 15) + lab(rx + 36, (by + wy) / 2 + 25, meters, 28, TEAL, 'start')
        if n == 2: m = x; b += meter(m, y + 76) + lab(m, y + 136, meters, 28, TEAL)
    return b

# ---------- a loop on the table: batteries in a row, a bulb lying with its tip on the last one, strips of foil ----------
def lying(x, y, look): return g(bulb(0, -72, look), x, y, 1, 90)  # the tip is at x, y and the glass to the right; the metal side is at x + 22..48
def table(x, y, ds, looks, L=100, push=False, el=False, names=None, open_=False, flap=False):
    body, ex = row(x, y, ds, L, 46, push=push); b = ''; sx = ex + 30; low = y + 84; paths = []
    if len(looks) == 1: paths.append([(sx, y + 14), (sx, low), (x - 22, low), (x - 22, y), (x, y)])
    else:
        y2 = y + 118; paths += [[(sx, y + 14), (sx, y + 58), (ex - 34, y + 58), (ex - 34, y2), (ex, y2)], [(sx, y2 + 14), (sx, y2 + 70), (x - 22, y2 + 70), (x - 22, y), (x, y)]]
        if open_: paths = [paths[0][:-1], paths[1][1:]]
    b += ''.join(foil(p) for p in paths)
    if el: b += ''.join(dots(p[::-1], 30) for p in paths)
    b += body + lying(ex, y, looks[0])
    if len(looks) == 2 and not open_: b += lying(ex, y + 118, looks[1])
    if flap: b += foil([(ex + 3, y + 118), (ex - 2, y + 92), (ex + 34, y + 92), (ex + 34, y + 103)])
    if names:
        b += lab(ex + 158, y + 11, names[0], 34, TEAL)
        if not open_: b += lab(ex + 158, y + 129, names[1], 34, TEAL)
    return b
def tablew(ds, L=100): return rowlen(ds, L) + 108

# ---------- other things ----------
def led(x, y, lit):
    c = '#ff4d3a' if lit else '#e0b5ae'
    b = f'<circle cx="{x}" cy="{y}" r="52" fill="#ffc9c0"/>' if lit else ''
    return b + path(f'M{x - 24},{y + 24} L{x - 24},{y - 6} Q{x - 24},{y - 32} {x},{y - 32} Q{x + 24},{y - 32} {x + 24},{y - 6} L{x + 24},{y + 24} Z', c) + rect(x - 29, y + 20, 58, 10, c, 3)
def resistor(x, y): return rect(x - 32, y - 13, 64, 26, '#e8cf9f', 9) + ''.join(f'<rect x="{x - 20 + k * 14}" y="{y - 11}" width="7" height="22" fill="{c}"/>' for k, c in enumerate(('#8a5a2b', '#1f2440', '#8a5a2b')))
def clock(x, y, r=50): return circ(x, y, r, '#fff') + thin(x, y, x, y - r * .65, INK, 6) + thin(x, y, x + r * .45, y + r * .2, INK, 6) + ''.join(thin(x + r * .82 * math.cos(a), y + r * .82 * math.sin(a), x + r * .92 * math.cos(a), y + r * .92 * math.sin(a), INK, 4) for a in (math.pi * k / 6 for k in range(12)))
def torch(x, y, ds, look, L=120, push=True):  # a torch cut open, the bulb on the right
    w = rowlen(ds, L); body, ex = row(x, y, ds, L, 54, push=push, over=44)
    b = rect(x - 40, y - 74, w + 58, 122, '#f3e3c2', 18) + poly([(ex + 16, y - 74), (ex + 92, y - 104), (ex + 92, y + 78), (ex + 16, y + 48)], '#dfe6f2')
    b += eline([(x - 30, y), (x - 24, y - 12), (x - 18, y + 12), (x - 12, y - 12), (x - 6, y + 12), (x, y)], '#7b8294', 5)
    if look == 'bright': b += poly([(ex + 96, y - 100), (ex + 240, y - 150), (ex + 240, y + 124), (ex + 96, y + 74)], '#fff0a0').replace('class="o"', '')
    return b + body + lying(ex, y, look)
def paper(w=560, h=420): return rect(400 - w / 2, 85, w, h, '#fffef8', 6)
def sign_bat(x, y, n=1): return ''.join(thin(x + k * 30 - (n - 1) * 15 - 7, y - 30, x + k * 30 - (n - 1) * 15 - 7, y + 30, INK, 5) + thin(x + k * 30 - (n - 1) * 15 + 8, y - 15, x + k * 30 - (n - 1) * 15 + 8, y + 15, INK, 10) for k in range(n))
def sign_loop(cx, cy, w, h, n=1, switch=False):  # the signs: long line plus, short line minus; cross in a circle
    l, r, t, bo = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2; k = (n - 1) * 15 + 12
    b = eline([(cx - k, bo), (l, bo), (l, t), (cx - 30, t)], INK, 5) + sign_bat(cx, bo, n) + eline([(cx + k, bo), (r, bo)], INK, 5)
    b += (eline([(r, bo), (r, cy + 28)], INK, 5) + eline([(r, cy - 28), (r, t), (cx + 30, t)], INK, 5) + eline([(r, cy + 28), (r + 34, cy - 22)], INK, 5) + f'<circle cx="{r}" cy="{cy + 28}" r="6" fill="{INK}"/><circle cx="{r}" cy="{cy - 28}" r="6" fill="{INK}"/>') if switch else eline([(r, bo), (r, t), (cx + 30, t)], INK, 5)
    return b + circ(cx, t, 30, '#fff') + thin(cx - 21, t - 21, cx + 21, t + 21) + thin(cx - 21, t + 21, cx + 21, t - 21)
def person(x, y, d, shirt, name, hx, hy):  # seen from the side, both hands at hx, hy; d = 1 looks right
    b = rect(x - 24, y, 48, 110, shirt, 18) + rect(x - 22, y + 105, 20, 100, '#4b5162', 8) + rect(x + 2, y + 105, 20, 100, '#4b5162', 8)
    b += circ(x, y - 34, 32, '#b97a4f') + path(f'M{x - 32},{y - 34} Q{x - 30},{y - 72} {x},{y - 70} Q{x + 30},{y - 72} {x + 32},{y - 34} Q{x},{y - 56} {x - 32},{y - 34} Z', INK) + f'<circle cx="{x + d * 15}" cy="{y - 30}" r="4" fill="{INK}"/>'
    for dy in (-30, 30): b += eline([(x, y + 22), (hx, hy + dy)], INK, 21) + eline([(x, y + 22), (hx, hy + dy)], '#b97a4f', 14)
    return b + lab(x, y - 84, name, 32, TEAL)
def ropes(x1, x2, y1, y2, rib): return f'<rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" rx="26" fill="none" stroke="{INK}" stroke-width="17"/><rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" rx="26" fill="none" stroke="#d9b36a" stroke-width="11"/>' + poly([(rib - 9, y1 - 6), (rib + 9, y1 - 6), (rib + 16, y1 + 44), (rib, y1 + 30), (rib - 16, y1 + 44)], '#e0417a')

# ---------- the opening ----------
def hook(): return head('Two new batteries in a torch') + g(torch(130, 290, [1, -1], 'dark', 150, False)) + lab(690, 180, '?', 110, TEAL) + lab(290, 410, 'The bumps are touching.', 30) + point(290, 375, 290, 320) + foot('What will the light do?', TEAL)
def summary():
    b = g(torch(110, 180, [1, 1], 'bright', 130)) + g(torch(110, 430, [1, -1], 'dark', 130))
    return b + lab(260, 76, 'Both face the same way', 30) + lab(260, 326, 'The bumps are touching', 30)
def intro1(): return head('One battery, one strip of foil, one bulb') + g(table(0, 0, [1], ['dull'], 130), 180, 200, 1.9)

# ---------- the cards ----------
def e0_0(): return head('An AA battery') + g(bat(0, 0, 1, 150, 62, '1.5 V'), 400, 260, 3) + lab(120, 430, 'flat end|minus (−)', 30) + lab(680, 430, 'bump|plus (+)', 30) + point(120, 398, 165, 318) + point(680, 398, 642, 300)
def e0_1():
    one = wire([(150, 400), (90, 400), (90, 230), (183, 230)]) + row(150, 400, [1])[0] + bulb(200, 180)
    return one + loop(590, 180, [1], ['dull'], 250, 220, el=False, push=False) + lab(200, 75, 'One wire', 32) + lab(590, 75, 'Two wires: a full loop', 32) + lab(200, 500, 'dark', 32, RED) + lab(590, 500, 'the bulb lights up', 32, TEAL) + thin(390, 90, 390, 520, GREY, 4)
def e0_2(): return lab(200, 80, 'As it looks', 32) + lab(600, 80, 'With signs', 32) + loop(200, 200, [1], ['dull'], 260, 220, el=False, push=False) + g(sign_loop(0, 0, 260, 220), 600, 310, -1).replace('scale(-1)', 'scale(-1 1)') + lab(600, 265, 'bulb', 28) + lab(600, 480, 'battery', 28) + lab(200, 480, 'battery', 28) + lab(400, 560, 'The long line is plus and the short line is minus.', 28)
def bigbulb(line_=False):  # a torch bulb much enlarged, middle of the glass at 400, 200
    b = circ(400, 205, 140, '#eef3fa') + rect(340, 325, 120, 120, GREY, 8) + ''.join(thin(344, y, 456, y, '#7b8294', 3) for y in (350, 375, 400, 425)) + rect(360, 445, 80, 22, '#4b5162', 4) + rect(384, 467, 32, 34, GREY, 5)
    b += eline([(352, 335), (345, 190)], '#4b5162', 8) + eline([(400, 480), (400, 400), (448, 335), (455, 190)], '#4b5162', 8)
    f = [(345 + i * 11, 190 - (22 if i % 2 else 0)) for i in range(11)]
    b += eline(f, '#d9760b', 6)
    if line_: p = [(190, 385), (352, 385), (352, 335), (345, 190)] + f + [(455, 190), (448, 335), (400, 400), (400, 545), (560, 545)]; b += eline(p, GREEN, 13) + tri(250, 385, 0, GREEN, 24) + tri(345, 260, -92, GREEN, 24) + tri(452, 270, 90, GREEN, 24) + tri(540, 545, 0, GREEN, 24)
    return b
def e1_0():
    L = [(130, 110, 'glass', 210, 110, 262, 140), (660, 150, 'filament', 585, 145, 468, 172), (670, 270, 'two stiff wires', 560, 262, 462, 262), (160, 385, 'metal side', 240, 378, 334, 378), (645, 432, 'ring (lets no|electricity through)', 510, 452, 446, 456), (200, 520, 'metal tip', 275, 510, 376, 490)]
    return bigbulb() + ''.join(lab(x, y, s, 28) + point(a, b, c, d) for x, y, s, a, b, c, d in L)
def e1_1(): return bigbulb(True) + lab(105, 345, 'in at the|metal side', 28, GREEN) + lab(670, 190, 'through the|filament', 28, GREEN) + lab(660, 500, 'out at the tip', 28, GREEN)
def metal(x, y, w, h, cols, rows, el, arr=True):
    b = rect(x, y, w, h, '#f6d9bd', 30); dx, dy = w / cols, h / rows
    for i in range(cols):
        for j in range(rows): b += circ(x + dx * (i + .5), y + dy * (j + .5), 24, '#ee9f5e')
    return b + ''.join(minus(px, py, 13) + (arrow(px + 17 * math.cos(a), py + 17 * math.sin(a), px + 46 * math.cos(a), py + 46 * math.sin(a), BLUE, 5, 11) if arr else '') for px, py, a in el)
def e2_0():
    E = [(130, 232, -.5), (250, 205, .9), (340, 335, 2.6), (447, 262, -1.2), (558, 232, 2.8), (640, 340, -.9), (160, 332, .5), (448, 385, -2.0), (650, 200, 1.9), (545, 332, .6)]
    return head('Inside a wire, with no battery') + metal(50, 125, 700, 300, 7, 3, E) + circ(150, 490, 22, '#ee9f5e') + lab(190, 500, 'an atom', 28, a='start') + minus(440, 490, 15) + lab(470, 500, 'a free electron', 28, a='start')
def e2_1(): return head('The battery pushes the electrons round') + g(loop(0, 0, [1], ['dull'], 300, 170), 400, 185, 1.45) + lab(305, 545, 'out at minus', 28, TEAL) + lab(520, 545, 'in at plus', 28, TEAL)
def e2_2(): return head('A gap in the loop') + g(loop(0, 0, [1], ['dark'], 300, 170, gap=True), 400, 185, 1.45) + lab(695, 370, 'gap', 32, RED) + point(665, 360, 636, 360) + foot('Nothing moves, and the bulb is dark.')
def e3_0(): return head('The push is written on the label') + g(bat(0, 0, 1, 150, 62, '1.5 V'), 400, 270, 3.2) + lab(400, 480, '1.5 volts', 40, TEAL) + point(400, 440, 400, 320)
def standing(x, yb, w, h, s, name): return rect(x - w * .17, yb - h - 14, w * .34, 16, GREY, 3) + rect(x - w / 2, yb - h, w, h, '#7cc8bb', 10) + f'<rect x="{x - w / 2 + 2}" y="{yb - 22}" width="{w - 4}" height="20" fill="#4b5162"/>' + lab(x, yb - h / 2 + 10, s, 30) + lab(x, yb - h + 36, '+', 34) + lab(x, yb + 42, name, 30)
def e3_1(): return head('Thin or fat, the push is the same') + standing(260, 490, 84, 293, '1.5 V', 'AA') + standing(520, 490, 197, 357, '1.5 V', 'D')
def e4_0():
    b = ''
    for k, (n, v) in enumerate(((1, '1.5 volts'), (2, '3 volts'), (3, '4.5 volts'))): b += row(45, 175 + k * 155, [1] * n, 152, 58, '1.5 V', True, 46)[0] + lab(660, 186 + k * 155, v, 38, TEAL)
    return head('Every arrow points the same way') + b
def pair(a, b, la, lb, ta=None, tb=None): return lab(205, 75, la, 30) + lab(595, 75, lb, 30) + a + b + (lab(205, 510, ta, 32, TEAL) if ta else '') + (lab(595, 510, tb, 32, TEAL) if tb else '')
def e4_1(): return pair(loop(205, 190, [1], ['dull'], 250, 230), loop(595, 190, [1, 1], ['bright'], 270, 230), 'One battery', 'Two batteries', 'dull orange', 'bright')
def e5_0(): return head('The bumps are touching') + g(loop(0, 0, [1, -1], ['dark'], 320, 180, el=False, L=110), 400, 180, 1.5) + lab(215, 545, '1.5 volts this way', 28, BLUE) + lab(590, 545, '1.5 volts that way', 28, RED)
def e5_1(): return head('The middle one pushes against the other two') + g(loop(0, 0, [1, -1, 1], ['dull'], 400, 180, L=100), 400, 180, 1.45) + foot('2 batteries take away 1 is 1 battery.', TEAL)
def remote(x, y, s=1, names=True):  # two batteries next to each other with a strip at the right end
    b = rect(-250, -130, 500, 260, '#5b6175', 30) + rect(-215, -100, 430, 200, '#e9ebf1', 12)
    b += bat(0, -48, 1, 320, 74) + bat(0, 48, -1, 320, 74) + rect(184, -84, 20, 168, '#d9b36a', 4) + rect(-206, -74, 18, 52, '#d9b36a', 4) + rect(-206, 22, 18, 52, '#d9b36a', 4)
    return g(b, x, y, s)
def e5_2():
    b = head('Inside a remote') + remote(400, 280, 1.25)
    b += arrow(310, 340, 490, 340, BLUE, 9, 20) + arrow(490, 220, 310, 220, BLUE, 9, 20)
    return b + lab(400, 500, 'The metal strip on the right joins plus to minus.', 28) + foot('Blue arrows: the way the electrons go.', BLUE)
def e6_0():
    def w(y, n):
        b = rect(60, y, 680, 120, '#f6d9bd', 24) + dashed([(330, y - 20), (330, y + 140)], RED, 6)
        return b + ''.join(minus(355 + 105 * i, y + 26 + j * 34, 13) + arrow(373 + 105 * i, y + 26 + j * 34, 418 + 105 * i, y + 26 + j * 34, BLUE, 5, 11) for i in range(n // 3) for j in range(3))
    return head('One second later: how many crossed the line?') + w(110, 3) + w(330, 9) + lab(400, 290, '3 electrons: a small current', 30, TEAL) + lab(400, 512, '9 electrons: a current three times as large', 30, TEAL)
def e7_0():
    def one(x, on):
        t, bo = 200, 420; l, r = x - 135, x + 135; down = [(x, t + 72), (x, t + 88), (r, t + 88), (r, t + 120)]
        ps = [[(x - 50, bo), (l, bo), (l, t + 50), (x - 17, t + 50)]] + ([down + [(r, bo), (x + 59, bo)]] if on else [down, [(r, t + 170), (r, bo), (x + 59, bo)]])
        b = ''.join(wire(p) + dots(p) for p in ps) + bat(x, bo, 1, 100, 46) + bulb(x, t, 'dull' if on else 'dark')
        return b + (arrow(l - 26, 385, l - 26, 300, INK, 6, 15) + arrow(r + 26, 300, r + 26, 385, INK, 6, 15) + arrow(x + 34, 375, x - 34, 375, BLUE, 7, 15) if on else wire([(r, t + 170), (r + 38, t + 130)]))
    return lab(205, 75, 'Switch open', 30) + lab(595, 75, 'Switch closed', 30) + one(205, False) + one(595, True) + lab(205, 510, 'the loop is full of|electrons that wait', 28) + lab(595, 510, 'all of them start|at the same moment', 28, TEAL)
def e7_1():
    def m(y, dx): return ''.join(circ(150 + dx + i * 54, y, 27, c) for i, c in enumerate(('#e0417a', '#4aa3df', '#7ab648', '#f6c744', '#9b6bd3') * 2)) + thin(60, y + 31, 740, y + 31, '#8a5a2b', 8)
    b = head('Ten marbles in a row') + m(180, 0) + m(400, 36) + dashed([(663, 120), (663, 460)], RED, 5)
    b += rect(20, 382, 130, 36, '#b97a4f', 18) + lab(80, 360, 'push', 28) + lab(400, 255, 'before', 28) + lab(400, 475, 'after a small push', 28)
    return b + lab(400, 545, 'The first and the last have moved equally far.', 28, TEAL)
def e8_0():
    E = [(160, 170, 0), (290, 222, 0), (430, 170, 0), (560, 222, 0), (665, 170, 0), (160, 275, 0), (430, 275, 0), (600, 275, 0)]
    b = metal(50, 92, 700, 210, 5, 2, []) + ''.join(minus(x, y, 13) + arrow(x + 16, y, x + 42, y, BLUE, 5, 11) for x, y in ((115, 198), (255, 198), (395, 198), (535, 198), (675, 198), (170, 125), (450, 125), (590, 270), (310, 270)))
    y = 430
    b += f'<rect x="40" y="{y - 52}" width="720" height="104" rx="52" fill="#ffd58a"/>' + rect(50, y - 32, 700, 64, '#ff9d3c', 30)
    for i in range(5):
        x = 120 + i * 140; b += circ(x, y, 24, '#ffe9a0') + ''.join(path(f'M{x + s * 30},{y - 16} q{s * 8},16 0,32', w=4, col=RED) for s in (-1, 1)) + minus(x - 50, y, 13)
    return lab(400, 62, 'Thick copper wire: plenty of room', 30) + b + lab(400, 360, 'Thin filament: a tight squeeze', 30) + lab(400, 530, 'The atoms get hit hard. They shake and get hot.', 28, RED) + lab(400, 575, 'orange: atoms, blue: electrons', 26)
def e9_0():
    b = ''
    for k, s in enumerate(('bigger|push', 'more|current', 'hotter|filament', 'brighter|light')): x = 105 + k * 197; b += box(x - 80, 330, 160, 110) + lab(x, 378, s, 28) + (arrow(x + 84, 385, x + 114, 385, TEAL, 8, 16) if k < 3 else '')
    b += row(25, 240, [1, 1], 74, 40)[0] + rect(235, 205, 134, 70, '#f6d9bd', 16) + ''.join(electron(252 + i * 20, 223 + j * 17, 7) for i in range(6) for j in range(3))
    fl = [(445 + i * 15, 240 - (30 if i % 2 else 0)) for i in range(9)]
    return head('Why two batteries make it brighter') + b + eline(fl, '#ffd58a', 22) + eline(fl, '#e8501a', 8) + bulb(696, 200, 'bright')
def e9_1():
    b = ''
    for k, (c, h, s) in enumerate((('#8f1d12', '#eadcd8', 'dark red'), ('#e0601a', '#f9c48a', 'orange'), ('#f5b800', '#ffe27a', 'yellow'), ('#ffffff', '#ffef8f', 'nearly white'))):
        x = 110 + k * 193; fl = [(x - 48 + i * 12, 265 - (26 if i % 2 else 0)) for i in range(9)]
        b += circ(x, 250, 78, h) + eline(fl, INK if k == 3 else c, 13 if k == 3 else 9) + eline(fl, c, 8) + rect(x - 30, 322, 60, 54, GREY, 6) + lab(x, 425, s, 28)
    return head('The hotter the filament, the whiter the light') + b + arrow(60, 480, 740, 480, RED, 9, 22) + lab(90, 530, 'less hot', 28, RED, 'start') + lab(710, 530, 'over 2,000 °C', 28, RED, 'end')
def e10_0():
    def f(y, w, c, gap=False):
        b = rect(60, y - 18, 240, 36, c, 6) + rect(500, y - 18, 240, 36, c, 6)
        if gap: return b + poly([(300, y - 18), (375, y - 5), (370, y + 7), (300, y + 18)], c) + poly([(500, y - 18), (428, y - 6), (432, y + 6), (500, y + 18)], c)
        return poly([(298, y - 18), (380, y - w), (420, y - w), (502, y - 18), (502, y + 18), (420, y + w), (380, y + w), (298, y + 18)], c) + b.replace('class="o"', 'class="o"') + f'<polygon points="290,{y - 15} 380,{y - w + 3} 420,{y - w + 3} 510,{y - 15} 510,{y + 15} 420,{y + w - 3} 380,{y + w - 3} 290,{y + 15}" fill="{c}"/>'
    b = f(145, 13, '#e8803a') + f'<circle cx="400" cy="305" r="52" fill="#ffe14a"/>' + f(305, 8, '#f2a33a') + f(465, 0, '#9aa0ae', True)
    return head('A filament, drawn very large') + b + lab(400, 205, 'One place is a little thinner.', 28) + lab(400, 388, 'It gets the hottest, and gets thinner still.', 28, RED) + lab(400, 530, 'It melts through. Now there is a gap.', 28)
def e10_1():
    b = ''
    for k, (n, l, s) in enumerate(((1, 'dull', 'dull orange'), (2, 'bright', 'bright'), (3, 'burnt', 'burnt out'))): x = 130 + k * 265; b += loop(x, 210, [1] * n, [l], 206, 200, el=False, push=False, L=58) + lab(x, 490, s, 30, RED if k == 2 else TEAL) + lab(x, 90, ('1 battery', '2 batteries', '3 batteries')[k], 30)
    return b + foot('The bulb is marked 2.5 V.')
def e11_0(): return head('Never do this') + ''.join(heat(x, 165) for x in (200, 300, 400, 500, 600)) + eline([(250, 400), (130, 400), (130, 200), (670, 200), (670, 400), (550, 400)], INK, 19) + eline([(250, 400), (130, 400), (130, 200), (670, 200), (670, 400), (550, 400)], '#f0532d', 13) + bat(400, 400, 1, 300, 110) + cross(400, 300, 62) + foot('Nothing holds the current back. It all gets hot.', RED)
def tube(x, y, ok):
    b = rect(x - 130, y - 42, 260, 84, '#eef6fb', 20) + rect(x - 165, y - 48, 60, 96, GREY, 8) + rect(x + 105, y - 48, 60, 96, GREY, 8)
    return b + (eline([(x - 105, y), (x + 105, y)], '#8a5a2b', 7) if ok else eline([(x - 105, y), (x - 40, y), (x - 28, y + 12)], '#8a5a2b', 7) + eline([(x + 105, y), (x + 34, y), (x + 24, y + 11)], '#8a5a2b', 7))
def e12_0(): return lab(400, 70, 'A good fuse', 32) + tube(400, 160, True) + lab(400, 262, 'The thin wire goes all the way across.', 28) + thin(80, 300, 720, 300, GREY, 4) + lab(400, 360, 'After the current got too large', 32) + tube(400, 450, False) + lab(400, 552, 'The wire has melted. The loop has a gap.', 28, RED)
def breakers(hi=3):
    b = rect(70, 130, 660, 300, '#dfe3ec', 20)
    for k in range(6): x = 130 + k * 108; on = k != hi; b += rect(x - 38, 170, 76, 220, '#fffef8', 8) + rect(x - 16, 215 if on else 280, 32, 65, '#2e8b57' if on else RED, 6) + lab(x, 205 if on else 375, 'on' if on else 'off', 26, GREEN if on else RED)
    return b
def e12_1(): return head('Circuit breakers in a house') + breakers() + foot('The fourth one has switched itself off.', RED)
def e13_0(): return pair(loop(200, 190, [1, 1], ['bright'], 260, 230), loop(595, 190, [1, 1], ['dull', 'dull'], 290, 230), 'One bulb', 'Two bulbs in a row', 'bright', 'both dull')
def e13_1():
    b = ''
    for k, (l, s) in enumerate((('bright', 'bright'), ('dull', 'both dull'), ('faint', 'very dim or dark'))): b += g(loop(0, 0, [1, 1], [l] * (k + 1), 290, 132, el=False, push=False, L=90), 290, 88 + k * 190, .74) + lab(570, 130 + k * 190, ('1 bulb', '2 bulbs', '3 bulbs')[k], 30, a='middle') + lab(570, 170 + k * 190, s, 30, TEAL)
    return b
def e14_0(): return head('The same current everywhere') + g(loop(0, 0, [1, 1], ['dull', 'dull'], 380, 210, arrows=False, meters='0.2 A'), 400, 175, 1.3) 
def e14_1():
    def ring(x, y, r, n): return circ(x, y, r, '#fff6e0') + circ(x, y, r - 12, GREY) + circ(x, y, 10, '#fff') + ''.join(poly([(x + r * math.cos(a) - 5, y + r * math.sin(a) - 5), (x + r * math.cos(a) + 5, y + r * math.sin(a) - 5), (x + r * math.cos(a), y + r * math.sin(a) + 5)], INK) for a in (2 * math.pi * k / n for k in range(n)))
    b = circ(570, 300, 185, '#fff6e0') + ''.join(thin(570, 300, 570 + 182 * math.cos(a), 300 + 182 * math.sin(a), '#a5aabb', 2) for a in (math.pi * k / 9 for k in range(18)))
    b += ring(230, 330, 90, 24) + ring(570, 300, 48, 13)
    t, bo = [(222, 240), (566, 252)], [(576, 348), (240, 420)]
    for p in (t, bo): b += eline(p, INK, 12) + ''.join(f'<circle cx="{along(p, d)[0]:.1f}" cy="{along(p, d)[1]:.1f}" r="4" fill="#fff"/>' for d in range(8, int(length(p)), 20))
    b += eline([(230, 330), (285, 445)], INK, 12) + rect(255, 442, 70, 18, '#4b5162', 4) + arrow(330, 220, 440, 224, TEAL, 8, 18).replace('220', '214') + arrow(470, 412, 360, 436, TEAL, 8, 18)
    return head('The chain of a bicycle') + b + lab(130, 520, 'pedal', 28) + point(175, 508, 246, 466) + lab(570, 545, 'back wheel', 28) + lab(330, 195, 'chain', 28)
def e15_0(): return pair(loop(200, 190, [1], ['dull'], 250, 230), loop(595, 190, [1, 1], ['dull', 'dull'], 290, 230), '1 battery, 1 bulb', '2 batteries, 2 bulbs', '1.5 volts', '1.5 volts for each bulb')
def mini(x, y, looks, s=.62): n = len(looks); return ''.join(g(bulb(0, 0, l), x + (i - (n - 1) / 2) * 60, y, s) for i, l in enumerate(looks))
def e15_1():
    T = {(1, 1): ('dull', '1'), (1, 2): ('faint', '½'), (1, 3): ('dark', '⅓'), (2, 1): ('bright', '2'), (2, 2): ('dull', '1'), (2, 3): ('faint', '⅔'), (3, 1): ('burnt', '3'), (3, 2): ('medium', '1½'), (3, 3): ('dull', '1')}
    b = ''.join(lab(248 + c * 215, 50, ('1 bulb', '2 bulbs', '3 bulbs')[c], 28) for c in range(3))
    dim = 'very dim|or dark'; W = {'dull': 'dull', 'faint': dim, 'dark': dim, 'bright': 'bright', 'burnt': 'burns out', 'medium': 'medium'}
    for r in range(3):
        y = 75 + r * 172; b += lab(78, y + 75, ('1|battery', '2|batteries', '3|batteries')[r], 27)
        for c in range(3): l, v = T[(r + 1, c + 1)]; x = 145 + c * 215; b += box(x, y, 205, 160, '#e6f4ec' if v == '1' else '#fffdf6') + mini(x + 102, y + (40 if W[l] == dim else 54), [l] * (c + 1), .6) + lab(x + 102, y + (118 if W[l] == dim else 146), f'{v}: {W[l]}', 26, TEAL if v == '1' else INK)
    return b
def e15_2(): return head('Four batteries, one facing against the others') + g(loop(0, 0, [1, -1, 1, 1], ['dull', 'dull'], 460, 180, L=88), 400, 185, 1.35) + foot('3 take away 1 is 2. Two bulbs share it: 1 for each.', TEAL)
def level(x, y, full, w=120, h=250): return rect(x - 18, y - 14, 36, 16, GREY, 3) + rect(x - w / 2, y, w, h, '#fffef8', 12) + f'<rect x="{x - w / 2 + 4}" y="{y + 4 + (h - 8) * (1 - full):.0f}" width="{w - 8}" height="{(h - 8) * full:.0f}" fill="#86c98a" rx="8"/>'
def e16_0(): return head('Five hours later') + level(170, 140, .12) + level(520, 140, .99) + bulb(325, 240, 'dull') + clock(680, 260, 68) + lab(170, 440, 'nearly empty', 28, RED) + lab(520, 440, 'nearly full', 28, TEAL) + lab(325, 360, 'torch bulb', 28) + lab(680, 365, 'wall clock', 28) + lab(400, 540, 'Green: chemicals that can still push', 28, GREEN)
def e16_1():
    b = wire([(240, 330), (180, 330), (180, 210), (383, 210)]) + wire([(400, 232), (400, 248), (620, 248), (620, 330), (560, 330)]) + wire([(300, 330), (240, 330), (240, 450), (300, 450)]) + wire([(500, 330), (560, 330), (560, 450), (500, 450)])
    b += ''.join(dots(p) for p in ([(240, 330), (180, 330), (180, 210), (383, 210)], [(400, 248), (620, 248), (620, 330), (560, 330)], [(300, 450), (240, 450), (240, 330)], [(560, 330), (560, 450), (500, 450)])) + bat(400, 330, 1, 200, 76, '1.5 V') + bat(400, 450, 1, 200, 76, '1.5 V') + bulb(400, 160, 'dull')
    return head('Two batteries side by side') + b + lab(120, 395, 'both|flat ends', 28) + lab(690, 395, 'both|bumps', 28) + foot('Only to look at. Don\'t build this one.', RED)
def nine():
    b = rect(130, 150, 540, 330, '#5b6175', 20) + rect(155, 175, 490, 280, '#e9ebf1', 10) + circ(200, 128, 32, GREY) + circ(200, 128, 15, '#4b5162') + circ(600, 128, 24, GREY) + lab(140, 138, '−', 36) + lab(652, 138, '+', 36)
    for k in range(6): x = 200 + k * 80; d = k % 2; b += rect(x - 9, 198 if d else 418, 18, 14, GREY, 2) + rect(x - 30, 210, 60, 208, '#7cc8bb', 8) + lab(x, 252 if d else 402, '+', 34) + lab(x, 402 if d else 252, '−', 34) + g(lab(0, 9, '1.5 V', 27), x, 315, 1, -90)
    b += rect(193, 160, 14, 50, '#d9b36a', 3) + rect(593, 152, 14, 47, '#d9b36a', 3)
    for k in range(5): x = 240 + k * 80; y = 196 if k % 2 else 434; b += rect(x - 56, y - 5 if k % 2 else y - 2, 112, 10, '#d9b36a', 3)
    return b
def e17_0(): return head('Inside a 9 volt battery') + nine() + foot('6 × 1.5 volts = 9 volts', TEAL)
def e17_1():
    b = rect(90, 170, 620, 300, '#4b5162', 14) + rect(150, 130, 60, 42, GREY, 6) + rect(590, 130, 60, 42, GREY, 6) + lab(180, 118, '−', 36) + lab(620, 118, '+', 36)
    for k in range(6): b += rect(112 + k * 97, 200, 90, 245, '#a9d7ee', 6) + lab(157 + k * 97, 335, '2 V', 30)
    return head('Inside a car battery') + b + foot('6 × 2 volts = 12 volts', TEAL)
def e17_2():
    b = circ(690, 110, 48, '#ffd23f') + ''.join(thin(690 + 58 * math.cos(a), 110 + 58 * math.sin(a), 690 + 78 * math.cos(a), 110 + 78 * math.sin(a), '#e8a317', 6) for a in (math.pi * k / 5 for k in range(10)))
    b += rect(70, 190, 660, 330, '#c9ced9', 8) + ''.join(f'<rect x="{82 + i * 64}" y="{201 + j * 52}" width="59" height="47" fill="#27407a" rx="5"/>' for i in range(10) for j in range(6))
    return lab(330, 70, 'A solar panel', 34) + lab(330, 130, 'Each dark square is one solar cell.', 28) + b + foot('60 × half a volt = 30 volts', TEAL)

def e18(ds, l, m, h, f):
    x, W = 400, 420
    b = g(loop(0, 0, ds, [l] * 3, W, 190, arrows=False), x, 180, 1.35)
    return head(h) + b + meter(x - W / 2 * 1.35, 340, None, 34) + lab(x - W / 2 * 1.35 + 105, 350, m, 32, TEAL) + foot(f, TEAL)
def e19_0():
    def one(y, a, l):
        b = rect(140, y - 14, 420, 28, '#4b4f5e', 12) + row(250, y + 120, [1, 1], 90, 44)[0]
        b += foil([(150, y), (90, y), (90, y + 120), (250, y + 120)]) + foil([(a, y), (a, y - 52), (722, y - 52), (722, y + 76), (673, y + 76)]) + bulb(656, y + 18, l) + foil([(656, y + 95), (656, y + 120), (452, y + 120)])
        return b + arrow(165, y + 36, a, y + 36, BLUE, 7, 15) + arrow(a, y + 36, 165, y + 36, BLUE, 7, 15)
    return one(120, 520, 'faint') + one(390, 240, 'bright') + lab(340, 194, 'long way through the lead', 26, BLUE) + lab(385, 436, 'short way', 26, BLUE) + lab(575, 196, 'dim', 30, TEAL) + lab(540, 475, 'bright', 30, TEAL) + thin(40, 290, 760, 290, GREY, 4)
def e19_1():
    def k(x, ang):  # the track runs from 135 to 405 degrees; the electrons use the part up to the finger
        P = lambda a, r=110: (x + r * math.cos(math.radians(a)), 300 + r * math.sin(math.radians(a)))
        arc = lambda a, b_, c, w: eline([P(t) for t in range(a, b_ + 1, 5)], c, w)
        return circ(x, 300, 150, '#e9ebf1') + arc(135, 405, INK, 30) + arc(135, 405, '#6b7080', 22) + arc(135, ang, BLUE, 10) + eline([(x, 300), P(ang)], INK, 17) + eline([(x, 300), P(ang)], '#d9b36a', 11) + circ(x, 300, 24, GREY) + wire([P(135), (P(135)[0], 470)]) + wire([(x, 324), (x, 470)])
    return k(205, 225) + k(595, 365) + lab(205, 100, 'short way', 30) + lab(595, 100, 'long way', 30) + lab(205, 520, 'little resistance', 28, TEAL) + lab(595, 520, 'more resistance', 28, TEAL) + lab(400, 575, 'Dark: the track. Blue: the part the current uses.', 26)
def e20_0():
    b = lab(60, 130, 'Old bulb, 60 watts', 30, a='start') + rect(60, 155, 34, 90, '#ffd23f', 3) + rect(94, 155, 646, 90, '#e2604a', 3) + lab(430, 212, 'heat', 32, '#fff')
    b += lab(60, 350, 'LED bulb, 9 watts', 30, a='start') + rect(60, 375, 34, 90, '#ffd23f', 3) + rect(94, 375, 68, 90, '#e2604a', 3) + lab(185, 430, 'heat', 30, '#b3261e', 'start')
    return head('Where the energy goes') + b + lab(330, 430, 'The yellow part is the light.', 28, a='start') + foot('Equally much light from both', TEAL)
def part(x, y, n, what, strong):
    W, H = 250, 130; l, r, t, bo = x - W / 2, x + W / 2, y, y + H
    b = wire([(x - 32, bo), (l, bo), (l, t), (x - 45, t)]) + wire([(x + 45, t), (r, t), (r, bo), (x + 32, bo)]) + row(x - rowlen([1] * n, 64) / 2, bo, [1] * n, 64, 36)[0]
    if what == 'buzzer':
        b += circ(x, t, 38, '#4b4f5e') + circ(x, t, 9, '#1f2440')
        for k in range(3 if strong else 1): b += path(f'M{x + 46 + k * 15},{t - 48 - k * 8} q{14 + k * 3},{26} 0,{52}'.replace(' 0,52', ' 0,40'), w=5, col=TEAL)
    else:
        b += rect(x - 45, t - 32, 78, 64, '#9aa3b5', 10) + rect(x + 33, t - 6, 20, 12, GREY, 2) + rect(x + 53, t - 34, 12, 68, '#e0417a', 5)
    return b
def e21_0():
    b = ''
    for c, (w, a, z) in enumerate((('buzzer', 'quiet', 'loud'), ('motor', 'slow', 'fast'))):
        for r in range(2): x = 210 + c * 380; y = 150 + r * 250; b += part(x, y, r + 1, w, r) + lab(x, y + 60 + 12, (a, z)[r], 32, TEAL)
    return b + lab(210, 60, 'Buzzer', 32) + lab(590, 60, 'Motor', 32)
def e22_0():
    def one(x, n, lit):
        t, bo, l, r = 250, 420, x - 130, x + 130
        b = wire([(x - 50, bo), (l, bo), (l, t), (x - 14, t), (x - 14, t - 50)]) + wire([(x + 14, t - 50), (x + 14, t), (r, t), (r, bo), (x + 50, bo)]) + resistor(r - 55, t) + row(x - rowlen([1] * n, 90) / 2, bo, [1] * n, 90, 46)[0] + led(x, t - 78, lit)
        return b + lab(x + 62, t + 50, 'resistor', 26)
    return pair(one(205, 1, False), one(595, 2, True), 'One battery: 1.5 volts', 'Two batteries: 3 volts', 'dark', 'the red LED lights up')
def e23_1():
    b = path('M60,190 Q130,130 330,135 L640,130 Q735,135 755,190 Q735,245 640,250 L330,250 Q130,250 60,190 Z', '#4d5a4a') + f'<circle cx="715" cy="175" r="6" fill="#fff"/>' + rect(150, 160, 440, 62, '#f8d9c8', 20) + ''.join(rect(160 + i * 14, 165, 8, 52, '#f2a33a', 1).replace('class="o"', f'stroke="{INK}" stroke-width="1.5"') for i in range(30))
    b += thin(300, 222, 150, 330, INK, 4) + thin(356, 222, 650, 330, INK, 4) + box(130, 330, 540, 160)
    for k in range(4): x = 205 + k * 130; b += rect(x - 30, 348, 60, 124, '#f2a33a', 8) + lab(x - 13, 422, '−', 32) + lab(x + 14, 422, '+', 32)
    return head('Flat cells in a row in an electric eel') + b + lab(400, 535, 'Four of the cells, drawn much bigger', 28) + lab(400, 578, '(not to scale)', 26)
def e24_0(): return rect(20, 90, 370, 400, '#1b2145', 16) + rect(410, 90, 370, 400, '#cfeafb', 16) + g(bulb(0, 0, 'medium'), 205, 260, 1.5) + circ(700, 170, 42, '#ffd23f') + g(bulb(0, 0, 'dark').replace('#7b8294" stroke-width="4.5"', '#e0a860" stroke-width="4.5"'), 590, 260, 1.5) + lab(400, 60, 'The same bulb, with the same current', 32) + lab(205, 535, 'At night it dazzles you.', 28) + lab(595, 535, 'By a sunny window|it looks faint.', 28)
def e25_0():
    W = '#6db7e8'
    p = [(70, 180), (340, 180), (340, 420), (70, 420), (70, 180)]
    b = eline(p, INK, 44) + eline(p, W, 36) + rect(135, 395, 140, 50, '#fff6e0', 0).replace('class="o"', '') + thin(135, 398, 135, 442, INK, 4) + thin(275, 398, 275, 442, INK, 4) + eline([(120, 420), (290, 420)], INK, 21) + eline([(120, 420), (290, 420)], W, 13) + circ(205, 180, 46, '#e2604a') + tri(207, 180, 0, '#fff', 24) + tri(340, 300, 90, '#fff', 16) + tri(70, 300, -90, '#fff', 16)
    b += wire([(540, 180), (470, 180), (470, 420), (583, 420)]) + wire([(600, 442), (600, 458), (740, 458), (740, 180), (660, 180)]) + bat(600, 180, -1, 110, 50) + bulb(600, 370, 'dull')
    return b + lab(205, 75, 'Water in pipes', 32) + lab(600, 75, 'A circuit', 32) + lab(205, 262, 'pump', 28) + lab(600, 242, 'battery', 28) + lab(205, 480, 'narrow pipe', 28) + lab(600, 500, 'bulb', 28) + lab(400, 572, 'The arrows show which way the water goes round.', 26)
def hand(x, y, rot, tight):  # a fist around the rope
    return g(rect(-30, 18, 60, 90, '#b97a4f', 14) + ''.join(rect(-34 + k * 17, -26, 17, 50, '#c98a5e', 8) for k in range(4)), x, y, 1, rot)
def e25_1():
    b = f'<ellipse cx="400" cy="300" rx="250" ry="150" fill="none" stroke="{INK}" stroke-width="20"/><ellipse cx="400" cy="300" rx="250" ry="150" fill="none" stroke="#d9b36a" stroke-width="13"/>'
    b += hand(400, 450, 0, 1) + hand(190, 218, 125, 0) + hand(610, 218, -125, 0) + arrow(480, 490, 585, 442, TEAL, 9, 20).replace('490', '488') + arrow(520, 235, 420, 200, TEAL, 9, 20) + arrow(240, 330, 262, 385, TEAL, 9, 20)
    return head('A loop of rope through three pairs of hands') + b + lab(400, 585, 'pulls, like a battery', 28) + lab(98, 430, 'holds lightly,|like a bulb', 28) + lab(702, 430, 'holds lightly,|like a bulb', 28)
def e26_0():
    b = ''
    for k, (p, q, away, s) in enumerate(((plus, plus, 1, 'push each other away'), (minus, minus, 1, 'push each other away'), (plus, minus, 0, 'pull each other'))):
        y = 150 + k * 155; x1, x2 = (225, 335) if away else (160, 400)
        b += p(x1, y, 32) + q(x2, y, 32) + (arrow(x1 - 42, y, x1 - 110, y, RED, 9, 20) + arrow(x2 + 42, y, x2 + 110, y, RED, 9, 20) if away else arrow(x1 + 42, y, x1 + 105, y, TEAL, 9, 20) + arrow(x2 - 42, y, x2 - 105, y, TEAL, 9, 20)) + lab(470, y + 10, s, 28, a='start')
    return head('What electric charge does') + b

# ---------- the steps ----------
def s_e1_0():
    b = g(table(0, 0, [1], ['dull'], 130), 150, 220, 2)
    return head('Loop 1') + b + lab(395, 100, 'tip of the bulb|on the bump', 28) + point(415, 145, 434, 205) + lab(175, 118, 'foil on the|flat end', 28) + point(160, 165, 128, 212) + lab(640, 440, 'foil round the|metal side', 28) + point(590, 408, 510, 290)
SIX = (([1], 1), ([1, 1], 1), ([1, -1], 1), ([1, -1, 1], 1), ([1, 1], 2), ([1, 1, 1], 2))
def s_e1_1():
    b = ''
    for k, (ds, n) in enumerate(SIX):
        x, y = 25 + k % 3 * 255, 80 + k // 3 * 250; w = tablew(ds, 62)
        b += box(x, y, 240, 238) + lab(x + 26, y + 38, str(k + 1), 32, TEAL) + g(table(0, 0, ds, ['dark'] * n, 62), x + 120 - (w - 22) * .29, y + 84, .58) + lab(x + 212, y + 38, '?', 34, RED)
    return lab(400, 50, 'What will the bulbs do?', 32) + b

def s_e1_2(): return ''.join(lab(60, 135 + k * 178, str(k + 1), 32, TEAL) + g(table(0, 0, ds, ['dark'], 92), 130, 105 + k * 178) + lab(660, 125 + k * 178, 'How bright?', 30) for k, ds in enumerate(([1], [1, 1], [1, -1])))
def s_e1_3():
    b = lab(50, 120, '4', 32, TEAL) + g(table(0, 0, [1, -1, 1], ['dark'], 84), 110, 100, .95) + lab(50, 320, '5', 32, TEAL) + g(table(0, 0, [1, 1], ['dark', 'dark'], 60), 100, 290, .92)
    return b + lab(430, 320, '6', 32, TEAL) + g(table(0, 0, [1, 1, 1], ['dark', 'dark'], 60), 475, 290, .92) + lab(400, 560, 'How bright is each bulb?', 30)
def s_e1_4(): return head('Each battery alone, with one bulb') + ''.join(g(table(0, 0, [1], ['dark'], 96), 60 + k * 255, 200, .95) + lab(145 + k * 255, 370, f'battery {k + 1}', 28) + lab(145 + k * 255, 412, '?', 34, RED) for k in range(3))
def s_e1_5():
    R = (('1', '1 battery', '1'), ('2', '2 batteries', '1'), ('3', '1 take away 1', '1'), ('4', '2 take away 1 is 1', '1'), ('5', '2 batteries', '2'), ('6', '3 batteries', '2'))
    b = rect(20, 30, 760, 540, '#fffef8', 8) + lab(65, 75, 'Loop', 27) + lab(265, 75, 'Net push', 27) + lab(480, 75, 'Bulbs', 27) + lab(665, 75, 'For each bulb', 27)
    return b + ''.join(thin(24, 95 + k * 78, 776, 95 + k * 78, INK, 3) + lab(65, 145 + k * 78, n, 30, TEAL) + lab(265, 145 + k * 78, t, 28) + lab(480, 145 + k * 78, c, 30) + lab(665, 145 + k * 78, '1' if n == '4' else '?', 34, TEAL if n == '4' else RED) for k, (n, t, c) in enumerate(R))
def s_e2_0(): return head('Bulb A touches the battery') + g(table(0, 0, [1, 1], ['dark', 'dark'], 105, names='AB'), 110, 190, 1.45) + foot('Which one will be brighter?', TEAL)
def s_e2_1(): return head('Now bulb B touches the battery') + g(table(0, 0, [1, 1], ['dark', 'dark'], 105, names='BA'), 110, 190, 1.45) + foot('Which one is brighter now?', TEAL)
def s_e2_2(): return head('Bulb B is out') + g(table(0, 0, [1, 1], ['dark', 'dark'], 105, names='AB', open_=True), 110, 190, 1.45) + g(lying(0, 0, 'dark'), 560, 510, 1.2) + lab(720, 522, 'B', 40, TEAL) + lab(545, 375, 'gap', 30, RED)
def s_e2_3(): return lab(205, 70, 'First: one battery', 30) + lab(595, 70, 'Then: two batteries', 30) + g(table(0, 0, [1], ['dark', 'dark'], 95), 75, 170, 1.15) + g(table(0, 0, [1, 1], ['dark', 'dark'], 78), 445, 170, 1.02) + lab(200, 470, 'Look in the light,|and then in the dark.', 28) + lab(600, 470, 'What do you see now?', 28) + thin(400, 90, 400, 520, GREY, 4)
def a1loop(look, sw=None):  # two strips; sw: None, 'open' or 'closed' in the lower strip
    b = foil([(330, 200), (430, 200), (430, 330), (520, 330)]) + bat(240, 200, 1, 170, 70)
    lo = [(155, 200), (90, 200), (90, 460)]; hi = [(566, 460), (566, 350)]
    b += foil(lo + [(250, 460)]) + foil([(330, 460)] + hi) if sw else foil(lo + hi)
    if sw == 'closed': b += foil([(235, 448), (345, 448)])
    if sw == 'open': b += foil([(245, 412), (345, 385)])
    return b + g(lying(0, 0, look), 518, 330, 1.5)
def s_a1_0(): return head('Two strips of foil') + a1loop('dull') + lab(560, 145, 'from the bump to the tip', 27) + lab(330, 525, 'from the flat end to the metal side', 27)
def s_a1_1(): return lab(195, 70, 'Open', 32) + lab(600, 70, 'Closed', 32) + g(a1loop('dark', 'open'), 5, 110, .56) + g(a1loop('dull', 'closed'), 400, 110, .56) + lab(195, 470, 'The gap stops everything.', 27, RED) + lab(600, 470, 'The foil covers the gap.', 27, TEAL) + thin(395, 90, 395, 500, GREY, 4)

def planned(n, title):  # minus on the left, so the electrons go up the left side, through the bulb and down the right side
    l, r, t, bo = 230, 590, 190, 410; k = (n - 1) * 15 + 12
    b = paper(660, 450) + eline([(400 - k + 4, bo), (l, bo), (l, t), (380, t)], INK, 5) + eline([(440, t), (r, t), (r, 272)], INK, 5) + eline([(r, 328), (r, bo), (400 + k, bo)], INK, 5) + eline([(r, 328), (r + 36, 278)], INK, 5) + f'<circle cx="{r}" cy="272" r="6" fill="{INK}"/><circle cx="{r}" cy="328" r="6" fill="{INK}"/>'
    for i in range(n): x = 400 + i * 30 - (n - 1) * 15; b += thin(x - 8, bo - 15, x - 8, bo + 15, INK, 10) + thin(x + 7, bo - 30, x + 7, bo + 30, INK, 5)
    b += circ(410, t, 30, '#fff') + thin(389, t - 21, 431, t + 21) + thin(389, t + 21, 431, t - 21)
    b += lab(400 - k - 26, bo - 20, '−', 34) + lab(400 + k + 28, bo - 20, '+', 34) + lab(410, 145, 'bulb', 28) + lab(400, 475, 'battery' if n == 1 else 'two batteries', 28) + lab(r + 14, 365, 'switch', 27, a='start') + arrow(l - 28, 380, l - 28, 250, BLUE, 7, 17) + arrow(250, t + 32, 350, t + 32, BLUE, 7, 17) + lab(400, 275, 'the way the electrons|go when the switch|is closed', 27, BLUE)
    return head(title) + b
def s_a1_2(): return planned(1, 'Your drawing')
def rope(head_, foot_, pa, pb, tight=False, still=False, slow=''):
    b = person(130, 230, 1, '#4aa3df', 'A', 235, 300) + person(670, 230, -1, '#7ab648', 'B', 565, 300) + ropes(235, 565, 250, 360, 400)
    b += ''.join(circ(x, y, 17, '#c98a5e') for x in (235, 565) for y in (275, 335))
    return head(head_) + b + pa + pb + lab(400, 545, foot_, 28, TEAL)
UP = lambda x, col=BLUE, n=70: arrow(x, 340, x, 340 - n, col, 9, 19)
DN = lambda x, col=BLUE, n=70: arrow(x, 270, x, 270 + n, col, 9, 19)
def s_a2_0(): return rope('A pulls, and B lets it slide', 'The pink ribbon shows when one round is done.', UP(285), lab(385, 180, 'loose hands', 27) + point(472, 180, 545, 262))
def s_a2_1(): return rope('A pulls, and B holds it back', 'Where does the rope go slower?', UP(285), lab(380, 180, 'closed hands', 27) + point(475, 180, 545, 262) + circ(565, 275, 22, '#b97a4f') + circ(565, 335, 22, '#b97a4f'))
def s_a2_2(): return rope('Both pull the same way round', 'Is the ribbon faster now?', UP(285), DN(515))
def s_a2_3(): return rope('They pull opposite ways', 'What does the ribbon do?', UP(285), UP(515, RED))
def s_a3_0(): return head('The back of a remote') + remote(400, 290, 1.3) + lab(400, 510, 'Two batteries, facing opposite ways', 28) + lab(400, 560, 'The metal strip on the right joins them.', 28, TEAL)
def s_a3_1():
    b = rect(50, 110, 700, 400, '#fffef8', 8) + ''.join(thin(54, y, 746, y, INK, 3) for y in (210, 310, 410)) + thin(330, 114, 330, 506, INK, 3) + thin(540, 114, 540, 506, INK, 3)
    for y, r in ((172, ('Thing', 'Batteries', 'Volts')), (272, ('TV remote', '2', '3')), (372, ('wall clock', '1', '1.5')), (472, ('big torch', '4', '6'))): b += ''.join(lab(x, y, s, 30 if y > 180 else 28, TEAL if y > 180 and x > 200 else INK) for x, s in zip((190, 435, 645), r))
    return head('Batteries × 1.5 = volts') + b
def s_a3_2(): return head('The same kind of battery, after five hours') + level(150, 150, .12, 100, 220) + g(torch(0, 0, [1, 1], 'dull', 60, False), 250, 250, .66) + level(520, 150, .99, 100, 220) + clock(670, 250, 64) + lab(230, 430, 'torch: nearly empty', 28, RED) + lab(595, 430, 'clock: nearly full', 28, TEAL) + lab(400, 530, 'Green: chemicals that can still push', 28, GREEN)
def s_a4(bright):
    n = 4 if bright else 8
    b = rect(0, 0, 800, 600, '#cfeafb' if bright else '#1b2145', 0) + rect(-10, 440, 820, 170, '#b98a5a', 0)
    if bright: b += circ(700, 90, 46, '#ffd23f')
    b += rect(372, 340, 56, 100, '#e2604a', 8) + poly([(372, 340), (428, 340), (452, 300), (348, 300)], '#c9ced9') + ''.join(rect(290, 288 - k * 11, 220, 9, '#fffef8', 2).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for k in range(n))
    c = INK if bright else '#fff6e0'
    return b + lab(400, 70, 'A bright room' if bright else 'A dim room', 34, c) + lab(640, 250, f'{n} sheets', 30, c) + lab(190, 400, 'torch', 28, c) + point(230, 392, 365, 392).replace(INK, c) + lab(400, 540, 'Here 4 sheets hide the light.' if bright else 'Here it takes 8 sheets to hide the light.', 28)
def s_a4_2():
    b = rect(130, 110, 540, 390, '#fffef8', 8) + thin(400, 114, 400, 496, INK, 3) + thin(134, 190, 666, 190, INK, 3) + lab(265, 162, 'dim room', 30) + lab(535, 162, 'bright room', 30)
    return head('How many sheets?') + b + ''.join(lab(265, 250 + k * 90, x, 38, TEAL) + lab(535, 250 + k * 90, y, 38, TEAL) for k, (x, y) in enumerate((('8', '4'), ('8', '5'), ('7', '4')))) + foot('This is only an example.')
def s_a5_0(): return head('One battery faces the wrong way') + g(torch(0, 0, [1, -1], 'dark', 150), 110, 300, 1.15) + lab(400, 480, 'What will the light do?', 30, TEAL)
def s_a5_1():
    b = g(torch(0, 0, [1, 1], 'bright', 150, False), 70, 290, 1.1) + rect(200, 198, 70, 18, '#e0417a', 6)
    return head('Where to look') + b + lab(235, 130, 'switch', 28) + point(235, 142, 235, 190) + lab(480, 130, 'bulb', 28) + point(480, 142, 470, 242) + lab(250, 460, 'the ends, and the metal|parts they touch', 28) + point(150, 420, 62, 318) + point(245, 420, 245, 325) + point(330, 420, 410, 318)
def note(title, L): return rect(110, 40, 580, 520, '#fffef8', 8) + lab(400, 100, title, 32) + ''.join(thin(130, 128 + k * 82, 670, 128 + k * 82, '#b9cbe6', 3) + lab(145, 180 + k * 82, s, 28, a='start') for k, s in enumerate(L))
def s_a5_2(): return note('My torch stays dark', ('1. Which way do they face?', '2. Are the metal ends clean?', '3. Is the bulb screwed in?', '4. Does the switch click?', '5. Try new batteries.'))
def s_p1_0(): return planned(2, 'Plan for a lamp')
def s_p1_1():
    w = [1, 1]; body, ex = row(110, 200, w, 150, 64)
    b = foil([(ex + 46, 220), (ex + 46, 420), (420, 420)]) + foil([(330, 420), (60, 420), (60, 200), (110, 200)]) + foil([(312, 408), (438, 408)]) + body + g(lying(0, 0, 'bright'), ex, 200, 1.5)
    return head('Test it on the table first') + b + lab(375, 480, 'foil switch, pressed closed', 28) + lab(240, 130, 'two batteries, facing the same way', 26)
def s_p1_2():
    b = poly([(200, 330), (600, 330), (600, 530), (200, 530)], '#d9a866') + poly([(200, 330), (255, 280), (655, 280), (600, 330)], '#e8c08a') + poly([(600, 330), (655, 280), (655, 480), (600, 530)], '#c08f52')
    b += g(bulb(0, 0, 'bright'), 425, 215, 1.1) + poly([(335, 90), (515, 90), (570, 285), (280, 285)], '#fff3b8').replace('/>', ' fill-opacity=".55"/>') + foil([(250, 420), (330, 420)]) + foil([(375, 420), (450, 420)]) + foil([(318, 400), (392, 382)])
    return b + lab(660, 140, 'paper shade', 28) + point(580, 132, 530, 150) + lab(350, 490, 'foil switch', 28) + lab(150, 200, 'the shade does|not touch|the bulb', 27) + head('The finished lamp').replace('y="50"', 'y="52"')
def s_ch1_0(): return head('The dim light') + g(table(0, 0, [1, 1], ['dull', 'dull'], 105), 130, 190, 1.45) 
def s_ch1_1():
    return head('The bright light') + g(table(0, 0, [1, 1], ['bright', 'dark'], 105, flap=True), 130, 190, 1.45) + lab(655, 500, 'foil across the tip|and the metal side', 27) + point(600, 465, 515, 322)
def s_ch1_2(): return lab(205, 70, 'Dim', 32) + lab(595, 70, 'Bright', 32) + g(table(0, 0, [1], ['dull'], 110), 70, 230, 1.2) + g(table(0, 0, [1, 1], ['bright'], 82), 445, 230, .98) + lab(205, 450, 'one battery', 30, TEAL) + lab(595, 450, 'two batteries', 30, TEAL) + thin(400, 90, 400, 500, GREY, 4)
def s_ch1_3():
    b = paper(700, 440) + thin(400, 90, 400, 520, INK, 3) + loop(225, 210, [1, 1], ['dull', 'dull'], 240, 150, el=False, push=False, L=70) + loop(575, 210, [1, 1], ['bright'], 220, 150, el=False, push=False, L=70)
    return head('Dim and bright') + b + lab(225, 460, '4 sheets', 34, TEAL) + lab(575, 460, '9 sheets', 34, TEAL) + foot('The numbers are only an example.')
TOK = (('Very dim|or dark', 'dark'), ('Dull', 'dull'), ('Medium', 'medium'), ('Bright', 'bright'), ('Burns out', 'burnt'))
def s_g1_0():
    b = ''.join(rect(95 + k * 5, 180 - k * 5, 150, 200, '#4aa3df', 12) for k in range(5)) + lab(180, 275, 'cards,|face down', 26, '#fff') + rect(330, 165, 400, 215, '#fffdf6', 12) + lab(530, 205, 'Helper card', 28, TEAL) + lab(530, 246, 'net push ÷ bulbs', 28) + lab(530, 286, 'less than 1: very dim or dark', 25) + lab(530, 322, '1: dull, 1½: medium', 25) + lab(530, 358, '2: bright', 25)
    return head('Ready to play') + b + ''.join(g(bulb(0, 0, l), 130 + k * 135, 448, .54) + lab(130 + k * 135, 512, s, 25) for k, (s, l) in enumerate(TOK)) + lab(400, 580, 'five tokens for each player', 26, TEAL)
def s_g1_1(): return rect(60, 90, 400, 250, '#fffdf6', 14) + lab(260, 145, 'Loop card', 28, TEAL) + lab(260, 195, '3 batteries, 1 facing|against the others,|and 1 bulb', 29) + lab(260, 410, '2 take away 1 is 1', 32, TEAL) + lab(260, 460, '1 divided by 1 is 1', 32, TEAL) + circ(630, 290, 120, '#fffdf6') + g(bulb(0, 0, 'dull'), 630, 255, 1) + lab(630, 375, 'Dull', 32) + lab(630, 470, 'your token', 28)
def s_g1_2():
    b = rect(120, 90, 560, 430, '#fffef8', 8) + thin(330, 94, 330, 516, INK, 3) + thin(505, 94, 505, 516, INK, 3) + ''.join(thin(124, 165 + k * 88, 676, 165 + k * 88, INK, 3) for k in range(4))
    for k, r in enumerate((('Turn', 'Devika', 'Ashiq'), ('1', '1', '0'), ('2', '1', '1'), ('3', '2', '1'), ('Total', '4', '2'))): b += ''.join(lab(x, 142 + k * 88 - (0 if k == 0 else 4) + (0), s, 30, TEAL if k and x > 250 else INK) for x, s in zip((225, 417, 592), r))
    return head('Score sheet') + b + foot('Only three turns are shown here.')

# ---------- everything you need ----------
def thing(k, x, y):
    if k == 'bulb': return bulb(x, y - 20, 'dark')
    if k == 'battery': return bat(x, y, 1, 120, 50)
    if k == 'foil': return poly([(x - 60, y - 30), (x - 20, y - 42), (x + 15, y - 30), (x + 60, y - 40), (x + 55, y + 32), (x + 10, y + 42), (x - 25, y + 30), (x - 58, y + 38)], FOIL)
    if k == 'tape': return circ(x, y, 42, '#f0dfa8') + circ(x, y, 20, '#fff6e0')
    if k == 'paper': return ''.join(rect(x - 45 + i * 6, y - 48 + i * 6, 76, 92, '#fffef8', 3) for i in range(3))
    if k == 'pencil': return g(rect(-55, -10, 90, 20, '#f6c744', 3) + poly([(35, -10), (62, 0), (35, 10)], '#f3dcb6') + poly([(54, -3), (62, 0), (54, 3)], INK) + rect(-68, -10, 14, 20, '#e0417a', 3), x, y, 1, -25)
    if k == 'torch': return rect(x - 70, y - 18, 85, 36, '#e2604a', 8) + poly([(x + 15, y - 18), (x + 55, y - 38), (x + 55, y + 38), (x + 15, y + 18)], '#c9ced9') + rect(x - 40, y - 26, 26, 9, INK, 3)
    if k == 'rope': return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r in (58, 42, 26) for c, w in ((INK, 14), ('#d9b36a', 9)))
    if k == 'ribbon': return poly([(x - 14, y - 45), (x + 14, y - 45), (x + 24, y + 45), (x, y + 25), (x - 24, y + 45)], '#e0417a')
    if k == 'clock': return clock(x, y, 46)
    if k == 'remote': return rect(x - 28, y - 52, 56, 104, '#4b5162', 12) + ''.join(f'<circle cx="{x - 12 + i * 12}" cy="{y - 28 + j * 18}" r="4.5" fill="#fff"/>' for i in range(3) for j in range(4))
    if k == 'cloth': return poly([(x - 55, y - 35), (x + 50, y - 42), (x + 58, y + 35), (x - 48, y + 42)], '#8fc1ee') + thin(x - 40, y - 20, x + 42, y - 26, '#fff', 4) + thin(x - 36, y + 24, x + 44, y + 18, '#fff', 4)
    if k == 'box': return poly([(x - 55, y - 15), (x + 40, y - 15), (x + 40, y + 45), (x - 55, y + 45)], '#d9a866') + poly([(x - 55, y - 15), (x - 35, y - 40), (x + 60, y - 40), (x + 40, y - 15)], '#e8c08a') + poly([(x + 40, y - 15), (x + 60, y - 40), (x + 60, y + 20), (x + 40, y + 45)], '#c08f52')
    if k == 'scissors': return circ(x - 18, y + 30, 15, '#fff6e0') + circ(x + 18, y + 30, 15, '#fff6e0') + thin(x - 10, y + 17, x + 16, y - 45, INK, 7) + thin(x + 10, y + 17, x - 16, y - 45, INK, 7)
def need(items):
    n = len(items); cols = 3 if n < 7 else 4; rows = -(-n // cols); b = ''
    for i, (k, c, s) in enumerate(items):
        r = i // cols; m = min(cols, n - r * cols); x = 400 + (i % cols - (m - 1) / 2) * (760 / cols); y = 300 - (rows - 1) * 120 + r * 235 - 20
        b += ''.join(thing(k, x + (j - (c - 1) / 2) * (88 if k == 'bulb' else 0), y + ((j - (c - 1) / 2) * 53 if k == 'battery' else 0)) for j in range(c)) + lab(x, y + 112, s, 26 if cols == 3 else 24)
    return b
B, BU, F, TA, PA, PE = lambda n: ('battery', n, f'{n} AA batter' + ('y' if n == 1 else 'ies')), lambda n: ('bulb', n, f'{n} torch bulb' + ('' if n == 1 else 's')), ('foil', 1, 'kitchen foil'), ('tape', 1, 'tape'), ('paper', 1, 'thin white paper'), ('pencil', 1, 'pencil')
P1 = ('paper', 1, 'paper')
NEED = {'e1': (B(3), BU(2), F, TA, PA, PE), 'e2': (B(2), BU(2), F, TA, PA, PE), 'a1': (B(1), BU(1), F, TA, P1, PE), 'a2': (('rope', 1, 'soft rope'), ('ribbon', 1, 'bright ribbon'), ('clock', 1, 'clock'), P1, PE),
        'a3': (('remote', 1, 'a remote'), ('torch', 1, 'a torch'), ('clock', 1, 'a wall clock'), P1, PE), 'a4': (('torch', 1, 'torch or phone'), PA, PE), 'a5': (('torch', 1, 'torch'), B(2), ('cloth', 1, 'dry cloth'), P1, PE),
        'p1': (B(2), BU(1), F, TA, ('box', 1, 'small box'), ('paper', 1, 'thin card'), PE, ('scissors', 1, 'scissors')), 'ch1': (B(2), BU(2), F, TA, PA, PE)}

# ---------- flashcards, things to spot, the story and the roots ----------
def t1():
    b = g(torch(0, 0, [1, 1], 'bright', 150, False), 75, 300, 1.05) + rect(200, 208, 70, 18, '#e0417a', 6)
    return b + lab(235, 130, 'switch', 30) + point(235, 142, 235, 200) + lab(430, 130, 'bulb', 30) + point(440, 142, 455, 256) + lab(230, 450, 'two batteries', 30) + point(200, 415, 160, 340) + point(260, 415, 300, 340)
def t4(): return g(bulb(0, 0, 'dark'), 400, 220, 3.4) + lab(140, 150, 'glass', 30) + point(185, 145, 285, 175) + lab(130, 385, 'metal side', 30) + point(215, 375, 335, 375) + lab(620, 470, 'metal tip', 30) + point(550, 460, 425, 450)
def t5(): return g(bulb(0, 0, 'dull'), 360, 250, 3) + lab(655, 150, 'filament', 32) + point(600, 165, 410, 230)
def t6(): return rect(330, 270, 400, 34, COPPER, 15) + rect(50, 245, 400, 84, '#2f6fb5', 20) + lab(240, 420, 'plastic outside', 32) + point(240, 385, 240, 338) + lab(600, 420, 'copper inside', 32) + point(600, 385, 600, 314)
def t19():
    b = wire([(330, 480), (90, 480), (90, 110), (455, 110), (455, 250), (503, 250)]) + wire([(90, 250), (183, 250)]) + wire([(200, 268), (200, 370), (690, 370), (690, 480), (470, 480)]) + wire([(520, 268), (520, 370)])
    return b + bat(400, 480, 1, 150, 62) + bulb(200, 200, 'dull') + bulb(520, 200, 'dull') + lab(335, 200, 'one|path', 30, TEAL) + lab(665, 200, 'another|path', 30, TEAL) + head('Each bulb has its own path')
def t11(): return g(loop(0, 0, [1], ['dull'], 320, 180, el=False, arrows=False), 400, 190, 1.5) + lab(400, 560, 'push: 1.5 volts', 32, BLUE)
def t16(): b = eline([(60, 260), (740, 260)], '#9aa3b5', 12) + rect(200, 185, 400, 150, '#e8cf9f', 50); return b + ''.join(f'<rect x="{x}" y="189" width="28" height="142" fill="{c}"/>' for x, c in ((275, '#d23c2a'), (335, '#d23c2a'), (395, '#8a5a2b'), (510, '#d4a72c'))) + lab(400, 430, '220 Ω', 44, TEAL) + lab(400, 490, 'This resistor has 220 ohms.', 30)
def t24(): b = rect(60, 210, 560, 130, '#f6c744', 8) + poly([(620, 210), (740, 275), (620, 340)], '#f3dcb6') + rect(60, 250, 600, 48, '#4b4f5e', 2) + poly([(660, 250), (742, 274), (660, 298)], '#4b4f5e'); return head('A pencil cut open') + b + lab(330, 450, 'The dark part is graphite.', 32) + point(330, 410, 330, 308)
def t29(): return bat(140, 300, 1, 190, 80) + arrow(260, 300, 345, 300, TEAL, 12, 26) + g(bulb(0, 0, 'medium'), 430, 265, 1.6) + arrow(530, 240, 625, 175, '#e8a317', 12, 26) + arrow(530, 330, 625, 395, RED, 12, 26) + lab(690, 170, 'light', 34) + lab(690, 425, 'heat', 34) + lab(300, 440, 'energy from|the battery', 30)
def t36():
    b = rect(260, 70, 280, 230, '#4b5162', 18) + rect(285, 95, 230, 110, '#dff0d8', 8) + lab(400, 172, '1.5 V', 54) + circ(400, 250, 26, GREY)
    return b + wire([(310, 300), (310, 350), (180, 350), (180, 450), (270, 450)], INK, 6) + wire([(490, 300), (490, 350), (620, 350), (620, 450), (534, 450)], RED, 6) + bat(400, 450, 1, 250, 96) + lab(400, 560, 'This meter measures volts.', 30)
def t40(): return foil([(480, 320), (480, 470), (35, 470), (35, 300), (75, 300)]) + g(bat(0, 0, 1, 130, 60), 220, 300, 2.3) + g(lying(0, 0, 'dull'), 395, 300, 2.3) + lab(390, 90, 'contact', 34, TEAL) + point(390, 105, 394, 260) + lab(190, 205, 'battery', 30) + lab(700, 490, 'bulb', 30) + lab(258, 525, 'foil, back to the flat end', 28)
def t41(): return head('Three batteries, one facing the wrong way') + row(75, 230, [1, -1, 1], 200, 84, None, True, 56)[0] + lab(400, 350, '2 take away 1 is 1', 32) + arrow(480, 430, 310, 430, BLUE, 16, 34) + lab(400, 510, 'net push: one battery', 32, TEAL)
def t43(): return rect(310, 60, 180, 60, '#b97a4f', 26) + g(bat(0, 0, 1, 130, 56), 400, 270, 1.3, 20) + arrow(560, 210, 560, 400, TEAL, 14, 30) + rect(-10, 500, 820, 120, '#c9b17a', 0) + lab(665, 310, 'gravity', 32, TEAL) + ''.join(thin(x, 150, x, 195, GREY, 6) for x in (360, 400, 440))
def t44(): return head('Two ways to draw the arrows') + loop(400, 170, [1], ['dull'], 320, 240, el=False, push=False, arrows=False) + arrow(210, 400, 210, 250, BLUE, 8, 18) + arrow(590, 380, 590, 230, RED, 8, 18) + lab(110, 300, 'electrons:|minus to|plus', 28, BLUE) + lab(702, 300, 'school|books: plus|to minus', 28, RED)
def t45():
    b = rect(360, 62, 80, 30, GREY, 5) + rect(270, 90, 260, 430, '#7cc8bb', 20) + rect(300, 120, 200, 370, '#4b5162', 10) + rect(340, 130, 120, 330, '#cfd6df', 12) + rect(388, 190, 24, 320, '#d9b36a', 4)
    return b + lab(125, 210, 'dark|chemical', 30) + point(200, 210, 318, 230) + lab(670, 260, 'zinc, in a|grey paste', 30) + point(590, 270, 445, 290) + lab(640, 480, 'metal case', 30) + point(560, 472, 520, 472)
def t46(): return g(table(0, 0, [1], ['dull'], 130), 170, 230, 1.9) + lab(330, 470, 'strip of kitchen foil', 32, TEAL) + point(330, 435, 330, 402)
def sp0(): return head('Two batteries in a TV remote') + remote(400, 300, 1.35) + foot('They face opposite ways.')
def sp2(): return g(bulb(0, 0, 'dark'), 200, 220, 2.6) + rect(150, 295, 100, 50, '#fffdf6', 6) + lab(200, 330, '2.5 V', 30) + g(bat(0, 0, 1, 150, 62, '1.5 V'), 570, 270, 2.2) + lab(200, 500, 'torch bulb', 32) + lab(570, 500, 'AA battery', 32)
def story2():
    b = head('Inside the torch') + row(160, 210, [-1, 1], 220, 92, None, True, 56)[0]
    return b + lab(400, 325, 'flat end to flat end', 30) + eline([(90, 440), (710, 440)], INK, 17) + eline([(90, 440), (710, 440)], '#d9b36a', 11) + poly([(388, 430), (412, 430), (420, 490), (400, 474), (380, 490)], '#d23c2a') + arrow(330, 400, 180, 400, BLUE, 9, 20) + arrow(470, 400, 620, 400, RED, 9, 20) + lab(400, 545, 'The rope: eight people pull at each end.', 30)
def palm(x, d):  # a hand from the side, fingers up, the palm towards the middle
    s = '#b97a4f'
    return g(path('M0,-130 Q0,-152 -18,-152 Q-38,-152 -40,-128 L-46,-20 Q-50,40 -74,80 L-190,190 L-130,250 L-30,130 Q0,90 0,40 Z', s) + eline([(-4, -40), (-4, 30)], '#8f5a36', 4) + path('M-44,10 Q-70,-20 -62,-50 Q-52,-66 -40,-50 L-34,-10 Z', s), x, 0, 1).replace('scale(1)', f'scale({d} 1)')
def roots0(): return g(palm(-3, 1) + palm(3, -1), 400, 200) + arrow(165, 130, 330, 130, BLUE, 13, 28) + arrow(635, 130, 470, 130, RED, 13, 28) + row(210, 500, [1, -1], 180, 76)[0] + lab(400, 590, 'Equal pushes, and nothing moves', 28)

out = {'hook': hook(), 'summary': summary(), 'intro.1': intro1(), 'roots.0': roots0(), 'story.2': story2(), 'spot.0': sp0(), 'spot.2': sp2(),
       'term.0': g(loop(0, 0, [1], ['dull'], 320, 200, el=False, push=False), 400, 180, 1.5), 'term.2': e0_0(), 'term.3': e17_0(), 'term.10': e0_0(), 'term.12': e3_0(), 'term.13': e2_1(),
       'term.18': g(loop(0, 0, [1, 1, 1], ['medium', 'medium'], 420, 200, el=False, push=False), 400, 170, 1.45), 'term.20': e11_0(), 'term.21': e12_0(), 'term.37': e25_0(),
       'expl.18.0': e18([1], 'dark', '0.1 A', 'One battery, three bulbs', 'They look dark, and still there is a current.'), 'expl.18.1': e18([1, 1, 1], 'dull', '0.2 A', 'Three batteries, the same three bulbs', 'Now all three glow.'),
       'setup.a4.0': s_a4(False), 'setup.a4.1': s_a4(True)}
out.update({f'flow.{k}': need(v) for k, v in NEED.items()})
for name, f in list(globals().items()):  # e4_1 is expl.4.1, s_e1_0 is setup.e1.0, t36 is term.36
    if callable(f) and name[0] == 'e' and name[1:2].isdigit() and '_' in name: out['expl.' + name[1:].replace('_', '.')] = f()
    if name.startswith('s_') and name != 's_a4': out['setup.' + name[2:].replace('_', '.')] = f()
    if callable(f) and name[0] == 't' and name[1:].isdigit(): out['term.' + name[1:]] = f()

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))

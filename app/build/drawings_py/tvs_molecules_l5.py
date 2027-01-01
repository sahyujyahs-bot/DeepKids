"""The pictures of sci.the-very-small.molecules.L5: the cards, every step of the activities and some flashcards.
python3 app/build/drawings_py/tvs_molecules_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: O red, H white, C grey, N blue; purple cloud = lone pair; orange = the spot that reacts."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, WHITE, GREY, BLUE, ORA, PUR, YEL, GRN, LIGHT, SKY = '#e0553f', '#ffffff', '#9aa3b5', '#4f8fd6', '#f0932b', '#b9a2e8', '#f6c945', '#7fb069', '#f3e6c4', '#cfe8f5'
COL = {'O': RED, 'H': WHITE, 'C': GREY, 'N': BLUE, 'D': '#5b6478', 'B': '#e8a5b4'}
SIZE = {'O': 1, 'H': .68, 'C': 1, 'N': 1, 'D': .68, 'B': 1}
def save(key, title, body, foot=None, good=True):
    t = big(400, 54, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 576, foot, 27 if len(foot) < 52 else 24, TEAL if good else '#b3261e') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); h = 10 + 1.6 * w; p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def at(cx, cy, r, deg): return round(cx + r * math.cos(math.radians(deg)), 1), round(cy + r * math.sin(math.radians(deg)), 1)
def many(*rows): return ''.join(big(*r) for r in rows)
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 12)
def ring(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#9aa3b5" stroke-width="3"/>'
def loop(x, y, rx, ry, rot=0, col=ORA, f='none', op=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{f}" fill-opacity="{op}" stroke="{col}" stroke-width="4" stroke-dasharray="10 7"/>'
def cloudy(x, y, rx, ry, rot=0, col=PUR, op=.75): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{col}" fill-opacity="{op}" stroke="#7a5fc0" stroke-width="3"/>'
def sq(x, y, n): return rect(x - 15, y - 15, 30, 30, WHITE, 4) + (path(f'M{x - 9},{y} l7,9 l12,-18', w=5, col='#2b8a3e') if n else '')
def tick(x, y, s=1): return path(f'M{x - 18 * s},{y} l{14 * s},{16 * s} l{26 * s},{-34 * s}', w=8, col='#2b8a3e')
def cross(x, y): return line([(x - 16, y - 16), (x + 16, y + 16)], 8, 'stroke="#c0392b"') + line([(x - 16, y + 16), (x + 16, y - 16)], 8, 'stroke="#c0392b"')
# ---------- molecules in three dimensions: y is up, z comes towards us ----------
def rot(v, yaw, pitch):
    x, y, z = v; a, b = math.radians(yaw), math.radians(pitch)
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    return x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
S3 = math.sqrt(8) / 3
TETRA = [(0, 1, 0)] + [(S3 * math.cos(math.radians(p)), -1 / 3, S3 * math.sin(math.radians(p))) for p in (200, 320, 80)]
def mol(cx, cy, L, atoms, bonds, yaw=0, pitch=12, R=34, name=True, fs=24, stick=12):
    """atoms: (element or '' for nothing, (x,y,z)); 'LP' draws a purple cloud; bonds: (i, j, 1 or 2)"""
    P = [rot(v, yaw, pitch) for _, v in atoms]; X = lambda p: (round(cx + L * p[0], 1), round(cy - L * p[1], 1)); items = []
    for i, j, n in bonds:
        rr = lambda q: .93 * R * SIZE.get(atoms[q][0], .8) / L / max(math.dist(P[i], P[j]), .01); u, w = rr(i), rr(j); mixp = lambda t: tuple(p + (q - p) * t for p, q in zip(P[i], P[j])); a, b = X(mixp(u)), X(mixp(1 - w)); z = (P[i][2] + P[j][2]) / 2 - .02; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        for o in ([0] if n == 1 else [-9, 9]):
            ox, oy = -dy / d * o, dx / d * o; items.append((z, line([(a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy)], stick + 5) + line([(a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy)], stick - 1, 'stroke="#d9dee8"')))
    for (e, _), p in zip(atoms, P):
        x, y = X(p)
        if e == 'LP':
            ang = math.degrees(math.atan2(y - cy, x - cx)); mx, my = (x + cx) / 2, (y + cy) / 2; ln = max(math.hypot(x - cx, y - cy) / 2, 26)
            items.append((p[2] / 2, cloudy(round(mx, 1), round(my, 1), round(ln + 8, 1), 27, round(ang, 1)) + dot(round(mx + (x - mx) * .45, 1), round(my + (y - my) * .45 - 9, 1), 6) + dot(round(mx + (x - mx) * .45, 1), round(my + (y - my) * .45 + 9, 1), 6))); continue
        r = R * SIZE.get(e, .8) * (1 + .12 * p[2]); items.append((p[2], circ(x, y, round(r, 1), COL.get(e, e)) + (big(x, y + fs * .36, e, fs, WHITE if e in 'OCND' else INK) if name and e in COL else '')))
    return ''.join(s for _, s in sorted(items, key=lambda t: t[0]))
def four(mid, ends, **k): return lambda cx, cy, L, **kk: mol(cx, cy, L, [(mid, (0, 0, 0))] + list(zip(ends, TETRA)), [(0, i + 1, 1) for i, e in enumerate(ends) if e != 'LP'], **{**k, **kk})
methane, ammonia = four('C', 'HHHH', yaw=18), four('N', ['LP', 'H', 'H', 'H'], yaw=18)
def flat(cx, cy, L, half=52, R=36, lp=False, up=True, fs=24, name=True): # water drawn flat, oxygen on top
    s = 1 if up else -1; b = ''
    if lp: b += ''.join(cloudy(round(cx + t * L * .36, 1), round(cy - s * L * .42, 1), L * .4, 27, t * -60 * s) + dot(round(cx + t * L * .44 - 8, 1), round(cy - s * L * .55, 1), 6) + dot(round(cx + t * L * .44 + 8, 1), round(cy - s * L * .55, 1), 6) for t in (-1, 1))
    for t in (-1, 1):
        x, y = cx + t * L * math.sin(math.radians(half)), cy + s * L * math.cos(math.radians(half)); b += line([(cx, cy), (round(x, 1), round(y, 1))], 17) + line([(cx, cy), (round(x, 1), round(y, 1))], 11, 'stroke="#d9dee8"') + circ(round(x, 1), round(y, 1), R * .7, WHITE) + (big(round(x, 1), round(y + fs * .36, 1), 'H', fs) if name else '')
    return b + circ(cx, cy, R, RED) + (big(cx, cy + fs * .36, 'O', fs, WHITE) if name else '')
def co2(cx, cy, L, R=34, rt=0, name=True, fs=24):
    a = math.radians(rt); return mol(cx, cy, L, [('C', (0, 0, 0)), ('O', (math.cos(a), math.sin(a), 0)), ('O', (-math.cos(a), -math.sin(a), 0))], [(0, 1, 2), (0, 2, 2)], pitch=0, R=R, name=name, fs=fs)
# ---------- a ball with dots on it ----------
SQUARE = [(math.cos(math.radians(a)), 0, math.sin(math.radians(a))) for a in (20, 110, 200, 290)]
TRI = [(math.cos(math.radians(a)), 0, math.sin(math.radians(a))) for a in (90, 210, 330)]
def ballp(cx, cy, r, v, yaw=0, pitch=25): x, y, z = rot(v, yaw, pitch); return round(cx + r * x, 1), round(cy - r * y, 1), z
def sphere(cx, cy, r, pts, yaw=0, pitch=25, col=RED, edges=False, ringy=False, f='#efe7d3'):
    P = [ballp(cx, cy, r, v, yaw, pitch) for v in pts]; b = circ(cx, cy, r, f) + f'<ellipse cx="{cx - r * .35}" cy="{cy - r * .4}" rx="{r * .22}" ry="{r * .13}" fill="#fff" opacity=".8"/>'
    if ringy: b += dashed([ballp(cx, cy, r, (math.cos(t / 20 * math.pi), pts[1][1], math.sin(t / 20 * math.pi)) if False else (math.sqrt(1 - pts[1][1] ** 2) * math.cos(t / 20 * math.pi), pts[1][1], math.sqrt(1 - pts[1][1] ** 2) * math.sin(t / 20 * math.pi)), yaw, pitch)[:2] for t in range(41)], '#a08c5b', 3)
    if edges: b += ''.join(line([p[:2], q[:2]], 4, 'stroke="#2f6fb5"') for i, p in enumerate(P) for q in P[i + 1:])
    return b + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{col}" stroke-width="4" stroke-dasharray="6 5"/>' if z < -.05 else circ(x, y, 16, col) for x, y, z in P)
def arc(cx, cy, r, u, v, yaw=0, pitch=25, col=BLUE, w=8): # the string, along the ball, from one dot to another
    d = math.acos(sum(a * b for a, b in zip(u, v))); pts = []
    for k in range(21):
        t = k / 20; s = [(math.sin((1 - t) * d) * a + math.sin(t * d) * b) / math.sin(d) for a, b in zip(u, v)]; pts.append(ballp(cx, cy, r, s, yaw, pitch)[:2])
    return line(pts, w, f'stroke="{col}"')
def ruler(x, y, w, n, step=5, h=44): return rect(x, y, w, h, '#f4dd8a', 4) + ''.join(line([(round(x + w * k / n, 1), y), (round(x + w * k / n, 1), y + (20 if k % step == 0 else 11))], 2) for k in range(n + 1)) + ''.join(big(round(x + w * k / n, 1), y + 40, str(k), 20) for k in range(step, n, step))
# ---------- electrons ----------
def atom(cx, cy, n, tot, name, inner=2, rs=(46, 92), share=(), fs=26): # outer dots at the eight places, free ones dashed
    b = ''
    if inner: b += ring(cx, cy, rs[0]) + ''.join(circ(*at(cx, cy, rs[0], a), 10, '#b9c3d3') for a in (0, 180))
    R = rs[1] if inner else rs[0] + 10; b += ring(cx, cy, R)
    order = [-98, -8 + 90 + 0, 172, -8, -82, 98, 188, 8] if tot == 8 else [0, 180]
    for k in range(tot):
        x, y = at(cx, cy, R, order[k]); b += circ(x, y, 11, RED) if k < n else f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="{RED}" stroke-width="3" stroke-dasharray="5 5"/>'
    return b + circ(cx, cy, 27, LIGHT) + big(cx, cy + 9, name, fs)
def pm(x, y, s, r=32): return circ(x, y, r, '#d23c2a' if s == '+' else '#2f6fb5') + big(x, y + r * .42, s.replace('-', '−'), r * 1.3, WHITE)
def e(x, y, c='#2f6fb5', r=12): return circ(x, y, r, c)
def chain(pts, r=17, cols=(RED, YEL, GRN, BLUE, PUR, ORA), w=6, seed=0): return line(pts, w) + ''.join(circ(x, y, r, cols[(k * 5 + k // 3 + seed) % len(cols)]) for k, (x, y) in enumerate(pts))
def wig(x1, y1, n, dx, amp, seed=1): R = random.Random(seed); return [(round(x1 + dx * k, 1), round(y1 + amp * math.sin(k * 1.1 + seed) + R.uniform(-6, 6), 1)) for k in range(n)]
def spring(x1, y1, x2, y2, n=7, amp=12, w=5, col=INK):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return line([(x1, y1)] + [(round(x1 + ux * d * (k + .5) / n - uy * amp * (-1) ** k, 1), round(y1 + uy * d * (k + .5) / n + ux * amp * (-1) ** k, 1)) for k in range(n)] + [(x2, y2)], w, f'stroke="{col}"')
def wave(x, y, w, amp, n, col, sw=6): return path(' '.join(f'{"M" if i == 0 else "L"}{x + w * i / 160:.1f},{y - amp * math.sin(2 * math.pi * n * i / 160):.1f}' for i in range(161)), w=sw, col=col)
FOLD = [(0, -70), (34, -62), (58, -36), (66, -4), (40, 14), (16, -8), (-10, -26), (-38, -44), (-64, -22), (-66, 12), (-40, 30), (-52, 58), (-22, 70), (-4, 42), (24, 50), (52, 44), (40, 76), (8, 82)]
def folded(cx, cy, s=1, r=15, seed=0): return chain([(round(cx + x * s, 1), round(cy + y * s, 1)) for x, y in FOLD], r, seed=seed)

# ---------- opening ----------
b = flat(210, 260, 130, R=54, fs=32) + big(210, 460, 'What gives it this shape?', 27)
b += line([(400, 120), (400, 500)], 3) + flat(520, 250, 70, R=30, fs=20) + flat(690, 290, 70, R=30, fs=20, up=False) + arrow(455, 190, 490, 215, 5) + arrow(755, 350, 722, 325, 5) + big(600, 460, 'What happens when', 27) + big(600, 494, 'two of them bump?', 27)
save('intro.0', 'Two questions about molecules', b)
CH = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})">' + path('M-70,-20 Q0,-46 66,8 Q84,26 96,44 Q50,40 0,32 Q-62,22 -70,-20 Z', GRN) + path('M-70,-6 Q-92,-16 -104,-40', w=9, col='#3f7d3a') + '</g>'
b = pan(30, 90, 360, 220) + flat(130, 180, 72, R=32, fs=22) + many((285, 190, 'the shape', 27), (285, 224, 'of water', 27)) + pan(410, 90, 360, 220) + sphere(510, 200, 78, TRI, 0, 30) + many((680, 190, 'dots that', 27), (680, 224, 'push apart', 27))
b += pan(30, 330, 360, 220) + path('M50,500 h60 q50,0 80,-70 q30,-70 60,0 q30,70 80,70 h40', '#cfe3b4') + circ(80, 480, 18, ORA) + arrow(104, 480, 140, 480, 5) + big(210, 375, 'bumps and a hill', 27) + pan(410, 330, 360, 220) + CH(590, 460, 1.3) + big(590, 385, 'why a chilli burns', 27)
save('summary', 'What this lesson is about', b)
# ---------- 0 molecule ----------
b = path('M180,120 Q270,260 270,330 A90,90 0 0 1 90,330 Q90,260 180,120 Z', '#8ec9ea') + many((180, 470, 'one drop', 28)) + rect(192, 322, 14, 14, WHITE, 2) + arrow(225, 320, 400, 290, 5) + big(318, 275, 'one piece', 24)
b += flat(590, 250, 130, R=58, fs=34) + many((590, 180, 'oxygen', 27), (487, 400, 'hydrogen', 27), (693, 400, 'hydrogen', 27), (590, 470, 'one molecule: H2O', 29))
save('expl.0.0', 'A molecule of water', b, 'Not to scale: a real one is far too small to see')
b = pan(30, 100, 235, 400) + mol(147, 260, 62, [('O', (-1, 0, 0)), ('O', (1, 0, 0))], [(0, 1, 2)], pitch=0, R=34) + pan(282, 100, 235, 400) + co2(400, 260, 74, R=36) + pan(534, 100, 236, 400) + methane(652, 262, 84, R=36)
b += many((147, 420, 'oxygen', 28), (147, 458, 'O2', 28), (400, 420, 'carbon dioxide', 28), (400, 458, 'CO2', 28), (652, 420, 'methane', 28), (652, 458, 'CH4', 28))
save('expl.0.1', 'Three more molecules', b, 'O is oxygen, C is carbon, H is hydrogen')
# ---------- 1 bond ----------
b = pan(40, 90, 720, 140) + pm(270, 160, '+') + pm(530, 160, '-') + arrow(312, 160, 372, 160, 7) + arrow(488, 160, 428, 160, 7) + big(130, 168, 'pull', 30)
b += pan(40, 245, 720, 140) + pm(350, 315, '+') + pm(450, 315, '+') + arrow(308, 315, 248, 315, 7) + arrow(492, 315, 552, 315, 7) + big(130, 323, 'push', 30) + pan(40, 400, 720, 140) + pm(350, 470, '-') + pm(450, 470, '-') + arrow(308, 470, 248, 470, 7) + arrow(492, 470, 552, 470, 7) + big(130, 478, 'push', 30)
save('expl.1.0', 'What charges do to each other', b)
b = f'<ellipse cx="400" cy="290" rx="290" ry="150" fill="#cfe0f5" stroke="#7fa6d6" stroke-width="3"/>' + pm(240, 290, '+', 40) + pm(560, 290, '+', 40) + pm(400, 235, '-', 24) + pm(400, 345, '-', 24)
b += arrow(366, 244, 294, 272, 6) + arrow(434, 244, 506, 272, 6) + arrow(366, 336, 294, 308, 6) + arrow(434, 336, 506, 308, 6) + many((240, 375, 'proton', 26), (560, 375, 'proton', 26), (400, 485, 'the two shared electrons', 27)) + line([(400, 458), (400, 376)], 3)
save('expl.1.1', 'Two hydrogen atoms hold on to each other', b, 'The arrows show how the electrons are being pulled')
b = pan(30, 110, 235, 370) + f'<ellipse cx="147" cy="260" rx="98" ry="60" fill="#cfe0f5" stroke="#7fa6d6" stroke-width="3"/>' + pm(95, 260, '+', 22) + pm(199, 260, '+', 22) + e(147, 242) + e(147, 278) + pan(282, 110, 235, 370) + mol(400, 260, 56, [('H', (-1, 0, 0)), ('H', (1, 0, 0))], [(0, 1, 1)], pitch=0, R=54) + pan(534, 110, 236, 370) + big(652, 282, 'H – H', 60)
b += many((147, 400, 'protons and', 25), (147, 432, 'electrons', 25), (400, 400, 'balls and', 25), (400, 432, 'a stick', 25), (652, 400, 'letters and', 25), (652, 432, 'a line', 25))
save('expl.1.2', 'The same bond, drawn in three ways', b, 'The stick and the line both mean two shared electrons')
# ---------- 2 outer electrons ----------
b = atom(130, 280, 1, 2, 'H', 0) + atom(385, 280, 4, 8, 'C') + atom(650, 280, 6, 8, 'O')
b += many((130, 440, 'hydrogen', 28), (130, 476, '1 outer', 25), (130, 508, '1 place free', 25), (385, 440, 'carbon', 28), (385, 476, '4 outer', 25), (385, 508, '4 places free', 25), (650, 440, 'oxygen', 28), (650, 476, '6 outer', 25), (650, 508, '2 places free', 25))
save('expl.2.0', 'Electrons sit in shells', b, 'Each ring is a shell. Each dot is an electron.')
def waterdots(cx, cy, groups=False):
    b = ring(cx, cy, 105) + ''.join(ring(cx + t * 168, cy + 0, 72) for t in (-1, 1)) + circ(cx, cy, 34, RED) + big(cx, cy + 10, 'O', 28, WHITE) + ''.join(circ(cx + t * 182, cy, 27, WHITE) + big(cx + t * 182, cy + 10, 'H', 26) for t in (-1, 1))
    b += ''.join(circ(cx + t * 101, cy - 14, 11, '#d23c2a') + circ(cx + t * 101, cy + 16, 11, '#2f6fb5') for t in (-1, 1)) + ''.join(circ(cx + d, cy + s * 104, 11, '#d23c2a') for s in (-1, 1) for d in (-16, 16))
    return b
b = waterdots(400, 290) + ring(400, 290, 50) + ''.join(circ(400 + t * 50, 290, 8, '#b9c3d3') for t in (-1, 1))
b += many((130, 460, '2 electrons', 26), (130, 492, 'here: full', 26), (670, 460, '2 electrons', 26), (670, 492, 'here: full', 26), (400, 460, '8 electrons', 26), (400, 492, 'here: full', 26)) + line([(160, 434), (215, 345)], 3) + line([(640, 434), (585, 345)], 3) + line([(400, 434), (400, 410)], 3)
save('expl.2.1', 'Oxygen shares with two hydrogens', b, 'Red: from oxygen. Blue: from the hydrogens.')
# ---------- 3 groups ----------
b = waterdots(400, 290) + loop(299, 291, 28, 44) + loop(501, 291, 28, 44) + loop(400, 186, 46, 28, 0, '#7a5fc0') + loop(400, 394, 46, 28, 0, '#7a5fc0')
b += many((600, 140, 'lone pair', 27), (600, 460, 'lone pair', 27), (150, 420, 'bond', 27), (650, 400, 'bond', 27)) + line([(535, 138), (448, 176)], 3) + line([(535, 448), (448, 402)], 3) + line([(170, 395), (276, 318)], 3) + line([(630, 375), (526, 318)], 3)
save('expl.3.0', 'Four groups around the oxygen', b, '2 bonds + 2 lone pairs = 4 groups')
b = co2(400, 270, 210, R=62, fs=34) + loop(298, 270, 56, 50) + loop(502, 270, 56, 50) + ''.join(circ(x + d, y, 10, '#d23c2a') for x in (300, 500) for y in (261, 279) for d in (-14, 14)) + many((298, 400, 'group 1', 29), (502, 400, 'group 2', 29), (400, 470, 'Each double bond is 2 pairs of electrons,', 27), (400, 504, 'but they sit on the same side.', 27))
save('expl.3.1', 'Carbon dioxide: only two groups', b)
# ---------- 4 rule ----------
def grp(cx, cy, dirs, L, yaw=0, pitch=0, R=30): return mol(cx, cy, L, [(GREY, (0, 0, 0))] + [(BLUE, v) for v in dirs], [(0, i + 1, 1) for i in range(len(dirs))], yaw=yaw, pitch=pitch, R=R * 1.25, name=False)
T3 = [(math.sin(math.radians(a)), math.cos(math.radians(a)), 0) for a in (0, 120, 240)]
b = pan(30, 90, 360, 440) + grp(210, 270, [(1, 0, 0), (-1, 0, 0)], 115) + path('M160,250 A52,52 0 0 1 260,250', w=4, col=ORA) + many((210, 205, '180°', 30, '#b5600c'), (210, 420, '2 groups', 29), (210, 460, 'a straight line', 27))
b += pan(410, 90, 360, 440) + grp(590, 270, T3, 108) + path('M590,212 A58,58 0 0 1 640,299', w=4, col=ORA) + many((675, 240, '120°', 30, '#b5600c'), (590, 420, '3 groups', 29), (590, 460, 'a flat triangle', 27))
save('expl.4.0', 'Groups move as far apart as they can', b)
b = pan(30, 90, 360, 440) + grp(210, 265, [(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1)], 120, 28, 32) + many((210, 410, 'flat square: 90°', 28), (210, 450, 'nobody uses the space', 24), (210, 480, 'above and below', 24)) + arrow(210, 212, 210, 130, 5, ORA) + arrow(210, 318, 210, 372, 5, ORA)
b += pan(410, 90, 360, 440) + grp(590, 270, TETRA, 125, 18, 14) + many((590, 410, 'pyramid: 109.5°', 28), (590, 450, 'all four have', 24), (590, 480, 'more room', 24)) 
save('expl.4.1', 'Four groups: a square or a pyramid?', b)
def cage(cx, cy, L, yaw=18, pitch=12):
    P = [rot(v, yaw, pitch) for v in TETRA]; X = [(round(cx + L * p[0], 1), round(cy - L * p[1], 1)) for p in P]
    return ''.join(dashed([X[i], X[j]], '#2f6fb5', 4) for i in range(4) for j in range(i + 1, 4))
b = cage(330, 320, 190) + methane(330, 320, 190, R=54, fs=32) + many((620, 190, '1 carbon in', 27), (620, 224, 'the middle', 27), (620, 310, '4 hydrogens at', 27), (620, 344, 'the 4 corners', 27), (620, 430, '4 faces, each', 27), (620, 464, 'one a triangle', 27))
save('expl.4.2', 'Methane, CH4', b)
# ---------- 5 methane ----------
b = circ(200, 300, 24, INK) + line([(200, 300), (200, 130)], 14, f'stroke="{ORA}"') + line([(200, 300), (70, 450)], 14) + line([(200, 300), (330, 450)], 14) + line([(200, 300), (215, 490)], 14) + many((285, 150, 'one more leg', 25), (200, 540, 'a stand with 3 legs', 27)) + methane(590, 310, 165, R=50, fs=30) + big(590, 540, 'methane', 27)
save('expl.5.0', 'Like a camera stand with one more leg', b)
def diamond():
    A = [(0, 0, 0)] + TETRA; at_ = [(GREY, v) for v in A]; bd = [(0, i, 1) for i in range(1, 5)]
    for i in range(1, 5):
        for w in TETRA:
            d = tuple(a - b for a, b in zip(A[i], w))
            if math.hypot(*d) > .1: at_.append((GREY, d)); bd.append((i, len(at_) - 1, 1))
    at_[0] = (RED, A[0]); 
    for i in range(1, 5): at_[i] = (YEL, A[i])
    return mol(300, 310, 118, at_, bd, yaw=14, pitch=10, R=30, name=False, stick=9)
save('expl.5.1', 'A tiny piece of a diamond', diamond() + many((640, 210, 'red: one carbon', 25), (640, 285, 'yellow: its four', 25), (640, 317, 'neighbours', 25), (640, 392, 'grey: the next', 25), (640, 424, 'carbons', 25)), 'All of them are carbon. The colours only help you to count.')
# ---------- 6 lone pairs ----------
b = pan(30, 90, 360, 440) + flat(210, 300, 130, R=46, lp=True, fs=30) + many((210, 450, 'all four groups', 27), (210, 176, 'lone pairs', 26), (210, 488, 'around the oxygen', 27)) + pan(410, 90, 360, 440) + flat(590, 250, 130, R=46, fs=30) + many((590, 440, 'only the atoms:', 27), (590, 480, 'a bent line', 27))
save('expl.6.0', 'The same water molecule, drawn twice', b)
b = pan(30, 90, 360, 400) + cloudy(210, 250, 88, 20, 0, '#9fc3ee') + circ(105, 250, 44, RED) + big(105, 261, 'O', 30, WHITE) + circ(315, 250, 32, WHITE) + big(315, 260, 'H', 28) + e(200, 250, '#2f6fb5', 9) + e(228, 250, '#2f6fb5', 9) + many((210, 380, 'shared pair:', 27), (210, 416, 'pulled from both ends, thin', 24))
b += pan(410, 90, 360, 400) + cloudy(620, 250, 84, 62) + circ(530, 250, 44, RED) + big(530, 261, 'O', 30, WHITE) + e(630, 226, '#2f6fb5', 9) + e(630, 274, '#2f6fb5', 9) + many((590, 380, 'lone pair:', 27), (590, 416, 'pulled by one atom, wide', 24))
save('expl.6.1', 'A lone pair takes more room', b, 'So it pushes the bonds a little closer together')
b = pan(20, 90, 245, 440) + pan(278, 90, 245, 440) + pan(536, 90, 245, 440) + methane(142, 265, 92, R=34) + ammonia(400, 280, 92, R=34) + flat(658, 260, 95, R=34, lp=True)
b += many((142, 425, 'methane', 28), (142, 465, '109.5°', 28, '#b5600c'), (142, 502, 'no lone pair', 24), (400, 425, 'ammonia', 28), (400, 465, 'about 107°', 28, '#b5600c'), (400, 502, '1 lone pair', 24), (658, 425, 'water', 28), (658, 465, '104.5°', 28, '#b5600c'), (658, 502, '2 lone pairs', 24))
save('expl.6.2', 'Four groups each, three shapes', b, 'The number is the angle between two bonds')
# ---------- 7 pulls ----------
b = f'<ellipse cx="395" cy="290" rx="260" ry="100" fill="#e4ecf8" stroke="#9db7dc" stroke-width="3"/>' + circ(250, 280, 66, RED) + big(250, 294, 'O', 42, WHITE) + circ(560, 280, 46, WHITE) + big(560, 293, 'H', 38) + e(350, 262, '#2f6fb5', 14) + e(350, 298, '#2f6fb5', 14) + arrow(540, 165, 300, 165, 8, ORA) + many((420, 140, 'the pair is pulled this way', 26, '#b5600c'), (250, 445, 'slightly minus', 28, '#2f6fb5'), (560, 445, 'slightly plus', 28, '#c0392b'), (400, 515, 'The two blue dots are the shared electrons.', 25))
save('expl.7.0', 'Oxygen pulls the shared pair harder', b)
b = co2(400, 280, 210, R=60, fs=34) + arrow(350, 180, 190, 180, 11, ORA) + arrow(450, 180, 610, 180, 11, ORA) + many((400, 410, 'The same pull to the left and to the right,', 27), (400, 448, 'so the two cancel.', 27), (400, 505, 'Both ends of the molecule are the same.', 26))
save('expl.7.1', 'Carbon dioxide is straight', b)
b = flat(300, 260, 180, R=62, fs=36) + arrow(125, 330, 218, 250, 10, ORA) + arrow(475, 330, 382, 250, 10, ORA) + arrow(620, 380, 620, 190, 16, BLUE) + many((620, 430, 'both pulls', 27), (620, 464, 'together', 27), (300, 170, 'slightly minus side', 27, '#2f6fb5'), (300, 440, 'slightly plus side', 27, '#c0392b'))
save('expl.7.2', 'Water is bent', b, 'The two pulls add up, so the molecule has two different sides')
def hb():
    Pos = [(140, 230, 1), (262, 232, 1), (140, 340, 1), (262, 342, 1), (140, 450, 1), (262, 452, 1)]; b = ''
    for x, y, _ in Pos:
        if y < 440:
            for t in (-1, 1): b += dashed([(x + t * 32, y + 34), (x + t * 10, y + 92)], '#2f6fb5', 4) if t == 1 else ''
    b += ''.join(dashed([(172, y + 22), (236, y + 4)], '#2f6fb5', 4) for y in (230, 340, 450))
    return b + ''.join(flat(x, y, 42, R=23, name=False) for x, y, _ in Pos)
b = path('M60,120 L80,520 H320 L340,120', '#e7f4fb') + rect(72, 190, 256, 322, '#bfe1f4', 4) + hb() + big(200, 560, 'water: they cling', 27)
b += pan(430, 120, 330, 400) + ''.join(co2(x, y, 34, R=18, rt=r, name=False) for x, y, r in ((500, 190, 20), (690, 180, -50), (600, 300, 75), (500, 430, -25), (690, 430, 10))) + ''.join(arrow(x, y, x + dx, y + dy, 4, '#8a93a8') for x, y, dx, dy in ((545, 215, 34, 22), (660, 225, -24, 30), (630, 335, 34, 22), (545, 405, 30, -26), (690, 400, 8, -42))) + big(595, 560, 'carbon dioxide: they fly apart', 25)
save('expl.7.3', 'A liquid and a gas', b)
# ---------- 8 C60 ----------
def c60():
    g = (1 + 5 ** .5) / 2; V = []
    for a, bb, c in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (2, 1 + 2 * g, g)):
        for s in range(8):
            p = [a * (-1) ** (s & 1), bb * (-1) ** (s >> 1 & 1), c * (-1) ** (s >> 2 & 1)]
            for k in range(3):
                q = tuple(round(p[(i + k) % 3], 5) + 0.0 for i in range(3))
                if q not in V: V.append(q)
    m = math.hypot(*V[0]); N = [[j for j in range(60) if j != i and abs(math.dist(V[i], V[j]) - 2) < .01] for i in range(60)]
    return [tuple(x / m for x in v) for v in V], N
C60, NB = c60()
def faces():
    F = set()
    def go(p):
        if len(p) > 6: return
        for j in NB[p[-1]]:
            if j == p[0] and len(p) in (5, 6): F.add(tuple(sorted(p)) + ('|',) + tuple(p)) if p[0] == min(p) and p[1] < p[-1] else None
            elif j not in p and j > p[0]: go(p + [j])
    for i in range(60): go([i])
    return [f[f.index('|') + 1:] for f in F]
FA = [f for f in faces() if len(f) == 5]; HX = [f for f in faces() if len(f) == 6 and max(abs(sum((C60[a][k] for a in f)) / 6 - 0) for k in range(3)) > 0 and math.hypot(*[sum(C60[a][k] for a in f) / 6 for k in range(3)]) > .9]
assert len(C60) == 60 and len(FA) == 12 and len(HX) == 20, (len(C60), len(FA), len(HX))
def buck(cx, cy, r, pent, ball):
    P = [rot(v, 32, 20) for v in C60]; X = [(round(cx + r * p[0], 1), round(cy - r * p[1], 1)) for p in P]; b = circ(cx, cy, r * 1.02, WHITE if ball else '#fbf7ec')
    fr = [f for f in FA + HX if sum(P[a][2] for a in f) > .3]
    b += ''.join(poly([X[a] for a in f], pent if len(f) == 5 else WHITE) for f in fr)
    return b + ('' if ball else ''.join(circ(*X[i], 9, GREY) for i in range(60) if P[i][2] > -.02))
b = buck(210, 290, 155, INK, True) + buck(590, 290, 155, YEL, False) + many((210, 490, 'a football', 28), (590, 490, 'C60: each ball is', 27), (590, 524, 'a carbon atom', 27))
save('expl.8.0', 'The same pattern twice', b, '12 rings with five sides and 20 with six')
def sheet():
    s = 46; A = {}; E = set()
    for r in range(5):
        for c in range(8):
            cx, cy = 130 + c * s * math.sqrt(3) + (r % 2) * s * math.sqrt(3) / 2, 160 + r * s * 1.5; pts = [(round(cx + s * math.cos(math.radians(60 * k + 30))), round(cy + s * math.sin(math.radians(60 * k + 30)))) for k in range(6)]
            key = [next((q for q in A if abs(q[0] - p[0]) < 4 and abs(q[1] - p[1]) < 4), p) for p in pts]
            for k in range(6): A[key[k]] = 1; E.add(tuple(sorted((key[k], key[(k + 1) % 6]))))
    mid = min(A, key=lambda p: math.dist(p, (400, 300))); nb = {a if bb == mid else bb for a, bb in E if mid in (a, bb)}
    return ''.join(line([a, bb], 5) for a, bb in E) + ''.join(circ(x, y, 12, GREY) for x, y in A) + ''.join(circ(x, y, 14, YEL) for x, y in nb) + circ(*mid, 15, RED)
save('expl.8.1', 'A flat sheet of carbon', sheet(), 'The red atom has three neighbours, in yellow. So has every other.')
# ---------- 9 mirror ----------
M4 = list(zip((ORA, BLUE, GRN, RED), TETRA)); M5 = [(c, (-v[0], v[1], v[2])) for c, v in M4]
def hand(L, cx): return mol(cx, 300, 135, [(GREY, (0, 0, 0))] + L, [(0, i, 1) for i in range(1, 5)], yaw=0, pitch=14, R=48, name=False)
b = hand(M4, 210) + hand(M5, 590) + dashed([(400, 100), (400, 500)], INK, 5) + many((400, 530, 'mirror', 27), (210, 480, 'left-handed', 28), (590, 480, 'right-handed', 28))
save('expl.9.0', 'Mirror twins', b)
# ---------- 10 how we know ----------
def fb(x, y, r): return buck(x, y, r, INK, True)
b = circ(560, 340, 9, '#8a5a1c') + line([(610, 440), (568, 352)], 3) + big(620, 470, 'a mustard seed', 26) + fb(190, 280, 120) + arrow(330, 290, 440, 315, 7) + many((190, 440, 'a football rolling at it', 26), (400, 520, 'A wave of light is over a thousand times', 25), (400, 552, 'as wide as a water molecule.', 25))
save('expl.10.0', 'Too big to notice the shape', b)
b = ''.join(wave(30, y, 130, 9, 9, '#7a5fc0', 4) for y in (250, 290, 330)) + arrow(165, 290, 200, 290, 5, '#7a5fc0') + pan(210, 180, 200, 220, '#f4f0ff') + ''.join(flat(x, y, 20, R=11, name=False) for x in (246, 310, 374) for y in (215, 285, 355))
b += ''.join(arrow(415, 290, 540, y, 4, '#7a5fc0') for y in (190, 240, 290, 340, 390)) + rect(560, 130, 200, 320, INK, 8) + ''.join(dot(660 + dx, 290 + dy, r, '#ffe9a8') for dx, dy, r in ((0, 0, 11), (-50, 0, 6), (50, 0, 7), (0, -60, 7), (0, 60, 6), (-50, -60, 9), (50, 60, 9), (50, -60, 4), (-50, 60, 4), (0, -120, 5), (0, 120, 6), (-50, -120, 4), (50, 120, 4)))
b += many((95, 220, 'X-rays', 27), (310, 440, 'a crystal: molecules', 24), (310, 470, 'in neat rows', 24), (660, 490, 'spots', 27))
save('expl.10.1', 'X-rays make a pattern of spots', b, 'From the places of the spots people work out where the atoms are')
def ghost(cx, cy, L, H=(38, 45, 59, 66), R=50, fs=30):
    b = ''
    for h in H:
        for k in (.94, 1.07):
            for t in (-1, 1): b += f'<circle cx="{cx + t * L * k * math.sin(math.radians(h)):.1f}" cy="{cy + L * k * math.cos(math.radians(h)):.1f}" r="{R * .68}" fill="#fff" stroke="#9aa3b5" stroke-width="2" opacity=".55"/>'
    return b + flat(cx, cy, L, R=R, fs=fs)
b = ghost(400, 220, 180, R=60, fs=36) + many((400, 470, 'The faint hydrogens are some of the places', 26), (400, 504, 'where they are from moment to moment.', 26))
save('expl.10.2', 'The atoms never stand still', b, 'The shape in a book is the average')
b = pan(20, 90, 245, 440) + wave(40, 190, 90, 20, 3, '#c0392b') + spring(150, 190, 215, 190, 6, 10) + circ(150, 190, 18, RED) + circ(222, 190, 14, WHITE) + rect(50, 275, 190, 55, '#f0c9a8', 4) + ''.join(rect(x, 275, w, 55, INK, 0) for x, w in ((92, 9), (140, 14), (200, 7))) + many((142, 400, 'infrared light:', 25), (142, 432, 'the dark lines show', 23), (142, 462, 'what the molecule', 23), (142, 492, 'has taken in', 23))
b += pan(278, 90, 245, 440) + poly([(360, 110), (440, 110), (400, 215)], GREY) + dot(400, 226, 6, RED) + ''.join(poly([(round(320 + k * 40 + 23 * math.cos(math.radians(60 * j + 30)), 1), round(290 + 23 * math.sin(math.radians(60 * j + 30)), 1)) for j in range(6)], '#e8ecf4') for k in range(5)) + many((400, 400, 'a sharp tip:', 25), (400, 432, 'it feels its way over', 23), (400, 462, 'a molecule with', 23), (400, 492, 'five rings', 23))
b += pan(536, 90, 245, 440) + ''.join(arrow(x, 110, x, 185, 4, '#2f6fb5') for x in (600, 658, 716)) + rect(560, 210, 198, 110, '#d6ecf7', 8) + folded(605, 262, .42, 7) + f'<g transform="rotate(100 705 265)">{folded(705, 265, .42, 7, 2)}</g>' + many((658, 400, 'frozen very fast:', 25), (658, 432, 'electrons go through', 23), (658, 462, 'and show the shape', 23))
save('expl.10.3', 'Three other ways', b)
# ---------- 11 wiggle ----------
def sw(cx, cy, L, h, d=1):
    b = ''
    for t in (-1, 1):
        x, y = cx + t * L * math.sin(math.radians(h)), cy + L * math.cos(math.radians(h)); b += spring(cx, cy, round(x, 1), round(y, 1), 8, 14) + circ(round(x, 1), round(y, 1), 34, WHITE) + big(round(x, 1), round(y + 10, 1), 'H', 28)
    return b + circ(cx, cy, 52, RED) + big(cx, cy + 12, 'O', 34, WHITE)
b = pan(30, 100, 360, 400) + sw(210, 210, 150, 52) + arrow(120, 255, 75, 290, 5, ORA) + arrow(300, 255, 345, 290, 5, ORA) + big(210, 450, 'the bonds stretch', 27) + pan(410, 100, 360, 400) + sw(590, 210, 150, 52) + arrow(520, 358, 568, 370, 5, ORA) + arrow(660, 358, 612, 370, 5, ORA) + big(590, 450, 'the angle closes and opens', 26)
save('expl.11.0', 'How a water molecule wiggles', b, 'About a hundred trillion times a second')
def amm(cx, cy, up): return mol(cx, cy, 120, [('N', (0, .38 if up else -.38, 0))] + [('H', (v[0], 0, v[2])) for v in TETRA[1:]], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], yaw=18, pitch=16, R=44, fs=28)
b = amm(200, 290, True) + amm(600, 290, False) + arrow(345, 270, 455, 270, 7) + arrow(455, 310, 345, 310, 7) + many((200, 430, 'nitrogen above', 27), (600, 430, 'nitrogen below', 27), (400, 500, 'about 24 billion times a second', 28))
save('expl.11.1', 'Ammonia turns inside out', b)
# ---------- 12 speed ----------
RR = random.Random(5); zig = [(70, 430), (190, 210), (300, 380), (430, 170), (520, 400), (640, 250), (730, 420)]; crowd = []
while len(crowd) < 40:
    p = (RR.randint(40, 760), RR.randint(110, 480))
    def far(p): return min(abs((p[0] - a[0]) * (b_[1] - a[1]) - (p[1] - a[1]) * (b_[0] - a[0])) / math.dist(a, b_) if min(a[0], b_[0]) - 20 < p[0] < max(a[0], b_[0]) + 20 else 99 for a, b_ in zip(zig, zig[1:]))
    if far(p) > 26 and all(math.dist(p, q) > 42 for q in crowd) and not (430 < p[0] < 800 and p[1] < 175): crowd.append(p)
b = ''.join(circ(x, y, 13, '#c9d4e6') for x, y in crowd) + ''.join(circ(x + (16 if k % 2 else 12), y - 18 if k % 2 else y + 18, 13, '#8fa3c4') for k, (x, y) in enumerate(zig[1:-1])) + line(zig, 5, f'stroke="{RED}"') + circ(*zig[0], 15, RED) + arrow(700, 363, 730, 420, 5, RED)
b += path('M300,172 L196,226', w=0.1) + big(620, 130, 'from bump to bump:', 26) + big(620, 162, 'about 70 nanometres', 26) + line([(500, 168), (458, 232)], 3)
save('expl.12.0', 'The way of one molecule in the air', b, 'Not to scale: real molecules are much further apart')
b = pan(60, 110, 680, 110) + many((400, 150, 'In one second it flies', 27), (400, 192, '500 metres', 32, '#b5600c')) + big(400, 262, 'divided by', 27) + pan(60, 285, 680, 110) + many((400, 325, 'the way from one bump to the next', 27), (400, 367, '70 nanometres', 32, '#b5600c')) + big(400, 437, 'gives', 27) + pan(60, 458, 680, 90, '#dff0d0') + big(400, 513, 'about 7 billion bumps in one second', 31)
save('expl.12.1', 'How many bumps in a second?', b)
# ---------- 13 hill ----------
def hill(x, y, w, h, f='#cfe3b4'): return path(f'M{x},{y} h{w * .16} C{x + w * .36},{y} {x + w * .38},{y - h} {x + w * .5},{y - h} C{x + w * .62},{y - h} {x + w * .64},{y} {x + w * .84},{y} h{w * .16} v40 h-{w} Z', f)
b = hill(30, 260, 560, 130) + circ(110, 240, 20, '#8fb8e8') + arrow(138, 240, 190, 240, 5) + path('M196,232 Q226,210 205,190 Q180,180 160,205', w=5, col='#2f6fb5') + big(150, 130, 'slow: rolls back', 26)
b += hill(30, 500, 560, 130) + circ(70, 480, 20, RED) + arrow(100, 480, 185, 480, 8) + path('M200,450 Q310,290 430,430', w=5, col=RED, extra='stroke-dasharray="12 9"') + circ(440, 450, 20, RED) + arrow(465, 465, 540, 478, 6) + big(150, 395, 'fast: gets over', 26) + arrow(610, 370, 610, 498, 4) + arrow(610, 498, 610, 370, 4) + line([(320, 370), (625, 370)], 2) + many((702, 410, 'this height', 23), (702, 440, 'is the', 23), (702, 470, 'activation', 23), (702, 500, 'energy', 23))
save('expl.13.0', 'Only a fast one gets over the hill', b)
def dots(x, y, n, c): return ''.join(circ(x + (k % 7) * 42, y + (k // 7) * 50, 14, c) for k in range(n))
b = pan(30, 100, 350, 400) + big(205, 150, 'at 27 °C', 30) + dots(79, 210, 14, '#8fb8e8') + big(205, 460, '14 hard bumps', 28) + pan(420, 100, 350, 400) + big(595, 150, 'at 37 °C', 30) + dots(469, 210, 28, ORA) + big(595, 460, '28 hard bumps', 28)
save('expl.13.1', 'One molecule, one second', b, 'All the other 7 billion bumps in that second were too soft')
# ---------- 14 aim ----------
def pill(x, y, a): # a big molecule with one orange spot at its end
    dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a)); return f'<ellipse class="o" cx="{x}" cy="{y}" rx="66" ry="36" transform="rotate({a} {x} {y})" fill="#c9d4e6"/>' + circ(round(x + 54 * dx, 1), round(y + 54 * dy, 1), 15, ORA)
b = ''.join(pan(20 + k * 258, 90, 245, 430) for k in range(3)) + pill(142, 190, 90) + pill(142, 326, -90) + pill(400, 190, 90) + pill(400, 326, 90) + pill(658, 190, 180) + pill(658, 265, 0)
b += tick(142, 430, 1.2) + cross(400, 430) + cross(658, 430) + many((142, 495, 'they react', 27), (400, 495, 'bounces off', 27), (658, 495, 'bounces off', 27))
save('expl.14.0', 'The orange spots have to touch', b)
# ---------- 15 femto ----------
b = ''
for k, (d, t) in enumerate(((26, '0'), (38, '50'), (50, '100'), (62, '150'), (74, '200'))):
    x = 92 + k * 154; b += rect(x - 70, 190, 140, 180, WHITE, 8) + (line([(x - d * .6, 280), (x + d * .6, 280)], 12 - k * 3) if k < 4 else '') + circ(x - d * .62 - 2, 280, 21, PUR) + circ(x + d * .62 + 2, 280, 17, GRN) + big(x, 412, t, 30)
b += many((400, 455, 'femtoseconds after the first flash', 27), (400, 140, 'Purple and green are the two parts of the molecule.', 25), (400, 520, 'At about 200 the bond has let go.', 27))
save('expl.15.0', 'The film of a bond breaking', b)
# ---------- 16 random walk ----------
def walk(x, y, s, n, seed):
    R = random.Random(seed); P = [(x, y)]
    for _ in range(n): a = R.uniform(0, 2 * math.pi); P.append((round(P[-1][0] + s * math.cos(a), 1), round(P[-1][1] + s * math.sin(a), 1)))
    return P
def pick(n, goal, tol=3):
    for sd in range(9000):
        P = walk(0, 0, 26, n, sd)
        if abs(math.dist(P[0], P[-1]) - goal) < tol and P[-1][0] > goal * .9 and max(abs(p[1]) for p in P) < 130 and min(p[0] for p in P) > -75: return P
w1, w2 = pick(25, 130), pick(100, 260)
def wk(P, x, y, c): Q = [(round(a + x, 1), round(b_ + y, 1)) for a, b_ in P]; return line(Q, 4, f'stroke="{c}"') + dashed([Q[0], Q[-1]], INK, 4) + circ(*Q[0], 12, GRN) + circ(*Q[-1], 12, RED)
b = pan(25, 100, 320, 410) + wk(w1, 110, 270, BLUE) + many((185, 445, '25 steps', 28), (185, 482, 'this far', 25)) + pan(365, 100, 410, 410) + wk(w2, 450, 270, BLUE) + many((570, 445, '100 steps', 28), (570, 482, 'only about twice as far', 25))
save('expl.16.0', 'Four times the steps, twice as far', b, 'Green: start. Red: end.')
b = ''
for k, (d, t, w) in enumerate((('1 micrometre', '0.05 seconds', 26), ('1 millimetre', 'about 14 hours', 190), ('1 metre', 'about 1,600 years', 560))): y = 120 + k * 140; b += big(60, y + 22, d, 29, INK, 'start') + big(740, y + 22, t, 29, '#b5600c', 'end') + rect(60, y + 42, w if k else 14, 34, (GRN, YEL, RED)[k], 5)
save('expl.16.1', 'How long a protein needs to wander', b, 'The bars are not to scale: the real ones would not fit on any page')
# ---------- 17 protein ----------
b = chain(wig(60, 230, 18, 17, 50, 2), 15) + arrow(385, 250, 470, 250, 7) + folded(620, 250, 1.35, 20) + many((210, 360, 'the chain when it is new', 26), (620, 420, 'the same chain, folded', 26), (400, 490, 'Each bead is one amino acid.', 27))
save('expl.17.0', 'A chain folds into a shape', b, 'A real protein has many more beads')
b = pan(30, 90, 360, 440, '#f4f7ea') + folded(125, 190, .68, 10) + f'<g transform="rotate(70 290 200)">{folded(290, 200, .68, 10, 1)}</g>' + f'<g transform="rotate(160 200 340)">{folded(200, 340, .68, 10, 3)}</g>' + many((210, 450, 'raw: clear and runny', 27), (210, 488, 'each chain is folded', 24))
def tang(s, x=590, y=245): R = random.Random(s); return [(round(x + 130 * math.sin(k * (.55 + s * .07) + s) + R.uniform(-10, 10), 1), round(y + 110 * math.sin(k * (.8 + s * .05) + 2 * s), 1)) for k in range(20)]
b += pan(410, 90, 360, 440) + chain(tang(1), 10) + chain(tang(2), 10, seed=2) + chain(tang(3), 10, seed=4) + many((590, 450, 'cooked: white and solid', 27), (590, 488, 'the chains are in a tangle', 24))
save('expl.17.1', 'What happens in a cooked egg', b)
# ---------- 18 Levinthal ----------
b = ''
for k, (n, s) in enumerate((('1 bead', '3 shapes'), ('2 beads', '9'), ('5 beads', '243'), ('10 beads', '59,049'), ('100 beads', '5 with 47 zeros after it'))): y = 100 + k * 84; b += pan(60, y, 680, 70, WHITE if k < 4 else '#ffe3d6') + big(95, y + 46, n, 29, INK, 'start') + big(705, y + 46, s, 29, '#b5600c', 'end')
save('expl.18.0', 'How many shapes can a chain have?', b, 'Three ways to bend at every bead')
b = path('M60,150 Q120,470 400,490 Q680,470 740,150 L740,540 H60 Z', '#e4d3a8') + ''.join(chain([(x + 20 * k, y + 14 * math.sin(k * 1.4 + x)) for k in range(7)], 9, seed=x) for x, y in ((130, 150), (330, 120), (560, 150))) + arrow(170, 215, 270, 390, 6) + arrow(400, 165, 400, 380, 6) + arrow(620, 215, 520, 390, 6) + folded(400, 440, .5, 8) + many((400, 90, 'loose chains', 26), (400, 530, 'the folded shape', 25))
save('expl.18.1', 'Every way goes down to the same place', b, 'Down means less energy')
# ---------- 19 enzyme ----------
def enz(x, y, s=1, lift=0, f=GRN): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-100,-40 Q-100,-70 -70,-66 L-58,-64 L-58,4 Q-58,16 -46,16 H46 Q58,16 58,4 L58,-64 L70,-66 Q100,-70 100,-40 Q112,70 0,78 Q-112,70 -100,-40 Z', f) + '</g>'
def mm(x, y, left, c): return rect(x - 26, y - 22, 52, 44, c, 10) + circ(x + (26 if left else -26), y, 11, ORA)
b = ''.join(big(142 + 258 * k, 480, t, 26) for k, t in enumerate(('1. they wander in', '2. held together', '3. one new molecule'))) + ''.join(enz(142 + 258 * k, 360, 1) for k in range(3)) + mm(85, 170, True, SKY) + mm(205, 140, False, '#f6d0d0') + arrow(95, 210, 115, 265, 5) + arrow(195, 180, 172, 265, 5) + mm(372, 350, True, SKY) + mm(428, 350, False, '#f6d0d0')
b += rect(606, 130, 54, 44, SKY, 10) + rect(656, 130, 54, 44, '#f6d0d0', 10) + arrow(658, 285, 658, 195, 5)
save('expl.19.0', 'In the pocket the right sides meet', b, 'Green: the enzyme. Orange: the spots that can react.')
b = pan(30, 90, 360, 430) + hill(50, 400, 320, 230) + circ(85, 382, 17, RED) + big(210, 480, 'without the enzyme', 27) + pan(410, 90, 360, 430) + hill(430, 400, 320, 85) + circ(465, 382, 17, RED) + path('M488,360 Q590,265 690,365', w=5, col=RED, extra='stroke-dasharray="11 8"') + path('M108,360 Q150,310 120,290 ', w=5, col='#2f6fb5') + big(590, 480, 'with the enzyme', 27) + big(210, 140, 'high hill', 27) + big(590, 260, 'low hill', 27)
save('expl.19.1', 'The enzyme makes the hill lower', b)
def pkd(x, y, a): return dashed([(x - a, y - 62), (x - 36, y + 10), (x + 36, y + 10), (x + a, y - 62)], RED, 4)
def pk(x, y, a=58, t=0, f=GRN): return f'<g transform="translate({x} {y})">' + path(f'M-95,-30 Q-95,-62 {-a - 8 + t},-62 L{-a + t},-62 L-36,10 H36 L{a - t},-62 Q95,-62 95,-30 Q100,66 0,70 Q-100,66 -95,-30 Z', f) + '</g>'
TR = lambda x, y, c=ORA: poly([(x - 54, y - 36), (x + 54, y - 36), (x + 34, y + 32), (x - 34, y + 32)], c)
b = ''.join(pan(20 + k * 258, 90, 245, 450) for k in range(3))
for x, t1, t2 in ((142, 'fits from', 'the start'), (400, 'closes around', 'the molecule'), (658, 'wobbles until', 'one shape fits')): b += many((x, 480, t1, 26), (x, 514, t2, 26))
b += TR(142, 145) + arrow(142, 188, 142, 222, 4) + pk(142, 310) + TR(400, 145) + arrow(400, 188, 400, 222, 4) + pk(400, 310, 80) + pkd(400, 310, 54) + arrow(304, 232, 336, 232, 4) + arrow(496, 232, 464, 232, 4) + TR(658, 145) + arrow(658, 188, 658, 222, 4) + pk(658, 310) + pkd(658, 310, 80) + pkd(658, 310, 38) + big(142, 430, 'lock and key', 24, TEAL) + big(400, 430, 'hand and glove', 24, TEAL) + big(658, 430, 'catch the moment', 24, TEAL)
save('expl.19.2', 'How does the molecule fit in the pocket?', b, 'Red dashes: other shapes the pocket can take')
# ---------- 20 retinal ----------
Bt = [(0, 0), (30, -18), (60, 0), (90, -18), (120, 0), (132, 36), (112, 64), (130, 94)]; St = [(k * 30, -18 * (k % 2)) for k in range(8)]
def ch(P, x, y): Q = [(x + a, y + c) for a, c in P]; return line(Q, 7) + ''.join(circ(a, c, 13, ORA) for a, c in Q)
def prot(x, y): return path(f'M{x - 40},{y - 75} H{x + 190} Q{x + 225},{y - 75} {x + 225},{y - 40} V{y + 120} Q{x + 225},{y + 150} {x + 190},{y + 150} H{x - 40} Q{x - 75},{y + 150} {x - 75},{y + 120} V{y - 40} Q{x - 75},{y - 75} {x - 40},{y - 75} Z', '#e6c9dd')
b = prot(110, 270) + path('M85,235 H270 V390 H200 V315 H85 Z', WHITE) + ch(Bt, 110, 278) + prot(530, 270) + path('M505,235 H690 V390 H620 V315 H505 Z', WHITE) + ch(St, 522, 282) + wave(330, 160, 110, 14, 3, '#e0a800', 7) + arrow(345, 300, 445, 300, 7) + many((400, 122, 'one packet of light', 25), (185, 470, 'bent: it fits', 27), (605, 470, 'straight: too long', 27), (400, 530, 'Pink: the protein. White: its pocket.', 25))
save('expl.20.0', 'Light straightens the bend', b)
# ---------- 21 smell ----------
b = ''
for k, (n, L) in enumerate((('jasmine', (1, 2, 5, 8)), ('garlic', (0, 3, 5, 6)), ('mango', (2, 4, 7, 8, 9)))):
    y = 170 + k * 130; b += big(100, y + 10, n, 29) + ''.join(path(f'M{200 + j * 58},{y - 28} v44 q0,14 14,14 h16 q14,0 14,-14 v-44 l-12,0 l{-10 + (j * 7) % 12},{18 + (j * 5) % 14} l-12,-{18 + (j * 5) % 14} Z', YEL if j in L else '#e3e6ee') for j in range(10))
b += big(400, 520, 'Ten receptors, the same ten in each row', 26)
save('expl.21.0', 'Each smell switches on a different set', b, 'Only an example: you have about 400 kinds')
# ---------- 22 shape or wiggle ----------
def smell(cx, cy, f, amp, w):
    b = ''.join(spring(cx, cy, *at(cx, cy, 110, a), 7, amp, w) for a in (-90, 30, 150)) + ''.join(circ(*at(cx, cy, 110, a), 30, f) for a in (-90, 30, 150)) + circ(cx, cy, 38, GREY)
    return b
b = pan(30, 90, 360, 400) + smell(210, 265, WHITE, 11, 4) + many((210, 400, 'light hydrogen', 27), (210, 440, 'wiggles fast', 26)) + pan(410, 90, 360, 400) + smell(590, 265, '#5b6478', 11, 4) + many((590, 400, 'heavy hydrogen', 27), (590, 440, 'wiggles more slowly', 26))
save('expl.22.0', 'The same shape, a different wiggle', b, 'Do the two smell the same? The tests don’t agree.')
# ---------- 23 chilli ----------
def skin(x, w, y=330): return rect(x, y, w, 26, '#f2c7ae', 0) + rect(x, y + 44, w, 26, '#f2c7ae', 0)
def gate(x, y, open_, c='#d98a8a', guest=None, pocket=True, odd=False, gc=ORA): # a sensor in the wall of a nerve: two halves, with a pocket on the left side
    g_ = 26 if open_ else 4; b = ''
    L = f'M{x - g_},{y - 70} H{x - 62} ' + (f'Q{x - 84},{y - 70} {x - 84},{y - 50} V{y - 32} ' + (f'l34,16 l-34,16 ' if not odd else f'h22 v12 h-10 v20 h-12 ') if pocket else f'Q{x - 84},{y - 70} {x - 84},{y - 50} ') + f'V{y + 50} Q{x - 84},{y + 70} {x - 62},{y + 70} H{x - g_} Z'
    b += path(L, c) + path(f'M{x + g_},{y - 70} H{x + 62} Q{x + 84},{y - 70} {x + 84},{y - 50} V{y + 50} Q{x + 84},{y + 70} {x + 62},{y + 70} H{x + g_} Z', c)
    if guest: gx, gy = guest; b += poly([(gx - 22, gy - 16), (gx, gy - 16), (gx + 34, gy), (gx, gy + 16), (gx - 22, gy + 16)], gc)
    if open_: b += arrow(x, y - 105, x, y + 112, 6, '#2f6fb5')
    return b
def trio(key, title, c, gc, n2, n3, msg, foot):
    b = ''.join(pan(20 + k * 258, 90, 245, 440) + skin(22 + k * 258, 241, 232) for k in range(3)) + gate(150, 267, False, c) + gate(408, 267, True, c) + gate(666, 267, True, c, (582, 251), gc=gc)
    b += many((142, 425, 'closed', 27), (142, 462, 'no message', 25), (400, 425, n2, 27), (400, 462, msg, 25), (658, 425, n3, 27), (658, 462, msg, 25)) + big(582, 205, '', 20)
    save(key, title, b, foot)
trio('expl.23.0', 'The heat sensor in your mouth', '#e59a8c', '#3f9d4f', 'above 43 °C', 'with capsaicin', 'message: hot!', 'Green: capsaicin in its pocket. Blue: the gate is open.')
trio('expl.23.2', 'The cool sensor in your mouth', '#9cc4e4', '#3f9d4f', 'cool air', 'with menthol', 'message: cool!', 'Green: menthol in its pocket. Blue: the gate is open.')
b = pan(30, 90, 360, 440) + skin(32, 356, 232) + gate(235, 267, True, '#e59a8c', (151, 251), gc='#3f9d4f') + many((210, 430, 'your sensor', 28), (210, 470, 'it fits, the gate opens', 25)) + pan(410, 90, 360, 440) + skin(412, 356, 232) + gate(625, 267, False, '#e59a8c', (492, 251), odd=True, gc='#3f9d4f') + many((590, 430, 'the bulbul’s sensor', 28), (590, 470, 'it doesn’t fit', 25))
save('expl.23.1', 'Nearly the same sensor', b, 'Green: capsaicin. The real shapes are more complicated.')
# ---------- 24 computer ----------
R = random.Random(8); pts = [(round(320 + 210 * r * math.cos(a), 1), round(300 + 180 * r * math.sin(a), 1)) for r, a in ((math.sqrt(R.random()), R.uniform(0, 6.28)) for _ in range(150))]; kp = []
for p in pts:
    if all(math.dist(p, q) > 34 for q in kp): kp.append(p)
b = ''.join(spring(*p, *q, 5, 5, 2.5, '#8a93a8') for i, p in enumerate(kp) for q in kp[i + 1:] if math.dist(p, q) < 64) + ''.join(circ(*p, 11, GREY) for p in kp) + circ(400, 270, 58, '#fff4c2') + mol(400, 272, 30, [('O', (0, .4, 0)), ('H', (-1, -.5, 0)), ('C', (1, -.5, 0))], [(0, 1, 1), (0, 2, 1)], pitch=0, R=18, name=False)
b += many((665, 180, 'the pocket:', 26), (665, 214, 'exact sum', 26), (665, 400, 'the rest: balls', 26), (665, 434, 'and springs', 26)) + line([(590, 190), (460, 255)], 3) + line([(570, 392), (500, 372)], 3)
save('expl.24.0', 'An enzyme in the computer', b)
# ---------- e1 ----------
b = sphere(210, 260, 120, [(0, 0, 1)], 0, 20, '#efe7d3') + f'<ellipse cx="210" cy="260" rx="120" ry="40" fill="none" stroke="{BLUE}" stroke-width="8"/>' + circ(210, 300, 9, RED) + many((210, 430, 'string once around', 27), (530, 200, 'then lay it straight', 27)) + line([(420, 268), (745, 268)], 8, f'stroke="{BLUE}"') + circ(745, 268, 9, RED) + ruler(420, 284, 351, 27) + big(595, 380, '25 centimetres', 30, '#b5600c')
save('setup.e1.0', 'How long is it once around?', b, 'Red: your pen mark')
b = sphere(330, 290, 160, [(0, 1, 0), (.6, .1, .79)], 0, 20) + arc(330, 290, 160, (0, 1, 0), (.6, .1, .79), 0, 20) + big(100, 200, 'string', 27) + line([(145, 192), (362, 170)], 3) + many((650, 290, 'Can this dot', 26), (650, 324, 'go further away?', 26))
save('setup.e1.1', 'Two dots and a string between them', b, 'The string lies on the ball, by the shortest way')
b = sphere(330, 290, 160, [(0, 1, 0), (.75, .5, .43), (-.1, .2, .97)], 0, 20) + big(640, 260, '3 dots', 34) + big(640, 310, '3 gaps', 34) + big(640, 380, 'which is the smallest?', 25)
save('setup.e1.2', 'Now three dots', b, 'Move them until the smallest gap is as big as it can be')
b = rect(200, 100, 400, 430, WHITE, 6) + circ(400, 290, 120, '#f6f2e6') + big(400, 320, '?', 90, GREY) + big(400, 480, 'my guess for 4 dots', 29) + line([(620, 430), (720, 250)], 20, f'stroke="{YEL}"') + poly([(609, 426), (631, 438), (608, 462)], INK)
save('setup.e1.3', 'Draw your guess', b)
b = sphere(330, 290, 160, SQUARE, 0, 25) + ''.join(arrow(x, y, x, y + d, 5, ORA) for x, y, d in ((480, 205, -60), (180, 375, 60))) + many((640, 220, 'start here:', 27), (640, 256, 'a square', 27), (640, 340, 'then move them', 27), (640, 376, 'up or down', 27))
save('setup.e1.4', 'Four dots: can you beat the square?', b, 'A dashed dot is behind the ball')
b = rect(150, 95, 500, 450, WHITE, 6) + ''.join(big(190, 150 + k * 145, t, 29, INK, 'start') + line([(190, 190 + k * 145), (610, 190 + k * 145)], 2, 'stroke="#9aa3b5"') + line([(190, 225 + k * 145), (610, 225 + k * 145)], 2, 'stroke="#9aa3b5"') for k, t in enumerate(('What I thought', 'What I saw', 'Why')))
save('setup.e1.5', 'Write three things', b)
# ---------- a1 ----------
def books(x, y, w, n, cols=('#d9705f', '#7fb069', '#6f9fd8', '#e0b04a')): return ''.join(rect(x, y - 22 * (k + 1), w, 22, cols[k % 4], 3) for k in range(n))
def track(s, h, m, title, key, foot, lab=True): # s: books under the start, h: books in the hill, m: marble height in books
    y = 440; top = y - 22 * s; H = y - 22 * h; b = rect(0, y, 800, 30, '#c9a66b', 0) + books(40, y, 90, s) + line([(128, top), (300, y)], 9) + books(560, y, 90, h) + line([(490, y), (562, H)], 9) + path(f'M662,{y - 72} L760,{y - 62} V{y} H662 Z', SKY) + f'<ellipse class="o" cx="662" cy="{y - 36}" rx="10" ry="36" fill="#fff"/>'
    t = 1 - m / s if s else 0; mx, my = 128 + 172 * t, top + (y - top) * t; b += circ(round(mx + 7, 1), round(my - 17, 1), 15, BLUE)
    if lab: b += arrow(305, y + 52, 485, y + 52, 4) + arrow(485, y + 52, 305, y + 52, 4) + big(395, y + 88, '20 cm', 26) + many((105, top - 50, 'start', 27), (605, H - 24, 'the hill', 27), (720, y - 105, 'cup', 26))
    return b, mx, my, y
b, *_ = track(6, 2, 6, '', '', ''); save('setup.a1.0', 'The marble, the hill and the cup', b)
b, mx, my, y = track(6, 2, 3, '', '', '', False); b += rect(330, 200, 40, 240, '#f4dd8a', 3) + ''.join(line([(330, y - 22 * k), (348, y - 22 * k)], 3) + (big(356, y - 22 * k + 8, str(k), 20) if k else '') for k in range(0, 11)) + dashed([(mx + 20, y - 66), (330, y - 66)], RED, 4) + many((540, 210, 'this start is 3 cm', 27), (540, 244, 'above the table', 27), (605, 380, '2 cm', 25))
save('setup.a1.1', 'Measure straight up from the table', b, 'Let it go, don’t push')
b, mx, my, y = track(10, 4, 10, '', '', '', False); b += many((605, 335, '4 cm', 27), (400, 200, 'How high do you have to start now?', 27))
save('setup.a1.2', 'A higher hill', b, 'More books under the start too')
def table(x, y, w, heads, rows, hs=58):
    n = len(heads); b = ''
    for r, row in enumerate([heads] + rows): b += ''.join(rect(x + k * w, y + r * hs, w, hs, '#f3e6c4' if r == 0 else WHITE, 0) + big(x + k * w + w / 2, y + r * hs + hs * .65, c, 27) for k, c in enumerate(row))
    return b
save('setup.a1.3', 'What did you find?', table(120, 150, 280, ('hill', 'lowest start'), [('2 cm', ''), ('4 cm', ''), ('6 cm', '')], 80), 'Is there a rule in your numbers?')
# ---------- a2 ----------
def star(cx, cy, r, f, short=None, k=.45): return poly([at(cx, cy, (r if j % 2 == 0 else r * k) * (.58 if short is not None and j == short * 2 else 1), -90 + 36 * j) for j in range(10)], f)
b = star(170, 270, 100, ORA) + star(420, 270, 140, '#c9d4e6') + rect(590, 180, 160, 160, '#b8d8a8', 2) + many((170, 440, 'capsaicin', 28), (170, 476, '5 cm wide', 25), (420, 440, 'a bigger star', 28), (420, 476, '7 cm wide', 25), (670, 440, 'a square', 28), (670, 476, 'sides of 5 cm', 25))
save('setup.a2.0', 'Three molecules made of card', b)
b = rect(60, 110, 340, 360, '#f2c7ae', 8) + star(230, 270, 112, '#fff6e0') + big(230, 445, 'my heat sensor', 28) + star(600, 270, 100, ORA) + arrow(485, 270, 385, 270, 7) + big(600, 420, 'Does it go in?', 28)
save('setup.a2.1', 'Cut a hole for the star', b, 'The hole is a little bigger than the star')
b = rect(40, 110, 340, 360, '#f2c7ae', 8) + star(210, 270, 112, '#fff6e0') + big(210, 445, 'my heat sensor', 28) + rect(420, 110, 340, 360, '#f2c7ae', 8) + star(590, 270, 112, '#fff6e0', 1) + big(590, 445, 'bird', 28) + big(590, 148, 'one short point', 25) + arrow(655, 160, 665, 222, 4)
save('setup.a2.2', 'The bulbul’s card is a little different', b)
def face(x, y): return circ(x, y, 80, '#c98d5f') + path(f'M{x - 82},{y - 10} Q{x - 80},{y - 100} {x},{y - 96} Q{x + 80},{y - 100} {x + 82},{y - 10} Q{x + 40},{y - 60} {x - 82},{y - 10} Z', '#2b2320') + dot(x - 28, y + 2, 8) + dot(x + 28, y + 2, 8) + path(f'M{x - 26},{y + 40} Q{x},{y + 26} {x + 26},{y + 40}', w=6, col='#7a2f2a')
def bulbul(x, y): return path(f'M{x - 40},{y + 50} L{x - 130},{y + 120} L{x - 100},{y + 130} L{x},{y + 90} Z', '#3c312c') + f'<ellipse class="o" cx="{x}" cy="{y + 50}" rx="76" ry="54" transform="rotate(-28 {x} {y + 50})" fill="#8a7564"/>' + f'<ellipse cx="{x - 42}" cy="{y + 98}" rx="22" ry="14" fill="#c0392b"/>' + circ(x + 56, y - 14, 40, '#2b2320') + poly([(x + 32, y - 42), (x + 44, y - 72), (x + 66, y - 50)], '#2b2320') + poly([(x + 92, y - 22), (x + 124, y - 10), (x + 92, y - 2)], '#4a4a4a') + circ(x + 66, y - 22, 7, WHITE) + line([(x - 2, y + 100), (x - 6, y + 138)], 5) + line([(x + 20, y + 98), (x + 20, y + 138)], 5)
b = face(190, 250) + bulbul(590, 230) + CH(388, 330, .6) + many((190, 400, 'you: it burns', 28), (600, 420, 'the bulbul: no burn', 27), (400, 520, 'So where is the heat?', 32, '#b5600c'))
save('setup.a2.3', 'The same chilli', b)
# ---------- a3 ----------
def strip(y, a, z, x0=40, w=720, big_=4): return rect(x0 - 15, y, w + 30, 70, WHITE, 5) + ''.join(line([(round(x0 + w * (k - a) / (z - a), 1), y), (round(x0 + w * (k - a) / (z - a), 1), y + (26 if k % big_ == 0 else 15))], 3) + (big(round(x0 + w * (k - a) / (z - a), 1), y + 56, str(abs(k)), 25) if k % big_ == 0 else '') for k in range(a, z + 1))
def button(x, y, r=24): return circ(x, y, r, BLUE) + ''.join(dot(x + a, y + c, 3.5, WHITE) for a in (-6, 6) for c in (-6, 6))
b = strip(260, -16, 16) + button(400, 225) + arrow(440, 190, 560, 190, 6) + arrow(360, 190, 240, 190, 6) + many((640, 200, 'heads', 28), (165, 200, 'tails', 28)) + circ(400, 430, 48, YEL) + big(400, 441, '₹', 36) + big(560, 440, 'toss the coin', 27)
save('setup.a3.0', 'Start at 0', b)
b = strip(420, -4, 4, 120, 560, 1)
for k, (p, q_, t) in enumerate(((0, 1, 'heads'), (1, 2, 'heads'), (2, 1, 'tails'), (1, 2, 'heads'))): y = 130 + k * 60; X = lambda v: 400 + 70 * v; b += arrow(X(p), y, X(q_), y, 7, BLUE if q_ > p else RED) + big(170, y + 9, f'{k + 1}. {t}', 27)
b += button(540, 388)
save('setup.a3.1', 'One walk of four tosses', b, 'It ended 2 away from 0. Yours can end somewhere else.')
b = pan(50, 90, 330, 450) + pan(420, 90, 330, 450) + ''.join(big(x, 138, t, 28) + ''.join(rect(x - 115 + (k % 5) * 48, 180 + (k // 5) * 80, 40, 56, '#f6f2e6', 4) for k in range(10)) + big(x, 400, 'average:', 27) + rect(x - 50, 430, 100, 60, '#fff1b8', 6) for x, t in ((215, '4 tosses'), (585, '16 tosses')))
save('setup.a3.2', 'Ten walks of each kind', b)
b = circ(170, 290, 62, '#dff0d0') + circ(520, 290, 186, '#dff0d0') + circ(108, 290, 10, RED) + circ(334, 290, 10, RED) + dashed([(118, 290), (222, 290)], RED, 4) + dashed([(344, 290), (696, 290)], RED, 4) + many((170, 400, '1 second', 29), (520, 260, '3 times as wide', 28), (520, 340, '? seconds', 30))
save('setup.a3.3', 'How long in the wider cell?', b)
# ---------- a4 ----------
def straw(x, y, L, c=RED): return rect(x, y, L, 16, WHITE, 4) + ''.join(poly([(x + k, y), (x + k + 9, y), (x + k + 3, y + 16), (x + k - 6, y + 16)], c) for k in range(8, int(L) - 8, 24))
b = ''.join(straw(60 + (k % 2) * 160, 120 + (k // 2) * 40, 130) for k in range(11)) + ''.join(straw(60 + k * 95, 430, 65, '#7a5fc0') for k in range(3)) + many((195, 400, '11 long ones, 6 cm', 26), (195, 490, '3 short ones, 3 cm', 26)) + ''.join(circ(470 + k * 82, 180, 32, '#c98d5f') for k in range(4)) + big(593, 260, '4 balls of clay', 26) + ''.join(circ(460 + (k % 6) * 52, 330 + (k // 6) * 54, 17, YEL) for k in range(11)) + big(593, 450, '11 beads', 26)
save('setup.a4.0', 'What you need', b)
CL, BD, SP = '#c98d5f', YEL, '#cbb9f0'
def model(cx, cy, L, kinds, dirs=TETRA, yaw=18, pitch=14, R=32, short=True):
    A = [(CL, (0, 0, 0))]; B = []; extra = ''
    for k_, v in zip(kinds, dirs):
        if k_ == 'b': A.append((BD, v)); B.append((0, len(A) - 1, 1))
        elif short: x, y, z = rot(v, yaw, pitch); extra += line([(cx, cy), (round(cx + L * .78 * x, 1), round(cy - L * .78 * y, 1))], 17) + line([(cx, cy), (round(cx + L * .78 * x, 1), round(cy - L * .78 * y, 1))], 10, f'stroke="{SP}"')
    return extra + mol(cx, cy, L, A, B, yaw=yaw, pitch=pitch, R=R * 1.25, name=False)
WD = [TETRA[0], TETRA[1], TETRA[3], TETRA[2]]
b = model(330, 310, 190, 'bbbb', R=40) + many((640, 220, 'one up,', 29), (640, 258, 'three down', 29), (640, 296, 'and out', 29), (640, 390, 'a bead on', 27), (640, 424, 'each end', 27))
save('setup.a4.1', 'Methane', b)
LR = [(1, 0, 0), (-1, 0, 0)]; TW = [rot(v, 0, 0) for v in TETRA]
def water_m(cx, cy, L, short=True): # two beads left and right below, short straws up, front and back
    D = [(-.8165, -.5774, 0), (.8165, -.5774, 0), (0, .5774, .8165), (0, .5774, -.8165)]; return model(cx, cy, L, 'bbss', D, 28, 16, 28, short)
b = ''.join(pan(20 + k * 258, 90, 245, 440) for k in range(3)) + model(142, 270, 92, 'sbbb', R=28) + water_m(400, 255, 92) + model(658, 260, 84, 'bb', LR, 0, 0, 28)
b += many((142, 420, 'ammonia', 28), (142, 458, '3 long, 1 short', 24), (400, 420, 'water', 28), (400, 458, '2 long, 2 short', 24), (658, 420, 'carbon dioxide', 28), (658, 458, '2 long', 24))
save('setup.a4.2', 'The other three', b, 'Purple: the short straws. They have no bead.')
b = ''.join(pan(20 + (k % 2) * 390, 85 + (k // 2) * 240, 370, 225) for k in range(4)) + model(120, 200, 74, 'bbbb', R=22) + model(510, 195, 74, 'sbbb', R=22, short=False) + water_m(120, 420, 76, False) + model(510, 440, 66, 'bb', LR, 0, 0, 22)
b += many((290, 190, 'methane', 27), (290, 226, '?', 34, '#b5600c'), (685, 190, 'ammonia', 27), (685, 226, '?', 34, '#b5600c'), (290, 430, 'water', 27), (290, 466, '?', 34, '#b5600c'), (683, 390, 'carbon dioxide', 23), (683, 480, '?', 34, '#b5600c'))
save('setup.a4.3', 'Look only at the balls. What shapes are they?', b)
# ---------- p1 ----------
GL = lambda x, y: path(f'M{x - 50},{y} L{x - 40},{y + 140} H{x + 40} L{x + 50},{y} Z', WHITE) + path(f'M{x - 46},{y + 40} L{x - 39},{y + 136} H{x + 39} L{x + 46},{y + 40} Z', '#bfe1f4')
RI = lambda x, y, r=22: circ(x, y, r, '#fffdf2') + ''.join(f'<ellipse cx="{x + a}" cy="{y + c}" rx="8" ry="4" fill="#fff" stroke="#cbbf98" stroke-width="2" transform="rotate({t} {x + a} {y + c})"/>' for a, c, t in ((-8, -6, 20), (6, -8, -30), (0, 6, 60), (10, 6, 10), (-10, 8, -20)))
b = f'<ellipse class="o" cx="150" cy="270" rx="70" ry="38" fill="#c3c9d4"/>' + line([(218, 270), (330, 250)], 14, 'stroke="#c3c9d4"') + RI(150, 262) + GL(430, 180) + poly([(540, 320), (650, 300), (640, 230), (530, 250)], WHITE) + circ(715, 260, 54, WHITE) + line([(715, 260), (715, 222)], 5) + line([(715, 260), (742, 260)], 5) + many((170, 400, 'rice, small as a pea', 24), (430, 400, 'water', 25), (590, 400, 'tissue', 25), (715, 400, 'clock', 25))
save('setup.p1.0', 'Chew a tiny ball of rice', b, 'First for 30 seconds, then a new one for 2 minutes')
b = f'<ellipse class="o" cx="400" cy="290" rx="330" ry="150" fill="#eef1f6"/>' + circ(190, 280, 40, '#e0b978') + ''.join(dot(190 + a, 280 + c, 5, '#9c6b30') for a, c in ((-14, -8), (10, 4), (-4, 16), (16, -16))) + rect(365, 250, 70, 60, '#f3dd8c', 16) + RI(610, 280, 34) + many((190, 365, 'roti', 28), (400, 365, 'potato', 28), (610, 365, 'rice', 28), (400, 500, 'Chew roti and potato. Only hold the rice in your cheek.', 25))
save('setup.p1.1', 'Three tiny pieces, 2 minutes each', b)
b = rect(130, 90, 600, 380, WHITE, 0) + ''.join(line([(130, 470 - 72 * k), (730, 470 - 72 * k)], 2, 'stroke="#c9cfdb"') + big(105, 480 - 72 * k, str(k), 25) for k in range(6)) + ''.join(f'<rect x="{155 + k * 115}" y="120" width="76" height="350" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="8 7"/>' + big(193 + k * 115, 502, t, 23) + big(193 + k * 115, 530, u, 23) for k, (t, u) in enumerate((('rice', '30 s'), ('rice', '2 min'), ('roti', '2 min'), ('potato', '2 min'), ('rice', 'held'))))
save('setup.p1.2', 'How sweet was it, from 0 to 5?', b, 'Colour each bar up to your number')
# ---------- ch1 ----------
ST = lambda a, c, w=13, col='#f0932b': line([a, c], w + 4) + line([a, c], w - 2, f'stroke="{col}"')
def cube(x, y, s, lean=0, diag=False):
    d = s * .42; F = [(x, y), (x + s, y), (x + s + lean, y - s), (x + lean, y - s)]; K = [(a + d, c - d * .6) for a, c in F]; b = ''
    b += ''.join(ST(K[i], K[(i + 1) % 4], 10) for i in range(4)) + ''.join(ST(F[i], K[i], 10) for i in range(4))
    if diag: b += ST(F[1], K[2], 9, BLUE) + ST(F[3], K[2], 9, BLUE) + ST(F[0], K[1], 9, BLUE) + ST(F[0], F[2], 9, BLUE)
    b += ''.join(ST(F[i], F[(i + 1) % 4], 10) for i in range(4))
    return b + ''.join(circ(*p, 14, CL) for p in F + K)
def pyr(x, y, s): P = [(x, y), (x + s, y - 20), (x + s * .55, y + 50), (x + s * .52, y - s * .8)]; return ''.join(ST(P[i], P[j], 10) for i in range(4) for j in range(i + 1, 4)) + ''.join(circ(*p, 14, CL) for p in P)
b = cube(120, 430, 170) + big(240, 500, 'before', 28) + cube(440, 430, 170, 75) + arrow(405, 215, 485, 215, 8, RED) + big(450, 180, 'push', 27, '#b3261e') + big(590, 500, 'after', 28)
save('setup.ch1.0', 'The cube leans over', b, '12 straws and 8 balls of clay')
b = pyr(70, 420, 210) + arrow(80, 250, 145, 250, 8, RED) + big(190, 520, 'a pyramid: 6 straws', 27) + cube(470, 440, 170, 0, True) + arrow(390, 290, 455, 290, 8, RED) + big(590, 520, 'a cube with slanting straws', 26) + many((90, 215, 'push', 27, '#b3261e'), (405, 255, 'push', 27, '#b3261e'))
save('setup.ch1.1', 'Push again. Do they lean?', b)
L_, R_ = [(200, 480), (560, 480)], [(240, 230), (520, 230)]
b = rect(0, 490, 800, 110, '#d8c08e', 0) + ''.join(ST(a, c, 11) for a, c in ((L_[0], R_[0]), (L_[1], R_[1]), (R_[0], R_[1]), (L_[0], (380, 480)), ((380, 480), L_[1]), ((380, 480), R_[0]), ((380, 480), R_[1]), ((290, 450), (620, 450)), ((620, 450), (570, 205)), ((290, 205), (570, 205)), ((290, 450), (290, 205)), (R_[0], (290, 205)), (R_[1], (570, 205)), (L_[0], (290, 450)), (L_[1], (620, 450)), (L_[1], (570, 205)))) + ''.join(circ(*p, 13, CL) for p in L_ + R_ + [(380, 480), (290, 450), (620, 450), (290, 205), (570, 205)]) + poly([(225, 212), (535, 212), (595, 180), (285, 180)], '#d9705f') + rect(225, 212, 310, 14, '#f6f2e6', 2)
b += rect(690, 222, 44, 268, '#f4dd8a', 3) + ''.join(line([(690, 490 - 12.5 * k), (690 + (24 if k % 5 == 0 else 12), 490 - 12.5 * k)], 2) for k in range(21)) + big(712, 205, '20 cm', 25) + big(410, 150, 'a light notebook', 26)
save('setup.ch1.2', 'A table with triangles', b)
b = rect(150, 95, 500, 450, WHITE, 6) + ''.join(big(190, 150 + k * 145, t, 28, INK, 'start') + line([(190, 205 + k * 145), (610, 205 + k * 145)], 2, 'stroke="#9aa3b5"') for k, t in enumerate(('What I changed', 'How many triangles', 'What I would try next')))
save('setup.ch1.3', 'Write down what worked', b)
# ---------- g1 ----------
def die(x, y, n, s=90): D = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}[n]; return rect(x - s / 2, y - s / 2, s, s, WHITE, 14) + ''.join(dot(x + a * s * .27, y + c * s * .27, 9) for a, c in D)
def card(x, y, t, u, f, w=130, h=180): return rect(x - w / 2, y - h / 2, w, h, f, 12) + big(x, y - 4, t, 30) + (big(x, y + 40, u, 30 if len(u) < 4 else 24) if u else '')
b = ''.join(rect(95 + k * 5, 160 - k * 4, 140, 200, GRN, 12) for k in range(5)) + ''.join(rect(330 + k * 5, 160 - k * 4, 140, 200, ORA, 12) for k in range(3)) + many((180, 410, '12 hill cards', 27), (405, 410, '6 helper cards', 27)) + die(590, 250, 5) + die(700, 250, 2) + big(645, 410, 'two dice', 27)
save('setup.g1.0', 'Two piles and two dice', b)
b = card(150, 270, 'Hill', '4', '#cfe3b4') + die(400, 250, 5) + die(620, 250, 2) + many((400, 160, 'energy', 28), (620, 160, 'aim', 28), (400, 350, '5 is more than 4', 25), (620, 350, '1 to 4 is good', 25)) + tick(400, 410) + tick(620, 410)
save('setup.g1.1', 'Hard enough, and the right sides', b, 'Both are good, so you get 1 point')
b = card(110, 270, 'Hill', '5', '#cfe3b4') + die(290, 250, 3) + big(375, 264, '+', 46) + card(465, 270, 'Heat', 'add 2', '#f7c79b') + die(680, 250, 1) + many((290, 160, 'energy', 28), (680, 160, 'aim', 28), (370, 420, '3 + 2 = 5, just enough', 27), (680, 350, '1 to 4 is good', 25)) + tick(370, 470) + tick(680, 410)
save('setup.g1.2', 'A helper card can save a bump', b)
def tally(x, y, n): return ''.join(line([(x + k * 20, y), (x + k * 20, y + 40)], 6) for k in range(min(n, 4))) + (line([(x - 10, y + 34), (x + 70, y + 6)], 6) if n > 4 else '')
b = table(90, 130, 310, ('player 1', 'player 2'), [('', ''), ('', '')], 110) + many((245, 270, 'worked', 24, TEAL), (555, 270, 'worked', 24, TEAL), (245, 380, 'failed', 24, '#b3261e'), (555, 380, 'failed', 24, '#b3261e')) + tally(215, 285, 2) + tally(540, 285, 1) + tally(205, 395, 4) + tally(515, 395, 5)
save('setup.g1.3', 'Count what worked and what failed', b, 'Here 3 bumps worked and 9 failed')
# ---------- what you need ----------
def need(key, items): save(key, 'What you need', pan(30, 85, 740, 480, '#f6e7bf') + ''.join(f(130 + (k % 3) * 270, 200 + (k // 3) * 225) + big(130 + (k % 3) * 270, 300 + (k // 3) * 225, t, 25) for k, (t, f) in enumerate(items)))
need('flow.e1', [('paper', lambda x, y: rect(x - 50, y - 60, 90, 115, '#e9e9e4', 3) + ''.join(line([(x - 38, y - 40 + 16 * k), (x + 28, y - 40 + 16 * k)], 3, 'stroke="#8a8f99"') for k in range(6))), ('tape', lambda x, y: circ(x, y, 50, '#e7d39a') + circ(x, y, 26, '#f6e7bf')), ('string', lambda x, y: ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{24 + 9 * k}" ry="{20 + 8 * k}" fill="none" stroke="{BLUE}" stroke-width="6"/>' for k in range(4))), ('a pen', lambda x, y: line([(x - 45, y + 40), (x + 45, y - 40)], 20, f'stroke="{RED}"')), ('round stickers', lambda x, y: ''.join(circ(x - 40 + 40 * (k % 3), y - 20 + 42 * (k // 3), 15, RED) for k in range(6))), ('a ruler', lambda x, y: ruler(x - 90, y - 20, 180, 15))])
need('flow.a1', [('a marble', lambda x, y: circ(x, y, 32, BLUE) + dot(x - 10, y - 12, 7, WHITE)), ('stiff cards', lambda x, y: rect(x - 60, y - 45, 100, 75, '#e0b978', 3) + rect(x - 40, y - 25, 100, 75, '#efd3a0', 3)), ('thin books', lambda x, y: books(x - 60, y + 50, 120, 4)), ('a cup', lambda x, y: path(f'M{x - 40},{y - 45} h80 l-10,95 h-60 Z', SKY)), ('tape', lambda x, y: circ(x, y, 50, '#e7d39a') + circ(x, y, 26, '#f6e7bf')), ('a ruler', lambda x, y: ruler(x - 90, y - 20, 180, 15))])
need('flow.a4', [('clay', lambda x, y: circ(x - 24, y + 8, 34, CL) + circ(x + 34, y - 6, 28, CL)), ('straws', lambda x, y: straw(x - 80, y - 30, 160) + straw(x - 80, y, 160) + straw(x - 80, y + 30, 160)), ('beads', lambda x, y: ''.join(circ(x - 50 + 34 * (k % 4), y - 30 + 34 * (k // 4), 14, YEL) for k in range(12))), ('scissors', lambda x, y: line([(x - 50, y - 45), (x + 40, y + 30)], 12, 'stroke="#aab2c2"') + line([(x - 50, y + 30), (x + 40, y - 45)], 12, 'stroke="#aab2c2"') + circ(x + 56, y + 40, 20, RED) + circ(x + 56, y - 54, 20, RED))])
# ---------- flashcards ----------
def mist(x, y, r, n, s): # where the electrons are likely to be, as dots
    R = random.Random(s); return ''.join(dot(*at(x, y, r * R.uniform(.12, 1) ** 1.3, R.uniform(0, 360)), 3.5, '#2f6fb5') for _ in range(n))
b = circ(400, 290, 100, '#f6f2e6') + circ(170, 290, 16, '#2f6fb5') + circ(620, 290, 70, '#f6f2e6') + flat(620, 275, 40, R=22, name=False) + f'<circle cx="400" cy="290" r="100" fill="#fff" stroke="{INK}" stroke-width="4"/>' + mist(400, 290, 88, 150, 3) + circ(400, 290, 11, RED) + many((170, 440, 'an electron', 27), (400, 440, 'an atom', 27), (620, 440, 'a molecule', 27))
save('term.4', 'These are all particles', b, 'Not to scale')
b = f'<ellipse cx="400" cy="290" rx="270" ry="140" fill="#cfe0f5" stroke="#7fa6d6" stroke-width="3"/>' + ''.join(dot(round(400 + max(-200, min(200, RR.gauss(0, 95))), 1), round(290 + max(-80, min(80, RR.gauss(0, 42))), 1), 4, '#2f6fb5') for _ in range(260)) + pm(270, 290, '+', 34) + pm(530, 290, '+', 34) + big(400, 490, 'The rules say where the electrons are likely to be.', 27)
save('term.24', 'Electrons in a molecule make a cloud', b, 'Blue: the two electrons. Red: the two protons.')
b = wk(walk(0, 0, 40, 40, next(s for s in range(999) if 180 < math.dist((0, 0), walk(0, 0, 40, 40, s)[-1]) < 260 and max(max(abs(c) for c in p) for p in walk(0, 0, 40, 40, s)) < 215 and walk(0, 0, 40, 40, s)[-1][0] > 150)), 300, 310, BLUE)
save('term.36', 'A random walk', b, 'Green: start. Red: end. Chance decides every step.')
b = f'<ellipse class="o" cx="250" cy="290" rx="130" ry="70" fill="#c3c9d4"/>' + f'<ellipse cx="250" cy="284" rx="108" ry="52" fill="#9fd3ee"/>' + line([(375, 285), (560, 250)], 24, 'stroke="#c3c9d4"') + many((400, 430, '6 with 23 zeros after it:', 30), (400, 475, '600,000,000,000,000,000,000,000', 32, '#b5600c'), (400, 515, 'molecules', 30))
save('term.40', 'One mole of water fits in a big spoon', b)
b = pan(30, 90, 360, 440) + skin(32, 356, 232) + gate(215, 267, False, '#e59a8c') + big(210, 440, 'closed', 30) + pan(410, 90, 360, 440) + skin(412, 356, 232) + gate(595, 267, True, '#e59a8c') + big(590, 440, 'open: it’s too hot!', 28)
save('term.48', 'The heat sensor in your skin', b)
b = circ(220, 290, 110, '#f6f2e6') + mist(220, 290, 104, 130, 4) + pm(220, 290, '+', 34) + circ(580, 290, 110, '#f6f2e6') + mist(580, 290, 104, 130, 5) + pm(552, 290, '+', 34) + circ(612, 290, 32, GREY) + many((220, 450, 'hydrogen', 29), (580, 450, 'deuterium', 29), (580, 490, 'about twice as heavy', 25)) + line([(660, 380), (622, 318)], 3) + big(700, 410, 'a neutron', 25)
save('term.54', 'Two kinds of hydrogen', b, 'Blue dots: where the one electron may be')
b = rect(90, 180, 380, 240, '#e4e8ef', 12) + rect(120, 210, 250, 180, '#3a4358', 8) + circ(420, 250, 18, WHITE) + circ(420, 320, 18, WHITE) + ''.join(wave(150, y, 80, 12, 1.5, '#f0932b', 5) for y in (260, 300, 340)) + flat(305, 285, 42, R=24, name=False) + path('M305,222 A62,62 0 0 1 362,270', w=5, col=YEL) + many((620, 250, 'microwaves make', 26), (620, 284, 'the water in', 26), (620, 318, 'food turn', 26))
save('term.56', 'Inside a microwave oven', b)
b = buck(400, 290, 185, YEL, False) + line([(520, 190), (610, 130)], 4) + many((690, 122, 'a ring of six', 26), (680, 440, 'yellow:', 26), (680, 472, 'a ring of five', 26), (110, 440, 'each ball:', 26), (110, 472, 'a carbon atom', 26))
save('term.18', 'Buckminsterfullerene: 60 carbon atoms', b, '12 rings of five and 20 rings of six, like a football')
b = co2(400, 200, 130, R=56, fs=34) + big(400, 320, 'one carbon, two oxygens', 29) + path('M330,370 h140 l-16,160 h-108 Z', SKY) + ''.join(circ(x, y, r, WHITE) for x, y, r in ((370, 500, 7), (395, 460, 8), (430, 490, 7), (420, 420, 9), (375, 410, 9), (445, 395, 8))) + big(625, 455, 'the bubbles in soda', 27)
save('term.16', 'Carbon dioxide', b)
b = circ(300, 300, 190, '#5a4632') + big(300, 290, 'a hair, cut across', 29, WHITE) + big(300, 330, '70 micrometres', 29, WHITE) + dot(560, 300, 2.7, '#2b8a3e') + loop(560, 300, 18, 18) + line([(573, 285), (625, 225)], 4) + many((650, 170, 'a small bacterium:', 27), (650, 206, '1 micrometre', 29))
save('term.26', 'How big is a micrometre?', b, 'Drawn to scale: 70 bacteria side by side cross the hair')
P = lambda s: [(round(90 + 620 * k / 120, 1), round(270 + 75 * math.sin(k / 120 * 3 * 2 * math.pi + s), 1)) for k in range(121)]
A, B = P(0), P(math.pi); b = ''.join(line([A[k], ((A[k][0]), (A[k][1] + B[k][1]) / 2)], 9, f'stroke="{(RED, BLUE, GRN, YEL)[k // 5 % 4]}"') + line([(A[k][0], (A[k][1] + B[k][1]) / 2), B[k]], 9, f'stroke="{(BLUE, RED, YEL, GRN)[k // 5 % 4]}"') for k in range(5, 120, 5) if abs(A[k][1] - B[k][1]) > 25) + line(A, 9) + line(B, 9)
save('term.45', 'A short piece of DNA', b + big(400, 430, 'The order of the coloured pieces is the instruction', 27) + big(400, 466, 'for building a protein.', 27), 'The real molecule is millions of pieces long')
def rec(x, full): return path(f'M{x - 130},300 H{x - 48} L{x - 30},380 H{x + 30} L{x + 48},300 H{x + 130} V470 H{x - 130} Z', '#f2b4c4') + poly([(x - 44, 300), (x - 28, 374), (x + 28, 374), (x + 44, 300)] if full else [(x - 44, 150), (x - 28, 224), (x + 28, 224), (x + 44, 150)], ORA)
b = rec(200, False) + arrow(200, 236, 200, 290) + rec(590, True) + many((200, 125, 'a jasmine molecule', 27), (200, 505, 'receptor with a pocket', 27), (590, 505, 'the molecule sits in it', 27)) + arrow(590, 255, 590, 150, 7, '#2b8a3e') + big(590, 125, 'message: jasmine!', 27)
save('term.47', 'A receptor in your nose', b)
# ---------- why a full shell is steady ----------
b = atom(270, 290, 8, 8, 'Ne', rs=(70, 150), fs=30) + big(270, 500, '10 protons pull on all of them', 26) + circ(600, 200, 13, BLUE) + arrow(578, 205, 492, 228, 5) + cross(462, 235) + many((640, 265, 'one more electron', 26), (640, 300, 'finds no place here', 26))
save('expl.2.2', 'Neon: a full outer shell', b, 'Nothing leaves easily, and nothing more fits in')

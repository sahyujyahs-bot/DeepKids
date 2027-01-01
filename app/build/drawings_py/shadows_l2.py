"""Every drawing of the Shadows lesson (sci.light.shadows.L2). Each shadow is worked out from where the light is, so that
it falls on the far side of the thing, starts at the thing and has the right length.
python3 app/build/drawings_py/shadows_l2.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py (the pictures on the game cards are card.<game>.<n>)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly
from l45_h4 import rect, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
INK = '#1f2440'; SH = '#3a3f58'; LITE = '#fff3bd'; DIM = '#e6dbc3'; BEAM = '#ffd84a'; RAY = '#d98b00'; SKIN = '#c98f62'
CARD = '#b98a56'; WOOD = '#c9a06a'; STEEL = '#c3cad6'; RED = '#d23c2a'; BLUE = '#2f6fb5'; WALLC = '#d9c8a4'; GREEN = '#5fae4a'


def save(key, body): open(f'{O}/{key}.svg', 'w').write(wrap(body))
def bg(col=DIM): return f'<rect width="800" height="600" fill="{col}"/>'
def flat(x, y, w, h, f, r=0, op=1): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" opacity="{op}"/>'
def disc(x, y, r, f, op=1): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" opacity="{op}"/>'
def area(pts, f, op=1): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{f}" opacity="{op}"/>'
def seg(a, b, col=RAY, w=3, dash=''): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def at(body, x, y, s=1, rot=0): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s})">{body}</g>'
def about(body, L, k): return f'<g transform="translate({L[0]} {L[1]}) scale({k}) translate({-L[0]} {-L[1]})">{body}</g>'
def q(x, y, size=90, col=TEAL): return big(x, y, '?', size, col)
BLUR = '<filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter>'
def soft(body): return BLUR + f'<g filter="url(#bl)">{body}</g>'


# ---------- things
def torch(x, y, ang=0, on=True, s=1.0):
    """A torch whose bright front is at (x, y), pointing along ang (0 is to the right, 90 is down)."""
    b = rect(-128, -17, 96, 34, '#e0533d', 8) + poly([(-36, -21), (0, -30), (0, 30), (-36, 21)], '#8f96a6') + rect(-100, -24, 26, 9, '#1f2440', 3)
    b += f'<ellipse class="o" cx="0" cy="0" rx="7" ry="29" fill="{BEAM if on else "#8a8fa0"}"/>'
    return at(b, x, y, s, ang)


def fingers(spread): return ([-36, -12, 12, 36], [-20, -7, 6, 19] if spread else [-3, -1, 1, 3], [78, 96, 90, 70])
def hand_parts(spread=True, arm=True, up=(1, 1, 1, 1), thumb=True):
    bx, an, ln = fingers(spread)
    p = ['<rect x="-48" y="-10" width="96" height="100" rx="30" {A}/>']
    for i in range(4):
        if up[i]: p.append(f'<rect x="{bx[i]-11}" y="{5-ln[i]}" width="22" height="{ln[i]+16}" rx="11" transform="rotate({an[i]} {bx[i]} 5)" {{A}}/>')
    if thumb: p.append(f'<rect x="-56" y="{50-62}" width="24" height="78" rx="12" transform="rotate({-62 if spread else -28} -44 50)" {{A}}/>')
    if arm: p.append('<rect x="-30" y="70" width="60" height="700" {A}/>')
    return p


def shape(parts, fill, outline=True):
    """Several overlapping parts as one flat shape: the outline is drawn first, then the fill covers the inner lines."""
    o = ''.join(p.replace('{A}', f'fill="{fill}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"') for p in parts) if outline else ''
    return o + ''.join(p.replace('{A}', f'fill="{fill}"') for p in parts)


def hand(x, y, s=1.0, fill=SKIN, outline=True, rot=0, **kw): return at(shape(hand_parts(**kw), fill, outline), x, y, s, rot)
def tips(x, y, s, spread=True):
    bx, an, ln = fingers(spread)
    t = [(x + s * (bx[i] + ln[i] * math.sin(math.radians(an[i]))), y + s * (5 - ln[i] * math.cos(math.radians(an[i])))) for i in range(4)]
    a = math.radians(-62 if spread else -28)
    return [(x + s * (-44 + 62 * math.sin(a)), y + s * (50 - 62 * math.cos(a)))] + t


def elephant(fill, eye=None, stick=True):
    p = [f'<ellipse cx="0" cy="-72" rx="76" ry="48" fill="{fill}"/>', f'<circle cx="80" cy="-98" r="37" fill="{fill}"/>',
         f'<path d="M108,-92 Q132,-60 122,-22 Q120,-8 136,-14" fill="none" stroke="{fill}" stroke-width="17" stroke-linecap="round"/>',
         f'<path d="M-72,-90 Q-96,-70 -90,-44" fill="none" stroke="{fill}" stroke-width="7" stroke-linecap="round"/>']
    p += [flat(x, -48, 21, 48, fill, 4) for x in (-60, -30, 22, 50)]
    if stick: p.append(flat(-5, -30, 10, 170, fill if fill == SH else '#8a5a3a', 3))
    if eye: p.append(disc(90, -106, 6, eye))
    return ''.join(p)


def crow(fill, eye=None, stick=True, paint=False):
    p = []
    if stick: p.append(flat(-5, -34, 10, 170, fill if fill == SH else '#8a5a3a', 3))
    p += [f'<ellipse cx="0" cy="-60" rx="64" ry="35" transform="rotate(-10 0 -60)" fill="{fill}"/>', f'<circle cx="58" cy="-94" r="25" fill="{fill}"/>',
          area([(78, -104), (122, -92), (78, -82)], fill), area([(-52, -66), (-124, -92), (-120, -58), (-56, -44)], fill),
          flat(-10, -32, 7, 32, fill), flat(12, -32, 7, 32, fill), flat(-18, -4, 22, 6, fill, 3), flat(6, -4, 22, 6, fill, 3)]
    if paint:
        p += [seg((-30 + k * 22, -84 + k * 2), (-40 + k * 22, -40 + k * 2), '#ffffff', 6) for k in range(3)]
        p += [disc(62, -98, 9, '#ffffff'), disc(64, -98, 4, INK), area([(78, -104), (122, -92), (78, -82)], '#f2a23a')]
    if eye: p.append(disc(62, -98, 6, eye))
    return ''.join(p)


def forkshape(fill): return flat(-5, 0, 10, 96, fill, 4) + flat(-17, -42, 34, 46, fill, 7) + ''.join(flat(x, -80, 6, 42, fill, 3) for x in (-17, -8, 2, 11))
def monster(fill, eye=None):
    b = flat(-6, 40, 12, 170, fill if fill == SH else STEEL, 4) + at(forkshape(fill if fill == SH else STEEL), -48, -40, 1, -8) + at(forkshape(fill if fill == SH else STEEL), 48, -40, 1, 8)
    b = disc(0, 0, 62, fill) + b   # the forks lie on the plate
    if eye: b += disc(-18, 8, 10, eye) + disc(18, 8, 10, eye)
    return b if fill == SH else f'<g stroke="{INK}" stroke-width="3">{b}</g>'


def kid(fill, pose='down', outline=False):
    """A child seen from the front, feet at (0, 0), 200 tall. pose: down, out (arms wide) or thin (seen sideways)."""
    if pose == 'thin': p = [disc(0, -175, 25, fill), flat(-15, -152, 30, 88, fill, 12), flat(-12, -70, 24, 70, fill, 6)]
    else:
        p = [disc(0, -175, 25, fill), flat(-30, -152, 60, 88, fill, 14), flat(-28, -70, 22, 70, fill, 6), flat(6, -70, 22, 70, fill, 6)]
        p += [flat(-112, -148, 84, 17, fill, 8), flat(28, -148, 84, 17, fill, 8)] if pose == 'out' else [flat(-47, -150, 16, 78, fill, 8), flat(31, -150, 16, 78, fill, 8)]
    return ''.join(p)


def person(x, fy, h, col, arm=None):
    b = flat(x - .09 * h, fy - .46 * h, .18 * h, .46 * h, '#4a4f66', 5) + f'<rect class="o" x="{x-.14*h:.1f}" y="{fy-.8*h:.1f}" width="{.28*h:.1f}" height="{.42*h:.1f}" rx="{.08*h:.1f}" fill="{col}"/>'
    b += circ(round(x, 1), round(fy - .89 * h, 1), round(.11 * h, 1), SKIN) + f'<path d="M{x-.11*h:.1f},{fy-.9*h:.1f} A{.11*h:.1f},{.11*h:.1f} 0 0 1 {x+.11*h:.1f},{fy-.9*h:.1f}Z" fill="{INK}"/>'
    if arm: b += seg((x, fy - .7 * h), arm, SKIN, max(6, .06 * h))
    return b


def peg(x, fy, h, col=RED):
    return f'<path class="o" d="M{x-.27*h:.1f},{fy} L{x-.14*h:.1f},{fy-.62*h:.1f} L{x+.14*h:.1f},{fy-.62*h:.1f} L{x+.27*h:.1f},{fy}Z" fill="{col}"/>' + circ(round(x, 1), round(fy - .81 * h, 1), round(.19 * h, 1), '#f3c98b')


def tumbler(x, fy, h=90, w=56): return f'<path class="o" d="M{x-w/2},{fy-h} L{x+w/2},{fy-h} L{x+w/2-7},{fy} L{x-w/2+7},{fy}Z" fill="{STEEL}"/>'
def eye(x, y, s=1): return at(f'<path class="o" d="M-40,0 Q0,-34 40,0 Q0,34 -40,0Z" fill="#ffffff"/>' + circ(0, 0, 15, '#6b4a3a') + disc(0, 0, 6, INK), x, y, s)
def pencil(x, y, L, rot, col='#f2c14e'): return at(rect(0, -8, L - 22, 16, col, 2) + poly([(L - 22, -8), (L, 0), (L - 22, 8)], '#f3d9b0') + area([(L - 8, -3), (L, 0), (L - 8, 3)], INK) + rect(-14, -8, 14, 16, '#e58a9a', 2), x, y, 1, rot)
def diya(x, y, s=1): return at(f'<path class="o" d="M-46,-8 Q0,44 46,-8 Q24,-18 0,-18 Q-24,-18 -46,-8Z" fill="#c98a3a"/>' + f'<path class="o" d="M30,-14 Q22,-44 34,-62 Q50,-40 38,-14Z" fill="{BEAM}"/>', x, y, s)
def table_grid(x, y, cw, rh, head, rows):
    w = sum(cw); b = rect(x, y, w, rh * (len(rows) + 1), '#ffffff', 4) + flat(x + 2, y + 2, w - 4, rh - 2, '#dfe9f3')
    xs = [x + sum(cw[:i]) for i in range(len(cw) + 1)]
    b += ''.join(line([(v, y), (v, y + rh * (len(rows) + 1))], 3) for v in xs[1:-1]) + ''.join(line([(x, y + rh * (k + 1)), (x + w, y + rh * (k + 1))], 3) for k in range(len(rows)))
    for r, cells in enumerate([head] + rows):
        for c, t in enumerate(cells):
            for n, ln in enumerate(t.split('|')): b += big((xs[c] + xs[c + 1]) / 2, y + rh * r + rh / 2 + 9 - (len(t.split('|')) - 1) * 14 + n * 28, ln, 24)
    return b


# ---------- a thing held in torch light in front of a wall. The shadow is the thing made k times bigger about the torch,
# so the torch, each point of the thing and the matching point of its shadow are always in one straight line.
def proj(L, H, k, thing, R=150, on=True, shadow=True, wall=DIM, show_thing=True, op=.92):
    C = (L[0] + k * (H[0] - L[0]), L[1] + k * (H[1] - L[1])); d = math.hypot(C[0] - L[0], C[1] - L[1]); n = ((C[1] - L[1]) / d, -(C[0] - L[0]) / d)
    b = bg(wall)
    if on:
        b += area([L, (C[0] + n[0] * R, C[1] + n[1] * R), (C[0] - n[0] * R, C[1] - n[1] * R)], BEAM, .22) + disc(C[0], C[1], R, LITE)
        if shadow: b += f'<g opacity="{op}">' + about(thing(SH), L, k) + '</g>'
    b += torch(L[0], L[1], math.degrees(math.atan2(C[1] - L[1], C[0] - L[0])), on, .8)
    return b + (thing(None) if show_thing else ''), C


L0, H0 = (130, 490), (300, 372)
def handthing(H=H0, s=.6, **kw): return lambda f: hand(H[0], H[1], s, f or SKIN, outline=f is None, **kw)
def puppet(fn, H, s=.7, eye=True, **kw):
    return lambda f: at(fn(f or CARD, **({'eye': (LITE if f else DIM)} if eye else {}), **kw), H[0], H[1], s)


# ---------- seen from the side: a torch, a toy standing on a table or a floor, and a wall. All to one scale.
def side(tx, ox, h, wall=690, fy=480, th=22, toy=peg, ray=True, lit=True, col=RED, marks=''):
    ty, top = fy - th, fy - h
    b = ''
    if lit: b += area([(tx, ty), (wall, 70), (wall, fy), (tx + 3 * th, fy)], BEAM, .28)
    wy = None
    if ox is not None:
        wy = ty + (top - ty) * (wall - tx) / (ox - tx)
        if lit: b += area([(ox, top), (wall, wy), (wall, fy), (ox, fy)], INK, .3)
    b += rect(30, fy, wall - 30 + 44, 26, WOOD, 3) + rect(wall, 40, 44, fy - 40 + 26, WALLC, 3)
    if ox is not None and lit: b += flat(ox, fy + 2, wall - ox, 9, SH) + flat(wall + 2, wy, 11, fy - wy + 11, SH)
    if ox is not None and ray and lit: b += seg((tx, ty), (wall, wy))
    b += rect(tx - 100, fy - 2 * th + 6, 74, 2 * th - 6, '#e0533d', 6) + poly([(tx - 28, fy - 2 * th + 4), (tx, fy - 2 * th), (tx, fy), (tx - 28, fy)], '#8f96a6') + f'<ellipse class="o" cx="{tx}" cy="{ty}" rx="5" ry="{th-3}" fill="{BEAM if lit else "#8a8fa0"}"/>'
    if ox is not None: b += toy(ox, fy, h, col)
    return b + marks, wy


def bracket_h(x0, x1, y, label): return seg((x0, y), (x1, y), INK, 4) + seg((x0, y - 8), (x0, y + 8), INK, 4) + seg((x1, y - 8), (x1, y + 8), INK, 4) + big((x0 + x1) / 2, y + 34, label, 24)
def bracket(x, y0, y1, label, left=True, col=INK):
    s = -1 if left else 1
    return seg((x, y0), (x, y1), col, 4) + seg((x - 8, y0), (x + 8, y0), col, 4) + seg((x - 8, y1), (x + 8, y1), col, 4) + big(x + s * 16, (y0 + y1) / 2 + 9, label, 25, col, 'end' if left else 'start')


# ---------- seen from above: torches, a round toy and the floor. Each shadow starts at the toy and runs away from its torch.
def edges(T, P, r, far):
    """Where the two paths that just pass a round toy at P touch it, and where each one ends."""
    dx, dy = P[0] - T[0], P[1] - T[1]; D = math.hypot(dx, dy); a0 = math.atan2(dy, dx); a = math.asin(r / D); g = math.acos(r / D)
    t1 = (P[0] + r * math.cos(a0 + math.pi - g), P[1] + r * math.sin(a0 + math.pi - g)); t2 = (P[0] + r * math.cos(a0 + math.pi + g), P[1] + r * math.sin(a0 + math.pi + g))
    return t1, far(t1, (math.cos(a0 + a), math.sin(a0 + a))), far(t2, (math.cos(a0 - a), math.sin(a0 - a))), t2


def wedge(T, P, r, far, op=.8, col=SH):
    """The shadow of a round toy at P (radius r) from a torch at T; far(point, direction) gives where an edge of it ends."""
    t1, e1, e2, t2 = edges(T, P, r, far)
    if col is None: return dashed([t1, e1, e2, t2], INK, 3)  # only the outline: where a shadow was
    return area([t1, e1, e2, t2], col, op) + disc(P[0], P[1], r - 1, col, op)


def upto(length): return lambda p, d: (p[0] + d[0] * length, p[1] + d[1] * length)
def to_y(y): return lambda p, d: (p[0] + d[0] * (y - p[1]) / d[1], y)
def to_x(x): return lambda p, d: (x, p[1] + d[1] * (x - p[0]) / d[0])
def beam(T, P, half=20, length=900, op=.3):
    a0 = math.atan2(P[1] - T[1], P[0] - T[0]); h = math.radians(half)
    return area([T, (T[0] + length * math.cos(a0 - h), T[1] + length * math.sin(a0 - h)), (T[0] + length * math.cos(a0 + h), T[1] + length * math.sin(a0 + h))], BEAM, op)


def ttorch(T, P, on=True, s=.62): return torch(T[0], T[1], math.degrees(math.atan2(P[1] - T[1], P[0] - T[0])), on, s)
def toytop(P, r=34, col=RED): return circ(P[0], P[1], r, col) + circ(P[0], P[1], r * .5, '#f3c98b')
FLOOR = '#efe3c8'


# =====================================================================================================================
# the hook, the intro, the summary, the roots, the story
wallfront = lambda: bg(DIM) + flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4)
b = wallfront() + rect(580, 110, 190, 430, '#a9744a', 4) + circ(606, 330, 9, BEAM) + disc(290, 300, 270, LITE)
b += f'<g opacity=".9">{hand(110, 330, .42, SH, False, arm=False)}{at(flat(-30, 70, 60, 160, SH), 110, 330, .42)}</g>'
b += f'<g opacity=".9">{hand(390, 255, 1.45, SH, False)}</g>'
b += flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4) + big(120, 250, 'as big as', 25) + big(120, 280, 'a hand', 25) + big(390, 90, 'as tall as the door', 26)
save('hook', b)

b, C = proj(L0, H0, 2.1, handthing())
b += big(150, 575, 'torch', 27) + big(215, 360, 'hand', 27) + big(675, 250, 'shadow', 28)
save('intro', b)
b, C = proj(L0, H0, 2.1, handthing())
save('setup.a1.0', b)

HP = (300, 400)
b, C = proj((110, 510), HP, 1.9, puppet(elephant, HP, .85, eye=False), R=215)
save('summary', b + big(C[0], 585, 'the shadow is much bigger than the puppet', 25))

b = wallfront() + disc(400, 280, 330, LITE)
for x, s, t in ((120, .42, 'near the wall'), (330, .75, 'halfway'), (610, 1.3, 'near the torch')):
    b += f'<g opacity=".9">{hand(x, 300 - s * 40, s, SH, False, arm=False)}{at(flat(-30, 70, 60, 700, SH), x, 300 - s * 40, s)}</g>'
b += flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4)
for x, t in ((120, 'near the wall'), (330, 'halfway'), (620, 'near the torch')): b += big(x, 580, t, 25)
save('roots.0', b + big(400, 40, 'The same hand, held in three places', 28))

HP = (330, 350); LL = (150, 452)
b, C = proj(LL, HP, 2.0, puppet(elephant, HP, .8), R=215, wall='#cbbfa8')
b = b.replace(torch(LL[0], LL[1], math.degrees(math.atan2(C[1] - LL[1], C[0] - LL[0])), True, .8), '')
b += rect(20, 500, 240, 28, WOOD, 4) + diya(120, 482, 1) + hand(330, 468, .5, SKIN, True, arm=True, spread=False)
save('story.4', b)

b = bg('#cbbfa8') + disc(400, 300, 300, LITE)
b += f'<g opacity=".45">{at(elephant(SH), 330, 420, 1.5)}</g><g opacity=".45">{at(elephant(SH), 450, 420, 1.5)}</g>'
save('story.5', b + big(400, 560, 'two pale shadows, and a darker part where they cross', 25))

# =====================================================================================================================
# words
HP = (310, 380)
def fan_scene():
    """Straight paths from the torch: each one that meets the hand or the arm ends there, and only those that pass above
    the fingertips go on to the bright wall, above the shadow."""
    L = (110, 330); H = (330, 360)
    b, C = proj(L, H, 2.0, handthing(H, .6, spread=False), R=240)
    r = ''.join(seg(L, e) for e in ((560, 166), (640, 217), (306, 338), (292, 366), (306, 400), (318, 470), (322, 540)))
    i = b.rfind(hand(H[0], H[1], .6, SKIN, True, spread=False)); b = b[:i] + r + b[i:]
    return b, C
b, C = fan_scene()
save('term.2', b + big(215, 440, 'stops here', 25) + big(590, 130, 'goes on to the wall', 25))
PL = (330, 380)
plate = lambda f: at(disc(0, 0, 70, f or STEEL) + ('' if f else f'<circle cx="0" cy="0" r="70" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="0" cy="0" r="46" fill="none" stroke="#8f96a6" stroke-width="3"/>'), PL[0], PL[1], .75)
b, C = proj((130, 500), PL, 2.0, plate, R=175)
save('term.3', b + big(330, 475, 'steel plate', 26) + big(C[0], C[1] + 150, 'dark shadow', 26))
CP = (300, 420)
b, C = proj((110, 520), CP, 1.9, puppet(crow, CP, .85, eye=False), R=215)
save('term.8', b)
b = rect(90, 60, 620, 480, '#ffffff', 6) + hand(270, 330, 1.0, arm=False) + hand(560, 330, 1.0, '#ffffff', arm=False) + pencil(640, 470, 170, -140)
save('term.5', b + big(270, 500, 'a hand on paper', 26) + big(545, 500, 'its outline', 26))
wallshadow = lambda body: wallfront() + disc(400, 280, 270, LITE) + body + flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4)
save('term.6', wallshadow(f'<g opacity=".9">{hand(400, 270, .85, SH, False)}</g>'))
save('term.7', wallshadow(soft(hand(400, 270, .85, SH, False))))

# =====================================================================================================================
# card 0: what a shadow is
b, C = proj(L0, H0, 2.1, lambda f: '', shadow=False)
save('expl.0.0', b + big(C[0], C[1] + 200, 'the light reaches the wall', 26))
b, C = proj(L0, H0, 2.1, handthing())
save('expl.0.1', b + big(200, 300, 'light stops here', 25) + big(655, 440, 'no torch light', 25) + big(655, 472, 'gets here', 25))
# card 1: three things
b, C = proj(L0, H0, 2.1, handthing(), on=False, wall='#cfc5b0')
save('expl.1.0', b + big(520, 120, 'torch off', 30) + big(520, 160, 'the whole wall is dim', 25))
b, C = proj(L0, H0, 2.1, handthing((440, 500), .6), shadow=False)
save('expl.1.1', b + big(640, 520, 'hand out of the light', 25))
b = bg('#cfc5b0') + rect(330, 40, 430, 420, '#1c2346', 4) + ''.join(disc(x, y, 3, '#ffffff') for x, y in ((380, 90), (460, 150), (560, 80), (640, 200), (700, 110), (420, 260), (610, 330), (720, 300), (500, 380)))
b += line([(545, 40), (545, 460)], 6) + rect(310, 460, 470, 24, '#a9744a', 3)
b += area([L0, (760, 60), (760, 330)], LITE, .22) + torch(L0[0], L0[1], -33, True, .8) + hand(H0[0], H0[1], .6)
save('expl.1.2', b + big(545, 530, 'an open window:', 25) + big(545, 562, 'no wall behind the hand', 25))
# card 2: straight lines
b, C = fan_scene()
save('expl.2.0', b)
lampfar = lambda x, y: ''.join(seg((x + 30 * math.cos(a), y + 30 * math.sin(a)), (x + 44 * math.cos(a), y + 44 * math.sin(a)), RAY, 4) for a in (2.2, 2.9, 3.6, 4.3, 1.5, 5.0)) + circ(x, y, 22, BEAM)
# the paths of light move apart: a wall close by gets a small bright patch and a wall far away a big one
b = bg(FLOOR)
for y0, x, t in ((150, 290, 'a wall close to the torch: a small bright patch'), (430, 720, 'a wall far from the torch: a big bright patch')):
    T = (90, y0); hh = (x - 90) * math.tan(math.radians(12))
    b += area([T, (x, y0 - hh), (x, y0 + hh)], BEAM, .3) + ''.join(seg(T, (x, y0 + (x - 90) * math.tan(math.radians(a)))) for a in (-12, -6, 0, 6, 12))
    b += flat(x, y0 - hh - 20, 16, 2 * hh + 40, WALLC) + flat(x, y0 - hh, 16, 2 * hh, LITE) + f'<rect x="{x}" y="{y0-hh-20:.1f}" width="16" height="{2*hh+40:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>' + torch(T[0], T[1], 0, True, .62)
    b += big(400, y0 + (95 if x < 400 else 165), t, 25)
save('expl.2.1', b)
tube = lambda pts: f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="58" stroke-linejoin="round"/><polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#f3e2b8" stroke-width="48" stroke-linejoin="round"/>'
b = tube([(300, 150), (610, 150)]) + seg((100, 150), (690, 150), RAY, 5) + lampfar(70, 150) + eye(710, 150) + big(400, 235, 'a straight tube: the light gets through', 26)
b += tube([(300, 420), (450, 420), (610, 340)]) + seg((100, 420), (472, 420), RAY, 5) + lampfar(70, 420) + eye(690, 300, 1) + big(400, 520, 'a bent tube: the light hits the inside', 26)
b += ''.join(seg((472 + 14 * math.cos(a), 420 + 14 * math.sin(a)), (472 + 26 * math.cos(a), 420 + 26 * math.sin(a)), RED, 4) for a in (-1.2, -.4, .4, 1.2))
save('expl.2.2', b + big(150, 290, 'a lamp across the room', 24))
b = bg('#dfe8d8') + ''.join(flat(x, 0, w, 600, '#6f7f6a', 0, .55) for x, w in ((40, 34), (190, 22), (330, 40), (520, 26), (650, 36), (750, 22)))
S0 = (620, -60)
for a0, a1 in ((118, 124), (130, 134), (140, 147), (153, 157), (163, 170)):
    b += area([S0, (S0[0] + 1100 * math.cos(math.radians(a0)), S0[1] + 1100 * math.sin(math.radians(a0))), (S0[0] + 1100 * math.cos(math.radians(a1)), S0[1] + 1100 * math.sin(math.radians(a1)))], '#fff6c4', .85)
b += ''.join(flat(x, 0, w, 600, '#3f4a3c') for x, w in ((110, 44), (430, 52), (700, 40))) + ''.join(disc(x, y, r, '#55704a') for x, y, r in ((120, 20, 90), (300, -10, 110), (470, 30, 100), (640, -20, 120), (780, 40, 80), (20, 50, 70)))
b += flat(0, 560, 800, 40, '#55704a')
save('expl.2.3', b)
# card 3: same shape
HS = (290, 330); LS = (130, 90)   # the torch is high on the left, so no line to a fingertip crosses another finger on its way
b, C = proj(LS, HS, 1.6, handthing(HS, .55), R=210)
r = ''.join(seg(LS, (LS[0] + 1.6 * (x - LS[0]), LS[1] + 1.6 * (y - LS[1])), RAY, 3) for x, y in tips(HS[0], HS[1], .55))
i = b.rfind(hand(HS[0], HS[1], .55)); b = b[:i] + r + b[i:]
save('expl.3.0', b)
b = at(crow(BLUE, stick=False, paint=True), 200, 380, 1.5) + at(crow(SH, stick=False), 590, 380, 1.5) + big(200, 470, 'the card crow', 28) + big(590, 470, "the crow's shadow", 28)
save('expl.3.1', b)
# card 4: nearer the light, bigger shadow (to scale: the shadow is as tall as the line over the head says)
TX, WX, FY, HT = 120, 690, 490, 90
for n, frac, words in ((0, .85, 'a little taller than the toy'), (1, .3, 'nearly 3 times as tall'), (2, .5, 'nearly 2 times as tall')):
    ox = TX + frac * (WX - TX)
    b, wy = side(TX, ox, HT, WX, FY)
    b += bracket(WX + 64, wy, FY, '', False) + big(400, 50, 'The shadow is ' + words, 28) + big(ox, FY - HT - 16, 'toy', 25) + big(TX - 50, FY - 62, 'torch', 25) + big(WX + 22, 585, 'wall', 25)
    b += big(WX - 12, wy - (50 if n == 0 else 14), 'shadow', 25, INK, 'end')
    if n == 2: b += seg((ox, FY + 40), (ox, FY + 56), INK, 4) + big(ox, 585, 'halfway', 25)
    save(f'expl.4.{n}', b)
b = bg(FLOOR) + seg((0, 300), (800, 300), INK, 3)
for y0, frac, t in ((150, .3, 'toy near the torch: a wide shadow'), (450, .85, 'toy near the wall: a narrow shadow')):
    T = (110, y0); Pt = (110 + frac * 580, y0); t1, e1, e2, t2 = edges(T, Pt, 20, to_x(690))
    b += area([T, (690, y0 - 135), (690, y0 + 135)], BEAM, .3) + wedge(T, Pt, 20, to_x(690)) + seg(T, e1) + seg(T, e2) + toytop(Pt, 20)
    b += flat(690, y0 - 140, 18, 280, WALLC) + seg((690, y0 - 140), (690, y0 + 140), INK, 4) + flat(692, e1[1], 12, e2[1] - e1[1], SH) + torch(T[0], T[1], 0, True, .55) + big(330, y0 + 125, t, 25)
save('expl.4.3', b + big(745, 30, 'wall', 24))
# card 5: which side (seen from above)
P = (400, 300)
def above(T, P, far=upto(230), half=20):
    b = bg(FLOOR) + beam(T, P, half)
    b += wedge(T, P, 34, far) + toytop(P) + ttorch(T, P)
    return b
save('expl.5.0', above((110, 300), P) + big(110, 250, 'torch', 26) + big(400, 240, 'toy', 26) + big(560, 240, 'shadow', 26))
b = above((110, 300), P) + f'<g opacity=".3">{ttorch((400, 85), P, False)}</g>' + f'<path d="M130,240 Q170,120 320,95" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="14 10"/>' + area([(318, 80), (346, 94), (318, 110)], TEAL)
save('flow.a3', b + big(590, 120, 'the next place for the torch', 24))
b = above((400, 90), P, half=38) + dashed([(400, 110), (400, 560)], INK, 3)
save('expl.5.1', b + big(500, 100, 'torch', 26) + big(470, 300, 'toy', 26) + big(520, 500, 'shadow', 26))
P2 = (400, 190); T = (110, 300)
moved = bg(FLOOR) + beam(T, P, 36) + wedge(T, P2, 34, upto(230)) + toytop(P2) + ttorch(T, P)
moved += f'<circle cx="{P[0]}" cy="{P[1]}" r="34" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>' + wedge(T, P, 34, upto(230), col=None)
save('expl.5.2', moved + big(540, 420, 'the shadow was here', 25) + big(330, 130, 'the toy now', 25))
save('expl.12.0', moved + big(540, 420, 'here a moment ago', 25) + big(600, 60, 'here now', 25) + q(720, 330, 80))
# card 6: low light, long shadow (side view, shadow on the floor)
def low(T, ox=330, h=110, fy=470, words=''):
    top = fy - h
    b = flat(0, fy, 800, 130, WOOD) + seg((0, fy), (800, fy), INK, 4)
    if abs(T[0] - ox) < 5:
        b += area([T, (ox - 150, fy), (ox + 150, fy)], BEAM, .28) + flat(ox - .42 * h, fy + 3, .84 * h, 11, SH, 5) + torch(T[0], T[1], 90, True, .7)
    else:
        xe = T[0] + (ox - T[0]) * (fy - T[1]) / (top - T[1])
        b += area([T, (min(xe + 160, 800), fy), (ox - 120, fy)], BEAM, .28) + area([(ox, top), (xe, fy), (ox, fy)], INK, .3) + flat(ox, fy + 3, xe - ox, 11, SH) + seg(T, (xe, fy))
        b += torch(T[0], T[1], math.degrees(math.atan2(top - T[1], ox - T[0])), True, .7)
    return b + peg(ox, fy, h) + big(400, 560, words, 28)
save('expl.6.0', low((80, 285), ox=300, words='a low torch: a long shadow'))
save('expl.6.1', low((150, 110), words='a high torch: a short shadow'))
save('expl.6.2', low((330, 150), words='the torch straight above: the shadow is round the feet'))
# card 7: turn the thing (seen from above, with the wall seen from the front in a small box)
def plate_top(flatface):
    T = (110, 300); wallx = 560
    b = bg(FLOOR) + area([T, (wallx, 150), (wallx, 450)], BEAM, .3)
    if flatface:
        a, c = (330, 250), (330, 350)
        e = lambda p: (wallx, T[1] + (p[1] - T[1]) * (wallx - T[0]) / (p[0] - T[0]))
        b += area([a, e(a), e(c), c], SH, .8) + seg(a, c, '#7d8596', 12) + seg(a, c, STEEL, 6)
    else:
        a, c = (290, 300), (390, 300)
        b += area([(390, 296), (wallx, 294), (wallx, 306), (390, 304)], SH, .8) + seg(a, c, '#7d8596', 12) + seg(a, c, STEEL, 6)
    b += flat(wallx, 90, 18, 420, WALLC) + seg((wallx, 90), (wallx, 510), INK, 4) + torch(T[0], T[1], 0, True, .62)
    b += rect(610, 190, 170, 220, LITE, 6) + (disc(695, 300, 62, SH) if flatface else flat(690, 240, 10, 120, SH, 5)) + big(695, 445, 'on the wall', 24)
    return b + big(110, 250, 'torch', 25) + big(340, 215 if flatface else 270, 'plate', 25) + big(540, 70, 'wall', 25)
save('expl.7.0', plate_top(True)); save('expl.7.1', plate_top(False))
# card 8: sharp and fuzzy
b = ''
for x, cover, t in ((150, 1, 'in the dark middle'), (400, .5, 'at the edge'), (650, 0, 'on the bright wall')):
    b += disc(x, 270, 92, BEAM) + f'<clipPath id="c{x}"><circle cx="{x}" cy="270" r="92"/></clipPath>' + flat(x - 100, 270 - 100 + 200 * (1 - cover), 200, 200 * cover + 2, SKIN).replace('<rect', f'<rect clip-path="url(#c{x})"') + f'<circle cx="{x}" cy="270" r="92" fill="none" stroke="{INK}" stroke-width="5"/>' + big(x, 410, t, 25)
b += big(400, 70, "The torch's bright window, seen from the wall", 28) + big(150, 450, 'all covered: dark', 24, TEAL) + big(400, 450, 'half covered: grey', 24, TEAL) + big(650, 450, 'not covered: bright', 24, TEAL) + big(400, 530, 'the brown part is the hand', 24)
save('expl.8.0', b)
def penumbra(hx):
    tx, wall, fy = 130, 690, 520; A, B = (tx, 230), (tx, 330); E = (hx, 300)
    land = lambda S: S[1] + (E[1] - S[1]) * (wall - S[0]) / (E[0] - S[0])
    ya, yb = land(A), land(B)  # the line from the top of the window lands lower than the one from the bottom
    b = area([A, B, (wall, fy), (wall, 60)], BEAM, .25) + area([E, (wall, ya), (wall, fy), (hx, fy)], INK, .3)
    b += rect(wall, 40, 44, fy - 40, WALLC, 3) + flat(wall + 2, ya, 12, fy - ya - 2, SH) + flat(wall + 2, yb, 12, max(ya - yb, 3), '#9a9db0')
    b += seg(A, (wall, ya)) + seg(B, (wall, yb)) + rect(hx - 9, 300, 18, 320, SKIN, 9)
    b += rect(tx - 110, 250, 80, 60, '#e0533d', 8) + poly([(tx - 32, 240), (tx, 226), (tx, 334), (tx - 32, 320)], '#8f96a6') + f'<ellipse class="o" cx="{tx}" cy="280" rx="8" ry="50" fill="{BEAM}"/>'
    b += big(hx - 55, 440, 'hand', 25)
    if ya - yb > 30: b += big(wall - 14, (ya + yb) / 2 + 9, 'grey band', 25, INK, 'end') + big(wall - 14, min(ya + 50, fy - 14), 'dark', 25, INK, 'end')
    else: b += big(400, 575, 'The two lines land almost together', 26)
    return b + big(tx - 50, 380, 'torch', 25) + big(400, 40, 'The torch is drawn bigger than it is', 24)
save('expl.8.1', penumbra(300)); save('expl.8.2', penumbra(650))
# card 9: a shadow play from the side
fy = 500; LP = (352, 398)
land = lambda y: LP[1] + (y - LP[1]) * (470 - LP[0]) / (456 - LP[0])
b = flat(0, fy, 800, 100, WOOD) + seg((0, fy), (800, fy), INK, 4) + area([LP, (470, 110), (470, fy)], BEAM, .3)
b += flat(470, 110, 12, fy - 110, '#ffffff') + seg((470, 110), (470, fy), INK, 3) + seg((482, 110), (482, fy), INK, 3)
b += flat(471, land(210), 10, land(372) - land(210), SH)
b += person(170, fy, 250, '#3f8f7f', arm=(452, 392)) + flat(450, 372, 6, 30, '#8a5a3a') + flat(451, 210, 10, 162, CARD, 3) + f'<rect x="451" y="210" width="10" height="162" fill="none" stroke="{INK}" stroke-width="2"/>'
b += rect(290, 420, 120, 14, '#8a5a3a', 3) + ''.join(diya(310 + k * 36, 408, .42) for k in range(3)) + rect(300, 434, 12, 66, '#8a5a3a', 2) + rect(388, 434, 12, 66, '#8a5a3a', 2)
b += ''.join(person(x, fy, 150, c) for x, c in ((600, '#d9822b'), (680, BLUE), (750, '#9a5fb5')))
b += big(350, 548, 'lamps', 25) + big(395, 200, 'puppet', 25) + big(560, 270, 'shadow', 25, INK, 'start') + seg((486, 262), (552, 262), INK, 3) + big(476, 90, 'white cloth', 25) + big(675, 335, 'people watching', 25) + big(160, 585, 'the puppeteer', 25)
save('expl.9.0', b)
# card 10: a puppet that lets no light through, and a thin painted one
def king(cols):
    c = cols; return disc(0, -150, 28, c[0]) + area([(-30, -172), (-30, -204), (-15, -186), (0, -212), (15, -186), (30, -204), (30, -172)], c[1]) + flat(-36, -122, 72, 96, c[2], 10) + flat(-40, -30, 80, 90, c[3], 8) + flat(-92, -116, 60, 16, c[0], 8) + flat(32, -116, 60, 16, c[0], 8) + flat(-4, 60, 8, 90, c[4])
b = bg('#3b3226')
for x, cols, t1 in ((210, [SH] * 5, 'thick leather: dark all over'), (590, ['#e7a24a', '#f2d04a', '#d23c2a', '#3f8f7f', SH], 'thin painted leather: colours')):
    b += rect(x - 170, 70, 340, 400, LITE, 6) + at(king(cols), x, 300, 1.15) + big(x, 520, t1, 24, '#ffffff').replace('stroke:#fff6e0', 'stroke:#3b3226')
save('expl.10.0', b)
# card 11: two lights (seen from above, wall at the top)
def two(a_on, b_on, horizontal=False, ask=False, labels=True):
    if horizontal: A, B, P, far, wallr = (110, 230), (110, 370), (470, 300), to_x(690), flat(690, 60, 24, 480, WALLC) + seg((690, 60), (690, 540), INK, 4)
    else: A, B, P, far, wallr = (300, 470), (500, 470), (400, 250), to_y(90), flat(60, 66, 680, 24, WALLC) + seg((60, 90), (740, 90), INK, 4)
    both = a_on and b_on; b = bg(FLOOR if (a_on or b_on) else '#cfc5b0')
    for T, on in ((A, a_on), (B, b_on)):
        if on: b += beam(T, P, 24, 900, .22)
    for T, on in ((A, a_on), (B, b_on)):
        if on: b += wedge(T, P, 30, far, .42 if both else .85)
    b += wallr + toytop(P, 30) + ttorch(A, P, a_on) + ttorch(B, P, b_on)
    if labels: b += big(A[0] - (0 if horizontal else 70), A[1] - (45 if horizontal else -10), 'A', 34) + big(B[0] + (0 if horizontal else 70), B[1] + (65 if horizontal else 10), 'B', 34) + (big(725, 40, 'wall', 25) if horizontal else big(680, 50, 'wall', 25))
    if ask: b += q(far((0, 0), (1, 0))[0] - 50 if horizontal else 400, 300 if horizontal else 180)
    return b
save('expl.11.0', two(1, 1) + big(640, 180, "A's shadow", 24) + big(160, 180, "B's shadow", 24))
save('expl.11.1', two(0, 1) + big(250, 400, 'A is off', 26))
# card 13: a plant in the shade
def arrow_down(x, y0, y1, col, w=12): return seg((x, y0), (x, y1 - 14), col, w) + area([(x - 16, y1 - 18), (x + 16, y1 - 18), (x, y1 + 6)], col)
b = big(400, 44, 'Sunlight is a mix of colours', 28)
for k, c in enumerate((RED, '#f2d04a', GREEN)): b += arrow_down(300 + k * 100, 70, 215, c)
b += f'<path class="o" d="M120,260 Q400,180 690,260 Q400,330 120,260Z" fill="{GREEN}"/>' + seg((150, 260), (660, 260), '#3d7d33', 4)
for k, c in enumerate((None, '#f2d04a', GREEN)):
    if c: b += arrow_down(300 + k * 100, 318, 420, c, 7)
b += big(135, 215, 'red', 26, RED) + big(135, 350, 'the red stays', 25) + big(135, 380, 'in the big leaf', 25)
b += rect(350, 520, 100, 60, '#b5653a', 6) + seg((400, 520), (400, 465), '#3d7d33', 7) + f'<path class="o" d="M400,480 Q350,440 330,470 Q360,500 400,480Z" fill="{GREEN}"/><path class="o" d="M400,480 Q450,440 470,470 Q440,500 400,480Z" fill="{GREEN}"/>'
b += big(620, 500, 'the small plant', 25) + big(620, 532, 'gets very little red', 25)
save('expl.13.0', b)
def leafpair(x, y, s=1): return at(f'<path class="o" d="M0,0 Q-44,-34 -62,-6 Q-34,22 0,0Z" fill="{GREEN}"/><path class="o" d="M0,0 Q44,-34 62,-6 Q34,22 0,0Z" fill="{GREEN}"/>', x, y, s)
b = flat(0, 520, 800, 80, WOOD) + seg((0, 520), (800, 520), INK, 4)
b += rect(150, 440, 110, 80, '#b5653a', 6) + seg((205, 440), (205, 330), '#3d7d33', 9) + ''.join(leafpair(205, y) for y in (420, 385, 350)) + leafpair(205, 325, .8)
b += circ(120, 110, 50, BEAM) + big(205, 575, 'in the open', 26)
b += rect(520, 440, 110, 80, '#b5653a', 6) + seg((575, 440), (575, 175), '#3d7d33', 6) + leafpair(575, 300, .7) + leafpair(575, 180, .8)
b += f'<path class="o" d="M400,120 Q590,20 790,110 Q600,170 400,120Z" fill="#3d8a3a"/><path class="o" d="M430,60 Q600,-20 770,50 Q600,100 430,60Z" fill="#4a9a44"/>' + big(575, 575, 'under bigger leaves', 26)
save('expl.13.1', b)
# card 14: the black heron fishing under their own wings
HER = '#2a2f45'; wy = 430
b = bg('#dff0f7') + circ(400, 70, 42, BEAM) + flat(0, wy, 800, 170, '#8cc6dd')
leg = lambda x: seg((x, 350), (x, wy + 44), HER, 6) + seg((x - 12, wy + 46), (x + 14, wy + 46), '#e0b23a', 6)
# standing
b += leg(170) + leg(200) + f'<path d="M95,345 Q110,285 190,290 Q255,300 250,350 Q215,385 150,375 Q110,368 95,345Z" fill="{HER}"/>' + area([(60, 372), (112, 330), (120, 362)], HER)
b += f'<path d="M232,318 Q262,280 246,236 Q238,210 262,196" fill="none" stroke="{HER}" stroke-width="20" stroke-linecap="round"/>' + disc(266, 192, 17, HER) + area([(278, 182), (344, 198), (278, 204)], HER)
b += f'<path d="M256,182 Q226,176 204,190" fill="none" stroke="{HER}" stroke-width="5" stroke-linecap="round"/>' + disc(270, 189, 4, '#e0b23a')
# fishing: the shade lies under the wings, a little to the side away from the Sun
b += flat(468, wy, 270, 170, '#5b93ad') + leg(585) + leg(615)
b += f'<path d="M455,{wy-14} Q450,250 600,236 Q750,250 745,{wy-14} Q722,{wy-36} 697,{wy-14} Q672,{wy-36} 648,{wy-14} Q624,{wy-36} 600,{wy-14} Q576,{wy-36} 552,{wy-14} Q528,{wy-36} 503,{wy-14} Q479,{wy-36} 455,{wy-14}Z" fill="{HER}"/>'
b += ''.join(f'<path d="M600,250 Q{(600+x)/2+ (x-600)*.12:.0f},300 {x},{wy-34}" fill="none" stroke="#4a5270" stroke-width="3"/>' for x in (479, 528, 576, 624, 672, 722))
b += disc(668, wy - 6, 13, HER) + area([(660, wy), (677, wy), (664, wy + 52)], HER) + disc(672, wy - 8, 3.5, '#e0b23a')
for x, y in ((520, 505), (610, 540), (690, 498)): b += f'<path class="o" d="M{x-28},{y} Q{x},{y-16} {x+24},{y} Q{x},{y+16} {x-28},{y}Z M{x+24},{y} L{x+42},{y-12} L{x+42},{y+12}Z" fill="#f2a23a"/>'
b += big(180, 560, 'a black heron', 26) + big(600, 215, 'wings spread over the water', 25) + big(600, 585, 'shade, and the fish in it', 25)
save('expl.14.1', b)

# =====================================================================================================================
# covers
b = rect(90, 110, 400, 380, CARD, 6) + at(crow('#fff6e0', stick=False), 290, 340, 1.25) + at(crow(CARD, eye='#fff6e0'), 640, 330, 1.0)
b += at(f'<circle class="o n" cx="-18" cy="60" r="20"/><circle class="o n" cx="22" cy="60" r="20"/>' + seg((-12, 42), (14, -60), '#8f96a6', 9) + seg((14, 42), (-12, -60), '#8f96a6', 9), 560, 130, 1.1, 40)
save('flow.a2', b + big(290, 540, 'the card, with the crow cut out', 25) + big(640, 540, 'the puppet', 25))
save('flow.e2', two(0, 0, horizontal=True))
b = wallfront() + disc(400, 300, 330, LITE) + f'<g opacity=".9">{at(kid(SH), 270, 600, 2.45)}{at(kid(SH), 600, 600, .95)}</g>'
save('flow.g2', b + big(600, 380, 'Tiny!', 34) + big(130, 80, 'Giant!', 34))
def theatre(heads=False):
    b = bg('#3b3226') + rect(90, 60, 620, 430, '#a9744a', 6) + rect(140, 105, 520, 330, LITE, 4)
    b += at(crow(SH), 290, 380, 1.1) + f'<path d="M470,435 L455,330 Q455,300 480,295 L480,270 L560,270 L560,295 Q585,300 585,330 L570,435Z" fill="{SH}"/>'
    if heads: b += ''.join(disc(x, 600, r, '#1f2440') + disc(x, 600 - r - 26, 30, '#1f2440') for x, r in ((170, 60), (330, 70), (520, 64), (680, 58)))
    return b
save('flow.p1', theatre()); save('setup.p1.3', theatre(True))

# =====================================================================================================================
# step pictures
b = wallfront() + disc(250, 270, 210, LITE) + f'<g opacity=".9">{hand(250, 270, .8, SH, False)}</g>' + flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4)
for k in range(3): b += rect(540, 70 + k * 150, 200, 120, '#ffffff', 10) + big(585, 145 + k * 150, str(k + 1), 44) + q(680, 158 + k * 150, 70)
save('setup.a1.1', b)
b = rect(60, 40, 680, 520, '#ffffff', 10) + hand(400, 380, .95, up=(1, 1, 1, 0), thumb=False, spread=True) + flat(56, 548, 688, 60, '#fff6e0') + ''.join(big(x, y, str(k + 1), 56, TEAL) for k, (x, y) in enumerate(((325, 250), (388, 232), (448, 240))))
save('setup.a1.2', b)
CP = (300, 420)
b, C = proj((110, 520), CP, 1.9, puppet(crow, CP, .85), R=215, shadow=False)
b += f'<circle cx="{C[0]}" cy="{C[1]}" r="120" fill="#ffffff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10"/>' + q(C[0], C[1] + 35, 110)
save('setup.a2.2', b)
CP = (250, 440)
b, C = proj((110, 520), CP, 3.0, puppet(crow, CP, .6), R=270)
save('setup.a2.3', b + big(560, 585, 'a bright dot for the eye', 25))
paper = rect(60, 50, 680, 500, '#ffffff', 4)
T = (110, 300)
b = bg('#d8c7a0') + paper + beam(T, P, 22, 640) + wedge(T, P, 34, upto(210)) + toytop(P) + ttorch(T, P) + pencil(440, 300, 200, 0)
save('setup.a3.0', b + big(540, 200, 'a pencil along the shadow', 25))
b = bg('#d8c7a0') + paper + toytop(P) + pencil(440, 300, 200, 0) + ttorch((400, 85), P) + f'<g opacity=".3">{ttorch(T, P, False)}</g>'
b += f'<path d="M130,240 Q170,120 320,95" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="14 10"/>' + area([(318, 80), (346, 94), (318, 110)], TEAL) + q(170, 500, 100)
save('setup.a3.1', b + big(560, 260, 'the first pencil', 25))
b = flat(0, 470, 800, 130, WOOD) + seg((0, 470), (800, 470), INK, 4) + area([(400, 170), (250, 470), (550, 470)], BEAM, .28) + torch(400, 170, 90, True, .7) + peg(400, 470, 110) + q(680, 170, 100)
save('setup.a3.2', b)
fy = 470; ox = 400; h = 90
b = flat(0, fy, 800, 130, WOOD) + seg((0, fy), (800, fy), INK, 4)
LA, LB = (120, 300), (640, 60)   # a table lamp low on the left, a ceiling light high on the right
xa = LA[0] + (ox - LA[0]) * (fy - LA[1]) / (fy - h - LA[1]); xb = LB[0] + (ox - LB[0]) * (fy - LB[1]) / (fy - h - LB[1])
b += flat(ox, fy + 3, xa - ox, 11, SH, 0, .6) + flat(xb, fy + 3, ox - xb, 11, SH, 0, .6) + seg(LA, (xa, fy)) + seg(LB, (xb, fy))
b += rect(70, 440, 100, 30, '#8a5a3a', 4) + rect(112, 330, 16, 110, '#8a5a3a', 2) + poly([(76, 330), (164, 330), (144, 264), (96, 264)], '#f2d04a') + circ(120, 300, 12, BEAM)
b += seg((640, 0), (640, 40), INK, 4) + poly([(600, 70), (680, 70), (660, 36), (620, 36)], '#f2d04a') + circ(640, 66, 12, BEAM) + tumbler(ox, fy, h)
b += big(575, 525, 'long shadow, away from the lamp', 24) + big(290, 578, 'short shadow, away from the ceiling light', 24)
save('setup.a5.1', b)
# e1
b, _ = side(TX, None, HT, WX, FY)
for frac in (.3, .5, .85):
    x = TX + frac * (WX - TX); b += flat(x - 26, FY - 6, 52, 8, '#ffffff') + f'<rect x="{x-26}" y="{FY-6}" width="52" height="8" fill="none" stroke="{INK}" stroke-width="2"/>' + q(x, FY - 40, 80)
save('setup.e1.0', b + big(TX - 50, FY - 62, 'torch', 25) + big(WX + 22, 585, 'wall', 25))
b, _ = side(TX, None, HT, WX, FY)
for frac, t, up in ((.3, 'near the torch', 26), (.5, 'halfway', 60), (.85, 'near the wall', 26)):
    x = TX + frac * (WX - TX); b += flat(x - 26, FY - 6, 52, 8, '#ffffff') + f'<rect x="{x-26}" y="{FY-6}" width="52" height="8" fill="none" stroke="{INK}" stroke-width="2"/>' + big(x, FY - up, t, 24) + (seg((x, FY - 50), (x, FY - 12), INK, 3) if up > 30 else '')
b += bracket_h(TX, TX + .3 * (WX - TX), FY + 50, 'a whole ruler') + bracket_h(TX + .85 * (WX - TX), WX, FY + 50, 'half a ruler')
save('setup.e1.2', b + big(TX - 50, FY - 62, 'torch', 25) + big(WX - 14, 160, 'wall', 25, INK, 'end'))
paperw = lambda: flat(WX - 6, 110, 8, FY - 110, '#ffffff') + f'<rect x="{WX-6}" y="110" width="8" height="{FY-110}" fill="none" stroke="{INK}" stroke-width="2"/>'
ox = TX + .85 * (WX - TX); b, wy1 = side(TX, ox, HT, WX, FY)
b += paperw() + flat(WX - 5, wy1, 6, FY - wy1, SH) + disc(WX - 2, wy1, 7, RED) + pencil(WX - 150, wy1 - 60, 150, 22) + big(WX - 160, wy1 - 70, 'dot the top', 25, INK, 'end') + big(560, 100, 'paper on the wall', 25)
save('setup.e1.3', b)
ox = TX + .5 * (WX - TX); b, wy2 = side(TX, ox, HT, WX, FY)
b += paperw() + flat(WX - 5, wy2, 6, FY - wy2, SH) + disc(WX - 2, wy2, 7, RED) + disc(WX - 2, wy1, 7, RED) + big(WX - 18, wy1 + 9, 'wall', 25, INK, 'end') + big(WX - 18, wy2 + 9, 'halfway', 25, INK, 'end')
save('setup.e1.4', b)
save('setup.e1.6', table_grid(70, 110, [200, 150, 170, 140], 92, ['Where', 'My guess', 'How tall', 'Edge'], [['near the wall', '', '', ''], ['halfway', '', '', ''], ['near the torch', '', '', '']]))
# e2
save('setup.e2.0', two(0, 0, horizontal=True, ask=True))
save('setup.e2.1', two(0, 0, horizontal=True) + bracket(60, 230, 370, '', True) + big(150, 470, 'a hand-span apart', 25) + big(470, 250, 'toy', 25) + seg((506, 300), (686, 300), INK, 4) + big(596, 345, 'a hand-span', 25))
save('setup.e2.2', two(1, 0, horizontal=True)); save('setup.e2.3', two(1, 1, horizontal=True)); save('setup.e2.4', two(0, 1, horizontal=True))
save('setup.e2.5', table_grid(85, 110, [170, 150, 120, 190], 92, ['Lights on', 'My guess', 'I saw', 'Dark or pale'], [['A only', '', '', ''], ['A and B', '', '', ''], ['B only', '', '', '']]))
# g1
b, C = proj(L0, H0, 2.1, handthing())
b += at(rect(-80, -55, 160, 110, '#ffffff', 10) + ''.join(seg((-55, y), (55, y), '#9aa3b5', 5) for y in (-22, 0, 22)), 640, 480, 1, -8) + hand(700, 560, .45, rot=-30, arm=False, spread=False)
save('setup.g1.1', b)
b = rect(170, 70, 460, 460, '#ffffff', 6) + big(400, 130, 'Points', 34) + line([(190, 160), (610, 160)], 3) + line([(400, 160), (400, 510)], 3) + big(295, 205, 'Meena', 28) + big(505, 205, 'Arjun', 28) + line([(190, 225), (610, 225)], 3)
for k, (a, c) in enumerate(((2, 1), (2, 2), (1, 2))): b += big(295, 275 + k * 55, str(a), 30) + big(505, 275 + k * 55, str(c), 30)
b += line([(190, 430), (610, 430)], 4) + big(295, 485, '5', 40, TEAL) + big(505, 485, '5', 40, TEAL) + pencil(560, 560, 170, -25)
save('setup.g1.2', b)
# g2 (side view, to scale: a torch on the floor, a wall four big steps away)
def kidside(x, fy, h, col): return person(x, fy, h, col)
GT, GW, GF = 150, 700, 500
def g2scene(px, ph, pcol='#3f8f7f'):
    ty = GF - 9; top = GF - ph; wy = ty + (top - ty) * (GW - GT) / (px - GT)
    b = area([(GT, ty), (GW, 40), (GW, GF)], BEAM, .28) + area([(px, top), (GW, wy), (GW, GF), (px, GF)], INK, .3)
    b += flat(0, GF, 800, 100, WOOD) + seg((0, GF), (800, GF), INK, 4) + rect(GW, 20, 44, GF - 20, WALLC, 3) + flat(px, GF + 3, GW - px, 11, SH) + flat(GW + 2, wy, 12, GF - wy, SH) + seg((GT, ty), (GW, wy))
    b += rect(GT - 86, ty - 9, 66, 18, '#e0533d', 5) + poly([(GT - 22, ty - 10), (GT, ty - 14), (GT, ty + 9), (GT - 22, ty + 9)], '#8f96a6') + f'<ellipse class="o" cx="{GT}" cy="{ty-2}" rx="4" ry="11" fill="{BEAM}"/>'
    return b + person(px, GF, ph, pcol), wy
b, wy = g2scene(430, 170)
save('setup.g2.0', b + big(GT - 30, GF + 50, 'torch', 25) + big(430, GF + 50, 'player', 25) + big(GW - 14, wy - 14, 'shadow', 25, INK, 'end'))
b, wy = g2scene(470, 170)
b += person(40, GF, 190, '#d9822b', arm=(95, 250)) + at(rect(-34, -46, 68, 92, '#ffffff', 8) + big(0, 18, '!', 56, RED), 103, 215, 1, 8)
save('setup.g2.1', b + big(50, GF + 50, 'caller', 25) + big(470, GF + 50, 'player', 25))
b, wy = g2scene(460, 215, '#d9822b')
b += person(535, GF, 140, '#3f8f7f')
save('setup.g2.2', b + big(440, GF + 50, 'caller', 25) + big(560, GF + 50, 'player', 25) + big(GW - 14, wy - 14, 'one big shadow', 25, INK, 'end'))
# c1
MP = (280, 400)
b, C = proj((100, 530), MP, 1.95, lambda f: at(monster(f or '#ffffff', eye=(LITE if f else DIM)), MP[0], MP[1], .7), R=235)
save('setup.c1.2', b + big(C[0], 585, 'two bright eyes and spiky claws', 25))
b = at(monster('#ffffff', eye='#fff6e0'), 400, 280, 1.5) + f'<circle cx="335" cy="150" r="105" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="14 12"/>' + q(650, 200, 110)
save('setup.c1.3', b)

# a2, a4, a5, p1 and the story: hands, things and light only
inked = lambda body, w=3: f'<g stroke="{INK}" stroke-width="{w}" stroke-linejoin="round">{body}</g>' + body   # a flat shape with a line round it
PLAIN = '#eadcbc'
b = bg(WOOD) + rect(90, 60, 620, 470, PLAIN, 6)
b += at(inked(crow(PLAIN, stick=False)) + ''.join(seg((-34 + k * 22, -82 + k * 2), (-42 + k * 22, -44 + k * 2), INK, 2.5) for k in range(3)) + f'<circle cx="62" cy="-98" r="6" fill="none" stroke="{INK}" stroke-width="2.5"/>' + disc(63, -98, 2, INK) + f'<path d="M50,-80 Q60,-74 70,-80" fill="none" stroke="{INK}" stroke-width="2.5"/>', 400, 420, 2.1)
save('setup.a2.0', b + pencil(600, 520, 190, -125) + big(250, 110, 'a face', 25) + big(250, 142, 'and stripes', 25) + big(400, 500, 'the plain side of the box', 25))

profile = lambda f: f'<path d="M0,-120 C-60,-120 -95,-85 -92,-40 L-114,-4 L-93,6 L-99,22 L-91,34 L-97,50 Q-86,76 -50,72 L-42,130 L66,130 L48,62 Q96,30 96,-30 C96,-85 60,-120 0,-120Z" fill="{f}"/>' + disc(104, -22, 36, f)
b = bg(DIM) + rect(190, 40, 420, 480, '#ffffff', 4) + ''.join(at(flat(-26, -9, 52, 18, '#f3e2b8', 0, .9), x, y, 1, r) for x, y, r in ((200, 50, -40), (600, 50, 40), (200, 510, 40), (600, 510, -40)))
b += at(profile(SH), 390, 270, 1.45) + at(rect(0, -11, 130, 22, '#2a2f45', 4) + poly([(130, -11), (160, 0), (130, 11)], '#2a2f45'), 640, 560, 1, -150)
save('flow.a4', b + flat(0, 560, 800, 40, WOOD) + seg((0, 560), (800, 560), INK, 4))

T = (400, 468); HD = (400, 156)
b = bg(FLOOR) + beam(T, HD, 16, 420) + wedge(T, HD, 30, to_y(66), .7)
b += flat(60, 40, 680, 26, WALLC) + seg((60, 66), (740, 66), INK, 4) + flat(230, 56, 340, 12, '#ffffff') + f'<rect x="230" y="56" width="340" height="12" fill="none" stroke="{INK}" stroke-width="2"/>'
b += flat(362, 58, 76, 9, SH) + rect(345, 105, 110, 110, '#a9744a', 6)
b += f'<ellipse class="o" cx="400" cy="156" rx="30" ry="68" fill="#3f8f7f"/>' + disc(432, 156, 17, INK) + circ(400, 156, 30, SKIN) + f'<path d="M378,136 A30,30 0 0 1 430,156 A30,30 0 0 1 378,176 Q392,156 378,136Z" fill="{INK}"/>' + area([(371, 148), (358, 156), (371, 164)], SKIN)
b += seg((340, 156), (262, 156), TEAL, 5) + area([(262, 146), (244, 156), (262, 166)], TEAL)
b += rect(350, 492, 100, 26, BLUE, 3) + rect(356, 518, 100, 24, RED, 3) + rect(346, 542, 100, 24, GREEN, 3) + ttorch(T, HD)
b += bracket(560, 180, 468, 'two big steps', False) + big(250, 200, 'looking this way', 24) + big(468, 122, 'shoulder close to the paper', 24, INK, 'start') + big(215, 520, 'torch on books,', 24) + big(215, 550, 'as high as the head', 24)
save('setup.a4.0', b)

fy = 500; LA = (330, 78)
b = flat(0, fy, 800, 100, WOOD) + seg((0, fy), (800, fy), INK, 4) + area([LA, (40, fy), (620, fy)], BEAM, .25)
ex = lambda x: LA[0] + (x - LA[0]) * (fy - LA[1]) / (300 - LA[1])
b += area([(180, 300), (480, 300), (ex(480), fy), (ex(180), fy)], INK, .28) + flat(ex(180), fy + 3, ex(480) - ex(180), 11, SH)
b += seg((330, 0), (330, 44), INK, 4) + poly([(290, 80), (370, 80), (350, 44), (310, 44)], '#f2d04a') + circ(330, 78, 12, BEAM)
b += rect(180, 300, 300, 18, '#a9744a', 3) + rect(194, 318, 14, 182, '#a9744a', 2) + rect(452, 318, 14, 182, '#a9744a', 2)
b += f'<path d="M352,92 L640,300" fill="none" stroke="{TEAL}" stroke-width="5" stroke-dasharray="12 10"/>' + hand(690, 352, .62, rot=-54, up=(1, 0, 0, 0), thumb=False, spread=False)
save('setup.a5.0', b + big(480, 70, 'ceiling light', 25) + big(330, 560, 'the shadow of the table', 25))

fy = 470; LA = (120, 300); ox = 360; h = 90
xa = LA[0] + (ox - LA[0]) * (fy - LA[1]) / (fy - h - LA[1])
b = flat(0, fy, 800, 130, WOOD) + seg((0, fy), (800, fy), INK, 4) + area([LA, (760, fy), (170, fy)], BEAM, .22) + area([(ox, fy - h), (xa, fy), (ox, fy)], INK, .28) + flat(ox, fy + 3, xa - ox, 11, SH)
b += rect(70, 440, 100, 30, '#8a5a3a', 4) + rect(112, 330, 16, 110, '#8a5a3a', 2) + poly([(76, 330), (164, 330), (144, 264), (96, 264)], '#f2d04a') + circ(120, 300, 12, BEAM) + tumbler(ox, fy, h)
b += at(rect(-110, -80, 220, 160, '#ffffff', 8) + ''.join(seg((-70 + k * 24, -40), (-70 + k * 24, 40), INK, 6) for k in range(4)) + seg((-84, 30), (16, -30), INK, 6) + seg((50, -40), (50, 40), INK, 6) + seg((74, -40), (74, 40), INK, 6), 620, 160, 1, 6)
save('flow.a5', b)

b = bg(WOOD) + at(rect(-290, -200, 580, 400, PLAIN, 6) + at(inked(elephant(PLAIN, stick=False)) + disc(90, -106, 4, INK), -30, 120, 2.0), 380, 320, 1, -6)
sc = lambda: ''.join(at(flat(-11, -170, 22, 185, STEEL, 11) + f'<rect x="-11" y="-170" width="22" height="185" rx="11" fill="none" stroke="{INK}" stroke-width="3"/>' + f'<circle cx="{-sx*16}" cy="58" r="30" fill="none" stroke="{INK}" stroke-width="19"/><circle cx="{-sx*16}" cy="58" r="30" fill="none" stroke="{RED}" stroke-width="12"/>', 0, 0, 1, sx * 14) for sx in (-1, 1)) + disc(0, 0, 6, INK)
b += at(sc(), 640, 470, 1, -48)
save('story.3', b + hand(92, 330, .8, rot=90, spread=False))

fy = 480; TL = (182, 372)
b = flat(0, fy, 800, 120, WOOD) + seg((0, fy), (800, fy), INK, 4) + area([TL, (606, 300), (606, fy)], BEAM, .28)
b += rect(50, 456, 120, 24, GREEN, 3) + rect(58, 432, 120, 24, RED, 3) + rect(46, 408, 120, 24, BLUE, 3) + rect(54, 392, 110, 16, '#f2d04a', 3) + torch(TL[0], TL[1], 0, True, .6)
ys = lambda y: TL[1] + (y - TL[1]) * (606 - TL[0]) / (566 - TL[0])
b += area([(566, 338), (606, ys(338)), (606, ys(450)), (566, 450)], INK, .3)
b += rect(432, 292, 180, 12, CARD, 2) + rect(432, 468, 180, 12, CARD, 2) + flat(604, 304, 8, 164, '#ffffff') + f'<rect x="604" y="304" width="8" height="164" fill="none" stroke="{INK}" stroke-width="2"/>' + flat(605, ys(338), 6, ys(450) - ys(338), SH)
b += flat(562, 338, 8, 82, CARD) + f'<rect x="562" y="338" width="8" height="82" fill="none" stroke="{INK}" stroke-width="2"/>' + flat(563, 420, 6, 30, '#8a5a3a')
b += rect(250, 440, 80, 26, '#3f8f7f', 6) + f'<rect class="o" x="320" y="442" width="250" height="22" rx="11" fill="{SKIN}"/>'
b += eye(720, 350, .9) + bracket_h(182, 432, 530, 'one big step') + big(120, 350, 'torch on books', 24) + big(530, 270, 'puppet', 24) + seg((545, 280), (562, 332), INK, 3) + big(660, 270, 'paper screen', 24) + seg((640, 280), (612, 310), INK, 3) + big(720, 410, 'watch from', 24) + big(720, 440, 'this side', 24)
save('setup.p1.2', b)

# =====================================================================================================================
# the game cards: only what the wall looks like when the trick has worked, never how it is done
def wallcard(body, lit=True, R=270, onfloor=False):
    """onfloor: the shadow runs on over the floor towards the one who makes it (someone standing on that floor)."""
    return wallfront() + (disc(400, 280, R, LITE) if lit else '') + (flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4) + body if onfloor else body + flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4))
hs = lambda x, y, s, op=.9, **kw: f'<g opacity="{op}">{hand(x, y, s, SH, False, **kw)}</g>'
head = circ(120, 430, 62, SKIN) + f'<path d="M58,430 A62,62 0 0 1 182,430 Q150,385 58,430Z" fill="{INK}"/>' + disc(100, 440, 5, INK) + disc(140, 440, 5, INK)
G1 = [
    wallcard(hs(450, 300, 1.5)) + head,
    wallcard(disc(400, 280, 20, SH, .9)),
    wallcard(f'<g opacity=".9"><circle cx="330" cy="255" r="58" fill="none" stroke="{SH}" stroke-width="34"/>{flat(370, 280, 120, 130, SH, 40)}{flat(400, 380, 70, 300, SH)}' + ''.join(f'<rect x="-14" y="-150" width="28" height="160" rx="14" fill="{SH}" transform="translate({x} 300) rotate({r})"/>' for x, r in ((405, 2), (440, 16), (470, 32))) + '</g>'),
    wallcard(hs(400, 260, .75)),
    wallcard(soft(hs(400, 290, 1.25, 1))),
    bg(FLOOR) + rect(690, 200, 90, 200, '#a9744a', 4) + circ(705, 300, 8, BEAM) + big(735, 180, 'door', 26) + wedge((-300, 300), (330, 300), 34, upto(300)) + toytop((330, 300), 34, STEEL),
    wallcard(f'<g opacity=".0"></g>', lit=False) + peg(400, 540, 150) + f'<path d="M520,540 L500,330 Q545,250 590,330 L570,540Z" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10"/>',
    wallcard(disc(400, 280, 150, SH, .9)),
    wallcard(flat(392, 130, 16, 300, SH, 8, .9)),
    wallcard(''.join(f'<g opacity=".45">{at(disc(0, -70, 52, SH) + flat(-13, -30, 26, 200, SH, 12), x, 290, 1.1)}</g>' for x in (340, 460))),
    bg(DIM) + disc(400, 300, 380, LITE) + flat(0, 0, 800, 36, '#ffffff') + seg((0, 36), (800, 36), INK, 4) + hs(400, 175, 1.15) + flat(0, 540, 800, 60, WOOD) + seg((0, 540), (800, 540), INK, 4),
    wallcard(f'<g opacity=".9">{flat(330, 170, 140, 170, SH, 60)}{flat(368, 300, 64, 400, SH)}</g>'),
]
for n, b in enumerate(G1): save(f'card.g1.{n}', b)
ks = lambda x, s, pose='down', op=.9: f'<g opacity="{op}">{at(kid(SH, pose), x, 640, s)}</g>'
G2 = [
    wallcard(ks(400, 2.6), R=330, onfloor=True),
    wallcard(ks(400, 1.0), R=330, onfloor=True),
    wallcard('', R=330),
    wallcard(ks(400, 1.5), R=330, onfloor=True),
    wallcard(soft(ks(400, 2.2, 'down', 1)), R=330, onfloor=True),
    wallcard(ks(400, 2.0, 'thin'), R=330, onfloor=True),
    wallcard(ks(400, 2.0, 'out'), R=330, onfloor=True),
    wallcard(ks(400, 2.75), R=330, onfloor=True),
]
for n, b in enumerate(G2): save(f'card.g2.{n}', b)

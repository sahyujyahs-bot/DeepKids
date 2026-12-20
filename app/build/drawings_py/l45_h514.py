"""Code-drawn diagrams for Science L4 units (polymers, reaction energy/speed, classification, community, day-night,
ecology, electricity). python3 app/build/drawings_py/l45_h514.py <out dir> writes <unit id>__<slot key>.svg;
render with render_svg.js, then add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PURP, DGREEN, WHITE, SAND, NAVY = '#9b59b6', '#3f8f3a', '#ffffff', '#e8d5a3', '#2a2f45'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def frect(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def ring(cx, cy, r, col='#8a8fa8', w=3): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
_clip = [0]
def clipped(body, cx, cy, r):
    _clip[0] += 1
    return f'<clipPath id="c{_clip[0]}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#c{_clip[0]})">{body}</g>'
def zoomc(cx, cy, r, inner, fill=WHITE): return circ(cx, cy, r, fill) + clipped(inner, cx, cy, r - 3) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" class="o"/>'
def zoomlines(x, y, cx, cy, r):
    return thin(x, y, cx - r * .8, cy - r * .6, GREY, 3) + thin(x, y, cx - r * .8, cy + r * .6, GREY, 3)

def sample(fn, t0, t1, n=800):
    pts = [fn(t0 + (t1 - t0) * i / n) for i in range(n + 1)]; res = [pts[0]]; acc = 0
    return pts
def along(pts, step):
    res = [pts[0]]; acc = 0
    for a, b in zip(pts, pts[1:]):
        acc += math.hypot(b[0] - a[0], b[1] - a[1])
        if acc >= step: res.append(b); acc = 0
    return res
def beads(pts, r=12, cols=(BLUE,), link=True, w=4):
    b = wl(pts, INK, w) if link else ''
    for i, (x, y) in enumerate(pts): b += circ(round(x), round(y), r, cols[i % len(cols)])
    return b
def hline_chain(x0, y, n, r=12, gap=30, col=BLUE): return beads([(x0 + i * gap, y) for i in range(n)], r, (col,))

def atom(cx, cy, rings, nr=22, ncol=ORG, plus=0, dr=9, ringcol='#8a8fa8', minus=False, skip=()):
    """rings: list of (radius, count, colour, start degree)"""
    b = ''.join(ring(cx, cy, r, ringcol) for r, *_ in rings) + circ(cx, cy, nr, ncol)
    if plus:
        for i in range(plus):
            if plus == 1: px, py = cx, cy
            else: px, py = cx + (nr - 9) * .62 * math.cos(2 * math.pi * i / plus + .5) * (1 if plus > 1 else 0), cy + (nr - 9) * .62 * math.sin(2 * math.pi * i / plus + .5)
            b += thin(px - 4, py, px + 4, py, INK, 2) + thin(px, py - 4, px, py + 4, INK, 2)
    for ri, (r, n, col, st) in enumerate(rings):
        for i in range(n):
            if (ri, i) in skip: continue
            x, y = pol(cx, cy, r, st + 360 * i / n)
            b += circ(round(x), round(y), dr, col)
            if minus: b += thin(x - 4, y, x + 4, y, INK, 2.5)
    return b
def ballat(x, y, r, col, lab=''):
    return circ(x, y, r, col) + (T(x, y + 8, lab, 't') if lab else '')

# ---------------- polymers L4
P4 = 'sci.chemistry.polymers.L4'
def boll(x, y, s=1):
    b = path(f'M{x-70*s},{y+110*s} L{x-30*s},{y+10*s} L{x+30*s},{y+10*s} L{x+70*s},{y+110*s} Z', '#7a5a2a')
    for dx, dy in ((-40, -30), (0, -55), (40, -30), (-25, 0), (25, 0), (0, -20)): b += circ(round(x + dx * s), round(y + dy * s), round(36 * s), WHITE)
    return b + path(f'M{x-40*s},{y+14*s} L{x-60*s},{y+60*s}', 'none', 3) + path(f'M{x+40*s},{y+14*s} L{x+60*s},{y+60*s}', 'none', 3)
put(P4, 'term.3', title('Cotton: long straight chains') + boll(170, 240, 1.3) + T(170, 500, 'COTTON', 't')
    + zoomlines(250, 230, 540, 300, 190) + zoomc(540, 300, 190, ''.join(hline_chain(330 + (i % 2) * 14 + 8, 160 + i * 36, 11, 11, 27, BLUE) for i in range(8))) + T(540, 530, 'CELLULOSE', 't'))
def plate(x, y):
    b = f'<ellipse class="o" cx="{x}" cy="{y}" rx="130" ry="46" fill="{STEEL}"/><ellipse class="o" cx="{x}" cy="{y-8}" rx="96" ry="30" fill="#e6e9f0"/>'
    for i in range(36):
        a = i * 2.4; r = 60 * ((i * 7) % 10) / 10 + 4
        b += el(round(x + r * math.cos(a)), round(y - 20 + .35 * r * math.sin(a) - (i % 5) * 2), 11, 5, WHITE, (i * 37) % 180, '')
    return b
def curly(cx, cy):
    main = along(sample(lambda t: (cx - 150 + 300 * t / 6.2, cy + 35 * math.sin(t * 2.3) + 18 * math.sin(t * 5)), 0, 6.2, 900), 28)
    b = beads(main, 11, (GREEN,))
    for k in range(1, len(main) - 1, 2):
        x, y = main[k]; sg = 1 if (k // 2) % 2 else -1
        b += beads([(x, y), (x + 8, y + sg * 30), (x + 16, y + sg * 56)], 9, (ORG,))
    return b
put(P4, 'term.4', title('Rice: coiled, branching chains') + sc(plate(0, 0), 170, 330, 1.2) + T(170, 450, 'RICE', 't')
    + zoomlines(300, 300, 540, 300, 190) + zoomc(540, 300, 190, ''.join(curly(540, 300 + k * 85) for k in (-1, 1))) + T(540, 530, 'STARCH', 't'))
def hair(x, y):
    b = ''
    for k in range(5): b += path(f'M{x-80+k*40},{y+150} C{x-120+k*40},{y+60} {x-20+k*40},{y-20} {x-70+k*40},{y-140}', 'none', 9, '#5b3a22')
    return b
def folded(cx, cy):
    pts = along(sample(lambda t: (cx + 105 * math.sin(2.3 * t + .5) + 38 * math.sin(5.1 * t), cy + 105 * math.cos(1.7 * t)), 0, 7.2, 1200), 30)
    return beads(pts, 13, (RED, BLUE, GREEN, YEL, PURP, ORG, PINK))
put(P4, 'term.5', title('Hair: one folded protein chain') + hair(170, 330) + T(170, 540, 'HAIR', 't')
    + zoomlines(250, 280, 540, 300, 190) + zoomc(540, 300, 190, folded(540, 300)) + T(540, 530, 'PROTEIN', 't'))
# thumb and fibre
fib = [(250 + i, 250 + 14 * math.sin(i / 22)) for i in range(0, 241, 6)]
put(P4, 'term.6', title('One cotton fibre is about a thumb-joint long')
    + path('M20,330 L430,330 Q520,330 520,385 Q520,440 430,440 L20,440 Z', '#f2c9a0') + path('M450,355 Q490,360 490,385 Q490,410 450,415 Z', '#f8e6d4', 3)
    + thin(270, 330, 270, 440, '#b88a62', 4) + thin(180, 330, 180, 440, '#b88a62', 4) + thin(180, 470, 270, 470, INK, 3) + thin(180, 462, 180, 478, INK, 3) + thin(270, 462, 270, 478, INK, 3) + T(225, 505, 'one joint', 's')
    + wl([(180 + i, 250 + 12 * math.sin(i / 14)) for i in range(0, 91, 5)], WHITE, 9) + wl([(180 + i, 250 + 12 * math.sin(i / 14)) for i in range(0, 91, 5)], INK, 4) + T(225, 215, 'FIBRE', 't')
    + thin(180, 262, 180, 318, GREY, 2) + thin(270, 262, 270, 318, GREY, 2) + T(630, 390, 'thumb', 's'))
def bottle(x, y, bent=0):
    b = path(f'M{x-40},{y+80} L{x-40},{y-40} Q{x-40},{y-70+bent} {x-12+bent},{y-95+bent} L{x+12+bent},{y-95+bent} Q{x+40+bent},{y-70+bent} {x+40+bent*1.6},{y-40+bent} L{x+40},{y+80} Z', '#d8f0fb')
    return b + rect(x - 14 + bent, y - 115 + bent, 28 + 0, 22, BLUE, 4)
put(P4, 'term.10', title('Hot water softens a plastic bottle')
    + '<path class="o" d="M130,330 L130,410 Q130,480 200,480 L420,480 Q490,480 490,410 L490,330 Z" fill="#c9ced8"/><rect class="o" x="120" y="318" width="380" height="26" rx="10" fill="#e1e5ee"/>'
    + '<path d="M138,355 L482,355 L482,410 Q482,470 420,470 L200,470 Q138,470 138,410 Z" fill="#8fd0f5" opacity=".9"/>'
    + path('M240,350 L240,250 Q240,215 262,190 Q290,165 330,175 L345,150 L372,165 L352,190 Q365,220 345,255 L345,350 Z', '#d8f0fb') + rect(335, 130, 50, 26, BLUE, 4).replace('<rect', '<rect transform="rotate(25 360 143)"')
    + ''.join(path(f'M{200+k*80},{300-j*0} q-20,-30 0,-60 q20,-30 0,-60', 'none', 4, '#9aa0b8') for k, j in ((0, 0), (1, 0), (2, 0)) if k != 1)
    + rect(570, 150, 24, 270, WHITE, 10) + circ(582, 430, 22, RED) + rect(577, 300, 10, 120, RED, 3) + ''.join(thin(594, 170 + k * 24, 606, 170 + k * 24, INK, 3) for k in range(10)) + T(660, 300, 'hot', 's') + T(650, 130, 'thermometer', 's') + T(560, 560, 'SOFTENS', 't'))
put(P4, 'term.11', title('Thermoset: chains tied in a net')
    + path('M60,430 L60,300 Q60,230 150,230 L330,230 Q420,230 420,300 L420,430 Q420,470 380,470 L100,470 Q60,470 60,430 Z', STEEL)
    + path('M70,240 Q240,130 410,240 Z', '#aeb4c2') + circ(240, 170, 14, '#2a2f45') + path('M420,320 L520,320 L520,360 L420,360 Z', '#2a2f45') + T(440, 405, 'handle', 's')
    + thin(520, 340, 540, 300, GREY, 3) + thin(520, 340, 540, 380, GREY, 3)
    + zoomc(640, 340, 150, ''.join(hline_chain(540, 250 + i * 50, 8, 10, 24, GREEN) for i in range(4)) + ''.join(thin(540 + j * 48, 250 + i * 50 + 10, 540 + j * 48, 250 + (i + 1) * 50 - 10, RED, 5) for i in range(3) for j in range(1, 4)))
    + T(640, 520, 'THERMOSET', 't') + T(640, 548, 'cross-links tie the chains', 's'))
def carbon(cx, cy, s1=60, s2=120, **k): return atom(cx, cy, [(s1, 2, BLUE, 0), (s2, 4, BLUE, 45)], **k)
put(P4, 'term.13', title('A carbon atom') + carbon(400, 320, 80, 150) + thin(415, 255, 600, 150, INK, 2) + circ(620, 140, 34, WHITE) + T(620, 152, '2', 't')
    + thin(500, 215, 600, 440, INK, 2) + circ(620, 450, 34, WHITE) + T(620, 462, '4', 't') + T(170, 120, 'dots on the inner ring: 2', 's', 'start') + T(170, 560, 'dots on the outer ring: 4', 's', 'start'))
put(P4, 'term.14', title('A covalent bond: a shared pair')
    + circ(300, 320, 110, '#9aa0ab') + circ(470, 320, 110, WHITE) + f'<ellipse cx="385" cy="320" rx="62" ry="38" fill="none" stroke="{RED}" stroke-width="5"/>'
    + circ(385, 305, 10, YEL) + circ(385, 335, 10, YEL) + T(250, 330, 'C', 't') + T(520, 330, 'H', 't') + T(400, 500, 'COVALENT BOND', 't') + T(400, 540, 'two atoms share two dots', 's'))
def bead_chain(x0, y, n, col, gap=44): return beads([(x0 + i * gap, y) for i in range(n)], 15, (col,))
put(P4, 'term.15', title('Hydrogen bonds hold chains side by side') + bead_chain(110, 200, 14, BLUE, 44) + bead_chain(110, 400, 14, GREEN, 44)
    + ''.join(f'<line x1="{110+i*88}" y1="218" x2="{110+i*88}" y2="382" stroke="{RED}" stroke-width="2.5" stroke-dasharray="4 8" stroke-linecap="round"/>' for i in range(7))
    + T(400, 310, 'weak, thin links', 's') + T(400, 520, 'HYDROGEN BOND', 't'))
put(P4, 'term.16', title('Protons and electrons in a carbon atom')
    + carbon(400, 320, plus=6, nr=34, minus=True).replace('r="9"', 'r="11"') + thin(400, 320, 400, 320) + T(210, 180, 'PROTON', 't') + thin(250, 195, 385, 305, INK, 3) + T(600, 130, 'ELECTRON', 't') + thin(580, 142, 494, 226, INK, 3)
    + T(400, 565, '6 plus inside, 6 minus around', 's'))
# expl.3 yarn
def fibre_ell(x, y, rot): return el(x, y, 46, 8, '#fff', rot)
yarn = ''
for i in range(34):
    x = 150 + i * 15.5; y = 300 + 55 * math.sin(i * .5); yarn += el(round(x), round(y), 52, 9, WHITE if i % 2 else '#f3ead2', 28 * math.sin(i * .5 + 1) + 20)
put(P4, 'expl.3', title('Yarn: short fibres, held by squeezing') + yarn
    + arrow(110, 300, 40, 300) + arrow(690, 300, 760, 300) + T(60, 270, 'PULL', 't') + T(740, 270, 'PULL', 't')
    + ''.join(arrow(x, 400, x, 360) + arrow(x, 200, x, 240) for x in (320, 480)) + T(400, 450, 'press together', 's') + T(400, 520, 'friction grips each short fibre', 's'))

# ---------------- reaction energy L4 + speed L4: atoms
RE = 'sci.chemistry.reaction-energy.L4'; RS = 'sci.chemistry.reaction-speed.L4'
def lab(x, y, s, tx, ty, anchor='middle'): return T(tx, ty, s, 't', anchor) + thin(x, y, tx, ty + (6 if ty < y else -28), INK, 3)
put(RE, 'term.37', title('Inside an atom: nucleus and electrons') + carbon(400, 320, 85, 155) + lab(400, 320, 'NUCLEUS', 140, 120, 'middle').replace('', '') if False else
    title('Inside an atom: nucleus and electrons') + carbon(400, 320, 85, 155) + thin(400, 320, 200, 150, INK, 3) + T(200, 130, 'NUCLEUS', 't') + thin(510, 210, 600, 160, INK, 3) + T(640, 150, 'ELECTRON', 't') + T(400, 565, 'carbon: 6 electrons', 's'))
put(RE, 'term.38', title('Hydrogen has 1 electron, oxygen has 8')
    + atom(200, 320, [(100, 1, BLUE, 0)], minus=True, dr=12) + curve('M222,222 A100,100 0 0 1 295,290')
    + atom(580, 320, [(70, 2, BLUE, 0), (130, 6, BLUE, 30)], nr=26, ncol=RED) + T(200, 480, 'hydrogen', 't') + T(580, 520, 'oxygen', 't') + thin(300, 150, 208, 214, INK, 3) + T(330, 150, 'ELECTRON', 't', 'start'))
put(RE, 'term.39', title('Oxygen: electrons in two shells') + atom(400, 320, [(85, 2, BLUE, 0), (160, 6, BLUE, 30)], nr=28, ncol=RED)
    + thin(485, 320, 580, 380, INK, 3) + T(640, 400, 'SHELL 1', 't') + thin(400, 160, 590, 130, INK, 3).replace('400', '420') + T(660, 125, 'SHELL 2', 't') + T(400, 560, '2 electrons inside, 6 outside', 's'))
put(RE, 'term.40', title('The outer electrons do the joining') + atom(380, 320, [(80, 2, '#aab0c0', 0), (155, 4, RED, 45)], nr=26) + arrow(630, 170, 520, 215) + T(660, 150, 'VALENCE', 't') + T(660, 182, 'ELECTRONS', 't') + T(380, 565, 'carbon: 2 inner (grey), 4 outer (red)', 's'))
na = atom(200, 330, [(55, 2, BLUE, 0), (105, 8, BLUE, 22)], nr=24, plus=0) + circ(200, 330, 24, ORG)
cl = atom(610, 330, [(55, 2, BLUE, 0), (105, 8, GREEN, 22)], nr=24, ncol=GREEN, skip=((1, 7),))
put(RE, 'term.41', title('Sodium gives one electron to chlorine') + na + cl
    + circ(300, 205, 11, YEL) + curve('M312,195 Q420,110 556,222') + T(335, 290, '+', 't').replace('<text', '<text style="font-size:64px"') + T(200, 460, 'Na+', 't') + T(610, 460, 'Cl\u2212', 't') + T(400, 540, 'sodium lost one electron, so it is a plus ion', 's'))
def water(cx, cy, s=1, pairs=False):
    b = ''
    for sg in (-1, 1):
        hx, hy = cx + sg * 105 * s, cy + 90 * s
        b += thin(cx, cy, hx, hy, INK, 14 * s) + thin(cx, cy, hx, hy, '#e6e6e6', 8 * s)
    for sg in (-1, 1):
        hx, hy = cx + sg * 105 * s, cy + 90 * s
        if pairs:
            mx, my = cx + sg * 52 * s, cy + 45 * s
            b += circ(round(mx - sg * 0 - 9), round(my - 6), 8, YEL) + circ(round(mx + 9), round(my + 6), 8, YEL)
        b += circ(round(hx), round(hy), round(30 * s), WHITE) + T(round(hx), round(hy + 9), 'H', 't')
    return b + circ(cx, cy, round(48 * s), RED) + T(cx, cy + 10, 'O', 't')
put(RE, 'term.42', title('A water molecule: one O, two H') + water(400, 220, 1.6, True) + T(400, 560, 'each stick holds a shared pair of dots', 's'))
put(RE, 'term.43', title('Two atoms share a pair') + circ(300, 320, 110, '#9aa0ab') + circ(480, 320, 100, WHITE) + f'<ellipse cx="392" cy="320" rx="52" ry="42" fill="none" stroke="{RED}" stroke-width="5"/>' + circ(392, 305, 10, YEL) + circ(392, 336, 10, YEL) + T(240, 330, 'carbon', 's') + T(520, 330, 'hydrogen', 's') + T(392, 500, 'SHARED PAIR', 't') + thin(392, 478, 392, 372, INK, 3))
def cball(x, y, col=GREY, r=34, l='C'): return circ(x, y, r, col) + T(x, y + 9, l, 't')
put(RE, 'term.44', title('Burning carbon makes carbon dioxide') + T(400, 190, 'C + O\u2082 \u2192 CO\u2082', 't').replace('<text', '<text style="font-size:64px"')
    + cball(110, 420, '#9aa0ab') + T(190, 430, '+', 't') + cball(270, 420, RED, 30, 'O') + thin(290, 420, 330, 420, INK, 6) + cball(350, 420, RED, 30, 'O')
    + arrow(410, 420, 480, 420) + cball(540, 420, RED, 30, 'O') + thin(570, 420, 600, 420, INK, 6) + cball(640, 420, '#9aa0ab', 34, 'C') + thin(674, 420, 700, 420, INK, 6) + cball(725, 420, RED, 30, 'O'))

# ---------------- flat-lay object library (each drawn around 0,0, about 120 wide)
def o_bowl(w='#8fd0f5', col='#e8b86a'):
    return f'<ellipse class="o" cx="0" cy="-8" rx="62" ry="20" fill="{col}"/><path class="o" d="M-62,-8 Q-50,56 0,56 Q50,56 62,-8 Q0,16 -62,-8 Z" fill="{col}"/><ellipse cx="0" cy="-8" rx="50" ry="13" fill="{w}"/>'
def o_glass(w='#8fd0f5', h=100):
    return path(f'M-24,{-h/2} L24,{-h/2} L19,{h/2} L-19,{h/2} Z', '#e9f6fd') + (path(f'M-21,{-h/6} L21,{-h/6} L18,{h/2-3} L-18,{h/2-3} Z', w, 2) if w else '')
def o_tumbler():
    return path('M-34,-50 L34,-50 L28,50 L-28,50 Z', STEEL) + thin(-20, -40, -16, 38, WHITE, 5) + thin(-34, -26, 34, -26, '#9aa0b0', 3)
def o_towel():
    return rect(-62, -40, 124, 80, '#5a9ad8', 6) + ''.join(thin(-62, y, 62, y, WHITE, 5) for y in (-20, 0, 20)) + ''.join(thin(x, -40, x, -52, '#5a9ad8', 3) for x in range(-56, 60, 12))
def o_paper(w=110, h=130, rot=0, lines=True):
    b = rect(-w / 2, -h / 2, w, h, WHITE, 3)
    if lines: b += ''.join(thin(-w / 2 + 14, -h / 2 + 24 + k * 20, w / 2 - 14, -h / 2 + 24 + k * 20, '#a8b6d0', 2.5) for k in range(int((h - 30) / 20)))
    return f'<g transform="rotate({rot})">{b}</g>'
def o_pencil(col=YEL, rot=0, L=130):
    return f'<g transform="rotate({rot})">' + rect(-L / 2, -8, L - 20, 16, col, 2) + poly([(L / 2 - 20, -8), (L / 2, 0), (L / 2 - 20, 8)], '#f2d3a0') + poly([(L / 2 - 8, -3), (L / 2, 0), (L / 2 - 8, 3)], INK) + rect(-L / 2, -8, 14, 16, PINK, 2) + '</g>'
def o_ruler(rot=0, L=170):
    return f'<g transform="rotate({rot})">' + rect(-L / 2, -14, L, 28, '#f7e08a', 3) + ''.join(thin(-L / 2 + 10 + k * 10, -14, -L / 2 + 10 + k * 10, -14 + (12 if k % 5 == 0 else 7), INK, 2) for k in range(int((L - 20) / 10) + 1)) + '</g>'
def o_lime(half=False):
    b = circ(0, 0, 40, '#9fd14a')
    return b + (circ(0, 0, 30, '#e3f2a0') + ''.join(thin(0, 0, 28 * math.cos(a), 28 * math.sin(a), '#9fd14a', 3) for a in [k * math.pi / 4 for k in range(8)]) if half else path('M0,-40 Q8,-52 18,-50', 'none', 4) + el(-14, -12, 8, 5, '#d4ec8a', -30).replace('class="o"', ''))
def o_spoon(heap=True, rot=0):
    return f'<g transform="rotate({rot})">' + thin(-10, 0, 62, 0, INK, 10) + thin(-10, 0, 62, 0, STEEL, 5) + el(-34, 0, 30, 16, STEEL) + (el(-34, -4, 22, 10, WHITE) if heap else '') + '</g>'
def o_thermo(rot=0):
    return f'<g transform="rotate({rot})">' + rect(-60, -8, 100, 16, WHITE, 8) + circ(50, 0, 17, RED) + rect(-10, -4, 55, 8, RED, 3) + ''.join(thin(-50 + k * 10, -8, -50 + k * 10, -14, INK, 2) for k in range(8)) + '</g>'
def o_notebook(col=BLUE, rot=0, w=110, h=140):
    return f'<g transform="rotate({rot})">' + rect(-w / 2, -h / 2, w, h, col, 5) + rect(-w / 2 + 12, -h / 2 + 18, w - 24, h - 36, WHITE, 3) + ''.join(circ(-w / 2, -h / 2 + 24 + k * 22, 5, GREY) for k in range(int(h / 28))) + '</g>'
def o_clock(hand=1):
    b = circ(0, 0, 44, WHITE) + thin(0, 0, 0, -30, INK, 4) + thin(0, 0, 22, 8, INK, 4) + thin(0, 0, -18, 14, RED, 2) + dot(0, 0, 4)
    return b + ''.join(thin(36 * math.sin(a), -36 * math.cos(a), 41 * math.sin(a), -41 * math.cos(a), INK, 3) for a in [k * math.pi / 6 for k in range(12)]) + rect(-8, -58, 16, 12, GREY, 3)
def o_phone():
    return rect(-36, -64, 72, 128, NAVY, 12) + rect(-30, -50, 60, 96, '#bfe3f5', 3) + circ(0, 56, 5, GREY) + T(0, 4, '0:30', 's').replace('class="s"', 'class="s" font-size="16"')
def o_scissors():
    return thin(-30, 30, 30, -30, INK, 5) + thin(-30, -30, 30, 30, INK, 5) + circ(-36, 36, 14, RED).replace('fill="#e8593b"', 'fill="#e8593b" fill-opacity=".9"') + circ(36, 36, 14, RED) + thin(0, 0, -30, -50, STEEL, 8) + thin(0, 0, 30, -50, STEEL, 8)
def o_tape():
    return circ(0, 0, 40, '#f4e3a0') + circ(0, 0, 16, CREAM) + path('M30,28 L70,34 L66,50 L26,44 Z', '#f4e3a0', 3)
def o_cards(n=4, cols=(PINK, SKY, '#f6e08a', '#b9e3a8'), mark=''):
    return ''.join(f'<g transform="translate({(k-(n-1)/2)*28} {abs(k-(n-1)/2)*6}) rotate({(k-(n-1)/2)*12})">' + rect(-34, -48, 68, 96, cols[k % len(cols)], 6) + (circ(0, 0, 14, WHITE) if mark else '') + '</g>' for k in range(n))
def o_cpencils():
    return ''.join(o_pencil(c, -24 + k * 16, 120) for k, c in enumerate((RED, BLUE, GREEN, ORG, PURP)))
def o_ball(): return circ(0, 0, 40, '#e8593b') + path('M-40,0 Q0,-24 40,0', 'none', 4) + path('M-34,-20 Q0,10 34,-20', 'none', 3)
def o_rope():
    return ''.join(f'<ellipse class="o n" cx="0" cy="0" rx="{60-k*10}" ry="{34-k*6}" style="stroke-width:8;stroke:#c9a46a"/>' for k in range(4)) + ''.join(f'<ellipse class="n" cx="0" cy="0" rx="{60-k*10}" ry="{34-k*6}" fill="none" stroke="#a9794a" stroke-width="3" stroke-dasharray="3 7"/>' for k in range(4))
def o_ribbon(): return rect(-60, -14, 120, 28, '#e8307a', 3) + poly([(60, -14), (78, -24), (78, 24), (60, 14)], '#c01f62')
def o_torch(rot=0):
    return f'<g transform="rotate({rot})">' + rect(-50, -14, 70, 28, RED, 5) + path('M20,-14 L50,-26 L50,26 L20,14 Z', '#aeb4c2') + ''.join(thin(60, y, 80, y * 1.6, YEL, 4) for y in (-14, 0, 14)) + '</g>'
def o_squares():
    return ''.join(f'<g transform="translate({k*5} {-k*5}) rotate({k*4})">' + rect(-40, -40, 80, 80, '#ece6d6', 2) + ''.join(thin(-30, -24 + j * 14, 30, -24 + j * 14, '#9aa0a8', 3) for j in range(4)) + '</g>' for k in range(4))
def o_slips(col='#fff0a0'):
    return ''.join(f'<g transform="translate({(k%3)*38-38} {(k//3)*30-15}) rotate({(k*17)%20-10})">' + rect(-16, -12, 32, 24, col, 2) + '</g>' for k in range(6))
def o_coin(): return circ(0, 0, 18, '#f6c744') + T(0, 7, '1', 's').replace('class="s"', 'class="s" font-size="18"')
def o_car(): return rect(-50, -14, 100, 30, RED, 8) + rect(-26, -34, 52, 24, '#e8593b', 8) + circ(-28, 18, 13, NAVY) + circ(28, 18, 13, NAVY)
def o_box(w=110, h=80, col='#e9c98a'): return rect(-w / 2, -h / 2, w, h, col, 4) + thin(-w / 2, -h / 2 + 18, w / 2, -h / 2 + 18, INK, 3) + rect(-26, -4, 52, 30, WHITE, 3)
def o_string(): return path('M-60,10 Q-30,-40 0,0 T60,-10 T20,40 T-40,40', 'none', 8, '#c9a46a')
def o_strip(w=150, h=34, col='#e9c98a'): return rect(-w / 2, -h / 2, w, h, col, 3)
def o_seed(cx, col, rx=8, ry=5, r=0): return el(cx, 0, rx, ry, col, r)
def o_seeds_bowls(n=8):
    return ''.join(f'<g transform="translate({(k%4)*60-90} {(k//4)*50-25})">' + circ(0, 0, 22, '#e8b86a') + circ(0, 0, 15, '#fff6e0') + el(0, 0, 8, 5, ('#7ab648', '#8b5a2b', '#d9a441', '#c0392b')[k % 4], k * 30) + '</g>' for k in range(n))
def o_plate(food=True):
    return circ(0, 0, 52, WHITE) + circ(0, 0, 38, '#eef3f9') + (el(-8, -4, 20, 14, '#f5ecd0') + circ(18, 8, 10, '#e8593b') + circ(10, -18, 8, '#7ab648') if food else '')
def o_pens(): return ''.join(f'<g transform="rotate({-30+k*20})">' + rect(-6, -60, 12, 100, c, 3) + poly([(-6, 40), (6, 40), (0, 56)], INK) + '</g>' for k, c in enumerate((RED, BLUE, GREEN, ORG)))
def o_table(rows): return ''  # reserved
def o_sheet_tab(): return rect(-60, -40, 120, 80, WHITE, 3) + ''.join(thin(-60, y, 60, y, INK, 2) for y in (-20, 0, 20)) + ''.join(thin(x, -40, x, 40, INK, 2) for x in (-20, 20))
def o_chart(): return rect(-70, -50, 140, 100, '#fffdf2', 3) + ''.join(thin(-70, y, 70, y, '#a8b6d0', 2) for y in (-25, 0, 25))
def o_wall(): return rect(-60, -50, 120, 100, '#e9c0a0', 4) + ''.join(thin(-60, y, 60, y, '#b88a62', 2) for y in (-25, 0, 25))
def o_book(col='#4aa3df', pic=''): return rect(-52, -40, 104, 80, col, 4) + rect(-44, -32, 88, 64, WHITE, 3) + pic
def o_calc(): return rect(-36, -52, 72, 104, '#3a3f58', 8) + rect(-28, -44, 56, 22, '#bfe3f5', 3) + ''.join(rect(-28 + (k % 3) * 20, -14 + (k // 3) * 20, 16, 14, '#aeb4c2', 3) for k in range(9))
def o_tins(): return ''.join(f'<g transform="translate({k*44-44} {abs(k-1)*-10})">' + rect(-18, -34, 36, 68, c, 3) + rect(-18, -10, 36, 20, WHITE, 0) + '</g>' for k, c in enumerate((RED, '#f6c744', GREEN)))
def o_fruit(): return circ(-14, 6, 24, '#f6c744') + circ(22, 0, 22, RED) + path('M22,-22 Q28,-34 36,-32', 'none', 4)
def o_deer():
    b = ''.join(thin(x, 10, x + d, 52, INK, 5) for x, d in ((-26, -3), (-14, 3), (18, -3), (28, 3)))
    return b + el(0, 0, 40, 22, '#d9a86a') + path('M26,-8 L44,-40 Q52,-52 62,-46 L66,-36 L50,-24 L40,10 Z', '#d9a86a') + dot(58, -40, 3) + thin(56, -50, 50, -66, INK, 3) + thin(50, -66, 42, -62, INK, 3) + thin(50, -66, 58, -72, INK, 3) + thin(-40, -4, -50, -12, INK, 4)
def o_house(): return rect(-30, -10, 60, 50, '#ffd9a8', 3) + poly([(-38, -10), (0, -42), (38, -10)], RED)
def o_gate(): return rect(-60, -30, 8, 60, '#8b5a2b', 1) + rect(52, -30, 8, 60, '#8b5a2b', 1) + thin(-52, -10, 52, -10, '#8b5a2b', 6) + thin(-52, 14, 52, 14, '#8b5a2b', 6)

def flat(title_s, items):
    b = rect(20, 90, 760, 490, '#e9d3a8', 14) + title(title_s)
    for fn, x, y, s, lab in items:
        b += f'<g transform="translate({x} {y}) scale({s})">{fn}</g>'
        if lab: b += T(x, y + 82 * s + 6, lab, 's')
    return b

# reaction energy flat-lay + speed
put(RE, 'flow.a1', flat('Two hands, three bowls: what you need', [
    (o_bowl('#bfe9ff'), 150, 250, 1, 'cool bowl'), (o_bowl('#cfe8f5'), 330, 250, 1, 'room bowl'), (o_bowl('#ffd9c2'), 510, 250, 1, 'warm bowl'),
    (o_tumbler(), 660, 250, 1, 'steel tumbler'), (o_towel(), 190, 450, 1, 'cotton towel'), (o_thermo(-10), 410, 450, 1.2, 'thermometer'), (o_paper(90, 110, 6), 600, 450, 1, 'paper'), (o_pencil(YEL, 20, 110), 700, 520, 1, '')]))
put(RS, 'flow.e3', flat('Same lime, more water: what you need', [
    (o_glass(None, 120), 130, 260, 1.1, ''), (o_glass(None, 120), 230, 260, 1.1, ''), (o_glass(None, 120), 330, 260, 1.1, 'three tall glasses'),
    (o_lime(True), 520, 250, 1, 'one lime'), (o_spoon(True, -10), 640, 260, 1, 'teaspoon'),
    (o_spoon(True, 0), 150, 450, 1, ''), (o_spoon(True, 0), 150, 500, 1, ''), (o_spoon(True, 0), 320, 480, 1, '3 level spoons of baking soda'), (o_ruler(0, 200), 580, 470, 1, 'ruler')]))
RS_ = RS
put(RS, 'term.15', title('Sodium: rings of 2, 8 and 1') + atom(400, 320, [(60, 2, BLUE, 0), (120, 8, BLUE, 22), (180, 1, RED, 0)], nr=26, ncol=ORG, plus=1)
    + circ(400, 320, 26, ORG) + T(400, 330, '+', 't') + ''.join(circ(x, 320, 15, WHITE) + T(x, 328, n, 's') for x, n in ((460, '2'), (520, '8'), (580, '1'))) + T(400, 580, 'inner ring 2, middle ring 8, outer ring 1', 's'))
put(RS, 'term.16', title('An atom has as many plus as minus') + atom(400, 310, [(70, 2, BLUE, 0), (140, 8, BLUE, 22), (210, 1, RED, 90)], nr=44, plus=11, minus=True, dr=10)
    + T(130, 120, 'PROTON', 't', 'start') + thin(190, 132, 385, 300, INK, 3) + T(640, 110, 'ELECTRON', 't') + thin(640, 122, 612, 294, INK, 3) + T(400, 580, 'sodium: 11 plus, 11 minus', 's'))
put(RS, 'term.17', title('Sodium loses its outer electron') + atom(300, 320, [(60, 2, BLUE, 0), (120, 8, BLUE, 22)], nr=26, ncol=ORG)
    + thin(430, 238, 440, 238, INK, 1) + circ(300, 320, 26, ORG) + T(380, 210, '+', 't').replace('<text', '<text style="font-size:60px"') + dashed([(440, 255)], INK) + circ(500, 250, 11, YEL) + arrow(515, 248, 660, 220)
    + T(300, 500, 'Na+', 't') + T(640, 180, 'ELECTRON', 't') + T(330, 560, 'the outer electron drifts away, leaving a plus ion', 's'))
put(RS, 'term.18', title('A water molecule is bent like a boomerang') + water(400, 220, 1.6) + T(400, 545, 'one O and two H', 's'))

# story.3 chain of four small pictures
R2 = RE
def panel(x, y, body, cap):
    return f'<g transform="translate({x} {y})"><rect class="o" x="0" y="0" width="170" height="210" rx="12" fill="#fffdf2"/><g>{body}</g></g>' + T(x + 85, y + 240, cap, 's')
forest = ''.join(circ(30 + k * 38, 150 - (k % 2) * 10, 30, DGREEN) + thin(30 + k * 38, 170, 30 + k * 38, 200, '#5b3a22', 8) for k in range(4)) + circ(130, 40, 24, YEL)
coal = frect(0, 100, 170, 110, '#8a6a4a') + path('M10,150 Q85,120 160,150 L160,180 Q85,205 10,180 Z', '#25252d') + frect(0, 0, 170, 100, '#bfe3f5') + frect(0, 80, 170, 24, '#6fbf4a')
furn = path('M40,200 L40,90 Q40,40 85,40 Q130,40 130,90 L130,200 Z', '#8a5a44') + path('M60,200 L60,120 Q85,95 110,120 L110,200 Z', '#ffb43a') + path('M70,200 Q85,130 100,200 Z', '#fff0a0', 2) + path('M10,60 L40,80', 'none', 4)
pouch = path('M30,60 L140,60 L140,160 L30,160 Z', '#fffdf5') + path('M30,60 L140,60 L130,160 L40,160 Z', '#e9c98a') + T(85, 118, 'warm', 's')
put(R2, 'story.3', title('Old sunlight becomes the warmth in a pouch')
    + panel(25, 150, frect(0, 0, 170, 210, '#bfe3f5') + forest, 'ancient forest')
    + panel(225, 150, coal, 'coal seam') + panel(425, 150, furn, 'furnace') + panel(625, 150, pouch, 'hand-warmer')
    + ''.join(arrow(x, 255, x + 28, 255) for x in (200, 400, 600)))

# ---------------- classification L4
KK = 'sci.classification.keys-and-kingdoms.L4'; SL = 'sci.classification.sorting-living-things.L4'
def leaf_big(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + path('M-300,0 Q-150,-170 300,0 Q-150,170 -300,0 Z', '#6fbf4a') + thin(-300, 0, 300, 0, '#3f8f3a', 5) + '</g>'
def ant_s(x, y, s=1):
    b = ''
    for sg in (-1, 1):
        for dx in (-14, 0, 14): b += thin(dx, 0, dx + sg * 6, sg * 22, INK, 3) 
    b += el(24, 0, 17, 11, '#6b4a3a') + el(0, 0, 11, 8, '#6b4a3a') + circ(-20, 0, 10, '#6b4a3a') + thin(-26, -6, -38, -16, INK, 2) + thin(-26, 6, -38, 16, INK, 2)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def snail(x, y, s=1, shell='#d9a441', body='#d7b88a'):
    b = rect(-105, 14, 210, 32, body, 16) + el(100, -8, 22, 38, body) + thin(106, -42, 114, -66, INK, 3) + thin(92, -42, 88, -68, INK, 3) + circ(114, -68, 5, INK) + circ(88, -70, 5, INK)
    return f'<g transform="translate({x} {y}) scale({s})">' + b + circ(-14, -22, 54, shell) + path('M-14,-22 m0,-8 a8,8 0 1,1 -10,10 a18,18 0 1,1 26,-26 a30,30 0 1,1 -38,44', 'none', 3) + '</g>'
def worm(x, y, s=1):
    pts = [(-120 + i * 8, 4 * math.sin(i / 3) - i * .3) for i in range(0, 32)]
    return f'<g transform="translate({x} {y}) scale({s})">' + wl(pts, INK, 22) + wl(pts, '#e89aa8', 15) + ''.join(thin(p[0], p[1] - 8, p[0], p[1] + 8, '#c46a7c', 2) for p in pts[::3]) + circ(-8 + 128, pts[-1][1] - 2 + 0, 0, 'none') + '</g>'
put(SL, 'term.1', title('Many small animals with no backbone') + leaf_big(400, 350, 1.2) + ant_s(190, 330, 1.8) + snail(430, 310, 1.2) + worm(520, 450, 1.6) + T(400, 560, 'NO BACKBONE', 't') + T(190, 400, 'ant', 's') + T(430, 400, 'snail', 's') + T(560, 505, 'earthworm', 's'))
def mussel(x, y, s=1):
    b = path('M-70,0 Q-50,-60 20,-50 Q80,-30 70,20 Q40,50 -40,40 Q-70,30 -70,0 Z', '#2f3e5c')
    b += ''.join(path(f'M-62,{k*2} Q{-30+k*10},{-40+k*14} {60-k*4},{14-k*3}', 'none', 2, '#6f7fa0') for k in range(1, 4))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def octopus(x, y, s=1):
    b = ''
    for k in range(8):
        a = (k - 3.5) * 22
        pts = [(a * 1.1 + 36 * math.sin(a / 20) + i * .0 + (k - 3.5) * 10 * i / 10, 30 + i * 9) for i in range(10)]
        pts = [(px + 10 * math.sin(i * .9 + k), py) for i, (px, py) in enumerate(pts)]
        b += wl(pts, INK, 20) + wl(pts, '#e8856a', 13)
    b += el(0, -10, 55, 62, '#e8856a') + circ(-20, -4, 11, WHITE) + circ(20, -4, 11, WHITE) + dot(-18, -3, 5) + dot(22, -3, 5)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
put(SL, 'term.15', title('Molluscs: soft bodies, with or without shells') + path('M0,420 Q100,360 250,380 Q500,340 700,380 Q790,400 800,420 L800,600 L0,600 Z', '#8a8fa0') + path('M0,470 Q300,440 800,480 L800,600 L0,600 Z', '#6f7488', 2)
    + snail(160, 330, 1.1) + mussel(370, 440, 1.2) + octopus(600, 360, 1.2) + T(160, 480, 'snail', 's') + T(370, 520, 'mussel', 's') + T(600, 540, 'octopus', 's') + T(400, 575, 'MOLLUSCS', 't').replace('#1f2440', '#fff'))
def dugong(x, y, s=1, rot=0, fl=1):
    b = path('M-150,10 Q-150,-40 -80,-50 Q60,-70 130,-30 Q160,-20 190,-40 L230,-70 L225,-20 L250,20 L190,10 Q150,20 120,30 Q0,70 -90,55 Q-150,50 -150,10 Z', '#8a7a6a')
    b += path('M-20,30 Q10,70 50,80 Q35,50 30,30 Z', '#7a6a5a') + dot(-98, -18, 5) + dot(-134, -20, 3) + dot(-128, -26, 3) + thin(-150, 14, -128, 22, INK, 2) + thin(-148, 24, -126, 28, INK, 2)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
sea = lambda: frect(0, 80, 800, 520, '#7fcfb8').replace('stroke-width:4', '')
SEA = '<rect x="0" y="90" width="800" height="510" fill="#7fcfb8"/><rect x="0" y="90" width="800" height="14" fill="#b8ecdc"/>'
net = ''.join(thin(40 + k * 50, 120, 20 + k * 50, 470, '#c9a46a', 3) for k in range(16)) + ''.join(thin(0, 120 + k * 45, 800, 130 + k * 45, '#c9a46a', 3) for k in range(8))
put(SL, 'story.2', title('A dugong trapped under a fishing net') + SEA + dugong(380, 320, 1.15, -12) + net + ''.join(circ(60 + k * 160, 100, 14, RED) for k in range(5)) + thin(0, 90, 800, 90, INK, 3) + T(170, 560, 'her snout pushes up to breathe', 's'))
def dface():
    b = path('M120,330 Q110,180 260,140 Q430,110 560,200 Q690,280 680,420 Q640,520 450,540 Q300,550 210,500 Q160,470 150,430 Q120,400 120,330 Z', '#8a7a6a')
    b += path('M120,330 Q80,400 120,450 Q170,490 230,470 Q200,420 190,390 Z', '#74665a') + path('M150,430 Q190,470 250,480', 'none', 4)
    b += ''.join(thin(130 + k * 14, 440 - k * 3, 118 + k * 14, 478 - k * 2, INK, 4) for k in range(7))
    b += circ(300, 210, 18, INK) + circ(305, 205, 6, WHITE)
    b += el(210, 170, 22, 10, '#4a3f36', -20) + el(262, 160, 22, 10, '#4a3f36', -20)
    return b
put(SL, 'story.3', title('A dugong face: nostrils on top, whiskers round the mouth') + dface() + T(150, 120, 'NOSTRILS', 't') + thin(190, 130, 220, 160, INK, 3) + T(120, 570, 'WHISKERS', 't', 'start') + thin(160, 555, 170, 480, INK, 3))
put(SL, 'story.5', title('Mother and calf rise together') + SEA + ''.join(f'<polygon points="{300+k*90},90 {330+k*90},90 {200+k*70},600 {120+k*70},600" fill="#fff7c8" opacity=".35"/>' for k in range(4))
    + dugong(380, 330, 1.0, -10) + dugong(560, 440, .5, -10) + path('M650,150 L760,200 L700,260 L610,210 Z', 'none', 3, '#c9a46a', 'stroke-dasharray="10 8"') + thin(0, 90, 800, 90, INK, 3) + T(380, 570, 'a torn net drifts behind', 's'))

# ---------------- more flat-lay objects and an auto layout
def o_chair(): return rect(-30, -60, 8, 60, '#8b5a2b', 1) + rect(-34, -60, 60, 10, '#a9794a', 3) + rect(-36, -6, 72, 12, '#c9955a', 3) + rect(-32, 6, 8, 46, '#8b5a2b', 1) + rect(24, 6, 8, 46, '#8b5a2b', 1)
def o_gridpaper(w=110, h=130):
    return rect(-w / 2, -h / 2, w, h, WHITE, 3) + ''.join(thin(-w / 2, -h / 2 + k * 16, w / 2, -h / 2 + k * 16, '#a8d0e0', 1.5) for k in range(1, int(h / 16) + 1)) + ''.join(thin(-w / 2 + k * 16, -h / 2, -w / 2 + k * 16, h / 2, '#a8d0e0', 1.5) for k in range(1, int(w / 16) + 1))
def o_bat(): return path('M0,0 Q-30,-30 -60,-10 Q-45,0 -40,10 Q-25,0 -14,12 Q-6,4 0,10 Q6,4 14,12 Q25,0 40,10 Q45,0 60,-10 Q30,-30 0,0 Z', NAVY) + circ(0, -4, 9, NAVY) + poly([(-8, -10), (-4, -24), (0, -12)], NAVY) + poly([(8, -10), (4, -24), (0, -12)], NAVY)
def o_picbook(pic): return rect(-52, -42, 104, 84, '#4aa3df', 5) + rect(-44, -34, 88, 68, '#fffdf2', 3) + f'<g transform="translate(0 6) scale(.7)">{pic}</g>'
def o_stack(n=16, w=60, h=84): return ''.join(f'<g transform="translate({(k%4)*7-14} {(k//4)*-5}) rotate({((k*37)%9)-4})">' + rect(-w / 2, -h / 2 + 6, w, h - 12, ['#f4a6b8', '#bfe3f5', '#f6e08a', '#b9e3a8'][k % 4], 5) + '</g>' for k in range(min(n, 8)))
def o_cardgrid(rows=2, cols=4): return ''.join(f'<g transform="translate({c*34-(cols-1)*17} {r*44-(rows-1)*22})">' + rect(-14, -19, 28, 38, ['#f4a6b8', '#bfe3f5', '#f6e08a', '#b9e3a8'][(r + c) % 4], 3) + '</g>' for r in range(rows) for c in range(cols))
def o_tinyp(n=8): return ''.join(f'<g transform="translate({(k%4)*34-51} {(k//4)*34-17}) rotate({(k*23)%16-8})">' + rect(-14, -14, 28, 28, WHITE, 2) + '</g>' for k in range(n))
def o_pad(): return rect(-44, -44, 88, 88, '#f6e08a', 3) + ''.join(thin(-34, -26 + k * 14, 34, -26 + k * 14, '#c9b66a', 2) for k in range(5))
def o_code(): return rect(-60, -62, 120, 124, WHITE, 3) + ''.join(T(-32, -28 + k * 28, a, 's').replace('class="s"', 'class="s" font-size="19"') + T(14, -28 + k * 28, m, 's').replace('class="s"', 'class="s" font-size="19"') for k, (a, m) in enumerate((('A', '\u2022\u2013'), ('B', '\u2013\u2022\u2022\u2022'), ('C', '\u2013\u2022\u2013\u2022'))))
def o_strips(): return rect(-70, -26, 140, 24, '#e9c98a', 2) + rect(-70, 6, 140, 24, '#e9c98a', 2)
def o_cereal(): return rect(-36, -52, 72, 104, '#f2a516', 4) + circ(0, -6, 24, '#fff6e0') + el(0, -6, 12, 8, '#a9794a')
def o_square_paper(): return rect(-14, -14, 28, 28, '#fff0a0', 2)
def o_tableclk(): return o_clock()
def wraplab(x, y, lab):
    if len(lab) <= 20: return T(round(x), round(y), lab, 's')
    w = lab.split(' '); best = min(range(1, len(w)), key=lambda i: abs(len(' '.join(w[:i])) - len(' '.join(w[i:]))))
    return T(round(x), round(y), ' '.join(w[:best]), 's') + T(round(x), round(y + 24), ' '.join(w[best:]), 's')
def lay(title_s, items):
    n = len(items); rows = -(-n // 3); sc_ = {1: 1.35, 2: 1.1, 3: .9}[rows]
    per = -(-n // rows); b = rect(20, 90, 760, 490, '#e9d3a8', 14) + title(title_s)
    ys = {1: [320], 2: [235, 450], 3: [190, 340, 490]}[rows]
    for r in range(rows):
        its = items[r * per:(r + 1) * per]
        for i, (fn, lab) in enumerate(its):
            x = 40 + (720 / len(its)) * (i + .5); y = ys[r]
            b += f'<g transform="translate({x:.0f} {y}) scale({sc_})">{fn}</g>'
            if lab: b += wraplab(x, y + 66 * sc_ + 20, lab)
    return b

put(KK, 'flow.e1', lay('The Stranger Test: what you need', [(o_seeds_bowls(8), '8 different dry seeds'), (sc(el(0, 0, 18, 11, '#c0763a'), 0, 0, 1.8), 'a 9th seed, not one of the 8'), (o_paper(150, 110, 0, False) + o_pencil(YEL, 20, 120), 'big sheet and pencil'), (o_slips(), '8 paper slips')]))
put(SL, 'flow.e1', lay('The Rule Test: what you need', [(o_stack(16), '16 animal cards'), (o_paper(90, 110, -6) + sc(o_paper(90, 110, 8), 14, 8, 1), '2 sheets of paper'), (o_pencil(YEL, 20, 120), 'pencil'), (o_sheet_tab(), 'results table')]))
put(SL, 'flow.e2', lay('Hold your breath: what you need', [(o_clock(), 'clock with a seconds hand'), (o_chair(), 'chair'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(SL, 'flow.a1', lay('Bat, Crow, Cat: what you need', [(o_picbook(o_bat()), 'a book with a bat picture'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(SL, 'flow.a4', lay('One animal, two shapes: what you need', [(o_tinyp(8), '8 small pieces of paper'), (o_cpencils(), 'coloured pencils')]))
put(SL, 'flow.a5', lay('The backbone family tree: what you need', [(o_paper(150, 110, 0, False), 'a big sheet of paper'), (o_cpencils(), 'coloured pencils'), (o_tinyp(8), '8 small pieces of paper')]))
put(SL, 'flow.p1', lay('A wall chart: what you need', [(o_paper(170, 120, 0, False), 'chart paper'), (o_cpencils(), 'coloured pencils'), (o_scissors(), 'scissors'), (o_tape(), 'tape'), (o_cardgrid(3, 4), '12 animal pictures')]))
put(SL, 'flow.c1', lay('Write a rule that never breaks: what you need', [(sc(o_cardgrid(3, 8), 0, 0, .55), '24 animal cards'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(SL, 'flow.c2', lay('The Alien Zoo: what you need', [(o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil'), (o_cpencils(), 'coloured pencils')]))
CH = 'sci.community.community-and-helpers.L4'; FE = 'sci.community.festivals.L4'; TC = 'sci.community.transport-and-communication.L4'; DN = 'sci.day-night-seasons.day-and-night.L4'
put(CH, 'flow.e2', lay('The paper cone line: what you need', [(o_squares(), '18 squares of newspaper'), (o_tape(), 'sticky tape'), (o_phone(), 'phone stopwatch'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(CH, 'flow.a1', lay('One plate, hundreds of hands: what you need', [(o_paper(160, 120, 0, False), 'large sheet of paper'), (o_pens(), 'coloured pens'), (o_plate(), 'a picture of your meal')]))
put(CH, 'flow.a3', lay('The paper bank: what you need', [(''.join(f'<g transform="translate({(k%6)*30-75} {(k//6)*30-45})">' + o_slips('#f6e08a')[0:0] + rect(-12, -10, 24, 20, '#9ad49a', 2) + '</g>' for k in range(30)), '30 paper slips as rupees'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(FE, 'flow.ch1', lay('A safe mela ground: what you need', [(o_paper(160, 120, 0, False) + o_pencil(RED, -10, 120), 'large sheet'), (o_ruler(0, 150), 'ruler'), (o_pencil(RED, 20, 100) + o_pencil(BLUE, 5, 100) + o_pencil(GREEN, -10, 100), 'pencils in 3 colours'), (o_tinyp(8), 'small paper squares')]))
put(TC, 'flow.e1', lay('The Runner and the Knock Test: what you need', [(o_phone(), 'phone stopwatch'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencils'), (o_wall(), 'a wall to knock on')]))
put(TC, 'flow.a2', lay('A torch code across the room: what you need', [(o_torch(), 'small torch'), (o_code(), 'code table')]))
put(DN, 'flow.c1', lay('Plan the family call: what you need', [(o_sheet_tab(), 'table of clock differences'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil'), (o_clock(), 'paper clock face')]))
BD = 'sci.ecology.biodiversity.L4'; PP = 'sci.ecology.populations.L4'; CC = 'sci.electricity.circuits.L4'; ES = 'sci.electricity.electrical-safety.L4'
put(BD, 'flow.e1', lay('The Kitchen Count: what you need', [(o_paper(90, 110, -6) + sc(o_paper(90, 110, 8), 14, 8, 1), '2 sheets of paper'), (o_pencil(YEL, 20, 120), 'pencil'), (o_tins(), 'kitchen shelf and tins'), (o_calc(), 'phone calculator')]))
put(BD, 'flow.a3', lay("A tiny People's Register: what you need", [(o_notebook(), 'notebook'), (o_tinyp(8), '8 sheets of paper'), (o_pencil(YEL, 20, 120), 'pencil'), (o_cpencils(), 'coloured pencils')]))
put(BD, 'flow.p1', lay('Five mornings at one spot: what you need', [(o_notebook(), 'notebook'), (o_pencil(YEL, 20, 120), 'pencil'), (o_clock(), 'clock or phone timer'), (o_picbook(circ(0, 0, 16, '#e8593b') + el(0, 0, 8, 12, YEL)), 'bird or plant book')]))
put(BD, 'flow.ch1', lay('A safe crossing: what you need', [(o_strips(), '2 strips of card'), (o_cereal(), 'card or cereal box'), (o_string(), 'string or wool'), (o_tape(), 'tape'), (o_pencil(YEL, 20, 120), 'pencil'), (o_car(), 'toy car'), (o_deer(), 'small paper deer')]))
put(PP, 'flow.p1', lay('Seven days of counts: what you need', [(o_notebook(), 'notebook'), (o_pencil(YEL, 20, 120), 'pencil'), (o_clock(), 'clock or phone timer'), (o_gridpaper(), 'squared paper')]))
put(CC, 'flow.a2', lay('The rope loop: what you need', [(o_rope(), 'soft rope, about 3 metres'), (o_ribbon(), 'bright ribbon'), (o_clock(), 'clock with a second hand'), (o_paper(90, 110, 0), 'paper'), (o_pencil(YEL, 20, 120), 'pencil')]))
put(ES, 'flow.a2', lay('Pass the ball: what you need', [(o_ball(), 'soft ball'), (o_slips(), 'paper slips'), (o_pencil(YEL, 20, 120), 'pencil')]))

# ---------------- scene helpers
def tree(x, y, s=1, col=DGREEN, trunk='#7a5a2a'):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-9, -10, 18, 70, trunk, 3) + circ(0, -40, 48, col) + circ(-34, -14, 34, col) + circ(34, -14, 34, col) + '</g>'
def palm(x, y, h=200, lean=20, s=1):
    b = path(f'M{x},{y} Q{x+lean*.2},{y-h*.5} {x+lean},{y-h}', 'none', 12, '#8b6a3a') + path(f'M{x},{y} Q{x+lean*.2},{y-h*.5} {x+lean},{y-h}', 'none', 6, '#b8935a')
    tx, ty = x + lean, y - h
    for a in (-160, -120, -75, -30, 15, 55):
        r = math.radians(a); ex, ey = tx + 90 * s * math.cos(r), ty + 60 * s * math.sin(r) + 30
        b += path(f'M{tx},{ty} Q{(tx+ex)/2},{ty-40} {ex:.0f},{ey:.0f} Q{(tx+ex)/2},{ty-10} {tx},{ty}', DGREEN, 3)
    return b + circ(tx, ty + 6, 9, '#5b3a22')
def sunc(x, y, r=40, col='#f6c744'): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, col)
def cloud(x, y, s=1, col=WHITE): return f'<g transform="translate({x} {y}) scale({s})">' + circ(-30, 6, 26, col) + circ(0, -8, 34, col) + circ(32, 6, 26, col) + frect(-40, 8, 82, 24, col) + '</g>'
def rain(x0, x1, y0, y1, n=14, col='#4aa3df'): return ''.join(thin(x0 + (x1 - x0) * k / n + (k % 3) * 8, y0 + (k * 37) % (y1 - y0 - 30), x0 + (x1 - x0) * k / n - 8 + (k % 3) * 8, y0 + (k * 37) % (y1 - y0 - 30) + 22, col, 4) for k in range(n))
def hill(y, col, amp=40, ph=0): return f'<path class="o" d="M-10,{y} Q150,{y-amp} 300,{y} T600,{y} T820,{y-10} L820,620 L-10,620 Z" fill="{col}"/>'
def banyan(x, y, s=1):
    b = ''.join(thin(x + dx * s, y - 120 * s, x + dx * s, y, '#7a5a2a', 7 * s) for dx in (-90, -60, -30, 30, 60, 90))
    return b + rect(round(x - 18 * s), round(y - 160 * s), round(36 * s), round(160 * s), '#7a5a2a', 3) + circ(x, round(y - 190 * s), round(80 * s), DGREEN) + circ(round(x - 70 * s), round(y - 150 * s), round(55 * s), DGREEN) + circ(round(x + 70 * s), round(y - 150 * s), round(55 * s), '#4f9a44')
def bird_myna(x, y, s=1):
    b = el(0, 0, 50, 30, '#6b4a3a') + circ(42, -22, 20, '#2a2a30') + poly([(58, -24), (84, -18), (58, -14)], YEL) + dot(48, -26, 3, WHITE) + el(-6, 6, 28, 14, '#8a6a52', 20) + poly([(-46, 0), (-80, 10), (-76, -6)], '#4a3a30') + thin(-6, 28, -6, 52, ORG, 4) + thin(10, 28, 10, 52, ORG, 4) + path('M30,-6 Q40,10 52,0', 'none', 2, WHITE).replace('stroke:', 'stroke:')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def cow_dead(x, y, s=1):
    b = el(0, 0, 90, 38, '#b07a4a') + ''.join(thin(dx, 20, dx + 6, 58, INK, 7) for dx in (-60, -40, 40, 60)) + el(-104, -6, 26, 20, '#b07a4a') + thin(-120, -26, -128, -40, INK, 4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def vulture(x, y, s=1, flip=1, peck=False):
    b = el(0, 0, 34, 42, '#4a3a30') + path('M-18,-30 Q-30,-60 -10,-62 Q8,-60 6,-40', '#e8b0a0') + circ(-12, -62, 14, '#e8b0a0') + poly([(-22, -64), (-40, -56), (-20, -54)], '#3a3a40') + dot(-12, -66, 3) + path('M-24,-34 Q0,-26 22,-34 L18,-26 Q0,-18 -20,-26 Z', WHITE) + thin(-12, 38, -14, 60, INK, 4) + thin(10, 38, 12, 60, INK, 4)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'
def bones(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 60, 8, WHITE, 10) + el(-60, 0, 10, 10, WHITE) + el(60, -10, 10, 10, WHITE) + ''.join(el(-30 + k * 22, 18, 22, 5, WHITE, 30 * (k % 2 - .5) * 2) for k in range(4)) + '</g>'
def rhino(x, y, s=1):
    b = el(0, 0, 100, 56, '#8f8f98') + el(-100, 14, 44, 34, '#8f8f98') + poly([(-136, 0), (-120, -50), (-104, -2)], '#e8e0d0') + path('M-62,-30 Q-20,-10 -50,34', 'none', 3) + ''.join(thin(dx, 36, dx, 78, INK, 14) + thin(dx, 36, dx, 78, '#8f8f98', 8) for dx in (-60, -30, 50, 80)) + dot(-96, 0, 4) + poly([(-84, -20), (-76, -44), (-66, -18)], '#8f8f98')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def grass(x0, x1, y, col='#5a9a3a', n=30):
    return ''.join(path(f'M{x0+(x1-x0)*k/n:.0f},{y} L{x0+(x1-x0)*k/n+6:.0f},{y-30-(k*13)%30} L{x0+(x1-x0)*k/n+12:.0f},{y}', col, 2) for k in range(n))

# keys and kingdoms
def mortar(): return path('M-44,-10 L44,-10 Q40,40 0,44 Q-40,40 -44,-10 Z', '#aeb4c2') + thin(-8, -10, 28, -60, '#c9ced8', 14).replace('stroke="#c9ced8"', 'stroke="#c9ced8"') + circ(30, -62, 10, '#c9ced8')
def bundle():
    b = ''.join(leaf(k * 10 - 20, -k * 4, 36, 12, -70 + k * 22) for k in range(5)) 
    return b + thin(-14, 24, 14, 28, '#c9a46a', 8) + ''.join(thin(-14, 20 + k, 14, 24 + k, '#8b5a2b', 2) for k in (0, 6))
def leaf(cx, cy, rx, ry, rot=0, f='#5fae4a'): return el(cx, cy, rx, ry, f, rot) + f'<line class="o" x1="{cx - rx * .8}" y1="{cy}" x2="{cx + rx * .8}" y2="{cy}" transform="rotate({rot} {cx} {cy})" style="stroke-width:2.5"/>'
def jar(): return path('M-34,-40 L34,-40 Q54,0 38,44 L-38,44 Q-54,0 -34,-40 Z', '#c9743a') + rect(-26, -56, 52, 18, '#a9552a', 4) + thin(-40, 0, 40, 0, '#8a3f1e', 3)
def manuscript(): return ''.join(rect(-70, -30 + k * 14, 140, 12, '#e8d9a0', 3) + ''.join(thin(-60 + j * 9, -26 + k * 14, -56 + j * 9, -22 + k * 14, '#7a5a2a', 1.5) for j in range(14)) for k in range(5)) + circ(-56, 6, 4, '#6b4a3a') + circ(56, 6, 4, '#6b4a3a')
put(KK, 'term.22', title('A Malabar healer\'s table') + rect(60, 330, 680, 40, '#a9794a', 6) + rect(100, 370, 20, 190, '#8b5a2b', 2) + rect(680, 370, 20, 190, '#8b5a2b', 2)
    + sc(mortar(), 190, 300, 1.5) + sc(bundle(), 360, 275, 1.7) + sc(jar(), 520, 285, 1.5) + sc(manuscript(), 650, 295, .9)
    + T(190, 420, 'mortar', 's') + T(360, 420, 'leaves', 's') + T(520, 420, 'clay jar', 's') + T(650, 420, 'palm leaves', 's') + T(400, 520, 'HEALING PLANTS', 't'))
def seedbox(x, y, w, h, lab, col=None): return rect(x, y, w, h, col or WHITE, 10) + T(x + w / 2, y + h / 2 + 8, lab, 's')
put(KK, 'expl.8', title('A key sorts, a tree shows kinship') + thin(400, 110, 400, 560, GREY, 3)
    + seedbox(100, 110, 200, 60, 'seed colour?') + thin(200, 170, 120, 250, INK, 4) + thin(200, 170, 280, 250, INK, 4)
    + circ(120, 290, 40, '#7ab648') + T(120, 360, 'green', 's') + T(120, 385, 'moong', 's') + circ(280, 290, 40, '#2a2a30') + T(280, 360, 'black', 's') + T(280, 385, 'urad', 's')
    + path('M580,540 L580,380', 'none', 14, '#7a5a2a') + ''.join(path(d, 'none', 8, '#7a5a2a') for d in ('M580,420 Q540,380 480,330', 'M580,420 Q620,380 660,320', 'M580,380 Q600,300 600,250'))
    + path('M480,330 Q450,300 440,270', 'none', 6, '#7a5a2a') + path('M480,330 Q500,300 520,270', 'none', 6, '#7a5a2a')
    + circ(440, 262, 22, '#7ab648') + circ(520, 262, 22, '#2a2a30') + T(440, 225, 'moong', 's') + T(525, 225, 'urad', 's') + circ(660, 312, 22, '#e8d09a') + T(670, 275, 'rice', 's') + circ(600, 240, 22, '#d9a441') + T(600, 205, 'wheat', 's')
    + T(200, 480, 'a key: one question at a time', 's') + T(580, 580, 'a tree: who is close kin', 's'))
def goat(x, y, s=1):
    b = el(0, 0, 90, 46, '#a9794a') + ''.join(thin(dx, 30, dx + 2, 90, INK, 12) + thin(dx, 30, dx + 2, 90, '#a9794a', 7) for dx in (-60, -36, 40, 64))
    b += path('M-70,-10 L-130,60 L-150,40 L-84,-30 Z', '#a9794a') + el(-150, 66, 30, 22, '#a9794a', 35) + dot(-150, 58, 3) + thin(-144, 86, -138, 100, INK, 3) + path('M-150,46 Q-140,26 -170,30', 'none', 6) + thin(-120, 40, -108, 24, INK, 4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
put(KK, 'story.3', frect(0, 480, 800, 120, '#c9b17a') + goat(520, 390, 1.3) + ''.join(el(190 + (k * 17) % 50, 520 - (k % 4) * 8, 18, 6, '#5fae4a', (k * 40) % 90 - 45) for k in range(12))
    + rect(80, 270, 360, 26, '#8b5a2b', 4) + rect(96, 296, 16, 250, '#8b5a2b', 2) + rect(408, 296, 16, 250, '#8b5a2b', 2)
    + rect(120, 296, 90, 120, '#fffdf2', 2) + ''.join(thin(132, 316 + k * 22, 196, 316 + k * 22, '#a8b6d0', 3) for k in range(4)) + title('A goat finds the drumstick leaves') + T(165, 440, 'chart paper', 's') + T(220, 580, 'drumstick leaves', 's'))
def sp(x, y, w, h, body, cap): return f'<g transform="translate({x} {y})"><rect class="o" width="{w}" height="{h}" rx="10" fill="#fffdf2"/><clipPath id="p{x}"><rect width="{w}" height="{h}" rx="10"/></clipPath><g clip-path="url(#p{x})">{body}</g></g>' + T(x + w / 2, y + h + 30, cap, 's')
sea1 = frect(0, 0, 190, 330, '#fde7b0') + sunc(95, 80, 28) + frect(0, 220, 190, 110, '#d9b16a') + ''.join(path(f'M{20+k*55},330 L{10+k*55},300 M{20+k*55},330 L{30+k*55},296', 'none', 3, '#8a6a3a') for k in range(3))
paddy = frect(0, 0, 190, 330, '#9fb6c8') + cloud(90, 70, 1.1, '#e8edf3') + rain(30, 170, 120, 250) + frect(0, 240, 190, 90, '#7ab648') + ''.join(path(f'M{14+k*20},330 L{14+k*20},290 M{14+k*20},296 L{4+k*20},284 M{14+k*20},296 L{24+k*20},284', 'none', 3, '#3f8f3a') for k in range(9))
mist = frect(0, 0, 190, 330, '#e6ecf2') + frect(0, 200, 190, 130, '#c3cdd6') + rect(80, 140, 14, 190, '#8b5a2b', 2) + path('M94,160 Q130,170 120,230 Q100,210 94,200 Z', '#c0392b', 3) + ''.join(wl([(0, 90 + k * 40), (60, 80 + k * 40), (130, 100 + k * 40), (190, 90 + k * 40)], '#ffffff', 8) for k in range(3))
sown = frect(0, 0, 190, 330, '#cfe8f5') + sunc(150, 60, 22) + frect(0, 170, 190, 160, '#a9794a') + ''.join(thin(0, 200 + k * 40, 190, 190 + k * 40, '#7a5a2a', 5) for k in range(4)) + ''.join(path(f'M{20+j*40},{198+k*40} l0,-14 M{20+j*40},{192+k*40} l-6,-6 M{20+j*40},{192+k*40} l6,-6', 'none', 3, '#3f8f3a') for k in range(3) for j in range(4))
put(FE, 'term.16', title('SEASONS of India') + sp(10, 110, 185, 330, sea1, 'hot and dry') + sp(205, 110, 185, 330, paddy, 'rains') + sp(400, 110, 185, 330, mist, 'cool and misty') + sp(595, 110, 185, 330, sown, 'field sown'))

# ---------------- day and night story.3: phone on windowsill
dawn = frect(0, 0, 150, 120, '#ffd27a') + frect(0, 70, 150, 50, '#f2a542') + circ(75, 70, 22, '#fff0a0') + frect(0, 92, 150, 28, '#4aa3df') + path('M30,96 L60,96 L55,108 L35,108 Z', '#8b5a2b', 2) + path('M100,100 L125,100 L120,112 L104,112 Z', '#c0392b', 2)
put(DN, 'story.3', title('The phone shows sunrise, the window shows night') + frect(100, 90, 600, 380, '#3a4058') + frect(120, 110, 560, 340, '#4a5068') + frect(120, 330, 560, 120, '#3a4058')
    + ''.join(path(f'M{150+k*95},330 L{150+k*95},300 L{175+k*95},300 L{175+k*95},330 Z', '#2e3348', 2) for k in range(6)) + path('M450,365 L520,365 L505,385 L465,385 Z', '#2a2f45', 2) + thin(485, 365, 485, 330, '#2a2f45', 3)
    + thin(400, 90, 400, 470, '#c9a46a', 10) + thin(100, 280, 700, 280, '#c9a46a', 10) + rect(80, 470, 640, 34, '#a9794a', 4)
    + rect(330, 270, 140, 200, NAVY, 14) + rect(340, 282, 120, 176, '#fff6e0', 4).replace('fill="#fff6e0"', 'fill="#fff6e0"') + sc(dawn, 345, 315, 0.8).replace('scale(0.8)', 'scale(0.77)') + T(400, 440, 'phone', 's').replace('class="s"', 'class="s" font-size="16"')
    + T(180, 160, 'outside: still dark', 's', 'start').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
# ---------------- biodiversity
put(BD, 'term.1', title('Two different species') + rect(40, 110, 340, 400, '#e6f2d8', 14) + rect(420, 110, 340, 400, '#e6f2d8', 14) + banyan(210, 400, 1.0) + bird_myna(590, 330, 1.7)
    + T(210, 470, 'BANYAN', 't').replace('<text', '<text') + T(590, 470, 'MYNA', 't'))
put(BD, 'term.13', title('Vultures clean the field') + frect(0, 360, 800, 240, '#d9b86a') + frect(0, 0, 800, 360, '#cfe8f5') + sunc(700, 100, 36) + path('M0,360 Q200,330 400,360 T800,350', '#d9b86a', 3)
    + cow_dead(250, 460, 1.3) + vulture(120, 450, 1.1, 1) + vulture(390, 440, 1.1, -1) + vulture(330, 540, 1.0, -1) + bones(600, 500, 1.2)
    + curve('M470,440 Q540,410 560,470') + T(600, 560, 'clean white bones', 's') + T(400, 100, 'CLEANING', 't') + T(250, 585, 'a dead animal, eaten clean', 's'))
put(BD, 'term.14', title('A carcass in a dry field') + frect(0, 340, 800, 260, '#d9b86a') + frect(0, 0, 800, 340, '#fbe6b0') + sunc(120, 110, 36) + cow_dead(400, 460, 1.6) + vulture(180, 470, 1.1, 1) + vulture(640, 480, 1.1, -1) + vulture(560, 540, .9, -1) + grass(0, 800, 345, '#a9a050', 24)
    + T(600, 200, 'CARCASS', 't') + arrow(600, 215, 470, 420))
def board():
    return rect(-110, -70, 220, 140, '#3f7a3a', 8) + rect(-100, -60, 200, 120, '#e8f2d8', 4) + rect(-8, 70, 16, 120, '#8b5a2b', 2) + sc(rhino(0, 0, .5), 0, -8, 1) + T(0, 46, 'NATIONAL PARK', 's').replace('class="s"', 'class="s" font-size="19"')
put(BD, 'term.34', title('A park board, and a rhinoceros behind it') + frect(0, 360, 800, 240, '#8fc46a') + frect(0, 0, 800, 360, '#cfe8f5') + cloud(150, 130, 1.2) + cloud(600, 100, 1) + rhino(590, 400, 1.6) + grass(0, 800, 470, '#4f8f3a', 50) + grass(0, 800, 530, '#3f7a2a', 40) + sc(board(), 200, 340, 1.2))
def jig(x, y, w, h, col): return rect(x, y, w, h, col, 12)
b = ''
cols = ['#5fae4a', '#4f9a44', '#7ab648']; gaps = {(1, 1), (2, 0), (0, 2), (3, 2)}
for r in range(3):
    for c in range(4):
        if (c, r) in gaps: continue
        b += jig(110 + c * 130, 120 + r * 115, 126, 111, cols[(r + c) % 3])
b += f'<polygon points="90,420 230,420 700,120 560,120" fill="#8f8f98" opacity="1" stroke="{INK}" stroke-width="4"/>' + thin(160, 405, 630, 135, '#f6c744', 4)
def ico_snare(): return circ(0, 0, 40, WHITE) + path('M-20,18 Q0,-40 20,18', 'none', 5, BROWN) + thin(-20, 18, 20, 18, INK, 4)
def ico_pipe(): return circ(0, 0, 40, WHITE) + rect(-30, -8, 44, 18, '#8f8f98', 3) + path('M14,2 Q30,4 30,26', 'none', 6, '#7a5a2a')
def ico_shrub(): return circ(0, 0, 40, WHITE) + circ(-8, 4, 14, '#7a3a8a') + circ(10, -4, 14, '#7a3a8a') + circ(2, 12, 12, '#7a3a8a') + thin(0, 14, 0, 30, '#3a2a40', 4)
def ico_sun(): return circ(0, 0, 40, WHITE) + sc(sunc(0, 0, 12), 0, 0, 1.0)
put(BD, 'expl.13', title('A forest is a jigsaw: pieces go missing') + b + sc(ico_snare(), 70, 150, .9) + T(70, 214, 'hunting', 's') + sc(ico_pipe(), 730, 150, .9) + T(730, 214, 'pollution', 's')
    + sc(ico_shrub(), 70, 400, .9) + T(70, 464, 'invader', 's') + sc(ico_sun(), 730, 400, .9) + T(730, 464, 'heat', 's') + T(400, 520, 'a road cuts it in two; gaps show lost kinds of living beings', 's'))
# ---------------- cycles and decomposers
CY = 'sci.ecology.cycles-and-decomposers.L4'
def scissors_s(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + thin(-10, 10, 10, -10, INK, 3) + thin(-10, -10, 10, 10, INK, 3) + circ(-12, 12, 5, RED) + circ(12, 12, 5, RED) + '</g>'
bread = path('M120,430 Q90,330 170,260 Q200,170 400,170 Q600,170 630,260 Q710,330 680,430 Q660,500 400,500 Q140,500 120,430 Z', '#e9c27a') + path('M160,430 Q140,350 200,290 Q230,215 400,215 Q570,215 600,290 Q660,350 640,430 Q620,470 400,470 Q180,470 160,430 Z', '#f6e2b0', 3)
hy = ''
for k in range(9):
    x0 = 400 + (k - 4) * 42; y0 = 340 + ((k * 31) % 60) - 30
    hy += thin(x0, y0, x0 + (k % 3 - 1) * 40, y0 - 50, WHITE, 6) + thin(x0, y0, x0 + (k % 2) * 50 - 25, y0 + 50, WHITE, 6) + scissors_s(x0 + (k % 3 - 1) * 40, y0 - 56, 1, 20) + scissors_s(x0 + (k % 2) * 50 - 25, y0 + 56, 1, -20)
crumbs = ''.join(el(150 + (k * 83) % 520, 520 + (k % 2) * 20, 9, 5, '#e9c27a', (k * 29) % 90) for k in range(8))
put(CY, 'term.3', title('Mould threads release enzymes that cut food apart') + bread + hy + crumbs + T(400, 120, 'ENZYMES', 't') + T(400, 575, 'tiny scissors = enzymes; the bread softens and breaks up', 's'))
def millipede(x, y, s=1):
    b = ''.join(thin(x + k * 14 * s, y + 6 * s, x + k * 14 * s - 3 * s, y + 20 * s, INK, 2) for k in range(10)) + ''.join(circ(round(x + k * 14 * s), y, round(9 * s), '#8a4a3a') for k in range(10)); return b + circ(round(x - 14 * s), y, round(9 * s), '#5a2a22')
def beetle(x, y, s=1): return el(x, y, 22 * s, 16 * s, '#2a2f45') + circ(round(x - 22 * s), y, round(9 * s), '#2a2f45') + thin(x, round(y - 16 * s), x, round(y + 16 * s), WHITE, 2) + ''.join(thin(round(x + k * 10 * s), round(y + 12 * s), round(x + k * 10 * s - 4), round(y + 26 * s), INK, 2) for k in (-1, 0, 1))
def earthworm(x, y, L=140): 
    pts = [(x + i, y + 6 * math.sin(i / 14)) for i in range(0, L, 4)]; return wl(pts, INK, 15) + wl(pts, '#e89aa8', 9)
def fungus_threads(x, y, n=7): return ''.join(wl([(x + k * 30, y), (x + k * 30 + 14, y - 22), (x + k * 30 + 28, y - 10), (x + k * 30 + 40, y - 30)], WHITE, 4) for k in range(n))
put(CY, 'term.8', title('Leaf litter: a busy layer on the forest floor') + frect(0, 90, 800, 190, '#d9eef7') + frect(0, 280, 800, 70, '#8a6a3a') + frect(0, 350, 800, 250, '#5a3f2a') + thin(0, 280, 800, 280, INK, 4) + thin(0, 350, 800, 350, INK, 3)
    + ''.join(el(40 + k * 62, 262 + (k % 3) * 4, 40, 12, ['#b8742a', '#c9a02a', '#a8501f', '#8a6a2a'][k % 4], (k * 37) % 50 - 25) for k in range(13)) + ''.join(thin(80 + k * 130, 270, 100 + k * 130, 250, '#6a4a2a', 5) for k in range(5))
    + millipede(120, 240, 1.0) + beetle(340, 238, 1.0) + earthworm(500, 310, 160) + fungus_threads(580, 255, 5) + fungus_threads(80, 325, 6)
    + T(110, 205, 'millipede', 's') + T(340, 205, 'beetle', 's') + T(580, 205, 'worm', 's') + T(680, 180, 'LEAF LITTER', 't') + T(400, 440, 'dead leaves and twigs sit on top of the soil', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    + T(400, 480, 'cut-away: litter above, soil below', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
def carrot(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + poly([(-26, -80), (26, -80), (0, 90)], ORG) + ''.join(thin(-14 + k * 6, -60 + k * 30, 14 - k * 6, -60 + k * 30, '#c46a10', 3) for k in range(3)) + ''.join(path(f'M0,-80 Q{-10+k*10},-110 {-14+k*14},-130', 'none', 6, '#3f8f3a') for k in range(3)) + '</g>'
shreds = ''.join(f'<g transform="translate({300 + (k * 53) % 330 - 40 * 0} {420 - ((k * 31) % 90) * (1 - abs((k * 53) % 330 - 165) / 190)}) rotate({(k * 47) % 180})">' + rect(-18, -3, 36, 7, ORG, 3) + circ(-18, 0, 4, RED) + '</g>' for k in range(60))
put(CY, 'term.9', title('Grating makes many more cut faces') + carrot(170, 340, 1.4, 70) + T(170, 540, 'one whole carrot', 's') + shreds + T(480, 540, 'grated: red cut faces', 's') + T(480, 150, 'more cut faces', 't') + T(480, 180, 'so more space for enzymes to work', 's'))
log = path('M60,430 Q40,380 70,340 L720,330 Q780,380 730,440 Z', '#7a5a2a') + ''.join(path(f'M{80+k*140},400 Q{120+k*140},380 {160+k*140},400', 'none', 3, '#5a3f2a') for k in range(5)) + el(65, 385, 22, 48, '#c9a46a')
shelf = path('M280,340 Q430,260 560,340 Q430,368 280,340 Z', '#f2a516') + ''.join(thin(320 + k * 35, 346, 330 + k * 30, 336, '#c9740a', 3) for k in range(6)) + rect(396, 330, 22, 30, '#e8cfa0', 4)
toad = el(0, 0, 38, 26, '#8a7a4a') + circ(-22, -22, 12, '#8a7a4a') + circ(18, -24, 12, '#8a7a4a') + dot(-22, -24, 5, INK) + dot(18, -26, 5, INK) + ''.join(circ(x, y, 4, '#6b5a30') for x, y in ((-10, -4), (10, 2), (0, 10))) + el(-30, 24, 14, 6, '#8a7a4a') + el(30, 24, 14, 6, '#8a7a4a')
put(CY, 'story.3', title('A mushroom shelf on a rotting log') + frect(0, 460, 800, 140, '#7a6a4a') + frect(0, 0, 800, 460, '#b8c8d4') + rain(30, 770, 80, 340, 26) + log + shelf + sc(toad, 450, 400, 1.0) + ellipse_puddle() if False else
    title('A mushroom shelf on a rotting log') + frect(0, 460, 800, 140, '#7a6a4a') + frect(0, 0, 800, 460, '#b8c8d4') + rain(30, 770, 70, 330, 26) + log + shelf + sc(toad, 470, 410, 1.0) + el(180, 470, 50, 12, '#8fb8d8') + T(400, 560, 'rain, a mushroom shelf, and a toad sheltering below', 's'))

# ---------------- food chains
FC = 'sci.ecology.food-chains.L4'; IN = 'sci.ecology.interdependence.L4'
def dung_beetle(x, y, s=1): return circ(round(x - 50 * s), y, round(26 * s), '#6a4a2a') + el(x, y + 6, 26 * s, 16 * s, '#2a2f45') + circ(round(x + 28 * s), y + 4, round(9 * s), '#2a2f45') + ''.join(thin(round(x + k * 10 * s), round(y + 18 * s), round(x + k * 10 * s - 8), round(y + 34 * s), INK, 3) for k in (-1, 0, 1))
put(FC, 'term.6', title('Detritivores eat dead leaves and dung') + frect(0, 130, 800, 400, '#8a6a3a') + path('M60,250 Q200,170 420,200 Q620,230 740,300 Q600,390 400,380 Q180,380 60,250 Z', '#a8742a') + thin(70, 252, 720, 300, '#6a4a1a', 3)
    + millipede(170, 300, 1.4) + earthworm(330, 420, 220) + dung_beetle(560, 330, 1.5) + T(210, 360, 'millipede', 's') + T(430, 470, 'earthworm', 's') + T(580, 400, 'dung beetle', 's') + T(400, 570, 'DETRITIVORES', 't'))
bact = ''.join(el(520 + (k % 3) * 60 - 60, 300 + (k // 3) * 56 - 56, 14, 14, GREEN, 0) if k % 2 else el(520 + (k % 3) * 60 - 60, 300 + (k // 3) * 56 - 56, 26, 11, ORG, (k * 40) % 90) for k in range(9))
put(FC, 'term.7', title('Decomposers: fungus and bacteria') + rect(20, 140, 420, 190, '#7a5a2a', 14) + ''.join(thin(40 + k * 55, 160, 50 + k * 55, 310, '#5a3f2a', 3) for k in range(7))
    + ''.join(wl([(60 + k * 60, 240), (75 + k * 60, 210), (95 + k * 60, 235), (110 + k * 60, 200)], WHITE, 5) for k in range(6)) + frect(0, 360, 440, 200, '#5a3f2a') + thin(20, 360, 440, 360, INK, 4)
    + ''.join(arrow(x, 345, x, 420) for x in (90, 200, 310, 400 - 10)) + T(230, 470, 'nutrients go back into the soil', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    + thin(440, 230, 470, 240, GREY, 3) + zoomc(580, 300, 140, bact) + T(580, 480, 'bacteria', 's') + T(580, 520, 'DECOMPOSERS', 't') + T(230, 120, 'fungus threads in a rotting log', 's'))
def flame(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M0,0 Q-40,-30 -20,-70 Q-10,-40 0,-60 Q20,-100 30,-60 Q50,-30 20,0 Z', '#f2742a') + path('M0,0 Q-18,-14 -6,-34 Q4,-20 10,-34 Q24,-14 8,0 Z', YEL) + '</g>'
spring = lambda x, y, n=6: wl([(x + k * 16, y + (14 if k % 2 else -14)) for k in range(n)], '#e8593b', 5)
put(FC, 'term.13', title('A peanut holds chemical energy') + rect(40, 150, 300, 260, '#e9c27a', 16) + el(190, 280, 120, 70, '#c99a5a') + ''.join(spring(90, 280 + (k - 1) * 40) for k in range(3)) + T(190, 130, 'stored in its bonds', 's') + T(190, 450, 'CHEMICAL ENERGY', 't')
    + arrow(350, 280, 440, 280) + thin(600, 150, 600, 330, '#8f8f98', 6) + el(600, 220, 52, 32, '#c99a5a', -20) + flame(600, 440, 1.5) + wl([(540 + k * 6, 160 - k * 12) for k in range(1)], INK, 1)
    + ''.join(path(f'M{540+k*60},170 q-14,-20 0,-40 q14,-20 0,-40', 'none', 4, '#f2742a') for k in (0, 2)) + T(600, 520, 'it burns and gives heat', 's').replace('class="s"', 'class="s"') + T(600, 120, 'heat waves', 's'))
vent = path('M560,560 L600,260 Q620,230 660,260 L690,560 Z', '#2a2f45') + ''.join(wl([(630, 250 - k * 60), (610, 220 - k * 60), (650, 190 - k * 60), (630, 160 - k * 60)], '#6a6f85', 14) for k in range(2))
tube = path('M250,560 L250,200 Q250,160 280,160 Q310,160 310,200 L310,560 Z', WHITE) + ''.join(path(f'M{262+k*14},170 Q{250+k*22},120 {270+k*14},100 Q{285+k*14},130 {274+k*14},170', RED, 2) for k in range(3)) + ''.join(thin(250, 220 + k * 50, 310, 220 + k * 50, '#c9ced8', 3) for k in range(6))
put(FC, 'term.14', title('Life with no Sun: chemosynthesis') + frect(0, 80, 800, 520, '#0f1a38') + frect(0, 520, 800, 80, '#2a2a30') + vent + tube + zoomlines(310, 300, 440, 300, 110).replace('stroke="#8f8f98"', 'stroke="#c9ced8"') + zoomc(440, 300, 110, ''.join(el(400 + (k % 3) * 40, 260 + (k // 3) * 40, 15, 8, GREEN, (k * 50) % 180) for k in range(9)))
    + T(440, 440, 'bacteria live inside her', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 580, 'CHEMOSYNTHESIS', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + T(620, 130, 'hot vent chemicals', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
def mangrove(x, y, s=1, col='#3f8f3a'): return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(path(f'M{dx},0 Q{dx*.6},-30 {dx*.2},-60', 'none', 6, '#7a5a2a') for dx in (-50, -25, 25, 50)) + rect(-8, -130, 16, 80, '#7a5a2a', 2) + circ(0, -150, 50, col) + circ(-36, -120, 32, col) + circ(36, -120, 32, col) + '</g>'
put(FC, 'story.2', title('Half the mangroves are cut') + frect(0, 90, 800, 220, '#cfe8f5') + frect(0, 280, 800, 70, '#8a7a5a') + frect(0, 350, 800, 250, '#6fb8c8') + frect(0, 480, 800, 120, '#5aa0b0')
    + ''.join(mangrove(500 + k * 90, 300, .9 + (k % 2) * .1) for k in range(4)) + ''.join(rect(60 + k * 90, 260, 28, 40, '#7a5a2a', 2) + el(74 + k * 90, 260, 14, 5, '#c9a46a') for k in range(4))
    + rect(180, 395, 340, 22, '#a9794a', 3) + ''.join(rect(220 + k * 90, 417, 12, 60, '#7a5a2a', 2) for k in range(3)) + T(140, 235, 'stumps', 's') + T(620, 195, 'mangroves still standing', 's') + T(350, 450, 'new landing', 's'))
# ---------------- interdependence
put(IN, 'term.5', title('EROSION: bare soil washes away') + frect(0, 80, 800, 520, '#cfe8f5') + path('M-10,200 Q250,180 520,360 L520,600 L-10,600 Z', '#c0623a') + path('M240,220 Q300,260 360,340 L420,340 Q330,250 280,205 Z', '#8a3f1e', 3) + path('M520,360 L820,420 L820,600 L520,600 Z', '#a9794a')
    + path('M430,440 Q620,480 820,470 L820,560 Q620,580 430,560 Z', '#a8643a') + ''.join(arrow(300 + k * 55, 260 + k * 52, 340 + k * 55, 300 + k * 52) for k in range(3)) + T(130, 160, 'no plants', 's') + T(300, 215, 'gully', 's') + T(640, 540, 'muddy river', 's').replace('class="s"', 'class="s"')
    + T(600, 130, 'EROSION', 't') + ''.join(el(120 + k * 70, 330 + k * 26, 20, 6, '#a8501f', 30) for k in range(3)))
shrine = rect(-26, -20, 52, 40, '#aeb4c2', 3) + poly([(-32, -20), (0, -48), (32, -20)], '#8f8f98') + rect(-8, -2, 16, 22, '#2a2f45', 2)
put(IN, 'term.9', title('A sacred grove among the fields') + frect(0, 80, 800, 520, '#cfe8f5') + frect(0, 260, 800, 340, '#a8d46a') + ''.join(thin(0, 300 + k * 60, 800, 300 + k * 60, '#7ab648', 4) for k in range(5))
    + ''.join(tree(250 + (k % 4) * 80 + (k // 4) * 40, 320 + (k // 4) * 50, .9 if k % 2 else 1.1, '#2f6a3a') for k in range(8)) + sc(shrine, 400, 480, 1.3) + T(400, 150, 'SACRED GROVE', 't') + T(110, 400, 'green paddy', 's') + T(690, 400, 'green paddy', 's') + T(400, 560, 'stone shrine at its edge', 's'))
put(IN, 'story.0', title('A well in April') + frect(0, 80, 800, 520, '#f6e8c0') + ''.join(path(f'M{30+k*120},{500+(k%2)*30} l30,-20 l-10,-30 l30,-10', 'none', 3, '#8a6a3a') for k in range(6)) + ''.join(path(f'M{80+k*110},{150+(k%3)*40} l25,15 l-5,30 l25,10', 'none', 3, '#8a6a3a') for k in range(7))
    + circ(400, 330, 160, '#a9a9a0') + circ(400, 330, 118, '#6a6a60') + circ(400, 330, 92, '#8fd0f5') + circ(400, 330, 40, '#bfe9ff') + ''.join(thin(400 + 118 * math.cos(a), 330 + 118 * math.sin(a), 400 + 160 * math.cos(a), 330 + 160 * math.sin(a), INK, 3) for a in [k * math.pi / 8 for k in range(16)])
    + T(400, 560, 'clear water at the bottom; the fields are cracked', 's'))
put(IN, 'story.4', title('Mulch around every palm') + frect(0, 80, 800, 520, '#cfe8f5') + frect(0, 400, 800, 200, '#8a6a3a') + rain(20, 780, 90, 380, 30) + ''.join(palm(120 + k * 150, 420, 230, 30 if k % 2 else -20, .9) + f'<ellipse class="o" cx="{120+k*150}" cy="436" rx="62" ry="16" fill="#6a4a1a"/>' + ''.join(el(100 + k * 150 + j * 16, 434, 14, 4, '#a8742a', 15 * (j % 3)) for j in range(4)) for k in range(5)) + T(400, 565, 'a thick brown blanket of dead leaves holds the rain', 's'))

# ---------------- populations
def rabbit(x, y, s=1, flip=1, col='#b8a58a'):
    b = el(0, 0, 55, 38, col) + circ(-52, -20, 24, col) + el(-60, -64, 9, 30, col, -10) + el(-42, -62, 9, 30, col, 10) + el(-60, -64, 4, 20, PINK, -10).replace('class="o"', 'class="n"') + dot(-62, -24, 4) + circ(58, -4, 14, WHITE) + el(-30, 34, 22, 8, col) + el(34, 34, 22, 8, col) + circ(-76, -18, 4, PINK)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'
def pup(x, y): return el(x, y, 14, 9, '#f4a6b8') + circ(x - 10, y - 3, 6, '#f4a6b8')
put(PP, 'term.4', title('BIRTH: a rabbit nest of fur') + frect(0, 380, 800, 220, '#a8d46a') + el(400, 470, 220, 70, '#c9b8a0') + el(400, 470, 180, 48, '#e9dcc8') + ''.join(wl([(260 + k * 24, 480 + (k % 3) * 5), (270 + k * 24, 470), (280 + k * 24, 480)], '#c9b8a0', 3) for k in range(12))
    + ''.join(pup(330 + (k % 4) * 45, 455 + (k // 4) * 24) for k in range(6)) + rabbit(660, 360, 1.6, -1) + T(400, 575, 'BIRTH', 't') + T(400, 120, 'tiny young in a warm nest of the doe\'s own fur', 's'))
def bilby(x, y, s=1):
    b = path('M-60,8 Q-60,-10 -20,-16 Q30,-20 52,0 L90,12 L50,22 Q10,34 -40,26 Q-60,22 -60,8 Z', '#a8a0a0') + el(-56, -34, 12, 34, '#a8a0a0', -12) + el(-34, -38, 12, 34, '#a8a0a0', 12) + el(-56, -34, 6, 22, PINK, -12).replace('class="o"', 'class="n"') + dot(66, 4, 3) + path('M-60,10 Q-110,10 -130,-30 Q-120,-30 -112,-20', 'none', 9, '#a8a0a0') + ''.join(thin(dx, 24, dx, 44, INK, 5) for dx in (-30, 20))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
put(PP, 'term.15', title('BURROW: a bilby\'s home in red sand') + frect(0, 90, 800, 220, '#fbe6b0') + sunc(680, 150, 36) + frect(0, 300, 800, 300, '#c0623a') + path('M360,300 Q360,230 480,230 Q600,230 600,300 Z', '#8a3f1e') + path('M400,300 Q400,262 480,262 Q560,262 560,300 Z', '#2a1a10', 3)
    + ''.join(el(120 + k * 90, 330 + (k % 3) * 50, 36, 8, '#a8501f', 0).replace('class="o"', 'class="n"') for k in range(7)) + wl([(660, 520), (560, 440), (470, 380), (420, 330)], '#a8501f', 22) + bilby(300, 400, 1.5) + T(480, 180, 'BURROW', 't') + arrow(480, 195, 480, 245))
def virus(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(thin(40 * math.cos(a), 40 * math.sin(a), 62 * math.cos(a), 62 * math.sin(a), INK, 4) + circ(round(66 * math.cos(a)), round(66 * math.sin(a)), 7, RED) for a in [k * math.pi / 6 for k in range(12)]) + circ(0, 0, 42, '#9b59b6') + circ(-10, -6, 10, '#d9b8e8') + '</g>'
put(PP, 'term.18', title('A virus enters a rabbit\'s cell') + el(540, 320, 210, 180, '#f4c6b0') + el(560, 340, 70, 56, '#c9627a') + T(560, 346, 'nucleus', 's').replace('class="s"', 'class="s" font-size="16"') + virus(150, 320, 1.2) + arrow(240, 320, 345, 320) + T(150, 430, 'VIRUS', 't') + T(540, 530, 'CELL', 't') + T(150, 480, 'much smaller than the cell', 's'))
fruitp = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})">' + path('M0,-14 Q-12,-6 -12,6 Q-12,18 0,18 Q12,18 12,6 Q12,-6 0,-14 Z', '#8fd14a', 3) + thin(0, -14, 0, -22, '#3f8f3a', 3) + '</g>'
def rat(x, y, s=1, flip=1):
    b = el(0, 0, 26, 14, '#8a7a6a') + circ(-26, -2, 11, '#8a7a6a') + poly([(-36, -2), (-46, 2), (-36, 4)], PINK) + circ(-18, -12, 6, PINK) + dot(-30, -5, 2) + path('M26,2 Q50,8 62,-8', 'none', 3) + thin(-10, 12, -10, 20, INK, 3) + thin(12, 12, 12, 20, INK, 3)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'
def bamboo(x, y, h=260, col='#7ab648'):
    return rect(x - 7, y - h, 14, h, col, 3) + ''.join(thin(x - 7, y - h + k * 55, x + 7, y - h + k * 55, INK, 3) for k in range(1, int(h / 55) + 1)) + ''.join(path(f'M{x},{y-h+20+k*40} Q{x+30},{y-h+k*40} {x+50},{y-h+14+k*40}', '#5fae4a', 2) for k in range(3))
put(PP, 'term.26', title('MAST YEAR: bamboo fruits all at once') + frect(0, 80, 800, 520, '#cfe8f5') + hill(320, '#8fc46a', 50) + hill(420, '#6fb43a', 40)
    + ''.join(bamboo(90 + k * 100, 450, 250 + (k % 3) * 30) for k in range(8)) + ''.join(fruitp(70 + (k * 61) % 700, 150 + (k * 47) % 240, 1.2) for k in range(14)) + ''.join(fruitp(40 + (k * 57) % 720, 480 + (k % 3) * 24, 1.2) for k in range(18))
    + rat(220, 540, 1.4) + rat(500, 520, 1.4, -1) + rat(680, 560, 1.4) + T(400, 120, 'MAST YEAR', 't'))
def lynx(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 38, 20, '#d9a86a') + circ(-38, -10, 16, '#d9a86a') + poly([(-48, -22), (-46, -42), (-38, -24)], '#d9a86a') + poly([(-34, -24), (-30, -42), (-26, -20)], '#d9a86a') + dot(-44, -12, 3) + thin(30, -2, 50, -10, INK, 5) + ''.join(thin(dx, 14, dx, 38, INK, 5) for dx in (-22, 20)) + ''.join(dot(-10 + k * 14, -4 + (k % 2) * 8, 3, '#7a5a2a') for k in range(3)) + '</g>'
def fox(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 36, 16, '#e8742a') + circ(-36, -6, 13, '#e8742a') + poly([(-44, -16), (-42, -34), (-34, -18)], '#e8742a') + dot(-42, -8, 3) + el(46, -4, 28, 10, '#e8742a', -10) + el(66, -8, 10, 6, WHITE, -10) + ''.join(thin(dx, 10, dx, 34, INK, 5) for dx in (-20, 16)) + '</g>'
def eagle(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M0,0 Q-40,-30 -80,-14 Q-50,0 -34,6 Q-10,2 0,12 Q10,2 34,6 Q50,0 80,-14 Q40,-30 0,0 Z', '#6b4a3a') + circ(0, -4, 10, '#6b4a3a') + poly([(-10, -4), (-22, 2), (-8, 2)], YEL) + '</g>'
spain = frect(0, 0, 360, 380, '#e8edf3') + frect(0, 280, 360, 100, '#fff') + ''.join(circ(30 + k * 70, 296 + (k % 2) * 20, 4, '#cfe8f5') for k in range(5)) + rabbit(180, 300, .8) + lynx(60, 250, .9) + fox(290, 330, .8) + eagle(200, 110, .9) + ''.join(thin(20 + k * 60, 30 + (k * 37) % 120, 26 + k * 60, 36 + (k * 37) % 120, '#9aa0b8', 4) for k in range(6))
aus = frect(0, 0, 360, 380, '#cfe8f5') + sunc(290, 70, 30) + frect(0, 250, 360, 130, '#a8d46a') + ''.join(grass(0, 360, 330 + k * 24, '#5a9a3a', 12) for k in range(2)) + rabbit(180, 300, 1.0)
def panelS(x, y, body, cap): return f'<g transform="translate({x} {y})"><clipPath id="q{x}"><rect width="360" height="380" rx="12"/></clipPath><g clip-path="url(#q{x})">{body}</g><rect class="o n" width="360" height="380" rx="12"/></g>' + T(x + 180, y + 410, cap, 's')
put(PP, 'expl.6', title('The same rabbit, two homelands') + panelS(30, 90, spain, 'Spain: many hunters and snow') + panelS(410, 90, aus, 'Australia: open and sunny'))
def basket(): return path('M-130,0 L130,0 L100,100 L-100,100 Z', '#c9a46a') + ''.join(thin(-120 + k * 24, 0, -96 + k * 20, 100, '#8a6a3a', 3) for k in range(10)) + thin(-120, 40, 120, 40, '#8a6a3a', 3)
def tag(x, y): return f'<g transform="translate({x} {y})">' + rect(-30, -22, 60, 44, '#fffdf2', 4) + path('M-20,8 L20,8 L14,16 L-14,16 Z', '#8a5a2a', 2) + thin(0, 8, 0, -12, INK, 2) + path('M0,-12 L14,2 L0,2 Z', WHITE, 2) + '</g>'
put(PP, 'expl.16', title('Not native: they arrived after 1500') + sc(basket(), 400, 360, 1.5) + circ(250, 330, 44, RED) + path('M250,288 Q262,270 276,276', 'none', 6, '#3f8f3a') + path('M330,350 Q360,250 380,330 Q384,350 350,360 Z', '#c0392b', 3) + path('M330,296 Q340,276 352,286', 'none', 5, '#3f8f3a') + el(450, 340, 50, 38, '#c9a46a', 10) + circ(556, 336, 38, '#d9d070')
    + ''.join(sc(tag(x, 230), 0, 0, 1) for x in (250, 355, 460, 556)) + ''.join(T(x, 152 + 0, n, 's') for x, n in ((250, 'tomato'), (355, 'chilli'), (460, 'potato'), (556, 'guava'))) + T(400, 540, 'each tag: a ship that crossed the ocean', 's').replace('crossed the ocean', 'brought it'))
def toad_big(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 70, 46, '#8a7a4a') + circ(-34, -42, 18, '#8a7a4a') + circ(10, -44, 18, '#8a7a4a') + dot(-34, -44, 7, INK) + dot(10, -46, 7, INK) + ''.join(circ(-24 + k * 22, -6 + (k % 2) * 18, 7, '#6b5a30') for k in range(4)) + el(-52, 42, 26, 10, '#8a7a4a') + el(52, 42, 26, 10, '#8a7a4a') + '</g>'
def cane(x, y, h=300): return thin(x, y, x, y - h, '#6fb43a', 8) + ''.join(path(f'M{x},{y-h+k*55} Q{x+50},{y-h-10+k*55} {x+86},{y-h+40+k*55}', 'none', 5, '#5fae4a') for k in range(4))
def tiny_beetle(x, y, s=1, col='#2a2f45'): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 20, 13, col) + circ(-20, 0, 7, col) + thin(0, -13, 0, 13, WHITE, 2) + ''.join(thin(k * 9, 10, k * 9 - 4, 20, INK, 2) for k in (-1, 0, 1)) + '</g>'
fieldp = frect(0, 0, 360, 380, '#d9eef7') + frect(0, 300, 360, 80, '#8a6a3a') + ''.join(cane(30 + k * 62, 330, 270) for k in range(6)) + toad_big(180, 300, 1.2) + ''.join(tiny_beetle(40 + k * 80, 120 + (k % 3) * 60, 1.2) for k in range(4))
parth = frect(0, 0, 360, 380, '#e6f2d8') + path('M180,380 L180,200', 'none', 8, '#5a8a3a') + ''.join(path(f'M180,{300-k*40} q{-100 if k%2 else 100},-30 {-130 if k%2 else 130},{20}', '#6fb43a', 3) for k in range(3)) + sc(tiny_beetle(0, 0, 2.2, '#c9a02a'), 210, 150, 1) + path('M90,200 Q100,150 160,130', '#6fb43a', 3)
put(PP, 'expl.17', title('A toad that nothing stops, a beetle that works') + panelS(30, 90, fieldp, 'CANE TOAD') + panelS(410, 90, parth, 'BEETLE on a parthenium leaf'))
put(PP, 'expl.18', title('Bamboo flowers; rats feast, then fields are raided') + frect(0, 80, 800, 520, '#cfe8f5') + hill(280, '#8fc46a', 60) + ''.join(bamboo(100 + k * 70, 400, 230 + (k % 3) * 30) for k in range(10)) + ''.join(circ(100 + k * 70, 210 - (k % 3) * 10, 14, '#fff0a0') for k in range(10))
    + ''.join(fruitp(60 + (k * 59) % 700, 290 + (k * 43) % 100, 1.1) for k in range(12)) + ''.join(rat(120 + k * 160, 430, 1.3, 1 if k % 2 else -1) for k in range(5)) + frect(0, 480, 800, 120, '#a8742a') + ''.join(frect(30 + k * 190, 500 + (k % 2) * 20, 170, 60, '#9fd14a') for k in range(4)) + T(400, 580, 'small rice terrace below the hill', 's'))

# ---------------- electricity
CO = 'sci.electricity.conductors-and-insulators.L4'
def cell(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-60, -26, 120, 52, '#c9ced8', 6) + rect(60, -12, 14, 24, '#aeb4c2', 2) + rect(-60, -26, 22, 52, '#8f8f98', 6) + T(-26, 8, '+', 's').replace('class="s"', 'class="s" font-size="22"') + '</g>'
def bulb(x, y, s=1, lit=True): return f'<g transform="translate({x} {y}) scale({s})">' + (''.join(thin(70 * math.cos(a), -40 + 70 * math.sin(a), 92 * math.cos(a), -40 + 92 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 5 + .3 for k in range(10)]) if lit else '') + circ(0, -40, 52, '#fff0a0' if lit else '#e9f6fd') + path('M-18,-4 L-18,26 L18,26 L18,-4', '#aeb4c2') + rect(-20, 26, 40, 28, '#8f8f98', 3) + poly([(-8, 54), (8, 54), (0, 66)], INK) + wl([(-14, -4), (-10, -34), (10, -34), (14, -4)], '#c9740a', 3) + '</g>'
put(CC, 'term.40', title('Contact: cell end touches the bulb tip') + cell(383, 330, 1.6, 0) + '<g transform="translate(600 330) rotate(90)">' + bulb(0, 0, 1.5) + '</g>' + ''.join(thin(430 + k * 3, 325 + k * 18, 440 + k * 3, 320 + k * 20, '#f2a516', 5) for k in range(0)) + sc(flame(0, 0, .5), 0, 0, 0)
    + ''.join(thin(500 + 30 * math.cos(a), 330 + 30 * math.sin(a), 500 + 52 * math.cos(a), 330 + 52 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 3.5 for k in range(7)] if abs(a - math.pi / 2) < 4) + T(500, 450, 'CONTACT', 't') + T(300, 440, 'cell', 's') + T(640, 470, 'bulb', 's'))
put(CC, 'term.41', title('Three cells: two push right, one pushes left') + ''.join(cell(160, 150 + k * 140, .8, 0 if k != 2 else 180) + arrow(300, 150 + k * 140, 380, 150 + k * 140) if k != 2 else cell(160, 150 + k * 140, .8, 180) + arrow(380, 150 + k * 140, 300, 150 + k * 140) for k in range(3))
    + thin(420, 150, 420, 430, GREY, 2) + path('M500,290 L700,290', 'none', 22, INK) + poly([(700, 262), (770, 290), (700, 318)], INK) + T(620, 240, 'NET PUSH', 't') + T(620, 350, 'one bold arrow left over', 's') + T(560, 150, 'one pushes against another', 's').replace('one pushes against another', ''))
# conductors
chip = rect(-50, -30, 100, 60, '#6a6f85', 6) + ''.join(rect(-40 + k * 20, -40, 10, 10, '#c9ced8', 1) + rect(-40 + k * 20, 30, 10, 10, '#c9ced8', 1) for k in range(5)) + rect(-24, -14, 48, 28, '#3a3f58', 3)
panel_s = path('M-60,40 L-30,-40 L70,-40 L40,40 Z', '#2f5ea8') + ''.join(thin(-60 + k * 20 + 0, 40 - k * 0, -30 + k * 25 + 0, -40, '#7ab0e8', 2) for k in range(0)) + ''.join(thin(-45 + k * 30 * .5, 0, 55 + k * 0 - 30 + k * 15, 0, '#7ab0e8', 2) for k in range(0)) + thin(-45, 0, 55, 0, '#7ab0e8', 2) + thin(-12, -40, -42, 40, '#7ab0e8', 2) + thin(22, -40, -6, 40, '#7ab0e8', 2)
led = circ(0, -10, 28, RED) + rect(-28, -10, 56, 40, RED, 3).replace('class="o"', 'class="o"') + thin(-10, 30, -10, 60, INK, 3) + thin(10, 30, 10, 60, INK, 3) + el(-8, -16, 8, 5, '#f4a6b8', -30)
put(CO, 'term.12', title('One material: SILICON') + rect(30, 400, 740, 30, '#a9794a', 6) + sc(chip, 160, 345, 1.4) + sc(panel_s, 400, 345, 1.4) + sc(led, 640, 340, 1.5)
    + ''.join(thin(x, 270, 400, 176, INK, 4) for x in (160, 400, 640)) + rect(300, 110, 200, 66, WHITE, 12) + T(400, 152, 'SILICON', 't') + T(160, 470, 'computer chip', 's') + T(400, 470, 'solar panel', 's') + T(640, 470, 'LED', 's'))
put(CO, 'term.13', title('A magnet floats above a superconductor') + frect(0, 80, 800, 520, '#0f1a38') + el(400, 470, 290, 48, '#c9ced8') + el(400, 450, 250, 34, '#7fd0f0') + ''.join(wl([(260 + k * 70, 430), (250 + k * 70, 380 - (k % 2) * 20), (270 + k * 70, 330), (255 + k * 70, 280 - (k % 2) * 20)], '#c8e8f8', 8) for k in range(4))
    + rect(310, 440, 180, 28, '#2a2f45', 6) + rect(360, 270, 80, 40, RED, 4) + rect(360, 300, 80, 40, BLUE, 4) + T(400, 295, 'N', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(400, 330, 'S', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + ''.join(thin(x, 350, x, 424, '#f6c744', 3) for x in (370, 400, 430)).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="6 6"') + T(400, 570, 'SUPERCONDUCTOR', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + T(400, 140, 'very cold liquid, nothing touching the magnet', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
def ico(n): return n
sring = el(0, 0, 22, 18, '#e8e8ee') + el(0, 0, 12, 8, '#fff6e0')
cwire = ''.join(wl([(-28, 10 - k * 10), (0, -2 - k * 10 + 14), (28, 10 - k * 10)], '#c9743a', 6) for k in range(0, 3))
spoon_i = el(-10, 0, 20, 12, STEEL) + thin(10, 0, 44, 0, INK, 9) + thin(10, 0, 44, 0, STEEL, 4)
pencil_i = rect(-34, -7, 52, 14, YEL, 2) + poly([(18, -7), (34, 0), (18, 7)], '#f2d3a0') + poly([(28, -2), (34, 0), (28, 2)], INK)
cup = lambda col: path('M-22,-24 L22,-24 L16,24 L-16,24 Z', '#e9f6fd') + path('M-19,-6 L19,-6 L16,22 L-16,22 Z', col, 2)
stick = lambda col: rect(-30, -5, 60, 10, col, 3)
finger = path('M-8,26 L-8,-14 Q-8,-28 0,-28 Q8,-28 8,-14 L8,26 Z', '#f2c9a0')
glove = path('M-18,26 L-20,-6 L-12,-8 L-12,-20 L-6,-20 L-6,-10 L0,-26 L6,-26 L6,-10 L12,-22 L18,-22 L16,0 L20,26 Z', '#f6e08a')
marble = circ(0, 0, 22, '#bfe9ff') + el(-7, -8, 6, 4, WHITE, -30).replace('class="o"', 'class="n"')
items = [(sring, 'silver ring'), (cwire, 'copper wire'), (spoon_i, 'steel spoon'), (pencil_i, 'pencil lead'), (cup('#4a8fd0'), 'sea water'), (cup('#bfe9ff'), 'tap water'), (stick('#8a5a2a'), 'wet stick'), (finger, 'fingertip'), (stick('#d9b87a'), 'dry stick'), (glove, 'rubber glove'), (marble, 'glass marble')]
def line_items():
    b = ''
    for k, (ic, lb) in enumerate(items):
        x = 60 + k * 68; y = 300
        b += sc(ic, x, y, 1.1) + thin(x, 330 if k % 2 else 270, x, 345 if k % 2 else 255, GREY, 2) + T(x, 370 if k % 2 else 240, lb, 's').replace('class="s"', 'class="s" font-size="17" style="font-size:17px"')
    return b
put(CO, 'expl.0', title('From the best conductors to the best insulators') + f'<line x1="30" y1="300" x2="770" y2="300" stroke="{INK}" stroke-width="3"/>'.replace('<line', '<line style="display:none"') + line_items()
    + rect(30, 440, 740, 26, '#fff', 6) + f'<defs><linearGradient id="gg"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{RED}"/></linearGradient></defs>' + f'<rect x="32" y="442" width="736" height="22" rx="5" fill="url(#gg)"/>' + T(100, 505, 'conducts well', 't') + T(700, 505, 'insulates well', 't') + arrow(280, 495, 520, 495))
def bolt(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + poly([(10, -60), (-30, 4), (-4, 4), (-14, 60), (34, -10), (4, -10)], '#f6c744') + '</g>'
sc1 = frect(0, 0, 175, 260, '#6a7088') + cloud(88, 40, .9, '#c9ced8') + bolt(88, 120, 1.3)
sc2 = frect(0, 0, 175, 260, '#e9f6fd') + thin(20, 140, 50, 140, INK, 4) + thin(125, 140, 155, 140, INK, 4) + rect(50, 128, 75, 24, '#e8593b', 6).replace('#e8593b', '#ff7a3a') + sc(bulb(0, 0, .6), 88, 80, 1)
sc3 = frect(0, 0, 175, 260, '#9fb6c8') + rain(14, 160, 20, 170, 8) + rect(78, 120, 20, 120, '#5a3f2a', 3) + circ(88, 98, 44, '#2f6a3a')
sc4 = frect(0, 0, 175, 260, '#cfe8f5') + sunc(130, 40, 18) + path('M20,230 L50,110 L150,110 L120,230 Z', '#2f5ea8') + thin(35, 170, 135, 170, '#7ab0e8', 2) + thin(78, 110, 62, 230, '#7ab0e8', 2) + thin(114, 110, 96, 230, '#7ab0e8', 2)
def sp4(x, body, cap): return f'<g transform="translate({x} 120)"><clipPath id="r{x}"><rect width="175" height="260" rx="12"/></clipPath><g clip-path="url(#r{x})">{body}</g><rect class="o n" width="175" height="260" rx="12"/></g>' + wraplab(x + 88, 420, cap)
put(CO, 'expl.5', title('When an insulator starts to conduct') + sp4(20, sc1, 'air, struck by lightning') + sp4(210, sc2, 'glass, red-hot') + sp4(400, sc3, 'wood, wet') + sp4(590, sc4, 'silicon, in sunlight')
    + T(400, 540, 'enough push, heat, water or light changes what carries charge', 's'))
# nerve vs wire + touch-me-not
beads_myelin = ''.join(el(70 + k * 70, 150, 28, 20, '#f6e08a') for k in range(5))
wire = thin(40, 150, 400, 150, INK, 7) + beads_myelin
real = thin(430, 150, 760, 150, '#c9743a', 8) + rect(430, 134, 330, 32, 'none', 4, 'stroke-dasharray="1 0"').replace('fill="none"', 'fill="#3a6fc0" fill-opacity=".55"') + thin(430, 150, 760, 150, '#c9743a', 8)
mimosa_leaf = lambda x, y, rot: f'<g transform="translate({x} {y}) rotate({rot})">' + ''.join(el(0, -k * 14 - 14, 5, 12, '#5fae4a', 0) for k in range(4)) + '</g>'
put(CO, 'expl.7', title('A nerve works like a coated wire') + T(220, 100, 'nerve fibre', 's') + wire + T(220, 215, 'fatty beads insulate it', 's') + T(595, 100, 'copper wire', 's') + real + T(595, 215, 'plastic coat insulates it', 's')
    + thin(60, 260, 740, 260, GREY, 2) + path('M400,560 Q392,470 400,380', 'none', 10, '#6a8a3a') + ''.join(mimosa_leaf(400, 400 + k * 30, -70 - k * 8) + mimosa_leaf(400, 400 + k * 30, 70 + k * 8) for k in range(3)) + circ(400, 372, 14, '#d9a8e8')
    + wl([(430, 560), (440, 520), (424, 480), (440, 440), (424, 400)], RED, 5) + T(560, 480, 'a signal runs', 's') + T(560, 508, 'down the stalk', 's') + T(240, 480, 'touch-me-not plant', 's') + T(240, 508, 'folds its leaves', 's'))
# ---------------- safety
def plug(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + rect(-60, -20, 120, 100, '#2f5ea8', 14) + rect(-6, -80, 12, 60, '#c9ced8', 2) + rect(-50, 80, 14, 50, '#c9ced8', 2).replace('x="-50" y="80"', 'x="-50" y="80"') + rect(36, 80, 14, 50, '#c9ced8', 2) + '</g>'
def plug3(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-60, -30, 120, 110, '#2f5ea8', 14) + rect(-8, -80, 16, 54, '#c9ced8', 3) + rect(-48, 78, 14, 44, '#c9ced8', 2).replace('x="-48"', 'x="-44"') + rect(34, 78, 14, 44, '#c9ced8', 2) + '</g>'
put(ES, 'summary', title('Why a bird on one wire is safe') + frect(0, 80, 800, 250, '#9fb6c8') + rain(20, 780, 90, 290, 22) + frect(0, 280, 800, 50, '#6a7088') + thin(0, 150, 800, 150, INK, 7) + bird_myna(250, 100, .9) + T(250, 220, 'ONE WIRE', 't')
    + rect(20, 350, 760, 230, '#e9d3a8', 14) + plug3(240, 420, 1.0).replace('<rect', '<rect', 1) + arrow(450, 395, 262, 366) + T(520, 400, 'EARTH PIN', 't') + T(520, 440, 'the long top pin', 's') + T(240, 570, '3-pin plug on a dry table', 's'))
torso = path('M280,150 Q230,160 210,200 L180,420 Q180,470 220,480 L420,480 Q460,470 460,420 L430,200 Q410,160 360,150 Q320,170 280,150 Z', '#f2c9a0') + rect(300, 110, 40, 50, '#f2c9a0', 6)
put(ES, 'term.33', title('ECG: one peak for each heartbeat') + torso + circ(270, 250, 16, '#e9f6fd') + circ(390, 250, 16, '#e9f6fd') + circ(320, 350, 16, '#e9f6fd') + wl([(270, 250), (270, 300), (360, 540), (500, 540)], INK, 4) + wl([(390, 250), (440, 310), (500, 520)], INK, 4) + wl([(320, 350), (440, 400), (500, 530)], INK, 4)
    + rect(500, 480, 120, 90, '#aeb4c2', 10) + circ(530, 520, 12, GREEN) + rect(552, 505, 50, 36, '#bfe9ff', 4)
    + rect(450, 90, 330, 200, '#fffdf2', 4) + thin(450, 190, 780, 190, '#e8a8a8', 2) + wl([(460, 190), (490, 190), (500, 190), (510, 140), (520, 215), (530, 190), (560, 190), (580, 190), (590, 190), (600, 140), (610, 215), (620, 190), (660, 190), (680, 190), (690, 140), (700, 215), (710, 190), (770, 190)], RED, 4)
    + T(615, 270, 'strip of paper', 's') + T(560, 600, 'ECG', 't') + T(300, 580, 'pads on the chest', 's'))
def icon_card(x, y, body, l1, l2):
    return f'<g transform="translate({x} {y})">' + rect(0, 0, 240, 200, '#fffdf2', 12) + f'<g transform="translate(120 85)">{body}</g>' + T(120, 168, l1, 's') + T(120, 192, f'({l2})', 's').replace('class="s"', 'class="s" font-size="17" style="font-size:17px"') + '</g>'
sock = lambda: rect(-38, -34, 76, 68, '#e9e9ee', 10) + rect(-16, -14, 8, 22, INK, 1) + rect(8, -14, 8, 22, INK, 1) + circ(0, 18, 5, INK)
cross = lambda: thin(-34, -34, 34, 34, RED, 8) + thin(34, -34, -34, 34, RED, 8)
c1 = el(0, 6, 40, 34, '#5a9ad8') + thin(-30, 6, 30, 6, WHITE, 6) + thin(-30, 18, 30, 18, WHITE, 6) + circ(-26, -34, 5, '#9ad0f5') + circ(10, -40, 4, '#9ad0f5')
c2 = sc(sock(), 0, 0, 1) + sc(cross(), 0, 0, 1)
c3 = rect(-34, -24, 68, 48, '#2f5ea8', 8) + rect(-6, -52, 12, 28, '#c9ced8', 2) + rect(-30, 24, 10, 30, '#c9ced8', 1) + rect(20, 24, 10, 30, '#c9ced8', 1) + arrow(-50, -36, -34, -20).replace('x2="-34"', 'x2="-36"')
c4 = path('M-30,10 Q0,-70 30,10 Q0,36 -30,10 Z', '#4aa3df') + sc(sock(), 40, 20, .55) + thin(8, -4, 24, -4, GREY, 0)
c5 = rect(-50, -8, 100, 28, '#e9e9ee', 6) + ''.join(rect(-40 + k * 22, 20, 10, 26, '#c9ced8', 1) + rect(-44 + k * 22, 20 - 8, 18, 10, '#2f5ea8', 2) for k in range(4)) + wl([(-50, 6), (-70, 6)], INK, 4)
c6 = rect(-30, -40, 60, 80, '#e9e9ee', 8) + rect(-12, -28, 24, 30, GREEN, 3) + T(0, 30, 'OFF', 's').replace('class="s"', 'class="s" font-size="16"')
put(ES, 'expl.15', title('Six safety rules, six reasons') + icon_card(20, 100, c1, 'dry hands', 'resistance') + icon_card(280, 100, c2, 'nothing in sockets', 'way in') + icon_card(540, 100, c3, 'hold the plug', 'insulation')
    + icon_card(20, 330, c4, 'away from water', 'paths') + icon_card(280, 330, c5, 'one heavy load', 'currents add') + icon_card(540, 330, c6, 'switch off first', 'no push'))
def kingfisher(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 40, 26, '#3a8fd0') + el(-6, 14, 30, 16, '#f2a042') + circ(-38, -14, 20, '#3a8fd0') + poly([(-56, -14), (-92, -8), (-56, -4)], '#e8352b') + dot(-44, -18, 4) + el(-40, -4, 8, 5, WHITE, 0) + poly([(36, 0), (70, 14), (34, 14)], '#2a6fa8') + thin(-6, 38, -6, 50, '#e8352b', 4) + thin(10, 38, 10, 50, '#e8352b', 4) + '</g>'
def batf(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M0,0 Q-60,-40 -140,-20 Q-100,0 -80,20 Q-50,10 -30,30 Q-10,10 0,24 Q10,10 30,30 Q50,10 80,20 Q100,0 140,-20 Q60,-40 0,0 Z', '#5a3f2a') + el(0, 10, 18, 30, '#7a5a3a') + circ(0, -20, 18, '#7a5a3a') + poly([(-12, -30), (-10, -48), (-2, -34)], '#7a5a3a') + poly([(12, -30), (10, -48), (2, -34)], '#7a5a3a') + dot(-6, -22, 3, WHITE) + dot(6, -22, 3, WHITE) + '</g>'
put(ES, 'story.2', title('A kingfisher on one wire; a bat\'s wing could reach two') + frect(0, 80, 800, 520, '#cfe8f5') + thin(0, 200, 800, 200, INK, 7) + thin(0, 290, 800, 290, INK, 7) + kingfisher(160, 170, 1.4)
    + circ(380, 260, 10, WHITE) + circ(430, 240, 16, WHITE) + path('M470,130 Q470,90 540,90 L700,90 Q780,90 780,160 L780,250 Q780,300 700,300 L540,300 Q470,300 470,250 Z', WHITE) + batf(625, 220, 1.1) + path('M700,215 L770,288 L735,236 Z', '#5a3f2a')
    + T(160, 250, 'touches one wire only', 's') + T(300, 400, 'a bat bridging two wires makes a path', 's').replace('300, 400', '400, 430') + T(400, 470, 'for current through its body', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn pictures for the h535 batch (flat-lays, diagrams). python3 l45_h535.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

def rect(x, y, w, h, f, r=6, extra=''):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def rot(body, a): return f'<g transform="rotate({a})">{body}</g>'
def thin(pts, c=INK, w=2.5): return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="stroke-width:{w};stroke:{c}"/>'
def rules(x, y, w, n, gap=14): return ''.join(thin([(x, y + i * gap), (x + w, y + i * gap)], '#8aa0c8', 2) for i in range(n))

# ---- objects, drawn around (0,0), about 150 x 110 ----
def paper(): return rect(-55, -40, 110, 80, '#ffffff') + rules(-40, -18, 80, 4)
def paper2(): return rot(rect(-45, -35, 90, 70, '#ffffff'), -8) + rot(rect(-45, -35, 90, 70, '#fdfbf3') + rules(-32, -14, 64, 3), 6)
def pencil(): return rot(rect(-65, -9, 100, 18, '#f4c542', 3) + poly([(35, -9), (62, 0), (35, 9)], '#f2d7a8') + poly([(53, -3), (62, 0), (53, 3)], INK) + rect(-65, -9, 16, 18, '#e8593b', 3), -20)
def crayons(): return ''.join(rot(rect(-50, -8, 100, 16, c, 3) + poly([(50, -8), (66, 0), (50, 8)], c), a) for c, a in (('#d7372b', -14), ('#3b82c4', 0), ('#5fae4a', 14)))
def timer():
    b = circ(0, 0, 40, '#ffffff') + ''.join(thin([(33 * math.sin(math.radians(a)), -33 * math.cos(math.radians(a))), (38 * math.sin(math.radians(a)), -38 * math.cos(math.radians(a)))]) for a in range(0, 360, 90))
    return b + thin([(0, 0), (0, -26)], INK, 4) + thin([(0, 0), (18, 8)], INK, 4) + dot(0, 0, 4) + rect(-8, -52, 16, 10, '#d7372b', 3)
def phone(scr='#cfe8f7'): return rect(-34, -55, 68, 110, '#3a4160', 10) + rect(-28, -44, 56, 80, scr, 3) + dot(0, 46, 4, '#cfd5e8')
def phone_clock(): return phone('#1f2440') + f'<text class="s" x="0" y="2" text-anchor="middle" style="fill:#fff6e0;stroke:none;font-size:20px">0:42</text>'
def binoc(): return rect(-48, -26, 38, 56, '#3a4160', 12) + rect(10, -26, 38, 56, '#3a4160', 12) + rect(-14, -8, 28, 18, '#6a7399', 4) + circ(-29, 34, 15, '#9bd1ee') + circ(29, 34, 15, '#9bd1ee')
def notebook(l=0): return rect(-52, -42, 104, 84, '#ffffff') + rect(-52, -42, 16, 84, '#3b82c4', 4) + rules(-26, -22, 70, 4) + (''.join(thin([(-26 + i * 24, -30), (-26 + i * 24, 36)], '#8aa0c8', 2) for i in range(1, 3)) if l else '')
def window(): return rect(-48, -52, 96, 104, '#bfe3f5') + thin([(0, -52), (0, 52)], INK, 4) + thin([(-48, 0), (48, 0)], INK, 4) + rect(-56, 48, 112, 10, '#b98a5a', 3)
def thermo(): return rect(-9, -55, 18, 95, '#ffffff', 8) + circ(0, 44, 15, '#d7372b') + rect(-4, -10, 8, 55, '#d7372b', 3) + ''.join(thin([(9, -45 + i * 14), (19, -45 + i * 14)]) for i in range(6))
def saucer(c='#ffffff'): return el(0, 12, 62, 26, '#ffffff') + el(0, 8, 40, 14, '#e8e4d8')
def crumbs(): return saucer() + ''.join(dot(x, y, 4, '#c98b3d') for x, y in ((-18, 4), (-6, 10), (10, 3), (20, 9), (2, 0), (-24, 12)))
def cloth(): return rot(rect(-45, -22, 90, 44, '#8fd0e8', 10), -8) + thin([(-30, -12), (30, -4)], '#fff', 3)
def lens(): return circ(-8, -10, 34, '#d9f0fa') + circ(-8, -10, 24, '#ffffff') + rot(rect(24, 18, 46, 14, '#8b5a2b', 6), 40)
def cards(n=5):
    return ''.join(rot(rect(-30, -38, 60, 76, c, 5), a) for c, a in zip(('#ffe9a8', '#d6ecc2', '#cfe4f7', '#f8d0c8', '#ffffff')[:n], (-24, -12, 0, 12, 24)[:n]))
def cardphone(): return rect(-30, -50, 60, 100, '#e0b87a', 6) + rect(-22, -40, 44, 62, '#cfe8f7', 3) + circ(0, 36, 6, '#fff6e0')
def torch(): return rect(-60, -14, 70, 28, '#d7372b', 5) + poly([(10, -14), (36, -26), (36, 26), (10, 14)], '#8a93b5') + rect(36, -26, 6, 52, '#fff3a0', 2) + rect(-48, -4, 14, 8, '#fff6e0', 2)
def cereal(): return rect(-36, -52, 72, 104, '#f4b942') + circ(0, -8, 18, '#fff6e0') + rect(-36, -52, 72, 14, '#d7372b', 3)
def cello(c='#f58a1f'): return rot(rect(-45, -32, 90, 64, c, 4, 'opacity=".75"'), -10)
def ruler(): return rect(-70, -14, 140, 28, '#f4d26a', 3) + ''.join(thin([(-62 + i * 12, -14), (-62 + i * 12, -4 if i % 2 else -9)], INK, 2) for i in range(11))
def scissors(): return rot(thin([(-30, 30), (40, -30)], INK, 6) + thin([(-30, -30), (40, 30)], INK, 6) + circ(-40, 30, 12, '#d7372b') + circ(-40, -30, 12, '#d7372b'), 0)
def dish(): return el(0, 10, 62, 28, '#e7eef5') + el(0, 4, 50, 17, '#bfe3f5')
def pebbles(): return el(-26, 6, 24, 15, '#a9a69c') + el(14, 10, 20, 13, '#8f8c82') + el(0, -12, 18, 12, '#b8b5aa') + el(38, 14, 12, 8, '#9d9a90')
def marble(): return circ(0, 0, 22, '#5aa6dc') + circ(-7, -7, 6, '#ffffff')
def strip(): return rect(-60, -12, 120, 24, '#d9b07a', 3)
def tape(): return circ(0, 0, 38, '#e8c15a') + circ(0, 0, 18, '#fff6e0')
def shoebox(): return rect(-65, -30, 130, 70, '#b98a5a', 4) + rect(-69, -42, 138, 20, '#a67845', 4)
def marker(): return rot(rect(-60, -10, 90, 20, '#2a2f45', 4) + rect(30, -7, 24, 14, '#2a2f45', 3) + rect(-60, -10, 24, 20, '#d7372b', 3), -15)
def orange(): return circ(0, 0, 36, '#f58a1f') + dot(0, -30, 4, '#5a8a3a') + el(14, -34, 12, 6, '#5fae4a', -20)
def books(): return rect(-52, 10, 104, 24, '#3b82c4', 3) + rect(-46, -12, 92, 22, '#d7372b', 3) + rect(-50, -34, 100, 22, '#5fae4a', 3)
def tomato(): return circ(0, 0, 32, '#d7372b') + poly([(-12, -30), (0, -22), (12, -30), (0, -38)], '#5fae4a')
def tomato_half(): return circ(0, 0, 32, '#d7372b') + circ(0, 0, 22, '#f08a7a') + ''.join(el(12 * math.cos(math.radians(a)), 12 * math.sin(math.radians(a)), 5, 3, '#fff1c9', a) for a in (0, 90, 180, 270))
def board(): return rect(-70, -40, 140, 80, '#d9b07a', 8)
def knife(): return rot(poly([(-50, -8), (20, -8), (46, 6), (-50, 6)], '#cfd5e8') + rect(-86, -8, 40, 14, '#5a3a22', 4), -10)
def football(): return circ(0, 0, 38, '#ffffff') + poly([(0, -14), (13, -4), (8, 11), (-8, 11), (-13, -4)], INK) + ''.join(thin([(0, -14 + 0), (a, b)]) for a, b in ((0, -38), (36, -10), (22, 32), (-22, 32), (-36, -10)))
def seeds(): return rect(-30, -22, 60, 44, '#ffffff') + dot(-8, 0, 5, '#e8c15a') + dot(10, 5, 5, '#e8c15a')
def chalk(): return rot(rect(-30, -8, 60, 16, '#ffffff', 4), -20)
def slips(): return rot(rect(-20, -14, 40, 28, '#ffe9a8', 2), -10) + rot(rect(-20, -14, 40, 28, '#d6ecc2', 2), 8)
def soap(): return rect(-30, -8, 60, 60, '#8fd0e8', 8) + rect(-8, -38, 16, 30, '#6aa9c9', 4) + rect(-8, -42, 40, 10, '#6aa9c9', 4)
def bowl(c='#cfd5e8'): return f'<path class="o" d="M-62,-6 L62,-6 Q56,44 0,44 Q-56,44 -62,-6Z" fill="{c}"/>' + el(0, -6, 62, 12, '#bfe3f5')
def coins(): return ''.join(circ(x, y, 12, '#e8c15a') for x, y in ((-24, 10), (0, 14), (24, 8), (-10, -8), (14, -8)))
def cup(): return f'<path class="o" d="M-30,-34 L30,-34 L22,34 L-22,34Z" fill="#ffffff"/>' + thin([(-28, -20), (28, -20)], '#d7372b', 5)
def paint(c): return f'<path class="o" d="M-24,-10 L24,-10 L20,24 L-20,24Z" fill="#ffffff"/>' + el(0, -10, 24, 8, c)
def brush(): return rot(rect(-60, -6, 70, 12, '#b98a5a', 4) + rect(10, -8, 22, 16, '#cfd5e8', 2) + poly([(32, -8), (56, 0), (32, 8)], '#3b82c4'), -20)
def crayon1(): return rot(rect(-34, -8, 56, 16, '#d7372b', 3) + poly([(22, -8), (38, 0), (22, 8)], '#d7372b'), -14)
def news(): return rot(rect(-52, -38, 104, 76, '#e8e2d0'), -6) + rules(-40, -22, 78, 5, 12).replace('#8aa0c8', '#6b6a62')
def fastener(): return circ(0, 0, 13, '#e8c15a') + thin([(-4, 12), (-26, 36)], '#b8942a', 5) + thin([(4, 12), (26, 36)], '#b8942a', 5)
def string(): return f'<path class="o n" d="M-50,10 Q-30,-40 0,-5 T50,-10" style="stroke:#d7372b;stroke-width:5"/>'
def bands(): return circ(-20, 0, 26, '#f4c542').replace('fill="#f4c542"', 'fill="none"') + circ(20, 0, 26, '#f4c542').replace('fill="#f4c542"', 'fill="none"')
def label(): return rect(-30, -14, 60, 28, '#ffe9a8', 3)
def tray(c, t): return rect(-52, -42, 104, 84, '#ffffff') + f'<text class="s" x="0" y="-12" text-anchor="middle">{t}</text>' + rules(-38, 4, 76, 3)
def railing(): return rect(-70, -30, 140, 12, '#8a93b5', 4) + ''.join(rect(x, -30, 10, 70, '#8a93b5', 3) for x in (-64, -5, 54))
def tabletop(items, labels=None, cols=3):
    n = len(items); rows = -(-n // cols); b = ''
    cw, ch = 800 / cols, 560 / rows
    for i, (fn, lab) in enumerate(items):
        r, c = divmod(i, cols)
        inrow = min(cols, n - r * cols); x0 = (800 - inrow * cw) / 2
        cx, cy = x0 + cw * (c + .5), 20 + ch * (r + .5)
        s = min(1.5, ch / 220 * 1.2)
        b += g(fn(), cx, cy - 12, s) + text(cx, cy + 78 * s, lab, 's')
    return wrap(rect(20, 20, 760, 560, '#f6e3c0', 18, 'opacity=".55"') + b)

out = {}
U = 'sci.habitats.city-nature.L3'
out[U + '__flow.e1'] = tabletop([(window, 'window'), (notebook, 'notebook'), (timer, 'timer'), (binoc, 'binoculars')], cols=2)
out[U + '__flow.e2'] = tabletop([(thermo, 'thermometer'), (railing, 'balcony railing'), (paper, 'chalk or paper'), (timer, 'timer')], cols=2)
out[U + '__flow.a1'] = tabletop([(lambda: ''.join(g(label(), x, y) for x, y in ((-30, -20), (30, -20), (-30, 20), (30, 20))), '13 paper slips'), (pencil, 'pencil'), (crayons, 'crayons'),
    (lambda: tray('', 'Thrive'), 'sheet'), (lambda: tray('', 'Manage'), 'sheet'), (lambda: tray('', 'Leave'), 'sheet')])
out[U + '__flow.a2'] = tabletop([(crumbs, 'crumbs on a saucer'), (cloth, 'damp cloth'), (paper, 'paper'), (lens, 'magnifier')], cols=2)
out[U + '__flow.a4'] = tabletop([(lambda: cards(5), '5 cards'), (pencil, 'pencil'), (cardphone, 'cardboard phone')])
out[U + '__flow.a5'] = tabletop([(paper, 'paper'), (crayons, 'crayons'), (ruler, 'ruler')])
out[U + '__flow.p1'] = tabletop([(dish, 'shallow dish'), (pebbles, 'pebbles'), (lambda: notebook(1), 'notebook, 4 columns'), (pencil, 'pencil'), (timer, 'clock')])
out[U + '__flow.ch1'] = tabletop([(torch, 'torch'), (cereal, 'cereal box card'), (cello, 'orange cellophane'), (ruler, 'ruler'), (pencil, 'pencil'), (scissors, 'safe scissors')])
U = 'sci.how-we-know.models-and-diagrams.L3'
out[U + '__flow.e1'] = tabletop([(shoebox, 'shoebox + lid'), (marble, 'marble'), (strip, 'card strip'), (tape, 'tape'), (paper, 'paper'), (pencil, 'pencil')])
out[U + '__flow.e2'] = tabletop([(paper, 'paper'), (paper2, 'paper'), (marker, 'thick marker'), (ruler, 'ruler'), (pencil, 'pencil')])
out[U + '__flow.e3'] = tabletop([(orange, 'orange'), (pencil, 'pencil'), (marker, 'marker pen'), (torch, 'small torch'), (books, 'books')])
out[U + '__flow.a2'] = tabletop([(lambda: board() + g(tomato(), -20, -8) + g(tomato_half(), 30, 6, .8), 'tomatoes on board'), (knife, 'knife'), (phone, 'phone camera'), (paper, 'paper'), (pencil, 'pencil')])
out[U + '__flow.a3'] = tabletop([(football, 'football'), (seeds, '2 mustard seeds'), (chalk, 'chalk'), (slips, 'paper slips'), (pencil, 'pencil'), (paper, 'paper')])
out[U + '__flow.a4'] = tabletop([(soap, 'soap pump'), (bowl, 'bowl of water'), (phone_clock, 'phone clock'), (paper, 'paper'), (pencil, 'pencil')])
out[U + '__flow.p1'] = tabletop([(paper, 'paper'), (crayons, 'coloured pencils'), (phone, 'phone with map')])
out[U + '__flow.ch2'] = tabletop([(lambda: ''.join(g(paper(), 0, y, .8) for y in (-8, 0, 8)), '6 sheets A4'), (lambda: g(books(), -40, 0, .6) + g(books(), 40, 0, .6), '2 piles of books'), (cup, 'paper cup'), (coins, 'coins'), (ruler, 'ruler'), (pencil, 'pencil')])
out['sci.how-we-know.stories-of-discovery.L3__flow.old1'] = tabletop([(paper, 'paper'), (paper2, 'paper'), (lambda: g(paint('#d7372b'), -40, 0) + g(paint('#3b82c4'), 40, 0), 'red and blue paint'), (brush, 'brush'), (crayon1, 'crayon'), (news, 'old newspaper')])
out['sci.forces.push-and-pull.L3__flow.a5'] = tabletop([(lambda: strip() + g(strip(), 0, 30), '2 cardboard strips'), (fastener, 'paper fastener'), (string, 'string'), (bands, 'rubber bands'), (tape, 'tape')])

# ---------------- diagrams ----------------
def ground(y=470, c='#b7d98a'): return rect(0, y, 800, 600 - y, c, 0)
def sky(h=470, c='#cfeaf7'): return rect(0, 0, 800, h, c, 0)
def build(x, y, w, h, c='#9aa3c2'):
    b = rect(x, y, w, h, c, 3)
    for i in range(int(h // 34)):
        for j in range(int(w // 30)): b += rect(x + 8 + j * 30, y + 10 + i * 34, 16, 20, '#fff3b0', 2)
    return b
def skyline(x, y, k=1):
    return g(build(0, -150, 50, 150) + build(55, -220, 60, 220, '#8791b5') + build(120, -110, 55, 110, '#aab2cf') + build(180, -180, 45, 180), x, y, k)
def tree(x, y, s=1, c='#4f9a3c'): return g(rect(-8, -50, 16, 50, '#8b5a2b', 3) + circ(0, -75, 38, c) + circ(-22, -55, 26, c) + circ(22, -55, 26, c), x, y, s)
def coco(x, y, s=1): return g(thin([(0, 0), (6, -90), (-4, -150)], '#8b5a2b', 9) + ''.join(el(dx, -150 + dy, 42, 10, '#3f8f3a', a) for dx, dy, a in ((-35, 0, -25), (35, 0, 25), (-25, -14, -60), (25, -14, 60), (0, -18, 0))), x, y, s)
out2 = {}
U = 'sci.how-we-know.fair-tests.L3'
bars = rect(120, 150, 560, 0, 'none') 
out2[U + '__term.15'] = wrap(thin([(110, 470), (700, 470)], INK, 5) + rect(170, 270, 100, 200, '#3b82c4', 3) + rect(350, 150, 100, 320, '#3b82c4', 3) + rect(530, 220, 100, 250, '#3b82c4', 3)
    + '<line x1="130" y1="270" x2="640" y2="270" stroke="#d7372b" stroke-width="5" stroke-dasharray="14 10"/>' + text(700, 262, 'average', 's', 'end'))
# fixed: dotted line at the middle height crosses all three: bars heights 200,320,250 -> middle 250 top at y=220; use that
out2[U + '__term.15'] = out2[U + '__term.15'].replace('y1="270" x2="640" y2="270"', 'y1="220" x2="640" y2="220"').replace('text-anchor="end">average', 'text-anchor="end">average').replace('y="262"', 'y="205"')
def slice_(x, y, brown):
    return el(x, y, 120, 150, '#fff6e0') if False else ''
def apple(cx, cy, brown):
    c = '#c8873a' if brown else '#fffdf0'
    return f'<path class="o" d="M{cx-100},{cy-20} Q{cx-110},{cy-120} {cx},{cy-90} Q{cx+110},{cy-120} {cx+100},{cy-20} Q{cx+90},{cy+90} {cx+30},{cy+110} Q{cx},{cy+95} {cx-30},{cy+110} Q{cx-90},{cy+90} {cx-100},{cy-20}Z" fill="{c}"/>' + el(cx, cy + 5, 14, 22, '#5a3a22' if brown else '#d8c9a0') + line([(cx, cy - 88), (cx + 10, cy - 130)], 6)
out2[U + '__term.16'] = wrap(el(400, 440, 340, 90, '#ffffff') + el(400, 430, 290, 66, '#eef2f7') + apple(250, 300, False) + apple(550, 300, True)
    + text(250, 150, 'lemon juice', 's') + text(550, 150, 'plain', 's') + arrow(400, 150, 300, 200) .replace('x1="400" y1="150"', 'x1="330" y1="120"') if False else
    wrap(el(400, 450, 340, 90, '#ffffff') + el(400, 440, 290, 66, '#eef2f7') + apple(250, 320, False) + apple(550, 320, True)
    + text(250, 150, 'lemon juice', 's') + text(550, 150, 'plain', 's') + arrow(250, 565, 250, 470) + text(250, 592, 'evidence', 't')))
# term.1 pigeon under flyover, rain outside
def pigeon(x, y, s=1):
    return g(el(0, 0, 44, 28, '#9aa3b8') + circ(42, -18, 16, '#7d86a3') + poly([(56, -20), (72, -14), (56, -12)], '#f4b942') + dot(46, -22, 3) + poly([(-40, -5), (-85, 12), (-40, 18)], '#6f7894') + el(-4, 4, 26, 14, '#b8c0d4', 10) + thin([(-4, 26), (-4, 42)], '#d7372b', 4) + thin([(8, 26), (8, 42)], '#d7372b', 4) + el(34, -12, 14, 8, '#7ccf9b', 0), x, y, s)
rain = ''.join(thin([(x, y), (x - 10, y + 28)], '#3b82c4', 4) for x in range(40, 780, 70) for y in (30, 190) if not (150 < x < 650 and y > 100)) + ''.join(thin([(x, y), (x - 10, y + 28)], '#3b82c4', 4) for x in range(40, 780, 70) for y in (340,) if not (150 < x < 650))
out2['sci.habitats.city-nature.L3__term.1'] = wrap(rect(0, 0, 800, 600, '#b8c4d4', 0) + rain.replace('#3b82c4', '#3b82c4')
    + rect(0, 80, 800, 70, '#8a8f9c', 0) + rect(0, 150, 800, 36, '#6b707d', 0) + rect(120, 186, 560, 40, '#a9adb8', 0) + rect(0, 500, 800, 100, '#55596a', 0)
    + rect(120, 226, 36, 274, '#a9adb8', 0) + rect(644, 226, 36, 274, '#a9adb8', 0) + rect(150, 330, 500, 24, '#d3d6de', 3)
    + pigeon(400, 305, 1.1) + text(400, 420, 'shelter', 't') + thin([(400, 395), (400, 355)], INK, 3))
# term.23 tank with steps
out2['sci.habitats.city-nature.L3__term.23'] = wrap(sky(300) + ground(300, '#d9c38a') + rect(110, 300, 580, 200, '#7cc0d8', 20)
    + ''.join(rect(40 + i * 14, 300 + i * 34, 120 - i * 14 + 40, 34, '#c9b79a', 2) for i in range(5))
    + rect(690, 340, 110, 50, '#7cc0d8', 0) + rect(690, 335, 110, 6, '#c9b79a', 0) + rect(690, 390, 110, 6, '#c9b79a', 0)
    + ''.join(coco(300 + i * 110, 300, .85) for i in range(4)) + text(400, 570, 'tank', 't')
    + text(745, 372, 'channel', 's') .replace('x="745"', 'x="745"') )
# term.38 / expl.21 termites, ants, skyline
def mound(x, y, k=1):
    return g(f'<path class="o" d="M-90,0 Q-70,-70 -45,-120 Q-30,-190 0,-210 Q30,-190 45,-120 Q70,-70 90,0Z" fill="#b9825a"/>' + ''.join(el(a, b, 6, 10, '#7a5030') for a, b in ((-20, -60), (20, -90), (0, -140), (-30, -100), (35, -40))), x, y, k)
def antnest(x, y, k=1):
    return g(thin([(0, -220), (0, -170)], '#8b5a2b', 8) + el(0, -120, 40, 62, '#6fb04a') + ''.join(thin([(-30, -120 + i * 18), (30, -100 + i * 18)], '#4f8a3a', 2.5) for i in range(-2, 3)) + thin([(0, -190), (0, -182)]), x, y, k)
def trio(q):
    return wrap(sky(470) + ground(470, '#cfd9a0') + mound(150, 470, 1.15) + rect(300, 214, 200, 10, '#8b5a2b', 4) + antnest(400, 470, 1.15) + skyline(540, 470, 1.15)
        + text(150, 520, 'termite mound', 's') + text(400, 520, 'weaver ant nest', 's') + text(660, 520, 'city', 's') + '' + (f'<text x="660" y="140" text-anchor="middle" style="font:700 80px sans-serif;fill:#d7372b;paint-order:stroke;stroke:#fff6e0;stroke-width:6px">?</text>' if q else ''))
out2['sci.habitats.city-nature.L3__term.38'] = trio(False).replace('>nature?<', '>nature?<')
out2['sci.habitats.city-nature.L3__expl.21'] = trio(True)

# ---------------- more diagrams ----------------
def eye(x=400, y=300, k=1, blind=True, lab=True):
    b = circ(0, 0, 120, '#fffdf5') + circ(-95, 0, 40, '#cfe8f7') + circ(-95, 0, 22, '#2a2f45') + thin([(-85, -55), (-85, 55)], '#bfe3f5', 3)
    b += f'<path class="o n" d="M120,-10 L210,-10 L210,10 L120,10" style="stroke-width:14;stroke:#f4c542;fill:none"/>' + thin([(120, -10), (210, -10)], INK, 3) + thin([(120, 10), (210, 10)], INK, 3)
    b += f'<path class="n" d="M20,-110 Q125,-60 115,0 Q125,60 20,110" style="stroke:#d7372b;stroke-width:6;fill:none"/>'
    if blind: b += circ(116, 0, 14, '#2a2f45') + circ(116, 0, 14, 'none')
    return g(b, x, y, k)
out2['sci.how-we-know.models-and-diagrams.L3__term.37'] = wrap(eye(330, 300, 1.15) + text(560, 170, 'nerve', 't') + thin([(560, 182), (500, 292)], INK, 3)
    + text(600, 470, 'blind spot', 't') + thin([(560, 440), (478, 318)], INK, 3))
out2['sci.how-we-know.models-and-diagrams.L3__expl.18'] = wrap(g(eye(0, 0, .55), 190, 230) + text(200, 380, 'blind spot', 's') + thin([(240, 340), (262, 270)], INK, 3)
    + rect(420, 150, 330, 220, '#ffffff') + thin([(470, 230), (520, 280)], INK, 8) + thin([(470, 280), (520, 230)], INK, 8) + dot(690, 255, 15)
    + text(585, 420, 'cover one eye,', 's') + text(585, 448, 'look at the cross', 's'))
# term.45 cyclone
def spiral():
    b = ''
    for k in range(4):
        pts = []
        for i in range(60):
            a = i / 59 * 5.2 + k * math.pi / 2; r = 25 + i * 3.3
            pts.append((round(r * math.cos(a), 1), round(r * math.sin(a) * .95, 1)))
        b += f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="stroke:#ffffff;stroke-width:38;opacity:.95"/>'
    return circ(0, 0, 215, 'none').replace('class="o"', 'class="n"') + b + circ(0, 0, 24, '#2f78b8')
out2['sci.how-we-know.models-and-diagrams.L3__term.45'] = wrap(rect(0, 0, 800, 600, '#2f78b8', 0) + f'<path class="o" d="M520,0 L800,0 L800,600 L600,600 Q560,420 600,300 Q520,200 520,0Z" fill="#6fb04a"/>'
    + g(spiral(), 280, 300, 1) + arrow(300, 300, 540, 330) .replace('class="o"', 'class="o" style="stroke:#d7372b;stroke-width:5"') + text(280, 565, 'cyclone', 't') + text(690, 80, 'coast', 't'))
# expl.14 tongue
def tongue(x, y, zones):
    b = f'<path class="o" d="M-90,-120 Q-110,0 -70,90 Q0,160 70,90 Q110,0 90,-120 Q0,-150 -90,-120Z" fill="#f2909a"/>'
    if zones:
        b += thin([(0, -135), (0, 135)], INK, 3) + thin([(-100, -20), (100, -20)], INK, 3) + thin([(-80, 50), (80, 50)], INK, 3)
        for t, xx, yy in (('sweet', 0, -85), ('sour', -55, 10), ('salty', 55, 10), ('bitter', 0, 100)): b += f'<text class="s" x="{xx}" y="{yy}" text-anchor="middle" style="font-size:18px">{t}</text>'
    else:
        for i in range(60): b += dot(-60 + (i * 37) % 120, -100 + (i * 53) % 230, 4, '#c94f60')
    return g(b, x, y)
out2['sci.how-we-know.models-and-diagrams.L3__expl.14'] = wrap(tongue(210, 300, True) + tongue(600, 300, False)
    + f'<text x="210" y="320" style="display:none"></text>' + text(210, 520, 'old idea', 't') + text(600, 520, 'every part tastes', 't')
    + '<g stroke="#d7372b" stroke-width="14" stroke-linecap="round"><line x1="120" y1="190" x2="300" y2="400"/><line x1="300" y1="190" x2="120" y2="400"/></g>'
    + '<polyline points="540,60 570,95 640,30" fill="none" stroke="#3f9a3c" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>')
# disc
def spine():
    b = ''
    for i in range(4):
        y = 90 + i * 110
        b += el(400, y, 120, 40, '#f6e19a') + (f'<path class="o" d="M290,{y+40} Q400,{y+60} 510,{y+40} L510,{y+70} Q400,{y+92} 290,{y+70}Z" fill="#f2909a"/>' if i < 3 else '')
    return b
out2['sci.health.exercise-and-rest.L3__term.13'] = wrap(
    ''.join(el(300, 110 + i * 120, 110, 38, '#f6e19a') + el(300, 110 + i * 120, 110, 38, 'none') for i in (0, 1, 2, 3)).replace('class="o" cx', 'class="o" cx')
    + ''.join(rect(190, 148 + i * 120, 220, 44, '#f2909a', 22) for i in range(3))
    + ''.join(el(300, 110 + i * 120, 110, 38, '#f6e19a') for i in (0, 1, 2, 3)) * 0
    + circ(620, 300, 130, '#ffffff') + circ(620, 300, 110, '#f2909a') + ''.join(circ(620 + 60 * math.cos(a / 3), 300 + 55 * math.sin(a / 3), 12, '#8fd0e8') for a in range(0, 19, 3))
    + thin([(412, 270), (500, 250)], INK, 3) + text(620, 480, 'a disc full of water', 's') + text(620, 120, 'zoom', 's') + text(300, 585, 'yellow: bone, pink: disc', 's'))

# ---------------- batch 3 ----------------
def sea(y=380): return rect(0, y, 800, 600 - y, '#4f9ed0', 0) + ''.join(thin([(x, y + 40 + k * 40), (x + 40, y + 34 + k * 40), (x + 80, y + 40 + k * 40)], '#bfe3f5', 3) for k in range(4) for x in range(-30 + 60 * (k % 2), 800, 160))
sack = lambda x, y: el(x, y, 26, 18, '#e8d9b0')
out2['sci.india.government-and-rights.L3__term.20'] = wrap(sky(380, '#bfe3f5') + sea(380) + rect(0, 330, 300, 270, '#a9a69c', 0) + rect(0, 330, 300, 14, '#8f8c82', 0)
    + ''.join(sack(40 + i * 52 + (j % 2) * 26, 316 - j * 34) for j in range(3) for i in range(5 - j)) 
    + f'<path class="o" d="M360,380 L760,380 L720,450 L400,450Z" fill="#d7372b"/>' + rect(420, 300, 280, 80, '#ffffff', 4) + rect(600, 250, 70, 50, '#cfd5e8', 4)
    + ''.join(rect(410 + i * 22, 322, 20, 52, c, 2) for i, c in enumerate(('#3b82c4', '#f4b942', '#5fae4a', '#d7372b', '#3b82c4', '#f4b942', '#5fae4a', '#d7372b', '#3b82c4', '#f4b942', '#5fae4a', '#d7372b')))
    + rect(300, 180, 12, 150, '#f4b942', 2) + thin([(306, 190), (230, 190), (200, 290)], '#f4b942', 8) + rect(190, 290, 24, 22, '#8f8c82', 3)
    + arrow(500, 520, 740, 520) + text(620, 568, 'export', 't'))
# calendar + coins
cal = ''
for r in range(5):
    for c in range(7):
        n = r * 7 + c + 1
        if n > 31: continue
        x, y = 70 + c * 58, 150 + r * 56
        cal += rect(x, y, 54, 52, '#ffffff', 3) + (f'<line x1="{x+6}" y1="{y+6}" x2="{x+48}" y2="{y+46}" stroke="#d7372b" stroke-width="5"/><line x1="{x+48}" y1="{y+6}" x2="{x+6}" y2="{y+46}" stroke="#d7372b" stroke-width="5"/>' if n > 30 else '') + f'<text class="s" x="{x+27}" y="{y+34}" text-anchor="middle" style="font-size:18px">{n}</text>'
out2['sci.india.government-and-rights.L3__expl.9'] = wrap(rect(50, 80, 430, 350, '#fff6e0', 8) + rect(50, 80, 430, 56, '#d7372b', 8) + cal
    + rect(540, 250, 190, 160, '#d9b07a', 10) + rect(560, 230, 150, 14, '#8b5a2b', 4) + ''.join(circ(580 + i * 36, 392, 15, '#e8c15a') for i in range(4)) + circ(635, 200, 15, '#e8c15a') + arrow(635, 218, 635, 256).replace('class="o"', 'class="o" style="stroke-width:3"')
    + text(265, 118, 'month', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
# soapnut tree
def soapnut():
    b = rect(380, 120, 40, 230, '#8b5a2b', 6)
    b += ''.join(circ(x, y, r, '#4f9a3c') for x, y, r in ((400, 90, 90), (320, 140, 60), (480, 140, 60), (370, 60, 55), (440, 60, 55)))
    b += ''.join(circ(x, y, 13, '#e8b84a') for x, y in ((340, 110), (380, 150), (450, 100), (490, 150), (310, 160), (420, 60), (370, 40), (400, 120), (460, 175)))
    return b
out2['sci.health.hygiene.L3__expl.12'] = wrap(sky(470) + ground(470, '#cfd9a0') + g(soapnut(), -20, 20, 1)
    + bowl('#e8d9b0') + '' if False else wrap(sky(470) + ground(470, '#cfd9a0') + g(soapnut(), -150, 120, .9) + rect(0, 0, 0, 0, 'none')
    + g(bowl('#d9b07a') + ''.join(circ(x, -16, r, '#ffffff') for x, r in ((-40, 20), (-10, 26), (25, 22), (50, 16), (0, 14))), 560, 380, 1.1)
    + g(rect(-45, -12, 90, 36, '#f4a8c0', 8), 330, 480, 1.2) + text(190, 565, 'soapnut tree', 's') + text(420, 565, 'soap bar', 's') + text(560, 460, 'reetha foam', 's')))
# fair-test expl.7 bucket top-down with balls and tally
def ball(x, y): return el(x, y, 15, 13, '#f1ecd9') + thin([(x - 7, y - 4), (x + 4, y + 6)], '#8a8570', 2)
tally = ''.join(thin([(470 + i * 14, 180), (470 + i * 14, 240)], INK, 4) for i in range(4)) + thin([(462, 235), (522, 185)], INK, 4) + ''.join(thin([(570 + i * 14, 180), (570 + i * 14, 240)], INK, 4) for i in range(4)) + thin([(562, 235), (622, 185)], INK, 4)
out2['sci.how-we-know.fair-tests.L3__expl.7'] = wrap(rect(0, 0, 800, 600, '#e9dcc0', 0) + circ(220, 300, 130, '#8a93b5') + circ(220, 300, 105, '#3a4160')
    + ''.join(ball(220 + dx, 300 + dy) for dx, dy in ((-40, -30), (20, -50), (50, 0), (-20, 10), (10, 40), (-55, 30), (30, -10), (-10, -60), (60, 40))) + ball(400, 470)
    + rect(430, 130, 300, 200, '#ffffff', 6) + tally + thin([(470, 280), (730, 280)], '#8aa0c8', 2) + text(580, 372, 'tally: 9 in, 1 out', 's') + text(220, 500, 'bucket', 's') + text(410, 530, 'missed', 's'))
# bounce heights
out2['sci.how-we-know.fair-tests.L3__expl.8'] = wrap(rect(0, 0, 800, 600, '#e9e2d0', 0) + rect(0, 520, 800, 80, '#b8b09a', 0) + rect(120, 60, 60, 460, '#f4d26a', 3)
    + ''.join(thin([(120, 60 + i * 23), (120 + (26 if i % 5 == 0 else 14), 60 + i * 23)], INK, 2) for i in range(20))
    + ''.join(thin([(190, y), (420, y)], '#5a3a22', 7) for y in (240, 270, 296)) + '<line x1="190" y1="270" x2="520" y2="270" stroke="#d7372b" stroke-width="4" stroke-dasharray="12 8"/>'
    + text(580, 276, 'average', 's') + circ(300, 500, 20, '#d7372b') + text(300, 570, 'ball', 's') + text(150, 40, 'ruler', 's'))
# wasteland, wetland
def grass(x, y, h=60, c='#6fa83f'): return ''.join(thin([(x, y), (x + d, y - h + abs(d) * .4)], c, 4) for d in (-14, -6, 4, 14))
def flower(x, y, c): return thin([(x, y), (x, y - 55)], '#4f8a3a', 4) + ''.join(circ(x + 10 * math.cos(a), y - 58 + 10 * math.sin(a), 7, c) for a in (0, 1.6, 3.2, 4.8)) + circ(x, y - 58, 5, '#f4b942')
def bfly(x, y, c='#f28c28', k=1): return g(el(-10, -6, 12, 8, c, -25) + el(10, -6, 12, 8, c, 25) + el(-8, 6, 8, 6, c, 25) + el(8, 6, 8, 6, c, -25) + el(0, 0, 2.5, 10, INK), x, y, k)
out2['sci.habitats.city-nature.L3__term.21'] = wrap(sky(420) + ground(420, '#cfd28a') + skyline(520, 400, 1.1) + rect(60, 340, 240, 80, '#b8a590', 3) + thin([(60, 340), (110, 320), (150, 340), (200, 322), (240, 340)], '#8f7e6a', 4)
    + ''.join(grass(60 + i * 50 + (i * 17) % 20, 520 + (i % 3) * 20, 80 + (i * 13) % 50) for i in range(15)) + ''.join(flower(x, y, c) for x, y, c in ((200, 520, '#f4b942'), (330, 490, '#ffffff'), (450, 540, '#ffffff'), (540, 500, '#f4b942'), (110, 540, '#ffffff')))
    + bfly(260, 360) + bfly(420, 400, '#f4d03a') + bfly(120, 470, '#5aa6dc') + text(400, 592, 'wasteland', 't'))
def heron(x, y, k=1): return g(thin([(0, 0), (0, 70)], '#c9873a', 5) + el(0, -8, 22, 14, '#ffffff', -20) + thin([(14, -12), (34, -64)], '#ffffff', 9) + thin([(14, -12), (34, -64)], INK, 2) + circ(36, -68, 8, '#ffffff') + poly([(42, -70), (72, -64), (42, -62)], '#f4b942') + dot(38, -70, 2.5), x, y, k)
out2['sci.habitats.city-nature.L3__term.22'] = wrap(sky(250) + skyline(400, 250, 1.0) + rect(0, 250, 800, 350, '#7cc0d8', 0) + ''.join(thin([(x, 330 + k * 60), (x + 50, 324 + k * 60), (x + 100, 330 + k * 60)], '#bfe3f5', 3) for k in range(4) for x in range(20 + 70 * (k % 2), 800, 200))
    + ''.join(thin([(x, 330), (x - 4, 250 + (x % 40))], '#5a8a3a', 5) for x in (60, 80, 100, 700, 720, 740, 760)) + heron(260, 380, 1.4) + heron(520, 400, 1.2) + text(400, 570, 'wetland', 't'))
# ducks V over mountains
out2['sci.habitats.city-nature.L3__term.26'] = wrap(sky(420, '#cfeaf7') + poly([(0, 420), (140, 200), (260, 420)], '#e6eef7') + poly([(140, 200), (170, 255), (150, 245), (130, 262), (110, 248)], '#ffffff') + poly([(200, 420), (360, 140), (520, 420)], '#e6eef7') + poly([(360, 140), (400, 215), (375, 205), (355, 225), (335, 205)], '#ffffff') + poly([(480, 420), (620, 250), (800, 420)], '#e6eef7')
    + rect(0, 420, 800, 180, '#4f9ed0', 0) + ''.join(thin([(x, 80 + 0), (x, 80)]) for x in ()) 
    + ''.join(g(el(0, 0, 22, 9, '#6f5a3a') + circ(20, -3, 7, '#2f6a4a') + poly([(26, -3), (36, 0), (26, 2)], '#f4b942') + el(-6, -10, 18, 6, '#8a7550', -35) + el(-6, 10, 18, 6, '#8a7550', 35), 400 + dx, 100 + dy, 1.2) for dx, dy in ((200, 0), (130, -24), (130, 24), (60, -48), (60, 48), (-10, -72), (-10, 72)) if False)
    + ''.join(g(el(0, 0, 22, 9, '#6f5a3a') + circ(24, -2, 7, '#2f6a4a') + poly([(30, -2), (40, 1), (30, 3)], '#f4b942') + el(-6, -12, 20, 6, '#8a7550', -35) + el(-6, 12, 20, 6, '#8a7550', 35), 300 + dx * 2.6, 180 + dy * 2.2, 1.3) for dx, dy in ((70, 0), (35, -30), (35, 30), (0, -60), (0, 60)))
    + '<path d="M300 175 Q200 190 40 230" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="4 10"/>'
    + ''.join(thin([(x, 470), (x - 3, 430 + (x % 30))], '#5a8a3a', 5) for x in (60, 80, 100, 700, 720)) + text(400, 570, 'migrate', 't'))

out.update(out2)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

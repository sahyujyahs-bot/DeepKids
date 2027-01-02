"""Pictures for Inside plants L4 (opening, cards, steps, flashcards).
python3 app/build/drawings_py/rw_inside_plants_l4.py <out dir>   writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, el, poly, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big

RED, BLUE, GREEN, LEAF, DARK, BROWN, GOLD, ORANGE, GREY = '#d9412b', '#2f6fd0', '#2f8f3a', '#5fae4a', '#3f7d33', '#8b5a2b', '#ffc93c', '#ef8a1d', '#c9ccd6'
WALL, MEM, JELLY, SAP, NUC, CLEAR, WOOD, SOIL, PINK = '#7d9b3f', '#e0527a', '#e9f4d3', '#a9d6f5', '#7d4fb0', '#eef6e6', '#c89a5e', '#a97b4b', '#f4a3b5'
out = {}
def t(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def L(x, y, s, size=26, col=INK): return t(x, y, s, size, col, 'start')
def arr(x1, y1, x2, y2, col=INK, w=6):
    an = math.atan2(y2 - y1, x2 - x1); h = 12 + w * 1.6
    bx, by = x2 - h * math.cos(an), y2 - h * math.sin(an)
    p = [(x2, y2)] + [(bx + s * h * .55 * math.sin(an), by - s * h * .55 * math.cos(an)) for s in (1, -1)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in p)}" fill="{col}"/>'
def G(b, x, y, s=1, rot=0, mirror=False): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if mirror else s} {s})">{b}</g>'
def sun(x, y, r=40): return ''.join(thin(x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a), x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a), '#f0a020', 5) for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r, GOLD)
def moon(x, y, r=36): return f'<path class="o" d="M{x},{y - r} A{r},{r} 0 1 0 {x + r},{y + r * .3} A{r * .8},{r * .8} 0 0 1 {x},{y - r}Z" fill="#f4e9a8"/>'
def sq(x, y, w, h, f, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{op}"/>'
def leaf(x, y, n, rot=0, f=LEAF, fat=.3):  # a leaf from its stalk end at x, y
    return G(path(f'M0,0 Q{n * .45},{-n * fat * 1.6} {n},0 Q{n * .45},{n * fat * 1.6} 0,0 Z', f) + path(f'M0,0 L{n * .85},0', w=2.5) + ''.join(path(f'M{n * k},0 L{n * (k + .13)},{-n * .11} M{n * k},0 L{n * (k + .13)},{n * .11}', w=2) for k in (.25, .45, .62)), x, y, 1, rot)
def pot(x, y, w=150): return poly([(x - w / 2, y), (x + w / 2, y), (x + w * .36, y + 105), (x - w * .36, y + 105)], '#c8683a') + rect(x - w / 2 - 8, y - 14, w + 16, 30, '#d97a48', 6)
def plant(x, y, droop=False, s=1, p=True):
    if droop:
        b = path('M0,0 C0,-90 -4,-150 22,-176 C40,-192 62,-184 70,-160', w=9, col=DARK)
        b += leaf(0, -70, 100, 68, '#8aa84e') + leaf(0, -80, 100, 112, '#8aa84e') + leaf(6, -140, 100, 66, '#8aa84e') + leaf(2, -130, 100, 114, '#8aa84e') + leaf(70, -162, 95, 84, '#8aa84e')
    else:
        b = path('M0,0 L0,-215', w=9, col=DARK) + leaf(0, -70, 115, -22) + leaf(0, -80, 115, 202) + leaf(0, -140, 110, -28) + leaf(0, -150, 110, 208) + leaf(0, -212, 90, -90)
    return G((pot(0, 0) if p else '') + b, x, y, s)
def cell(x, y, w, h, vac=.8, chl=0, nuc=True, wall=10, f=JELLY, wc=WALL):
    b = rect(x, y, w, h, wc, 14) + f'<rect x="{x + wall}" y="{y + wall}" width="{w - 2 * wall}" height="{h - 2 * wall}" rx="10" fill="{f}" stroke="{MEM}" stroke-width="5"/>'
    if vac:
        vw, vh = (w - 2 * wall) * vac, (h - 2 * wall) * vac
        b += f'<rect class="o" x="{x + w / 2 - vw / 2}" y="{y + h / 2 - vh / 2}" width="{vw}" height="{vh}" rx="{min(vw, vh) * .22}" fill="{SAP}"/>'
    if nuc: b += circ(x + w * .17 if vac else x + w / 2, y + h * .2 if vac else y + h / 2, min(w, h) * .1, NUC)
    for k in range(chl):
        a = k * 2 * math.pi / chl + .45
        px = max(-1, min(1, 1.35 * math.cos(a))); py = max(-1, min(1, 1.35 * math.sin(a)))
        b += el(x + w / 2 + px * (w / 2 - wall - 24), y + h / 2 + py * (h / 2 - wall - 18), 17, 10, GREEN, 90 if abs(px) == 1 else 0)
    return b
def guard(open_=True, f=LEAF):  # two guard cells standing up, 160 high, centred on 0,0
    if open_: one, thick = 'M0,-80 C-76,-66 -76,66 0,80 C-30,44 -30,-44 0,-80Z', 'M-3,-72 C-29,-42 -29,42 -3,72'
    else: one, thick = 'M-1,-80 C-46,-70 -46,70 -1,80 Z', 'M-3,-74 L-3,74'
    h = path(one, f) + path(thick, w=8, col=DARK)
    return h + G(h, 0, 0, 1, 0, True)
def wavy(x, y, w, h, cols, rows, f=CLEAR):  # skin cells that fit like a jigsaw
    cw, rh = w / cols, h / rows; b = sq(x, y, w, h, f)
    for r in range(rows + 1):
        d = f'M{x},{y + r * rh}'
        for c in range(cols * 2): d += f' q{cw / 4},{(-13 if c % 2 else 13) if 0 < r < rows else 0} {cw / 2},0'
        b += path(d, w=3.5)
    for r in range(rows):
        for c in range(cols + 1):
            px = x + min(w, max(0, c * cw + (cw / 2 if r % 2 else 0)))
            e = 0 if px in (x, x + w) else 13
            b += path(f'M{px},{y + r * rh} q{e},{rh / 4} 0,{rh / 2} q{-e},{rh / 4} 0,{rh / 2}', w=3.5)
    return b
def slab(x, y, w, holes, top=(), h=150, n=10):  # a leaf cut across
    cw = w / n; b = ''
    for k in range(n): b += rect(x + k * cw, y, cw, 30, CLEAR, 5) + rect(x + k * cw, y + h - 30, cw, 30, CLEAR, 5)
    b += rect(x, y + 30, w, h - 60, '#cfe8b2', 2)
    for k in range(n): b += el(x + (k + .5) * cw, y + 30 + (h - 60) * .28, cw * .36, (h - 60) * .22, LEAF) + el(x + (k + .5) * cw, y + 30 + (h - 60) * .74, cw * .3, (h - 60) * .17, '#8cc56c')
    for px, py in [(p, y + h - 15) for p in holes] + [(p, y + 15) for p in top]:
        b += sq(px - 9, py - 16, 18, 32, '#fff6e0') + el(px - 16, py, 9, 15, GREEN) + el(px + 16, py, 9, 15, GREEN)
    return b
def drop(x, y, s=1, f='#5aa9e6'): return G(f'<path class="o" style="stroke-width:{2.5 / s}" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def mol(x, y, r=17): return dot(x - r * .8, y + r * .75, r * .58, '#fff') + f'<circle class="o" style="stroke-width:2" cx="{x - r * .8}" cy="{y + r * .75}" r="{r * .55}" fill="#fff"/><circle class="o" style="stroke-width:2" cx="{x + r * .8}" cy="{y + r * .75}" r="{r * .55}" fill="#fff"/><circle class="o" style="stroke-width:2" cx="{x}" cy="{y}" r="{r}" fill="#5aa9e6"/>'
def tree(x, y, h, s=1, crown=LEAF):
    w = 34 * s; cs = ((x - 52 * s, y - h * .64, 50 * s), (x + 52 * s, y - h * .64, 50 * s), (x, y - h * .8, 62 * s), (x, y - h * .66, 40 * s))
    return path(f'M{x - w / 2},{y} L{x - w * .36},{y - h * .6} L{x + w * .36},{y - h * .6} L{x + w / 2},{y} Z', WOOD) + ''.join(circ(*c, crown) for c in cs) + ''.join(dot(a, b, q - 2, crown) for a, b, q in cs)
def lens(x, y, r): return circ(x, y, r, '#fffdf5')
def glass(x, y, r=46, rot=45): return G(rect(-7, r, 14, 74, BROWN, 6), x, y, 1, -rot) + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#d6ecf8" opacity=".75"/>' + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="none" style="stroke-width:8"/>'
def tumbler(x, y, w=150, h=190, lvl=.75, f='#cfe8fa'):
    i = 16; wy = y - h * lvl; k = i * (1 - lvl)
    return path(f'M{x - w / 2 + k + 3},{wy} L{x - w / 2 + i + 2},{y - 3} L{x + w / 2 - i - 2},{y - 3} L{x + w / 2 - k - 3},{wy} Z', f, 2, '#8fbfe0') + path(f'M{x - w / 2},{y - h} L{x - w / 2 + i},{y} L{x + w / 2 - i},{y} L{x + w / 2},{y - h}')
def table(y=470, f='#e3c590'): return rect(-10, y, 820, 200, f, 0)
def tag(x, y, s, w=130, size=25): return rect(x - w / 2, y - 24, w, 40, '#fff', 6) + t(x, y + 5, s, size)
def hand(x, y, s=1, rot=0, mirror=False):  # a closed hand, the fingers to the right
    b = path('M-120,-26 L-30,-34 Q20,-44 50,-28 Q66,-18 50,-8 L26,-6 Q66,-4 62,12 Q58,26 24,20 Q50,30 40,42 Q24,52 -20,38 L-120,30 Z', '#b97a50')
    return G(b, x, y, s, rot, mirror)
def paper(x, y, w, h): return rect(x, y, w, h, '#fffdf6', 4)
def pencil(x, y, n=120, rot=-35): return G(rect(0, -9, n, 18, '#f3b53a', 3) + poly([(n, -9), (n + 24, 0), (n, 9)], '#f3dcb0') + poly([(n + 16, -3), (n + 24, 0), (n + 16, 3)], INK) + rect(-16, -9, 16, 18, '#f08ba0', 3), x, y, 1, rot)
def bag(x, y, w=150, h=180, tied=True):
    b = f'<path class="o" d="M{x - 14},{y} C{x - w * .7},{y - h * .25} {x - w * .6},{y - h} {x - w * .3},{y - h} L{x + w * .3},{y - h} C{x + w * .6},{y - h} {x + w * .7},{y - h * .25} {x + 14},{y} Z" fill="#dff0fb" fill-opacity=".45"/>'
    return b + (rect(x - 17, y - 6, 34, 13, RED, 5) + path(f'M{x - 14},{y + 8} L{x - 20},{y + 26} L{x + 20},{y + 26} L{x + 14},{y + 8}', '#dff0fb') if tied else '')
def flower(x, y, n, wet=0, petal='#fff', vein=None):
    b = path(f'M{x},{y} L{x},{y - n}', w=10, col=DARK) + leaf(x, y - n * .45, 60, -35) + leaf(x, y - n * .55, 60, 215)
    for k in range(8):
        a = k * 45
        b += G(path('M0,0 C-22,-20 -20,-62 0,-70 C20,-62 22,-20 0,0Z', petal), x, y - n - 10, 1, a)
    return b + circ(x, y - n - 10, 14, GOLD)
def longcell(x, y, w, h, wall=8, wc=WOOD, f=JELLY, nuc=True): return rect(x, y, w, h, wc, 5) + rect(x + wall, y + wall, w - 2 * wall, h - 2 * wall, f, 5) + (circ(x + w / 2, y + h / 2, 11, NUC) if nuc else '')
def pipe(x, y, w, h, f=SAP): return sq(x, y, w, h, f) + sq(x, y, 13, h, WOOD) + sq(x + w - 13, y, 13, h, WOOD) + ''.join(thin(x + 15, y + k, x + 26, y + k, WOOD, 4) + thin(x + w - 26, y + k, x + w - 15, y + k, WOOD, 4) for k in range(20, int(h) - 5, 26)) + thin(x, y, x, y + h) + thin(x + w, y, x + w, y + h) + thin(x + 13, y, x + 13, y + h, INK, 2) + thin(x + w - 13, y, x + w - 13, y + h, INK, 2)
def sieve(x, y, w, h, n=4, sug=True):
    ch = h / n; b = ''
    for k in range(n):
        b += sq(x, y + k * ch, w, ch, '#fdf0cf')
        if sug: b += ''.join(f'<rect x="{x + 22 + (j * 29) % (w - 46)}" y="{y + k * ch + 16 + (j * 37) % (ch - 36)}" width="12" height="12" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>' for j in range(4))
    for k in range(1, n): b += ''.join(thin(x + 4 + j * (w - 8) / 5, y + k * ch, x + 4 + (j + .6) * (w - 8) / 5, y + k * ch, INK, 7) for j in range(5))
    return b + rect(x, y, w, h, 'none', 4)
def steps(*s): return ''.join(t(x, 560, a, 25) for x, a in s)

# --- opening
out['hook'] = table(500) + plant(210, 395, True) + plant(590, 395) + t(210, 65, 'dry soil', 32) + t(570, 65, 'two hours after water', 32) + arr(345, 300, 445, 300, BLUE, 8) + drop(395, 250, 1.1)
# --- 0 a cell
def zoomcells(x, y, r):
    b = f'<clipPath id="z{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#z{x})">' + sq(x - r, y - r, 2 * r, 2 * r, WALL)
    for i in range(4):
        for j in range(4): b += cell(x - r - 20 + i * 92 + (-30 if j % 2 else 0), y - r - 5 + j * 82, 90, 80, 0, 0, False, 6) + ''.join(dot(x - r - 20 + i * 92 + (-30 if j % 2 else 0) + a, y - r - 5 + j * 82 + c, 8, GREEN) for a, c in ((25, 24), (62, 22), (45, 42), (24, 58), (64, 57)))
    return b + '</g>' + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="none"/>'
out['expl.0'] = leaf(50, 330, 320, -12) + rect(205, 270, 22, 22, 'none', 2) + thin(227, 270, 425, 180) + thin(227, 292, 430, 400) + zoomcells(570, 290, 155) + t(190, 480, 'a hibiscus leaf') + t(570, 490, 'a tiny square of the leaf,') + t(570, 524, 'made hundreds of times bigger') + t(570, 92, 'each box is one living cell', 28)
out['expl.0.0'] = t(400, 60, '1 millimetre, made much bigger', 32) + thin(80, 100, 80, 470) + thin(720, 100, 720, 470) + arr(330, 110, 90, 110) + arr(470, 110, 710, 110) + t(400, 119, '1 mm', 28) + ''.join(cell(80 + k * 160, 170, 160, 80, 0, 0, True, 6, '#f6e9f4', '#b58ab0') for k in range(4)) + t(400, 292, '4 cells of onion skin', 28) + ''.join(cell(80 + k * 32, 360, 32, 40, 0, 0, False, 4, '#a9d68a') for k in range(20)) + t(400, 445, '20 cells of a leaf', 28) + t(400, 545, 'The cells in a plant are not all the same size.', 27)
random.seed(4)
def onion(x, y, w, h):
    b = f'<clipPath id="on"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/></clipPath><g clip-path="url(#on)">' + sq(x, y, w, h, '#f3e3ee')
    for r in range(8):
        px = x - random.randint(20, 140); rh = h / 8
        while px < x + w:
            cw = random.randint(150, 215)
            b += f'<path d="M{px + 10},{y + r * rh} L{px + cw - 8},{y + r * rh} L{px + cw},{y + (r + .5) * rh} L{px + cw - 8},{y + (r + 1) * rh} L{px + 10},{y + (r + 1) * rh} L{px},{y + (r + .5) * rh} Z" fill="#f9eef5" stroke="#8d5b86" stroke-width="4"/>' + dot(px + cw * .3 + random.randint(0, 60), y + (r + .5) * rh, 9, '#8d4f9c')
            px += cw - 8
    return b + '</g>' + rect(x, y, w, h, 'none', 16)
out['expl.0.1'] = onion(60, 40, 680, 440) + t(400, 528, 'Onion skin, about 100 times bigger. Each long box is one cell.', 25) + t(400, 566, 'The dark dot in a cell is the nucleus (see the next card).', 25)
# --- 1 inside a cell
out['expl.1'] = cell(70, 110, 420, 380, .5, 0, False, 20) + circ(135, 175, 34, NUC) + t(280, 308, 'sac of water', 25) + ''.join(thin(a, b, 520, c, INK, 3) + L(530, c + 8, s, 27) for a, b, c, s in ((480, 130, 130, 'wall'), (467, 190, 200, 'membrane'), (425, 250, 275, 'cytoplasm'))) + L(530, 306, '(the clear jelly)', 24) + thin(135, 141, 200, 84) + t(215, 76, 'nucleus', 27) + t(280, 545, 'one plant cell, cut open', 28)
b = cell(130, 90, 540, 370, .55, 0, False, 18)
for p in ((170, 275, 90), (172, 180, 90), (255, 128, 0), (400, 128, 0), (545, 128, 0), (630, 200, 90), (628, 330, 90), (545, 424, 0), (400, 424, 0), (255, 424, 0), (172, 365, 90)): b += el(p[0], p[1], 20, 11, GREEN, p[2])
b += arr(300, 160, 490, 160, RED) + arr(590, 210, 590, 345, RED) + arr(490, 392, 300, 392, RED) + arr(212, 345, 212, 210, RED)
out['expl.1.0'] = b + t(400, 285, 'sac of water', 26) + t(400, 515, 'red arrows: the way the jelly flows', 27) + t(400, 555, 'green: small parts carried along by the jelly', 27)
def helix(x, y, h, a=52):
    p = [(x + a * math.sin(k / 9), x - a * math.sin(k / 9), y + k * 4) for k in range(int(h / 4))]
    b = ''.join(thin(u, v, w, v, GREY, 4) for u, w, v in p[3::5])
    for i, c in ((0, RED), (1, BLUE)): b += f'<polyline points="{" ".join(f"{q[i]:.0f},{q[2]}" for q in p)}" fill="none" stroke="{c}" stroke-width="8"/>'
    return b
out['expl.1.1'] = cell(40, 170, 270, 230, 0, 0, False, 12) + circ(175, 285, 48, NUC) + thin(200, 245, 470, 95) + thin(200, 325, 470, 465) + lens(560, 280, 200) + helix(560, 120, 320) + t(175, 440, 'nucleus (purple)') + t(560, 530, 'DNA, a long twisted ladder') + t(175, 130, 'one cell')
out['term.4'] = cell(110, 90, 580, 370, 0, 0, False, 18) + circ(400, 275, 85, NUC) + t(400, 285, 'nucleus', 30, '#fff') + t(250, 180, 'cytoplasm', 26) + t(400, 520, 'The nucleus holds the instructions of the cell.', 28)
# --- 2 walls
acell = circ(200, 280, 125, PINK) + circ(200, 280, 117, '#fde3e8') + circ(215, 290, 36, NUC)
out['expl.2'] = acell + cell(430, 150, 290, 260, .5, 0, False, 18) + circ(480, 200, 24, NUC) + t(200, 480, 'an animal cell', 30) + t(200, 516, 'membrane, and no wall', 25) + t(575, 480, 'a plant cell', 30) + t(575, 516, 'membrane and a stiff wall', 25) + thin(160, 161, 130, 110) + t(140, 98, 'membrane', 25) + thin(620, 155, 640, 110) + t(645, 98, 'wall', 25) + thin(462, 170, 440, 118) + t(435, 98, 'membrane', 25) + t(215, 360, 'nucleus', 24)
out['expl.2.0'] = rect(70, 130, 260, 260, '#d9a860', 4) + rect(90, 150, 220, 220, '#fff6e0', 2) + rect(93, 153, 214, 214, PINK, 60) + cell(470, 130, 260, 260, .6, 0, False, 20) + t(200, 265, 'balloon', 28) + t(200, 435, 'a balloon blown up', 27) + t(200, 470, 'in a cardboard box', 27) + t(600, 435, 'a plant cell: the membrane', 26) + t(600, 470, 'pressed against the wall', 26) + thin(75, 135, 110, 95) + t(120, 82, 'box', 27) + thin(475, 135, 500, 95) + t(505, 82, 'wall', 27) + thin(690, 148, 680, 95) + t(670, 82, 'membrane', 27)
b = ''.join(cell(400 + i * 110, 110 + j * 100, 112, 102, .55, 0, False, 11) for i in range(3) for j in range(3))
out['expl.2.1'] = G(acell, 0, -10) + b + t(200, 470, 'one animal cell, soft', 27) + t(565, 470, 'plant cells, each in a stiff wall,', 26) + t(565, 505, 'and all the walls glued together', 26)
def brick(x, y, broken):
    b = ''
    for i in range(4):
        for j in range(3):
            g = (14 if not broken else 0); ox = (i * g + (8 if j % 2 else 0) * (not broken)) + (46 if broken and i > 1 else 0)
            b += cell(x + i * 62 + ox, y + j * (58 + g * .7), 60, 56, 0, 0, False, 7, '#ffd9a8', ORANGE)
    return b
def zig(x, y, h): return path(f'M{x},{y} ' + ' '.join(f'l{18 if k % 2 else -18},{h / 6}' for k in range(6)), w=5, col=RED)
out['expl.2.2'] = poly([(70, 90), (185, 70), (176, 110), (190, 145), (70, 135)], ORANGE) + poly([(225, 75), (360, 105), (225, 142), (212, 108)], ORANGE) + path('M460,140 Q590,20 720,140 L690,165 Q590,85 490,165 Z', '#f4a95a') + brick(65, 220, True) + zig(212, 208, 200) + brick(450, 215, False) + t(215, 470, 'raw: cells break open', 27) + t(215, 505, 'along the red line, snap!', 27) + t(590, 470, 'boiled: the glue is soft, and', 27) + t(590, 505, 'whole cells slide apart', 27)
# --- 3 turgor
def ball(x, y, flat):
    return path(f'M{x - 85},{y + 30} C{x - 95},{y - 20} {x - 30},{y - 8} {x},{y - 24} C{x + 40},{y - 44} {x + 95},{y - 10} {x + 85},{y + 30} Q{x},{y + 48} {x - 85},{y + 30}Z', '#e9e2d4') if flat else circ(x, y - 40, 78, '#f6f1e4') + poly([(x + 26 * math.sin(k * 2 * math.pi / 5), y - 40 - 26 * math.cos(k * 2 * math.pi / 5)) for k in range(5)], INK) + ''.join(thin(x + 26 * math.sin(k * 2 * math.pi / 5), y - 40 - 26 * math.cos(k * 2 * math.pi / 5), x + 76 * math.sin(k * 2 * math.pi / 5), y - 40 - 76 * math.cos(k * 2 * math.pi / 5)) for k in range(5))
def slack(x, y, w=190, h=170):
    return path(f'M{x},{y + 8} Q{x + w / 2},{y + 30} {x + w},{y + 4} Q{x + w - 24},{y + h / 2} {x + w - 4},{y + h} Q{x + w / 2},{y + h - 20} {x + 6},{y + h - 6} Q{x + 24},{y + h / 2} {x},{y + 8}Z', WALL) + path(f'M{x + 20},{y + 28} Q{x + w / 2},{y + 46} {x + w - 22},{y + 24} Q{x + w - 36},{y + h / 2} {x + w - 22},{y + h - 18} Q{x + w / 2},{y + h - 34} {x + 24},{y + h - 22} Q{x + 38},{y + h / 2} {x + 20},{y + 28}Z', JELLY, 5, MEM) + el(x + w / 2, y + h / 2 + 4, w * .2, h * .15, SAP)
out['expl.3'] = ball(200, 190, True) + ball(590, 190, False) + slack(105, 300) + cell(495, 295, 190, 170, .86, 0, False, 11) + t(200, 60, 'without air: floppy', 28) + t(590, 60, 'full of air: firm', 28) + t(200, 510, 'a cell short of water: slack', 27) + t(590, 510, 'a cell full of water: firm', 27)
b = cell(60, 110, 300, 290, .84, 0, False, 15)
for x1, y1, x2, y2 in ((210, 215, 210, 150), (210, 300, 210, 362), (165, 257, 100, 257), (255, 257, 322, 257)): b += arr(x1, y1, x2, y2, BLUE, 8)
out['expl.3.0'] = b + slack(440, 115, 300, 280) + thin(590, 258, 620, 88, INK, 3) + t(620, 76, 'the vacuole has shrunk', 26) + thin(170, 138, 190, 88, INK, 3) + t(190, 76, 'full vacuole', 26) + t(210, 455, 'The water presses on the wall', 25) + t(210, 488, '(blue arrows). Firm.', 25) + t(590, 455, 'Nothing presses on the wall.', 25) + t(590, 488, 'Slack.', 25)
b = ''.join(cell(330 + i * 62, 100 + j * 54, 60, 52, .8, 0, False, 6) for i in range(2) for j in range(3))
b += ''.join(G(slack(0, 0), 655 + i * 62, 100 + j * 54, .31) for i in range(2) for j in range(3))
out['expl.3.1'] = table(520) + plant(170, 415) + plant(525, 415, True) + b + t(392, 300, 'firm cells', 26) + t(715, 300, 'slack cells', 26) + t(170, 90, 'enough water', 28) + t(560, 90, 'dry soil', 28)
out['expl.3.2'] = ''.join(cell(50 + i * 105, 130 + j * 92, 105, 92, .84, 0, False, 7) for i in range(3) for j in range(3)) + ''.join(rect(435 + i * 105, 130 + j * 92, 105, 92, '#9a6a38', 10) + rect(464 + i * 105, 158 + j * 92, 47, 36, '#fff6e0', 10) for i in range(3) for j in range(3)) + t(207, 95, 'soft stem', 30) + t(592, 95, 'wood', 30) + t(207, 450, 'thin walls, and water', 26) + t(207, 484, 'pressing from inside', 26) + t(592, 450, 'thick walls with lignin,', 26) + t(592, 484, 'stiff without any water', 26)
# --- 4 cellulose
shirt = path('M-60,-70 L-25,-80 Q0,-60 25,-80 L60,-70 L100,-30 L70,0 L56,-14 L56,90 L-56,90 L-56,-14 L-70,0 L-100,-30 Z', '#f6f4ee')
out['expl.4'] = G(shirt, 140, 240, 1.1) + paper(320, 145, 150, 200) + ''.join(thin(340, 180 + k * 24, 450, 180 + k * 24, GREY, 3) for k in range(6)) + rect(555, 190, 170, 110, BROWN, 10) + el(725, 245, 34, 55, WOOD) + el(725, 245, 20, 34, '#e0bb84') + el(725, 245, 8, 14, WOOD) + t(140, 400, 'cotton shirt', 28) + t(395, 400, 'paper', 28) + t(645, 400, 'wood', 28) + t(400, 490, 'All three are made mostly of plant cell walls.', 29)
def chain(x, y, n, gap=23, r=10): return thin(x, y, x + (n - 1) * gap, y) + ''.join(f'<circle class="o" style="stroke-width:2.5" cx="{x + k * gap}" cy="{y}" r="{r}" fill="#ffe08a"/>' for k in range(n))
b = circ(75, 110, 16, '#ffe08a') + t(75, 165, 'one sugar', 25) + arr(135, 110, 200, 110) + chain(230, 110, 22) + t(470, 165, 'sugars joined into a chain', 25)
b += ''.join(chain(50, 245 + k * 24, 13) for k in range(5)) + t(190, 395, 'chains side by side', 25) + t(190, 428, 'make a thread', 25) + arr(355, 295, 420, 295)
b += ''.join(thin(460, 225 + k * 22, 740, 225 + k * 22, '#d9a93a', 13) for k in range(8)) + ''.join(thin(475 + k * 36, 212, 475 + k * 36, 392, '#b98420', 13) for k in range(8)) + t(600, 430, 'threads laid across', 25) + t(600, 463, 'each other: the wall', 25)
out['expl.4.0'] = b + t(400, 545, 'Not to scale. A real chain has thousands of sugars.', 25)
out['expl.4.1'] = path('M250,560 C250,430 240,380 250,300', w=12, col=BROWN) + leaf(250, 470, 150, -25) + leaf(248, 440, 140, 205) + ''.join(G(path('M0,0 C-30,-30 -30,-100 0,-130 C14,-90 14,-40 0,0', '#a5793f'), 250, 320, 1, a) for a in (-75, -30, 30, 75)) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((205, 240, 48), (295, 240, 48), (250, 200, 52), (250, 265, 50))) + thin(292, 205, 470, 120) + thin(300, 262, 470, 380) + lens(580, 250, 165) + ''.join(path(f'M{450 + k * 6},{170 + k * 24} C{520},{140 + k * 26} {630},{215 + k * 20} {710 - k * 6},{175 + k * 24}', w=7, col='#cfc8b8') for k in range(7)) + t(580, 465, 'fine white fibres, each one', 26) + t(580, 499, 'the wall of one long cell', 26) + t(250, 90, 'cotton on the plant', 27)
# --- 5 chloroplasts
out['expl.5'] = cell(150, 90, 500, 360, .58, 14, False, 16) + t(400, 278, 'vacuole', 28) + t(400, 510, 'The green bodies in the jelly are chloroplasts.', 28) + thin(560, 125, 690, 70, INK, 3) + t(660, 58, 'chloroplast', 27)
out['expl.5.0'] = el(400, 300, 150, 92, GREEN) + ''.join(el(400 + dx, 300 + dy, 30, 9, '#7cc46a') for dx in (-75, 0, 75) for dy in (-30, 0, 30)) + sun(120, 105, 42) + arr(180, 150, 288, 228, '#f0a020', 9) + L(200, 105, 'sunlight') + drop(95, 300) + arr(130, 300, 242, 300, BLUE, 8) + t(95, 355, 'water') + t(125, 450, 'carbon dioxide') + arr(200, 420, 290, 372, RED, 8) + arr(558, 270, 660, 240, ORANGE, 9) + ''.join(rect(675 + k * 30, 205 - (k % 2) * 30, 28, 28, '#fff', 4) for k in range(3)) + t(715, 275, 'sugar') + arr(545, 345, 650, 400, '#3f9fb5', 8) + t(690, 435, 'oxygen') + t(400, 530, 'one chloroplast, made very much bigger', 27)
# --- 6 once bacteria
out['expl.6'] = el(210, 190, 120, 68, GREEN) + ''.join(el(210 + d, 190, 24, 40, '#7cc46a') for d in (-65, 0, 65)) + el(590, 190, 120, 68, '#58b59a') + ''.join(el(590 + d, 190, 24, 40, '#8ed6c0') for d in (-65, 0, 65)) + t(210, 90, 'a chloroplast', 30) + t(590, 90, 'a free green bacterium', 30) + t(400, 335, 'What they both have:', 29) + ''.join(L(210, 385 + k * 42, s, 27) + dot(190, 376 + k * 42, 7) for k, s in enumerate(('some DNA of their own', 'they divide in two', 'they make food from light')))
def big_cell(x, y, r, n): return circ(x, y, r, '#fde9c8') + circ(x - r * .3, y - r * .35, r * .26, NUC) + n
out['expl.6.0'] = big_cell(120, 250, 90, '') + el(232, 180, 26, 15, GREEN, 20) + path('M420,160 A90,90 0 1 0 485,235 Q440,262 432,222 Q428,190 420,160Z', '#fde9c8') + circ(365, 218, 24, NUC) + el(464, 206, 26, 15, GREEN, 30) + big_cell(670, 250, 92, ''.join(el(x, y, 25, 14, GREEN, r) for x, y, r in ((700, 200, 20), (720, 265, -30), (665, 305, 10), (610, 285, 50)))) + arr(232, 290, 290, 290) + arr(512, 290, 565, 290) + ''.join(t(x, 400 + k * 34, s, 24) for x, ss in ((125, ('a large cell and', 'a green bacterium')), (395, ('the large cell', 'takes them in')), (668, ('they live on inside', 'and divide there'))) for k, s in enumerate(ss)) + t(400, 540, 'Very long ago. Drawn from the evidence.', 26)
# --- 7 tissues
b = circ(290, 300, 230, LEAF) + circ(290, 300, 208, '#eef3cf')
b += ''.join(el(290 + 140 * math.sin(a), 300 - 140 * math.cos(a), 20, 36, WOOD, math.degrees(a)) for a in [k * math.pi / 5 for k in range(10)])
out['expl.7'] = b + ''.join(thin(a, c, 560, y, INK, 3) + L(570, y + 2, s, 29) + L(570, y + 34, s2, 24) for a, c, y, s, s2 in ((465, 170, 130, 'skin', 'keeps the water in'), (435, 262, 280, 'pipes', 'water and sugar'), (330, 330, 430, 'packing', 'stores food'))) + t(290, 570, 'a soft stem, cut straight across', 27)
# --- 8 stomata
def skinpatch(x, y, r, id_):
    b = f'<clipPath id="{id_}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{id_})">' + wavy(x - r - 20, y - r, 2 * r + 60, 2 * r, 4, 4)
    for dx, dy, a in ((-70, -60, 20), (50, -80, -30), (-20, 30, 70), (85, 40, 10), (-90, 85, -15)): b += G(guard(True), x + dx, y + dy, .42, a)
    return b + '</g>' + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="none"/>'
out['expl.8'] = leaf(50, 330, 310, -12, '#8cc56c') + rect(205, 272, 20, 20, 'none', 2) + thin(225, 272, 420, 170) + thin(225, 292, 425, 405) + skinpatch(570, 285, 160, 'sp') + t(190, 470, 'the underside') + t(190, 504, 'of a hibiscus leaf') + t(570, 495, 'the skin, made much bigger:', 26) + t(570, 530, 'each green pair has a pore', 25)
out['expl.8.0'] = wavy(60, 60, 680, 420, 4, 3) + circ(400, 270, 128, CLEAR) + G(guard(True), 400, 270, 1.5) + thin(400, 270, 560, 190, INK, 3) + rect(560, 160, 110, 46, '#fff', 6) + t(615, 192, 'pore', 28) + thin(330, 290, 205, 360, INK, 3) + rect(90, 345, 150, 46, '#fff', 6) + t(165, 377, 'guard cell', 26) + thin(470, 300, 560, 385, INK, 3) + rect(540, 370, 150, 46, '#fff', 6) + t(615, 402, 'guard cell', 26) + rect(90, 90, 130, 46, '#fff', 6) + t(155, 122, 'skin cell', 26) + t(400, 530, 'one stoma in the skin of a leaf', 28)
random.seed(7); b = rect(170, 50, 430, 430, CLEAR, 2)
for k in range(200):
    px, py = 170 + (k % 20 + .5) * 21.5 + random.uniform(-5, 5) * .8, 50 + (k // 20 + .5) * 43 + random.uniform(-9, 9)
    b += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="6" ry="9" fill="{GREEN}"/><ellipse cx="{px:.0f}" cy="{py:.0f}" rx="2" ry="6" fill="#fff"/>'
out['expl.8.1'] = b + arr(340, 510, 172, 510) + arr(430, 510, 598, 510) + t(385, 519, '1 mm', 27) + L(620, 250, '200 pores', 28) + t(400, 568, 'one square millimetre, made very big', 27)
out['expl.8.2'] = slab(60, 190, 680, [140, 250, 360, 470, 580, 690], [420], 190) + thin(300, 190, 300, 125, INK, 3) + t(300, 112, 'top: few pores, or none', 27) + thin(470, 395, 470, 440, INK, 3) + t(440, 470, 'underside: many pores', 27) + t(400, 545, 'a leaf cut across, made much bigger', 27)
out['term.20'] = wavy(60, 60, 680, 400, 4, 3) + circ(400, 260, 125, CLEAR) + G(guard(True), 400, 260, 1.45) + t(400, 515, 'The pore in the middle is the stoma.', 28) + t(400, 555, 'The two green cells open and close it.', 26)
# --- 9 guard cells
two = G(guard(False), 200, 260, 1.9) + G(guard(True), 590, 260, 1.9)
out['expl.9'] = two + t(200, 75, 'closed', 32) + t(590, 75, 'open', 32) + t(200, 470, 'the guard cells have', 27) + t(200, 504, 'lost water and are slack', 27) + t(590, 470, 'the guard cells are', 27) + t(590, 504, 'full of water and bent', 27)
out['term.21'] = two + t(200, 75, 'closed', 32) + t(590, 75, 'open', 32) + t(200, 480, 'slack guard cells', 28) + t(590, 480, 'guard cells full of water', 28)
def kin(x, water):
    b = G(guard(water), x, 260, 1.6)
    for s in (-1, 1):
        for dy in (-60, 0, 60):
            b += (drop(x + s * 130, 260 + dy, .7) + arr(x + s * 112, 260 + dy, x + s * (88 - abs(dy) * .25), 260 + dy, BLUE, 5)) if water else (dot(x + s * 120, 260 + dy, 11, PURP) + arr(x + s * 104, 260 + dy, x + s * (66 - abs(dy) * .25), 260 + dy, PURP, 5))
    return b + (''.join(dot(x + s * 42, 260 + dy, 9, PURP) for s in (-1, 1) for dy in (-45, 0, 45)) if water else '')
PURP = '#b03a8a'
out['expl.9.0'] = kin(200, False) + kin(590, True) + t(200, 75, '1. potassium goes in', 28) + t(590, 75, '2. water follows', 28) + dot(70, 481, 11, PURP) + L(92, 490, 'potassium', 26) + drop(465, 480, .7) + L(490, 490, 'water', 26) + t(590, 535, 'The cells fill up and bend.', 26) + t(200, 535, 'The cells are still slack.', 26)
g1 = path('M-30,-150 Q-62,-150 -62,-110 L-62,110 Q-62,150 -30,150 Q0,150 0,110 L0,-110 Q0,-150 -30,-150Z', LEAF) + path('M-3,-120 L-3,120', w=12, col=DARK) + ''.join(thin(-60, k, -2, k, '#fffdf5', 4) for k in range(-110, 120, 22))
g2 = path('M60,-180 C-130,-130 -130,130 60,180 C80,160 76,140 62,132 C-16,70 -16,-70 62,-132 C76,-140 80,-160 60,-180Z', LEAF) + path('M62,-128 C-14,-68 -14,68 62,128', w=12, col=DARK) + ''.join(thin(-82 + abs(k) ** 1.9 * .0033, k * 1.1, 2 + abs(k) ** 1.9 * .0032, k * .88, '#fffdf5', 4) for k in range(-105, 110, 21))
out['expl.9.1'] = G(g1, 200, 270) + G(g2, 560, 270) + t(185, 75, 'slack', 30) + t(540, 65, 'full of water', 30) + thin(197, 330, 260, 380, INK, 3) + L(228, 412, 'thick side,', 25) + L(228, 444, 'faces the pore', 25) + thin(140, 204, 90, 170, INK, 3) + t(70, 130, 'hoops', 26) + t(70, 160, '(white)', 24) + L(612, 260, 'the pore is', 25) + L(612, 292, 'on this side', 25) + t(400, 520, 'The hoops stop the cell from getting fatter, so it gets longer.', 26) + t(400, 556, 'The thick side hardly stretches, so the cell bends.', 26)
b = kin(400, True)
out['term.22'] = b + t(400, 75, 'potassium', 32) + dot(190, 471, 11, PURP) + L(212, 480, 'potassium is inside the guard cells', 27) + drop(190, 518, .7) + L(212, 528, 'water follows, and the pore opens', 27)
# --- 10 leaf skin
def skin10():
    b = wavy(60, 50, 680, 400, 6, 5)
    for x, y, a in ((180, 130, 15), (400, 210, -20), (620, 120, 70), (250, 330, 60), (560, 350, 5)): b += circ(x, y, 41, CLEAR) + G(guard(True), x, y, .5, a)
    return b
out['expl.10'] = lens(400, 285, 250) + f'<clipPath id="ey"><circle cx="400" cy="285" r="246"/></clipPath><g clip-path="url(#ey)">' + G(skin10(), -140, -75, 1.4) + sq(0, 0, 800, 600, '#d9e8a8', .25) + '</g><circle class="o" cx="400" cy="285" r="250" fill="none" style="stroke-width:10"/>' + t(400, 578, 'leaf skin through a microscope, about 100 times bigger', 26)
out['expl.10.0'] = skin10() + thin(400, 245, 400, 490, INK, 3) + t(400, 515, 'two guard cells with a pore between them', 26) + thin(90, 400, 90, 530, INK, 3) + L(70, 558, 'skin cell, clear', 26)
# --- 11 trade
out['expl.11'] = slab(60, 120, 680, [400], (), 210) + arr(330, 470, 385, 350, RED, 9) + arr(415, 350, 470, 470, BLUE, 9) + arr(410, 350, 545, 440, BLUE, 9) + arr(405, 350, 410, 480, BLUE, 9) + t(215, 480, 'carbon dioxide', 28, RED) + t(215, 514, 'goes in', 28, RED) + t(600, 480, 'water vapour', 28, BLUE) + t(600, 514, 'goes out', 28, BLUE) + t(400, 85, 'a leaf cut across, with one pore open', 28)
random.seed(3); b = G(guard(True), 400, 210, 1.7)
pts = []
while len(pts) < 60:
    p = (random.uniform(60, 740), random.uniform(385, 510))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 950 for q in pts) and abs(p[0] - 245) > 30: pts.append(p)
out['expl.11.0'] = b + ''.join(dot(round(x), round(y), 8, BLUE) for x, y in pts) + circ(245, 210, 15, RED) + arr(268, 210, 372, 210, RED, 7) + arr(418, 240, 470, 372, BLUE, 7) + t(165, 150, '1 carbon dioxide', 26, RED) + t(165, 255, 'goes in', 26, RED) + L(530, 290, '200 to 400 water', 26, BLUE) + L(530, 324, 'go out', 26, BLUE) + t(400, 560, 'Each dot is one molecule. Only some of the blue ones are drawn.', 25)
out['expl.11.1'] = ''.join(drop(75 + (k % 20) * 34, 90 + (k // 20) * 62, .72, '#9fd0f2' if k < 95 else '#1f4fa8') for k in range(100)) + drop(110, 440, 1, '#9fd0f2') + L(145, 455, 'go out through the leaves: more than 95', 27) + drop(110, 510, 1, '#1f4fa8') + L(145, 525, 'stay in the plant: fewer than 5', 27)
# --- 12, 13 where the pores are
def side(x, y, n, top, bot, f=LEAF):
    b = el(x, y, n, 20, f)
    for s, on in ((-1, top), (1, bot)):
        if on: b += ''.join(f'<path d="M{x + k * n * .27 - 9},{y + s * (24 + 0) - s * abs(k) * 2.4} a9,9 0 0 {1 if s < 0 else 0} 18,0" fill="{RED}"/>' for k in (-2, -1, 0, 1, 2))
    return b
out['expl.12'] = side(150, 250, 110, 0, 1) + path('M150,500 C150,420 90,330 42,252', w=6, col=DARK) + sq(290, 285, 220, 190, '#a9d6f5') + side(400, 263, 105, 1, 0) + path('M400,283 L400,475', w=6, col=DARK) + G(side(0, 0, 125, 1, 1), 665, 275, 1, -82) + path('M648,400 L645,500', w=6, col=DARK) + ''.join(t(x, 80, a, 29) + t(x, 114, c, 24) for x, a, c in ((150, 'hibiscus', 'pores underneath'), (400, 'lotus, floating', 'pores on top'), (665, 'rice', 'pores on both sides'))) + L(412, 450, 'pond', 25) + dot(215, 546, 10, RED) + L(238, 555, 'red: where most of the pores are', 27)
def cactus(x, y): return rect(x - 38, y - 220, 76, 220, LEAF, 38) + path(f'M{x - 38},{y - 90} L{x - 78},{y - 90} L{x - 78},{y - 150}', w=34, col=INK) + path(f'M{x - 38},{y - 90} L{x - 78},{y - 90} L{x - 78},{y - 150}', w=27, col=LEAF) + ''.join(thin(x + k, y - 195, x + k, y - 12, DARK, 3) for k in (-16, 0, 16))
out['expl.12.0'] = sq(0, 0, 400, 600, '#2b3163') + moon(75, 85) + rect(-10, 450, 820, 170, '#e3c590', 0) + cactus(215, 450) + cactus(600, 450) + sun(725, 90, 38) + arr(340, 270, 262, 300, '#ff8d7a', 8) + arr(340, 350, 262, 370, '#ff8d7a', 8) + t(235, 105, 'pores open', 28, '#fff') + t(235, 142, 'carbon dioxide goes in', 25, '#fff') + t(555, 105, 'pores shut', 28) + t(200, 515, 'night', 30) + t(600, 515, 'day', 30) + t(200, 552, 'she stores the gas', 25) + t(600, 552, 'she makes sugar from it', 25)
def count(x, n, f):
    random.seed(n); b = rect(x, 110, 290, 290, f, 4)
    for k in range(n): b += G(guard(True), x + 42 + (k % 4 if n == 10 else k % 3) * (69 if n == 10 else 100), 165 + (k // (4 if n == 10 else 3)) * 88, .32, random.randint(-40, 40))
    return b
out['expl.13'] = count(70, 10, '#e9dfb8') + count(440, 6, CLEAR) + t(215, 80, 'a leaf picked long ago', 27) + t(585, 80, 'a leaf from 1987', 27) + t(215, 445, '10 pores', 30) + t(585, 445, '6 pores', 30) + t(400, 510, 'The same size of square from the same kind of tree.', 26) + t(400, 548, 'Woodward found about 40 in 100 fewer on the new leaves.', 26)
# --- 14 xylem
b = path('M200,90 L200,500 M600,90 L600,500', w=5) + sq(200, 90, 400, 410, '#e6f0c4')
for x in (300, 365, 430): b += pipe(x, 90, 62, 410) + arr(x + 31, 440, x + 31, 180, BLUE, 7)
out['expl.14'] = b + thin(200, 90, 200, 500, LEAF, 16) + thin(600, 90, 600, 500, LEAF, 16) + thin(490, 200, 640, 200, INK, 3) + L(648, 208, 'xylem', 28) + L(648, 240, 'pipes', 28) + t(95, 300, 'skin', 27) + thin(125, 292, 196, 292, INK, 3) + t(400, 50, 'a stem cut open from top to bottom', 28) + t(400, 560, 'The blue arrows show water going up.', 27)
b = ''.join(longcell(95, 90 + k * 105, 90, 105, 7) for k in range(4)) + ''.join(longcell(355, 90 + k * 105, 90, 105, 19) for k in range(4)) + pipe(615, 90, 90, 420) + arr(660, 470, 660, 150, BLUE, 9) + arr(215, 290, 320, 290) + arr(475, 290, 580, 290)
out['expl.14.0'] = b + t(140, 548, '1. living cells', 26) + t(140, 580, 'in a row', 26) + t(400, 548, '2. they build', 26) + t(400, 580, 'thick walls', 26) + t(660, 548, '3. they die, and', 26) + t(660, 580, 'a pipe is left', 26)
def rootsys(x, y, col='#e6cf9a'): return ''.join(path(f'M{x},{y} Q{x + d * .4},{y + 45} {x + d},{y + 95}', w=8, col=col) for d in (-110, -45, 45, 110))
b = rect(-10, 430, 820, 200, SOIL, 0) + rootsys(330, 430) + path('M330,435 L330,140', w=22, col=DARK) + leaf(330, 300, 190, -22) + leaf(330, 250, 190, 202) + leaf(330, 145, 150, -90)
b += path('M330,430 L330,40 M330,300 L490,235 M330,250 L172,186 M330,430 Q312,475 220,525 M330,430 Q348,475 440,525 M330,430 Q325,480 285,525 M330,430 Q335,480 375,525', w=6, col=BLUE)
b += ''.join(thin(x, y, x + dx, y + dy, '#f6ead0', 3) for x, y, s in ((220, 525, -1), (440, 525, 1)) for dx, dy in ((s * 24, -8), (s * 26, 8), (s * 10, 22), (s * -6, 24), (s * 20, 18)))
out['expl.14.1'] = b + arr(365, 400, 365, 320, BLUE, 7) + thin(440, 255, 590, 190, INK, 3) + L(560, 178, 'vein of a leaf', 27) + thin(338, 380, 560, 350, INK, 3) + L(568, 358, 'xylem in the stem', 27) + thin(462, 532, 560, 510, INK, 3) + L(568, 518, 'root hairs', 27)
# --- 15 pull
out['expl.15'] = rect(-10, 490, 820, 130, SOIL, 0) + tree(360, 490, 430, 1.25) + rootsys(360, 490) + path('M360,490 L360,130 M360,490 Q342,535 250,585 M360,490 Q378,535 470,585', w=7, col='#1f6fe0') + sun(690, 90, 44) + ''.join(arr(x, y, x + dx, y - 62, '#5aa9e6', 6) for x, y, dx in ((268, 130, -30), (400, 75, 18), (470, 150, 34))) + L(520, 215, 'water leaves', 27) + L(520, 249, 'as vapour', 27) + thin(370, 360, 520, 350, INK, 3) + L(528, 345, 'the water in the pipe', 27) + L(528, 379, 'is pulled up', 27) + t(620, 560, 'water comes in', 27, '#fff')
b = sq(60, 60, 680, 400, '#dff0c8') + pipe(95, 60, 84, 400) + ''.join(mol(137, 425 - k * 44) for k in range(8))
pathp = [(137, 100), (185, 92), (233, 110), (281, 135), (329, 165), (372, 200), (410, 240), (440, 284), (462, 330), (478, 378)]
b += sq(60, 430, 680, 30, CLEAR) + thin(60, 430, 740, 430) + thin(60, 460, 740, 460) + sq(462, 424, 44, 42, '#fff6e0') + el(448, 445, 17, 26, GREEN) + el(520, 445, 17, 26, GREEN)
b += ''.join(thin(pathp[k][0], pathp[k][1], pathp[k + 1][0], pathp[k + 1][1], '#9cc4e4', 5) for k in range(9)) + ''.join(mol(x, y) for x, y in pathp) + mol(483, 425) + mol(505, 500) + mol(560, 525) + arr(590, 520, 660, 548, BLUE, 7)
out['expl.15.0'] = b + L(200, 300, 'xylem pipe', 26) + thin(178, 292, 196, 292, INK, 3) + L(500, 260, 'water molecules', 26) + L(500, 293, 'hold on to each other', 26) + t(300, 510, 'open pore', 26) + thin(365, 500, 440, 470, INK, 3) + t(250, 560, 'inside a leaf, not to scale', 25)
def dn(x, n):
    return tree(x, 470, 330, .95) + arr(x, 455, x, 270, BLUE, 16 if n else 5) + ''.join(arr(x + dx, y, x + dx * 1.35, y - 60, '#5aa9e6' if n else '#bfe0ff', 6) for dx, y in (((-62, 170), (0, 130), (62, 170)) if n else ((0, 130),)))
out['expl.15.1'] = sq(400, 0, 400, 600, '#39406f') + rect(-10, 470, 820, 150, SOIL, 0) + dn(200, 1) + dn(600, 0) + sun(75, 85, 34) + moon(725, 80, 30) + t(200, 520, 'day: pores open', 28, '#fff') + t(200, 556, 'strong pull, fast flow', 26, '#fff') + t(600, 520, 'night: most pores shut', 28, '#fff') + t(600, 556, 'weak pull, slow flow', 26, '#fff')
# --- 16 doubts
b = rect(-10, 540, 820, 80, SOIL, 0) + tree(130, 540, 500, 1)
for k, (a, c) in enumerate((('The leaves pull the water up.', 'Dixon and Joly, 1894'), ('Living cells in the stem pump it.', 'Bose, 1923'), ('Several forces work together.', 'Zimmermann, up to 2004'))): b += rect(260, 60 + k * 155, 510, 120, '#fffdf6', 14) + t(515, 112 + k * 155, a, 30) + t(515, 153 + k * 155, c, 26, BLUE)
out['expl.16'] = b
out['expl.16.0'] = rect(-10, 530, 820, 100, SOIL, 0) + tree(560, 530, 470, 1.1) + thin(200, 530, 200, 486, RED, 12) + thin(700, 60, 700, 530, INK, 3) + thin(688, 60, 712, 60, INK, 4) + t(700, 575, '100 metres', 27, '#fff') + t(200, 575, '10 metres', 27, '#fff') + t(200, 405, 'the highest that air can', 26) + t(200, 438, 'push water up a straw', 26)
b = rect(230, 190, 300, 280, '#aeb4c4', 30) + rect(255, 215, 250, 230, '#e8f2f8', 18) + path('M380,150 L380,330', w=12, col=BROWN) + leaf(380, 300, 95, 40) + leaf(380, 290, 95, 140) + leaf(380, 330, 90, 90) + rect(352, 178, 56, 44, INK, 6) + drop(380, 130, .9) + arr(120, 330, 222, 330, RED, 9) + t(105, 380, 'air is', 26) + t(105, 412, 'pressed in', 26)
out['expl.16.1'] = b + thin(400, 125, 540, 100, INK, 3) + L(548, 95, 'water shows here,', 26) + L(548, 128, 'at the cut end', 26) + thin(530, 260, 575, 250, INK, 3) + L(583, 258, 'strong metal box', 26) + thin(440, 365, 575, 365, INK, 3) + L(583, 373, 'leafy twig', 26) + t(400, 545, 'the harder the pull was, the more air is needed', 27)
# --- 17 root pressure
b = path('M-10,600 L-10,330 Q140,200 330,190 Q560,190 810,350 L810,600 Z', LEAF) + ''.join(path(f'M400,600 Q{400 + (x - 400) * .6},{420} {x},{y}', w=4, col=DARK) for x, y in ((60, 275), (200, 217), (340, 190), (480, 200), (620, 245), (735, 305)))
out['expl.17'] = b + ''.join(drop(x, y - 22, 1.15, '#cdeafc') for x, y in ((60, 275), (200, 217), (340, 192), (480, 200), (620, 245), (735, 305))) + t(400, 80, 'early morning, at the edge of a leaf', 29) + t(400, 118, 'the drops are always at the same spots', 26)
b = sq(0, 0, 800, 400, '#39406f') + moon(90, 90) + rect(-10, 400, 820, 220, SOIL, 0) + rootsys(400, 400) + path('M400,400 L400,190', w=18, col='#6fbf5a') + leaf(400, 300, 170, -18) + leaf(400, 270, 170, 198) + leaf(400, 195, 130, -90) + drop(566, 262, .9) + drop(234, 232, .9) + drop(400, 80, .9) + arr(400, 385, 400, 225, '#1f6fe0', 9)
out['expl.17.0'] = b + ''.join(dot(x, y, 8, PURP) for x, y in ((250, 520), (275, 545), (520, 548), (555, 515), (350, 530), (455, 525))) + drop(300, 510, .7) + drop(495, 500, .7) + L(600, 255, 'a drop is', 26, '#fff') + L(600, 288, 'pushed out', 26, '#fff') + L(590, 470, 'water and', 26, '#fff') + L(590, 503, 'minerals', 26, '#fff') + L(590, 536, 'go in', 26, '#fff') + L(420, 360, 'push from below', 26, '#fff')
# --- 18 embolism
b = ''.join(pipe(x, 70, 130, 400) for x in (110, 330, 550)) + el(395, 270, 48, 130, '#fffdf5')
for y in (110, 430): b += ''.join(sq(x - 1, y - 16, 92, 32, SAP) + ''.join(thin(x + 45 - 5 + j * 10, y - 16, x + 45 - 5 + j * 10, y + 16, INK, 2) for j in range(2)) + ''.join(thin(x + 38, y - 10 + j * 10, x + 52, y - 10 + j * 10, INK, 2) for j in range(3)) + thin(x, y - 16, x + 90, y - 16) + thin(x, y + 16, x + 90, y + 16) for x in (240, 460))
b += arr(175, 440, 175, 110, BLUE, 8) + arr(615, 440, 615, 110, BLUE, 8) + t(395, 265, 'bubble', 27)
out['expl.18'] = b + t(175, 515, 'water goes up', 26) + t(395, 515, 'blocked', 26) + t(615, 515, 'water goes up', 26) + t(400, 560, 'The mesh between the pipes lets water through, but no bubbles.', 25)
# --- 19 phloem
b = rect(-10, 490, 820, 130, SOIL, 0) + rootsys(330, 490) + tree(330, 490, 430, 1.35) + path('M330,200 L330,490', w=1) + arr(330, 260, 330, 470, ORANGE, 10) + path('M420,240 L470,300', w=5, col=DARK) + el(478, 335, 27, 36, '#f6b13a', 15) + arr(345, 262, 440, 320, ORANGE, 8) + arr(325, 480, 245, 575, ORANGE, 7) + arr(335, 480, 415, 575, ORANGE, 7) + arr(345, 180, 375, 95, ORANGE, 7)
out['expl.19'] = b + L(520, 345, 'to a mango', 26) + L(520, 110, 'up to new buds', 26) + L(520, 470, 'down to the roots', 26) + thin(345, 440, 512, 462, INK, 3) + thin(385, 105, 512, 103, INK, 3) + L(30, 38, 'orange: where sugar goes', 27)
b = pipe(130, 70, 130, 390) + arr(195, 420, 195, 120, BLUE, 9) + sieve(500, 70, 130, 390) + ''.join(el(652, 120 + k * 97, 20, 40, '#dff0c8') + dot(652, 120 + k * 97, 9, NUC) for k in range(4))
out['expl.19.0'] = b + t(195, 45, 'xylem', 30) + t(565, 45, 'phloem', 30) + t(195, 505, 'dead walls, an open tube', 26) + t(195, 540, 'water goes up', 26) + t(565, 505, 'living cells', 26) + t(565, 540, 'sugar goes up or down', 26) + thin(500, 168, 430, 190, INK, 3) + t(375, 200, 'wall with', 25) + t(375, 230, 'holes', 25) + rect(360, 345, 14, 14, '#fff', 2, f'style="stroke:{ORANGE}"') + L(384, 360, 'sugar', 25)
b = sq(280, 60, 200, 420, WOOD) + sq(240, 60, 40, 150, BROWN) + sq(480, 60, 40, 150, BROWN) + sq(240, 300, 40, 180, BROWN) + sq(480, 300, 40, 180, BROWN) + path('M240,60 L240,210 L280,210 L280,300 L240,300 L240,480 M520,60 L520,210 L480,210 L480,300 L520,300 L520,480')
out['expl.19.1'] = b + arr(340, 460, 340, 90, BLUE, 10) + arr(420, 460, 420, 90, BLUE, 10) + arr(260, 75, 260, 200, ORANGE, 8) + arr(500, 75, 500, 200, ORANGE, 8) + thin(520, 130, 580, 130, INK, 3) + L(588, 120, 'sugar in the bark', 25) + L(588, 152, 'stops here', 25) + thin(484, 255, 580, 255, INK, 3) + L(588, 263, 'bark cut off', 25) + thin(425, 380, 580, 380, INK, 3) + L(588, 370, 'water still goes', 25) + L(588, 402, 'up in the wood', 25) + t(140, 400, 'no sugar', 25) + t(140, 432, 'gets here', 25) + thin(195, 405, 238, 405, INK, 3) + t(380, 545, 'a tree trunk, cut open from top to bottom', 27)
b = sieve(330, 90, 110, 400, 4, False) + ''.join(f'<rect x="{345 + (j * 31) % 76}" y="{105 + j * 15}" width="12" height="12" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>' for j in range(12)) + ''.join(f'<rect x="{350 + (j * 31) % 70}" y="{330 + j * 45}" width="12" height="12" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>' for j in range(3))
b += arr(200, 130, 322, 130, ORANGE, 8) + arr(200, 180, 322, 180, BLUE, 8) + arr(445, 410, 560, 410, ORANGE, 8) + arr(445, 460, 560, 460, BLUE, 8) + arr(385, 290, 385, 395, INK, 9)
out['expl.19.2'] = b + t(125, 139, 'sugar in', 27) + t(125, 189, 'water in', 27) + L(570, 419, 'sugar out', 27) + L(570, 469, 'water out', 27) + L(460, 150, 'high pressure', 28, RED) + L(150, 440, 'low pressure', 28, BLUE) + t(385, 65, 'a leaf', 29) + t(385, 530, 'a root', 29)
# --- 20 many or one
def joined(x, y, w, h, n, ch=3, gap=26):
    b = ''.join(cell(x + k * (w + gap), y, w, h, .45, 0, False, 1, JELLY) + circ(x + k * (w + gap) + w * .2, y + h * .18, 15, NUC) for k in range(n))
    for k in range(n - 1):
        px = x + k * (w + gap) + w
        b += rect(px - 3, y, gap + 6, h, WALL, 2) + ''.join(sq(px - 8, y + h * (j + 1) / (ch + 1) - 7, gap + 16, 14, JELLY) + thin(px - 6, y + h * (j + 1) / (ch + 1) - 7, px + gap + 6, y + h * (j + 1) / (ch + 1) - 7, MEM, 3) + thin(px - 6, y + h * (j + 1) / (ch + 1) + 7, px + gap + 6, y + h * (j + 1) / (ch + 1) + 7, MEM, 3) for j in range(ch))
    return b
out['expl.20'] = rect(60, 90, 680, 360, WALL, 16) + joined(80, 110, 290, 320, 2, 4, 60) + thin(400, 176, 400, 60, INK, 3) + t(400, 48, 'fine channels full of jelly, through the wall', 27) + thin(412, 400, 440, 490, INK, 3) + t(440, 515, 'the wall between the cells', 27) + t(400, 560, 'The channels are drawn much too wide, so that you can see them.', 24)
out['expl.20.0'] = rect(40, 170, 720, 200, WALL, 14) + joined(54, 184, 152, 172, 4, 3, 28) + arr(100, 430, 700, 430, MEM, 8) + t(400, 480, 'You could go this way through the jelly', 28) + t(400, 515, 'without crossing a membrane.', 28) + t(400, 110, 'four cells, and their jelly is joined', 28)
b = ''.join(cell(60 + i * 104, 120 + j * 100, 94, 90, .45, 0, True, 9) for i in range(3) for j in range(3))
b += rect(450, 120, 300, 290, JELLY, 24) + f'<rect x="450" y="120" width="300" height="290" rx="24" fill="none" stroke="{WALL}" stroke-width="14"/>' + ''.join(thin(450 + 100 * i, 126 + j * 97 + 6, 450 + 100 * i, 126 + j * 97 + 36, WALL, 10) + thin(450 + 100 * i, 126 + j * 97 + 62, 450 + 100 * i, 126 + j * 97 + 92, WALL, 10) for i in (1, 2) for j in range(3)) + ''.join(thin(456 + i * 100 + 2, 120 + 97 * j, 456 + i * 100 + 32, 120 + 97 * j, WALL, 10) + thin(456 + i * 100 + 62, 120 + 97 * j, 456 + i * 100 + 90, 120 + 97 * j, WALL, 10) for i in range(3) for j in (1, 2)) + ''.join(circ(500 + i * 100, 168 + j * 97, 14, NUC) for i in range(3) for j in range(3))
out['expl.20.1'] = b + t(212, 470, 'a crowd of cells', 30) + t(600, 470, 'one body with rooms', 30) + t(212, 506, 'each has all their own parts', 25) + t(600, 506, 'and the doors are open', 25)
b = rect(-10, 470, 820, 150, '#e3d2a0', 0) + sq(0, 0, 800, 470, '#cfe9f2') + path('M50,450 C200,430 400,450 590,436', w=17, col=DARK)
for x, h, s in ((110, 260, 1), (250, 320, 1), (390, 290, 1), (520, 220, 1)):
    b += path(f'M{x},445 L{x},{445 - h}', w=10, col=GREEN) + ''.join(path(f'M{x},{445 - k} q{d * 30},-4 {d * 46},-30', w=11, col=LEAF) for k in range(50, h, 32) for d in (-1, 1))
b += ''.join(path(f'M{x},455 q-8,30 -22,60 M{x},455 q4,34 2,70 M{x},455 q12,30 26,54', w=4, col='#8a7a44') for x in (90, 220, 350, 480))
out['expl.20.2'] = b + t(400, 60, 'Caulerpa: all of this is one single cell', 30) + ''.join(thin(a, c, 625, y, INK, 3) + L(633, y + 8, q, 26) for a, c, y, q in ((572, 330, 300, 'like leaves'), (580, 436, 410, 'like a stem'), (512, 500, 520, 'like roots')))
# --- 21 growing
b = path('M240,40 L240,390 Q250,520 330,545 Q410,520 420,390 L420,40', '#f3e6c4')
for r, (y, h) in enumerate(((50, 100), (152, 85), (239, 62), (303, 42))): b += ''.join(cell(250 + c * 40, y, 40, h, 0, 0, False, 5, '#f9f2dc', '#c9b06a') for c in range(4))
b += ''.join(cell(262 + c * 27 + (r % 2) * 3, 352 + r * 25, 27, 25, 0, 0, False, 4, '#f6b6c6', '#b03a5a') for r in range(5) for c in range(5) if not (r == 4 and c in (0, 4)))
b += path('M244,440 Q262,560 330,565 Q398,560 416,440 Q398,530 330,532 Q262,530 244,440Z', WOOD) + ''.join(path(f'M{x},{y} q{s * 50},-8 {s * 110},{d}', w=7, col='#e0cf98') for y, d in ((75, -12), (115, 10), (170, -6)) for x, s in ((240, -1), (420, 1)))
out['expl.21'] = b + L(545, 80, 'root hairs', 27) + thin(420, 255, 540, 245, INK, 3) + L(548, 252, 'cells stretching', 27) + thin(398, 410, 540, 405, INK, 3) + L(548, 400, 'small cells that', 27) + L(548, 434, 'keep dividing', 27) + thin(390, 535, 540, 530, INK, 3) + L(548, 538, 'cap over the tip', 25) + t(110, 400, 'the tip', 27) + t(110, 434, 'of a root', 27)
def nail(x, y): return rect(x, y - 5, 40, 10, GREY, 2) + rect(x + 36, y - 13, 8, 26, GREY, 2)
out['expl.21.0'] = rect(-10, 480, 820, 140, SOIL, 0) + tree(200, 480, 260, .7) + nail(208, 385) + tree(560, 480, 420, 1.5) + nail(578, 385) + dashed([(255, 385), (560, 385)]) + t(200, 530, 'now', 30, '#fff') + t(560, 530, 'ten years later', 30, '#fff') + t(390, 360, 'same height', 27)
out['expl.22'] = el(95, 250, 58, 58, ORANGE) + el(95, 250, 30, 30, '#f9b867') + path('M270,170 L270,230 L225,330 Q222,345 240,345 L350,345 Q368,345 365,330 L320,230 L320,170', '#dff0fb') + ''.join(circ(x, y, 9, '#f9c98a') for x, y in ((262, 322), (280, 312), (296, 325), (318, 318), (288, 330))) + circ(480, 260, 32, '#f9c98a') + path('M480,290 q-6,30 4,60', w=7, col='#e6cf9a') + path('M480,230 q-4,-24 -14,-44 M480,230 q6,-24 20,-40', w=6, col=LEAF) + poly([(655, 240), (725, 240), (690, 400)], ORANGE) + ''.join(path(f'M690,240 Q{690 + d * .4},170 {690 + d},{110 + abs(d) * .5}', w=8, col=LEAF) for d in (-60, -25, 0, 25, 60)) + arr(165, 250, 210, 250) + arr(375, 250, 430, 250) + arr(525, 250, 630, 250) + ''.join(t(x, 440 + k * 33, s, 25) for x, ss in ((95, ('a slice', 'of carrot')), (295, ('cells in a', 'liquid with food')), (485, ('a root and', 'a shoot grow')), (690, ('a whole', 'carrot plant'))) for k, s in enumerate(ss))
# --- 23 deciding
out['expl.23'] = G(guard(True), 400, 290, 1.3) + sun(110, 110, 38) + arr(165, 145, 300, 225, '#f0a020', 8) + L(185, 90, 'light', 28) + arr(640, 145, 500, 225, '#8a8fa6', 8) + t(660, 120, 'dry air', 28) + arr(165, 440, 300, 360, BROWN, 8) + t(150, 480, 'a signal from', 27) + t(150, 514, 'the dry roots', 27) + arr(640, 440, 500, 360, RED, 8) + t(655, 480, 'carbon dioxide', 27) + t(655, 514, 'inside the leaf', 27) + t(400, 560, 'How far will the pore open?', 29)

# --- flashcards
def coriander(x, limp):
    b = tumbler(x, 480, 130, 150, .6)
    for d in (-44, -22, 0, 22, 44):
        b2 = path(f'M{x + d * .5},460 Q{x + d * .7},300 {x + d * 1.5},200', w=6, col=DARK) if not limp else path(f'M{x + d * .5},460 C{x + d * .6},300 {x + d * 1.6},250 {x + d * 3 + (18 if d >= 0 else -18)},{400 - abs(d) * .5}', w=6, col='#7f9146')
        ex, ey = (x + d * 1.5, 200) if not limp else (x + d * 3 + (18 if d >= 0 else -18), 400 - abs(d) * .5)
        b += b2 + ''.join(circ(ex + a, ey + c, 15, LEAF if not limp else '#9aab55') for a, c in ((-14, 0), (14, 0), (0, -16 if not limp else 14)))
    return b
out['term.13'] = table(480) + coriander(210, False) + coriander(590, True) + t(210, 100, 'fresh', 30) + t(590, 100, 'wilting', 30) + t(400, 560, 'When cells lose water, the stalks droop.', 28)
out['term.24'] = rect(250, 380, 260, 120, GREY, 12) + rect(235, 365, 290, 24, '#9aa0b0', 6) + rect(225, 500, 310, 40, INK, 6) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((330, 180, 36), (380, 150, 44), (435, 180, 38), (380, 200, 36))) + thin(440, 180 + 0, 570, 150, INK, 3) + L(578, 145, 'white cloud:', 26) + L(578, 177, 'tiny drops', 26) + thin(430, 325, 570, 320, INK, 3) + L(578, 315, 'just above the pan:', 24) + L(578, 347, 'vapour, a gas', 26) + L(578, 379, 'you can’t see', 26) + t(130, 450, 'hot water', 26)
out['term.34'] = path('M290,60 L290,360 Q300,500 400,520 Q500,500 510,360 L510,60', '#f3e6c4') + ''.join(cell(315 + c * 34, 330 + r * 32, 34, 32, 0, 0, False, 5, '#f6b6c6', '#b03a5a') for r in range(4) for c in range(5)) + path('M293,410 Q310,545 400,552 Q490,545 507,410 Q490,505 400,508 Q310,505 293,410Z', WOOD) + thin(486, 385, 560, 350, INK, 3) + L(568, 345, 'meristem: cells', 26) + L(568, 378, 'that keep dividing', 26) + thin(300, 490, 215, 500, INK, 3) + t(140, 508, 'root cap', 26) + t(400, 40, 'the tip of a root, cut open', 27)
out['term.36'] = circ(290, 300, 220, BROWN) + circ(290, 300, 188, '#f2c98a') + circ(290, 300, 160, GREEN) + circ(290, 300, 146, '#e3b677') + circ(290, 300, 100, '#e3b677') + circ(290, 300, 55, '#e3b677') + ''.join(thin(a, c, 560, y, INK, 3) + L(568, y + 9, s, 26) for a, c, y, s in ((460, 175, 130, 'bark'), (455, 240, 220, 'phloem'), (442, 300, 310, 'cambium (green)'), (385, 350, 400, 'xylem, the wood'))) + t(290, 570, 'a tree trunk, cut across', 27)

# --- steps
def rowleaf(x, y, s, lab=True): return leaf(x, y, 130, 90) + path(f'M{x},{y} l0,-30', w=6, col=DARK) + (tag(x, y + 175, s, 150) if lab else '')
NAMES = ('bare', 'top', 'underside', 'both')
out['setup.e1.0'] = ''.join(rowleaf(115 + k * 190, 190, n) for k, n in enumerate(NAMES)) + ''.join(t(x, 440, s, 25) for x, s in ((115, 'no jelly'), (305, 'jelly on top'), (495, 'jelly below'), (685, 'both sides'))) + t(400, 90, 'Which one will stay fresh the longest?', 32) + t(400, 530, '?', 60)
out['setup.e1.1'] = ''.join(leaf(70 + k % 2 * 380, 180 + k // 2 * 240, 190, 0) + path(f'M{70 + k % 2 * 380},{180 + k // 2 * 240} l-48,0', w=7, col=DARK) + tag(190 + k % 2 * 380, 270 + k // 2 * 240, n, 160) for k, n in enumerate(NAMES)) + t(400, 60, 'same plant, same size', 30) + thin(24, 205, 68, 205, RED, 5) + L(20, 236, '2 cm', 24, RED)
def edge(y, top, bot, n):
    b = rect(250, y, 380, 18, LEAF, 9) + path(f'M250,{y + 9} L180,{y + 9}', w=8, col=DARK) + circ(176, y + 9, 13, GOLD)
    return b + (rect(262, y - 14, 356, 13, GOLD, 6) if top else '') + (rect(262, y + 19, 356, 13, GOLD, 6) if bot else '') + t(90, y + 18, n, 28) + L(650, y + 18, {(0, 0): 'none', (1, 0): 'on top', (0, 1): 'below', (1, 1): 'on both'}[(top, bot)], 26)
out['setup.e1.2'] = ''.join(edge(120 + k * 105, a, c, n) for k, (a, c, n) in enumerate(((0, 0, 'bare'), (1, 0, 'top'), (0, 1, 'underside'), (1, 1, 'both')))) + t(400, 55, 'the leaves, seen from the edge', 30) + circ(190, 530, 13, GOLD) + L(215, 539, 'yellow: jelly (also on every stalk end)', 27)
out['setup.e1.3'] = rect(-10, 560, 820, 60, '#e3c590', 0) + G(rect(-10, 0, 20, 330, BROWN, 4) + rect(-70, 170, 80, 16, BROWN, 4) + rect(-70, 180, 16, 150, BROWN, 4), 85, 230) + G(rect(-10, 0, 20, 330, BROWN, 4) + rect(-10, 170, 80, 16, BROWN, 4) + rect(54, 180, 16, 150, BROWN, 4), 715, 230) + thin(85, 245, 715, 245, INK, 4) + ''.join(G(leaf(0, 30, 125, 90) + path('M0,30 L0,0', w=6, col=DARK) + rect(-14, -8, 28, 18, '#f0c27a', 2), 175 + k * 150, 245) + tag(175 + k * 150, 440, n, 138, 24) for k, n in enumerate(NAMES)) + t(400, 90, 'away from direct sun', 30) + t(400, 130, 'no leaf touches another', 27)
def score(x, k):
    if k == 0: b = leaf(x - 75, 230, 150, 0)
    elif k == 1: b = path(f'M{x - 75},235 Q{x - 10},165 {x + 75},255 Q{x},275 {x - 75},235Z', LEAF) + path(f'M{x - 75},235 Q{x},215 {x + 60},248', w=2.5)
    elif k == 2: b = path(f'M{x - 65},200 C{x - 10},150 {x + 50},210 {x + 52},330 C{x},320 {x - 15},250 {x - 65},200Z', '#8aa84e') + path(f'M{x - 65},200 C{x},205 {x + 30},250 {x + 46},315', w=2.5)
    else: b = path(f'M{x - 55},260 C{x - 60},180 {x + 20},170 {x + 45},215 C{x + 70},270 {x + 10},300 {x - 5},262 C{x - 12},235 {x + 20},225 {x + 24},248 C{x + 10},205 {x - 30},215 {x - 25},262 Z', '#a98a4a') + path(f'M{x - 55},260 l-22,16', w=5, col=BROWN)
    return b
out['setup.e1.4'] = ''.join(score(110 + k * 193, k) + circ(110 + k * 193, 420, 36, '#fff') + t(110 + k * 193, 433, str(k), 38) + t(110 + k * 193, 500, s, 25) for k, s in enumerate(('fresh and flat', 'a little soft', 'limp', 'curled and dry'))) + t(400, 80, 'How to score a leaf', 32)
b = paper(60, 60, 680, 470)
for k in range(6): b += thin(60, 60 + k * 94 if k < 5 else 530, 740, 60 + k * 94 if k < 5 else 530, INK, 3)
for k in range(1, 5): b += thin(60 + 136 * k, 60, 60 + 136 * k, 530, INK, 3)
out['setup.e1.5'] = b + ''.join(t(128 + 136 * k, 118, s, 25) for k, s in enumerate(('Day',) + NAMES)) + ''.join(t(128, 212 + 94 * k, str(k + 1), 30) for k in range(4)) + t(400, 575, 'one score in each box', 27)
out['setup.e1.6'] = paper(70, 110, 290, 330) + G(leaf(0, 30, 200, 90, '#fffdf6') + path('M0,30 L0,0', w=5), 215, 160) + t(215, 420, 'Day 1', 26) + thin(470, 130, 740, 130, INK, 4) + path('M605,130 L605,175', w=6, col=DARK) + rect(590, 122, 30, 18, '#f0c27a', 2) + rect(510, 180, 190, 210, '#eef0f4', 14) + t(605, 310, '?', 80) + arr(375, 280, 490, 280) + arr(490, 300, 375, 300) + t(215, 490, 'your drawing', 28) + t(605, 490, 'the leaf today', 28)
strip = lambda x, y, n=170, rot=0: G(rect(-n / 2, -14, n, 28, '#f3e2a4', 5), x, y, 1, rot)
out['setup.a1.0'] = rect(80, 250, 640, 260, WOOD, 16) + ''.join(strip(235 + (k % 2) * 250, 340 + (k // 2) * 90, 210) for k in range(4)) + arr(195, 300, 133, 300, INK, 5) + arr(275, 300, 337, 300, INK, 5) + t(235, 309, '5 cm', 25) + L(606, 349, 'half', 24) + L(606, 377, 'a cm', 24) + el(210, 140, 95, 62, '#c9a368') + dot(180, 125, 4, BROWN) + dot(235, 155, 4, BROWN) + dot(215, 110, 4, BROWN) + L(330, 150, 'a grown-up cuts', 29) + L(330, 188, 'four strips from one potato', 27)
def heap(x, y): return path(f'M{x - 32},{y} Q{x},{y - 34} {x + 32},{y} Z', '#fff') + path(f'M{x - 36},{y} Q{x},{y + 28} {x + 36},{y} Z', GREY) + rect(x + 32, y - 2, 62, 9, GREY, 4)
out['setup.a1.1'] = table(440) + tumbler(190, 440, 170, 230) + tumbler(480, 440, 170, 230) + ''.join(strip(x, 370, 120, 90) for x in (165, 215, 455, 505)) + tag(190, 480, 'plain', 120) + tag(480, 480, 'salty', 120) + ''.join(heap(650, 260 + k * 70) for k in range(3)) + t(680, 180, '3 heaped spoons', 25) + t(680, 212, 'of salt', 25) + t(400, 90, 'Wait 30 minutes.', 32) + t(335, 560, 'two strips in each, under the water', 27)
out['setup.a1.2'] = strip(400, 270, 300) + hand(235, 275) + hand(565, 275, 1, 0, True) + path('M250,210 Q400,110 550,210', w=5, col=RED) + arr(262, 200, 240, 222, RED, 5) + arr(538, 200, 560, 222, RED, 5) + t(400, 105, 'bend a little, both ends down', 28) + t(400, 420, 'Is it stiff, or does it bend easily?', 30)
def balloon(x, y, n=560, rot=0): return G(path(f'M{-n / 2},-10 L{-n / 2 + 40},-32 L{n / 2 - 40},-32 Q{n / 2},-32 {n / 2},0 Q{n / 2},32 {n / 2 - 40},32 L{-n / 2 + 40},32 L{-n / 2},10 Z', '#ef7d98') + rect(-n / 2 - 14, -14, 14, 28, '#d95f7e', 4), x, y, 1, rot)
tape = lambda x, y, n=470, rot=0: G(f'<rect class="o" x="{-n / 2}" y="-9" width="{n}" height="18" fill="#f6e3a8"/>', x, y, 1, rot)
out['setup.a2.0'] = table(400) + balloon(400, 330) + tape(410, 348) + thin(410, 360, 410, 440, INK, 3) + t(410, 470, 'tape along one side', 29) + t(400, 230, 'a long balloon with no air in it', 29) + t(112, 275, 'neck', 26) + t(690, 275, 'tip', 26)
out['setup.a2.1'] = balloon(400, 190, 560) + tape(410, 210) + balloon(400, 360, 560) + tape(410, 340) + t(400, 90, 'the two balloons before they are blown up', 28) + t(400, 283, 'tape faces tape', 27) + t(400, 470, 'When they are full of air, press the ends together.', 27) + t(400, 510, 'What do you see between them?', 29)
out['setup.a2.2'] = paper(70, 90, 660, 400) + rect(100, 130, 285, 290, '#fff', 8) + rect(415, 130, 285, 290, '#fff', 8) + t(242, 460, 'full of water', 27) + t(557, 460, 'lost their water', 27) + pencil(560, 560, 130, -40)
out['setup.a3.0'] = table(470) + tumbler(230, 470, 150, 170, .6) + flower(230, 440, 230) + flower(560, 440, 230) + f'<g opacity=".86">{path("M494,380 L500,467 L620,467 L626,380 Z", "#b3303c")}</g>' + tumbler(560, 470, 150, 170, 0) + t(230, 520, 'plain water', 27) + t(560, 520, 'coloured water', 27) + t(395, 70, 'Cut 1 cm off both stalks first (a grown-up).', 27) + t(395, 565, 'Leave them for a night.', 28)
out['setup.a3.1'] = paper(60, 80, 680, 380) + flower(230, 430, 220, petal='#f4f4f4') + flower(540, 430, 220, petal='#f4f4f4') + glass(560, 200, 78) + t(230, 500, 'plain water', 27) + t(540, 500, 'coloured water', 27) + t(400, 550, 'Where is the colour now?', 30)
out['setup.a3.2'] = rect(50, 130, 400, 180, WOOD, 14) + path('M80,220 L420,220', w=36, col=INK) + path('M80,220 L420,220', w=30, col=LEAF) + dashed([(210, 170), (210, 270)], RED, 6) + t(250, 105, 'a grown-up cuts here', 27, RED) + el(620, 400, 130, 60, '#fff') + el(620, 395, 42, 20, '#dfeecb') + glass(620, 300, 70, 45) + t(300, 420, 'Look at the cut side', 28) + t(300, 456, 'of the thin slice.', 28) + t(620, 510, 'the slice on a plate', 26)
win = rect(60, 50, 320, 380, '#dff2fb', 4) + thin(220, 50, 220, 430, WOOD, 10) + thin(60, 240, 380, 240, WOOD, 10) + f'<rect x="60" y="50" width="320" height="380" fill="none" stroke="{WOOD}" stroke-width="16"/>'
random.seed(2); tear = [(100 + k * 20, 200 + random.randint(-9, 9)) for k in range(13)]
out['setup.a4.0'] = win + poly([(100, 380)] + tear + [(340, 380)], '#fffdf6') + t(220, 320, 'torn paper', 27) + glass(330, 180, 50) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((560, 260, 50), (620, 230, 54), (670, 275, 48), (610, 300, 50))) + t(615, 400, 'cotton wool', 28) + t(400, 500, 'Hold each one up to the window, in the light.', 28) + t(400, 540, 'Never look at the Sun.', 28, RED)
out['setup.a4.1'] = path('M90,330 Q100,140 290,110 Q300,240 250,330 Z', '#f6e6ee') + path('M120,328 Q135,180 282,150', w=4, col='#c78fb5') + path('M155,328 Q170,220 276,195', w=4, col='#c78fb5') + path('M190,328 Q200,260 268,240', w=4, col='#c78fb5') + path('M330,330 Q345,180 480,140 Q500,160 480,190 Q380,230 372,330 Z', '#f6e6ee') + path('M372,330 Q380,230 480,190 L545,235 Q450,260 440,345 Z', '#e9f5fb') + thin(500, 250, 550, 185, INK, 3) + L(556, 180, 'thin clear skin', 26) + L(556, 213, 'on the inner side', 26) + el(560, 450, 150, 50, '#fff') + rect(500, 425, 110, 34, '#e9f5fb', 4) + el(555, 442, 70, 22, 'none') + t(560, 540, 'in a drop of water on a plate', 26) + t(200, 390, 'a piece of onion', 27) + t(405, 390, 'one layer', 27)
out['setup.a4.2'] = paper(50, 90, 700, 380) + ''.join(rect(75 + k * 222, 130, 205, 230, '#fff', 8) + t(177 + k * 222, 405, s, 26) + thin(90 + k * 222, 440, 265 + k * 222, 440, GREY, 4) for k, s in enumerate(('paper', 'cotton', 'onion skin'))) + pencil(590, 560, 130, -40) + t(300, 540, 'Write under each what it is made of.', 27)
def bagplant(x, y, s=1, drops=False): return G(pot(0, 0) + path('M0,0 L0,-200', w=9, col=DARK) + leaf(0, -70, 105, 200) + leaf(0, -130, 105, 212) + leaf(0, -198, 90, -90) + path('M0,-95 L95,-130', w=7, col=DARK) + leaf(70, -122, 85, -50) + leaf(95, -130, 95, -18) + leaf(85, -126, 80, 25) + G(bag(0, 0, 175, 190), 55, -115, 1, 72), x, y, s)
out['setup.p1.0'] = table(500) + bagplant(200, 395, 1.1) + rect(590, 100, 12, 400, BROWN, 4) + thin(596, 110, 680, 110, BROWN, 10) + thin(680, 110, 680, 165, INK, 3) + G(bag(0, 0, 160, 190), 680, 180, 1, 180) + t(290, 60, 'bag over a leafy branch', 27) + t(680, 420, 'empty bag,', 26) + t(680, 452, 'tied shut', 26) + t(400, 560, 'Look after 3 hours, and in the evening.', 27)
b = paper(60, 90, 680, 320) + ''.join(thin(60, y, 740, y, INK, 3) for y in (170, 250, 330)) + thin(260, 90, 260, 410, INK, 3) + thin(500, 90, 500, 410, INK, 3)
out['setup.p1.1'] = b + t(160, 140, 'time', 27) + t(380, 140, 'bag on plant', 27) + t(620, 140, 'empty bag', 27) + t(400, 480, 'Write one of these in each box:', 28) + ''.join(t(x, 530, q, 32, BLUE) for x, q in ((230, 'dry'), (400, 'misty'), (570, 'drops')))
out['setup.p1.2'] = sq(400, 0, 400, 600, '#c9c6d6') + sq(0, 0, 400, 600, '#fff3c4') + table(500) + bagplant(140, 400, .95) + bagplant(530, 400, .95) + t(200, 70, 'brighter place', 29) + t(600, 70, 'shadier place', 29) + t(400, 560, 'Change only the place. Look after 3 hours.', 27)
out['setup.p1.3'] = paper(60, 60, 440, 440) + ''.join(L(90, 130 + k * 135, s, 29) + thin(90, 180 + k * 135, 470, 180 + k * 135, GREY, 4) for k, s in enumerate(('What I thought:', 'What I saw:', 'Why I think so:'))) + G(bag(0, 0, 150, 180), 640, 290) + leaf(620, 260, 90, -100) + leaf(645, 265, 80, -60) + G(bag(0, 0, 150, 180), 640, 520) + pencil(300, 560, 120, -25)
sqr = lambda x, y, n=110: rect(x, y, n, n, '#e6dcc6', 4) + ''.join(dot(x + 18 + i * (n - 36) / 3, y + 18 + j * (n - 36) / 3, 3, '#b9ab8c') for i in range(4) for j in range(4))
def wrapped(x, y, holes, n=110):
    b = sqr(x, y, n) + f'<rect class="o" x="{x - 14}" y="{y - 14}" width="{n + 28}" height="{n + 28}" rx="6" fill="#bfe3f5" fill-opacity=".55"/>'
    pts = [] if not holes else [(x + n / 2, y + n / 2)] if holes == 1 else [(x + 20 + (k % 4) * (n - 40) / 3, y + n * .33 + (k // 4) * n * .34) for k in range(8)]
    return b + ''.join(f'<circle class="o" cx="{a:.0f}" cy="{c:.0f}" r="7" fill="#fff" style="stroke-width:3"/>' for a, c in pts)
tray = lambda y=180, h=260: rect(25, y, 750, h, GREY, 22) + rect(45, y + 18, 710, h - 36, '#e9ecf2', 16)
out['setup.ch1.0'] = tray() + ''.join(sqr(85 + k * 172, 245, 120) for k in range(4)) + arr(125, 225, 87, 225, RED, 5) + arr(165, 225, 203, 225, RED, 5) + t(145, 160, '8 cm', 26, RED) + t(145, 400, 'no covering', 25) + t(490, 400, 'to be wrapped', 25) + t(400, 90, 'four squares of paper towel, equally damp', 29) + t(400, 510, 'Squeeze them all in the same way.', 28)
out['setup.ch1.1'] = ''.join(wrapped(95 + k * 235, 190, h, 150) + t(170 + k * 235, 405, s, 29) for k, (h, s) in enumerate(((0, 'no hole'), (1, '1 hole'), (8, '8 holes')))) + t(400, 100, 'damp squares wrapped in plastic, edges taped', 28) + t(400, 500, 'A grown-up makes the holes with a pencil point.', 27)
out['setup.ch1.2'] = tray() + sqr(70, 250) + wrapped(219, 257, 0, 96) + wrapped(361, 257, 1, 96) + wrapped(503, 257, 8, 96) + rect(630, 236, 124, 138, '#fff3c4', 6) + t(692, 325, '?', 60) + ''.join(t(x, 410, s, 23) for x, s in ((125, 'no cover'), (267, 'no hole'), (409, '1 hole'), (551, '8 holes'), (690, 'your own'))) + t(400, 100, 'Wait two hours.', 32) + t(400, 510, 'The same place for all five.', 28)
out['setup.ch1.3'] = sqr(310, 300, 180) + paper(330, 240, 150, 120) + hand(330, 250, 1.25, 8) + arr(430, 120, 430, 200, RED, 8) + t(430, 100, 'press for 5 seconds', 29) + t(405, 530, 'a dry tissue on each square, a new one each time', 27) + L(520, 290, 'dry tissue', 26) + L(520, 420, 'damp square', 26)
def card(x, y, a, c, w=200, h=250): return rect(x, y, w, h, '#fffdf6', 14) + t(x + w / 2, y + 50, a, 27, BLUE) + ''.join(t(x + w / 2, y + 110 + k * 34, s, 24) for k, s in enumerate(c))
out['setup.g1.0'] = card(50, 150, 'Part', ('Chloroplast',)) + card(300, 150, 'Job', ('Uses', 'sunlight to', 'make sugar.')) + card(550, 150, 'Place', ('Small green', 'bodies inside', 'leaf cells.')) + t(400, 95, 'one set', 34) + t(400, 480, 'the same plant part on all three cards', 28)
back = lambda x, y, rot=0: G(rect(-40, -56, 80, 112, '#4a5fa8', 10) + rect(-28, -44, 56, 88, '#6c82cf', 6), x, y, 1, rot)
face = lambda x, y, rot=0: G(rect(-40, -56, 80, 112, '#fffdf6', 10) + thin(-20, -20, 20, -20, GREY, 5) + thin(-20, 0, 20, 0, GREY, 5) + thin(-20, 20, 10, 20, GREY, 5), x, y, 1, rot)
out['setup.g1.1'] = ''.join(back(250 + k * 100, 120) for k in range(4)) + ''.join(face(250 + k * 100, 480) for k in range(4)) + ''.join(back(300 + k * 4, 300 - k * 4) for k in range(4)) + face(500, 300) + t(155, 305, 'draw pile', 27) + L(560, 308, 'discard pile', 27) + t(400, 45, 'another player: 4 cards', 27) + t(400, 578, 'you: 4 cards', 27)
tally = lambda x, y, n: ''.join(thin(x + k * 20, y, x + k * 20, y - 44, INK, 5) for k in range(n))
out['setup.g1.2'] = paper(150, 90, 500, 380) + t(400, 145, 'Score sheet', 31) + ''.join(thin(150, y, 650, y, INK, 3) for y in (175, 275, 375)) + thin(400, 175, 400, 470, INK, 3) + t(275, 235, 'Player 1', 28) + t(275, 335, 'Player 2', 28) + tally(450, 245, 3) + tally(450, 345, 2) + t(275, 435, 'Player 3', 28) + tally(450, 445, 1) + t(400, 530, 'one line for each set', 28)
# --- things needed
def things(key, items):
    n = len(items); cols = 3 if n <= 6 else 4; rows = (n + cols - 1) // cols; cw, rh = 740 / cols, 540 / rows; b = rect(20, 20, 760, 560, '#f2dcae', 24)
    for k, (d, s) in enumerate(items):
        inrow = min(cols, n - k // cols * cols); x = 400 + (k % cols - (inrow - 1) / 2) * cw; y = 30 + (k // cols + .5) * rh
        b += G(d, round(x), round(y - 22)) + ''.join(t(x, y + min(rh / 2 - 42, 105) + j * 28, l, 24) for j, l in enumerate(s))
    out[key] = b
roll = circ(0, 0, 45, ORANGE) + circ(0, 0, 20, '#f2dcae') + poly([(30, 33), (92, 40), (92, 58), (20, 42)], '#f6c27a')
pp = paper(-45, -55, 75, 100) + pencil(-10, 45, 75, -45)
thread = rect(-24, -50, 48, 100, '#fff', 4) + rect(-36, -58, 72, 14, BROWN, 4) + rect(-36, 44, 72, 14, BROWN, 4) + ''.join(thin(-24, k, 24, k, BLUE, 5) for k in range(-34, 42, 11)) + path('M24,30 q40,10 60,40', w=4, col=BLUE)
jar = rect(-50, -25, 100, 70, '#fdf3c0', 12) + rect(-55, -45, 110, 24, BLUE, 6)
labels = lambda n: ''.join(rect(-70 + (k % 2) * 62, -52 + (k // 2) * 44, 54, 30, '#fff', 4) for k in range(n)) + pencil(-50, 62, 90, -12)
two_t = tumbler(-46, 50, 74, 100) + tumbler(46, 50, 74, 100)
mag = glass(-12, -14, 36, 45)
things('flow.e1', ((leaf(-85, -28, 75, 0) + leaf(8, -28, 75, 0) + leaf(-85, 28, 75, 0) + leaf(8, 28, 75, 0), ('4 leaves',)), (jar, ('petroleum jelly',)), (thread, ('thread, 1 metre',)), (roll, ('sticky tape',)), (labels(4), ('pencil, 4 labels',)), (paper(-45, -55, 90, 110), ('paper for the table',))))
things('flow.a1', ((el(0, 0, 80, 50, '#c9a368') + dot(-25, -12, 4, BROWN) + dot(20, 15, 4, BROWN), ('1 raw potato',)), (two_t, ('2 tumblers of water',)), (path('M-75,40 Q0,-85 75,40 Z', '#fff') + ''.join(dot(x, y, 3, GREY) for x, y in ((-20, 10), (10, -8), (25, 20), (-5, 28))), ('salt',)), (G(el(0, -40, 22, 32, GREY) + rect(-6, -8, 12, 75, GREY, 5), 0, 0, 1, 35), ('spoon',)), (labels(2), ('pencil, 2 labels',))))
things('flow.a2', ((G(balloon(0, 0, 300), 0, -28, .62) + G(balloon(0, 0, 300), 0, 28, .62), ('2 long balloons',)), (roll, ('sticky tape',)), (pp, ('paper and pencil',))))
things('flow.a3', ((G(flower(0, 0, 110), -38, 70, .7) + G(flower(0, 0, 110), 38, 70, .7), ('2 white flowers', )), (rect(-24, -20, 48, 72, RED, 8) + rect(-14, -48, 28, 28, INK, 4), ('food colour',)), (two_t, ('2 clear cups, water',)), (mag, ('magnifying glass',)), (pp, ('paper and pencil',))))
things('flow.p1', ((G(plant(0, 0), 0, 18, .36), ('potted plant',)), (G(bag(0, 0, 110, 120, False), -48, 55) + G(bag(0, 0, 110, 120, False), 52, 55), ('2 clear plastic bags',)), (thread, ('string',)), (pp, ('paper and pencil',)), (G(rect(-7, -75, 14, 150, BROWN, 6), 0, 0, 1, 40), ('a stick',))))
things('flow.ch1', ((''.join(G(sqr(0, 0, 70), -60 + k * 9, -52 + k * 9) for k in range(5)), ('5 squares',)), (G(bag(0, 0, 120, 125, False), 0, 60), ('plastic bag',)), (G(roll, -14, 0, .8), ('tape',)), (pencil(-60, 40, 100, -35), ('pencil',)), (rect(-55, -28, 110, 65, '#8fb6e0', 8) + path('M-28,-28 Q0,-75 28,-28 Z', '#fff'), ('dry tissues',)), (path('M-75,-20 Q-60,50 0,50 Q60,50 75,-20 Z', GREY) + el(0, -20, 75, 17, SAP), ('water',)), (rect(-80, -18, 160, 46, GREY, 10) + rect(-68, -10, 136, 26, '#e9ecf2', 8), ('tray',)), (''.join(circ(x, y, 30, '#fff') for x, y in ((-28, 8), (22, 10), (0, -18))), ('cotton wool',))))

D = sys.argv[1]; os.makedirs(D, exist_ok=True)
for k, v in out.items(): open(f'{D}/{k}.svg', 'w').write(wrap(v))
print(len(out))

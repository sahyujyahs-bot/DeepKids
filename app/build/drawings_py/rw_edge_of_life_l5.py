"""The pictures of sci.what-is-life.edge-of-life.L5: the cards, every step, the flashcards, the things needed and the story.
python3 app/build/drawings_py/rw_edge_of_life_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: blue blocks = the protein coat, red chain = the genome, orange ring = the skin of fat."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
BLUE, RED, FAT, GREEN, CELL, GOLD, GREY, WHITE, OIL, WATER = '#6fb7ea', '#d23c2a', '#f2a65a', '#8cc97a', '#f6d9c4', '#f2c14e', '#c3cad6', '#ffffff', '#f4d35e', '#a9d9f5'
OK, NO, PALE = '#2e8b57', '#c9302c', '#e9eef6'

def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 580, foot, 27 if len(foot) < 50 else 23, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def words(x, y, lines, size=25, col=INK, a='middle', step=None):
    return ''.join(big(x, y + i * (step or size * 1.25), s, size, col, a) for i, s in enumerate(lines))
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 5)
def tick(x, y, s=1, c=OK): return path(f'M{x-16*s},{y} L{x-4*s},{y+14*s} L{x+18*s},{y-16*s}', w=8 * s, col=c)
def cross(x, y, s=1, c=NO): return path(f'M{x-14*s},{y-14*s} L{x+14*s},{y+14*s} M{x+14*s},{y-14*s} L{x-14*s},{y+14*s}', w=8 * s, col=c)
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def coil(cx, cy, r, w=6, col=RED, turns=2.6):
    return path('M' + ' L'.join(f'{cx + r * t * math.cos(t * turns * 6.283):.1f},{cy + r * t * math.sin(t * turns * 6.283):.1f}' for t in [k / 70 for k in range(6, 71)]), w=w, col=col)
def chain(x, y, L, amp=14, n=4, w=6, col=RED):
    return path('M' + ' L'.join(f'{x + L * t:.1f},{y - amp * math.sin(t * n * 6.283):.1f}' for t in [k / 80 for k in range(81)]), w=w, col=col)
def ring(cx, cy, r, n, s, f=BLUE, sw=''):
    return ''.join(g(f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="{s*.15}" fill="{f}" stroke="{INK}" stroke-width="{max(1.5, s*.08)}"/>', *at(cx, cy, r, k * 360 / n), 1, k * 360 / n) for k in range(n))
def spike(x, y, rot, s, kind='tri'):
    tip = {'tri': f'<polygon points="0,{-10*s} {20*s},0 0,{10*s}" fill="{GOLD}" stroke="{INK}" stroke-width="{2.5*s}" stroke-linejoin="round"/>', 'dot': f'<circle cx="{8*s}" cy="0" r="{8*s}" fill="{GOLD}" stroke="{INK}" stroke-width="{2.5*s}"/>'}[kind]
    return g(f'<line x1="{-16*s}" y1="0" x2="2" y2="0" stroke="{INK}" stroke-width="{5*s}"/>' + tip, x, y, 1, rot)
def virus(cx, cy, r, env=False, spikes=0, kind='tri', gen=True, n=None, off=0):
    """a virus cut in half: the red chain, a ring of blocks, and if env a ring of fat; spikes outside"""
    b = ''; n = n or max(10, int(r / 4.2)); s = 2 * math.pi * r * .78 / n * .92; R = r * .78 + s / 2
    if env: R = r * 1.12
    for k in range(spikes): b += spike(*at(cx, cy, R + r * .18, off + k * 360 / spikes), off + k * 360 / spikes, r / 70, kind)
    if env: b += circ(cx, cy, r * 1.12, FAT)
    b += f'<circle cx="{cx}" cy="{cy}" r="{r*.8}" fill="#fff6e0"/>' + ring(cx, cy, r * .78, n, s)
    return b + (coil(cx, cy, r * .5, max(2.5, r * .06)) if gen else '')
def tiny(cx, cy, r=12, f=BLUE, sp=True):
    b = ''.join(line([at(cx, cy, r, k * 45), at(cx, cy, r * 1.45, k * 45)], max(2, r * .16)) for k in range(8)) if sp else ''
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{max(1.5, r*.14)}"/>'
def ribo(x, y, s=1, strip=False, f='#b79be0'):
    b = el(0, 12, 26, 18, f) + el(0, -10, 19, 14, f)
    return g(b, x, y, s)
def bact(cx, cy, w, h, f=GREEN): return rect(cx - w / 2, cy - h / 2, w, h, f, h / 2)
def phage(x, y, s=1, rot=0, full=True):
    b = ''.join(line([(0, 38), (sx * 22, 24), (sx * 34, 54)], 4) for sx in (-1, 1)) + rect(-6, -4, 12, 42, GREY, 2)
    b += poly([(0, -62), (26, -46), (26, -16), (0, 0), (-26, -16), (-26, -46)], BLUE) + (coil(0, -31, 17, 4) if full else '')
    return g(b, x, y, s, rot)
COL = {'A': '#e57368', 'U': '#6fa8dc', 'T': '#6fa8dc', 'G': '#8cc97a', 'C': '#f2c14e'}
def letters(x, y, s, w=36, hot=(), gaps=0):
    b = ''
    for i, c in enumerate(s):
        X = x + i * w + (i // 3) * gaps
        b += rect(X, y, w - 3, w + 4, COL[c], 5) + big(X + (w - 3) / 2, y + w * .78, c, w * .68)
        if i in hot: b += f'<rect x="{X-7}" y="{y-7}" width="{w+11}" height="{w+18}" rx="8" fill="none" stroke="{NO}" stroke-width="6"/>'
    return b
def cell(cx, cy, rx, ry, f=CELL): return el(cx, cy, rx, ry, FAT) + el(cx, cy, rx - 12, ry - 12, f)
def box(x, y, w, h, lines, f=WHITE, size=25):
    return rect(x, y, w, h, f, 14) + words(x + w / 2, y + h / 2 + size * .36 - (len(lines) - 1) * size * .62, lines, size)
def q(x, y, s=90, c=TEAL): return big(x, y, '?', s, c)
def paper(x, y, w, h, rows=0):
    return rect(x, y, w, h, WHITE, 4) + ''.join(line([(x + 14, y + 26 + k * 26), (x + w - 14, y + 26 + k * 26)], 2, 'stroke="#aab4c4"') for k in range(rows))
def clock(x, y, r, text=None):
    return circ(x, y, r, WHITE) + ''.join(dot(*at(x, y, r * .8, k * 30), 3) for k in range(12)) + line([(x, y), (x, y - r * .6)], 5) + line([(x, y), (x + r * .42, y + r * .2)], 5) + (big(x, y + r + 32, text, 25) if text else '')
def pencil(x, y, s=1, rot=-35, f=GOLD):
    return g(rect(-60, -9, 90, 18, f, 2) + poly([(30, -9), (56, 0), (30, 9)], '#f3dcb8') + poly([(47, -3), (56, 0), (47, 3)], INK) + rect(-74, -9, 14, 18, '#f0a3b5', 4), x, y, s, rot)
def ruler(x, y, w, h=42, mm=0):
    return rect(x, y, w, h, '#f7e3a1', 3) + ''.join(line([(x + k * w / 20, y), (x + k * w / 20, y + (18 if k % 2 == 0 else 10))], 2) for k in range(1, 20))
def glass(x, y, w, h, f, lvl=.6, op=1):
    s = h * (1 - lvl); i = 8 * s / h
    return f'<path d="M{x+i},{y+s} L{x+w-i},{y+s} L{x+w-8},{y+h} L{x+8},{y+h}Z" fill="{f}" opacity="{op}"/>' + path(f'M{x},{y} L{x+8},{y+h} L{x+w-8},{y+h} L{x+w},{y}')
def bottle(x, y, oil=True, name=None):
    b = rect(x - 55, y, 110, 190, WHITE, 18) + f'<rect x="{x-52}" y="{y+95}" width="104" height="92" rx="14" fill="{WATER}"/>'
    if oil: b += f'<rect x="{x-52}" y="{y+82}" width="104" height="16" fill="{OIL}"/>'
    b += path(f'M{x-55},{y+20} V{y+172} Q{x-55},{y+190} {x-37},{y+190} H{x+37} Q{x+55},{y+190} {x+55},{y+172} V{y+20}')
    return b + (big(x, y + 65, name, 40) if name else '')
def card(x, y, w, h, lines, f=WHITE, size=24): return box(x, y, w, h, lines, f, size)
def slip(x, y, w=150, h=42, s='', f=WHITE): return rect(x, y, w, h, f, 3) + (big(x + w / 2, y + h * .7, s, min(26, h * .62)) if s else '')
def strip(x, y, L=None, w=420, name=None, h=40):
    return rect(x, y, w, h, WHITE, 2) + (line([(x + 30, y + h / 2), (x + 30 + L, y + h / 2)], 5) if L else '') + (big(x - 14, y + h * .72, name, 25, INK, 'end') if name else '')
def hand(x, y, s=1, rot=0):
    return g(''.join(rect(-32 + k * 16, -62 + [10, 0, 2, 12][k], 16, 70, '#a9714b', 8) for k in range(4)) + '<path class="o" d="M-32,-10 V34 Q-32,60 0,60 Q32,60 32,34 V-10" fill="#a9714b"/><path class="o" d="M30,30 Q60,10 54,-8 Q44,-18 30,6" fill="#a9714b"/>', x, y, s, rot)
def molecules(pts, c): return ''.join(dot(x, y, 7, c) for x, y in pts)
import random
def scatter(n, x, y, w, h, seed=1, gap=24):
    R = random.Random(seed); out = []
    for _ in range(6000):
        p = (R.uniform(x, x + w), R.uniform(y, y + h))
        if all(math.dist(p, o) > gap for o in out): out.append(p)
        if len(out) == n: break
    return out
def drops(cx, cy, r, n, seed=2): return [p for p in scatter(n * 3, cx - r, cy - r, 2 * r, 2 * r, seed) if math.dist(p, (cx, cy)) < r - 14][:n]

# ---------- opening
b = rect(40, 120, 330, 400, '#dfe6ef', 18) + rect(90, 290, 230, 46, GOLD, 22) + circ(95, 313, 34, GOLD)
b += ''.join(tiny(x, 276, 11) for x in (150, 205, 262)) + words(205, 420, ['on a door handle'], 27)
b += cell(590, 320, 175, 175) + ''.join(tiny(x, y, 12) for x, y in drops(590, 320, 150, 26, 4)) + words(590, 540, ['in a cell of your nose'], 27)
save('hook', 'The same virus in two places', b + big(205, 200, '3', 46, TEAL) + big(205, 232, 'and nobody new', 24) + big(590, 104, 'more and more of them', 27, TEAL))
b = path('M60,330 Q60,380 130,380 Q200,380 200,330 Z', GREY) + path('M200,335 L330,300', w=16, col='#8d97a8') + el(130, 330, 70, 14, WATER) + line([(190, 300), (420, 170)], 3) + line([(190, 360), (430, 480)], 3)
b += circ(560, 320, 200, '#d5edfb') + bact(550, 330, 180, 66) + ''.join(tiny(x, y, 11, sp=False) for x, y in [(450, 220), (540, 190), (640, 220), (690, 300), (690, 390), (620, 450), (530, 470), (440, 420), (410, 330), (600, 250)])
b += words(130, 440, ['a teaspoon', 'of sea water'], 26) + big(550, 340, 'bacterium', 25) + words(185, 130, ['blue dots = viruses'], 26, TEAL)
save('intro.0', 'What lives in a drop of sea water', b, 'For one bacterium there are about ten viruses')
b = rect(70, 330, 330, 54, GOLD, 26) + circ(80, 357, 44, GOLD) + virus(240, 245, 62, True, 8) + q(590, 400, 320)
save('summary', 'Is a virus alive?', b)

# ---------- cards
b = virus(260, 320, 190) + lead(530, 200, 408, 262) + words(540, 196, ['coat (capsid):', 'blocks of protein'], 26, INK, 'start') + lead(530, 400, 322, 350) + words(540, 396, ['genome:', 'the instructions'], 26, INK, 'start')
save('expl.0.0', 'A virus, cut in half', b)
b = ''
for row in range(5):
    for k in range(13): b += g(rect(-21, -24, 42, 46, BLUE, 6), 130 + k * 44 + row * 6, 200 + row * 50)
b += chain(70, 300, 660, 110, 6, 7)
save('expl.0.1', 'Tobacco mosaic virus', b + big(400, 500, 'a rod of 2,130 equal blocks (only some are drawn)', 25) + big(400, 536, 'red: the chain of RNA that winds through it', 25, RED))
b = ''.join(spike(*at(320, 310, 206, k * 30), k * 30, 1.9, 'dot') for k in range(12)) + circ(320, 310, 185, FAT) + circ(320, 310, 155, '#fff6e0') + ring(320, 310, 142, 34, 24)
for k in range(8): x, y = (at(320, 310, 76, k * 51.4) if k < 7 else (320, 310)); b += chain(x - 24, y, 48, 9, 2, 5)
b += lead(600, 150, 512, 196) + words(606, 140, ['spike'], 27, INK, 'start') + lead(600, 250, 488, 285) + words(606, 244, ['envelope:', 'a skin of fat'], 26, INK, 'start') + lead(600, 360, 455, 340) + words(606, 366, ['coat'], 26, INK, 'start') + lead(600, 450, 388, 360) + words(606, 446, ['genome,', 'in 8 pieces'], 26, INK, 'start')
save('expl.0.2', 'A flu virus, cut in half', b)
b = ruler(80, 330, 640, 90) + ''.join(tiny(112 + k * 64, 290, 31, sp=False) for k in range(10)) + line([(80, 230), (80, 320)], 3) + line([(720, 230), (720, 320)], 3) + arrow(300, 240, 86, 240, 4) + arrow(500, 240, 714, 240, 4) + big(400, 250, '1,000 nm', 30)
save('expl.1.0', 'Ten flu viruses in a row', b + big(400, 470, 'nm is short for nanometres. Each virus is 100 nm.', 26) + big(400, 510, 'This piece of ruler is a thousandth of 1 millimetre.', 26))
b = chain(60, 210, 680, 60, 1.25, 8, '#e0a020') + tiny(400, 210, 22, sp=False) + big(400, 325, 'light: one wave is about 500 nm long', 26) + chain(60, 430, 680, 22, 60, 2.5, '#5a45d6') + tiny(400, 430, 22, sp=False) + big(400, 505, 'electron beam: the waves are far shorter', 26)
save('expl.1.1', 'Waves and a flu virus (blue)', b, 'In truth the electron waves are shorter still than drawn')
b = bact(400, 320, 620, 330, FAT) + bact(400, 320, 592, 302, '#d9efcf')
for x in (250, 400, 550): b += f'<rect x="{x-16}" y="150" width="32" height="26" fill="#fff6e0"/>' + rect(x - 24, 148, 9, 30, OK, 3) + rect(x + 15, 148, 9, 30, OK, 3)
b += path('M200,330 q30,-60 80,-20 q60,50 100,0 q50,-40 60,20 q-10,60 -80,30 q-60,-20 -100,20 q-50,10 -60,-50', w=7, col=RED)
b += ''.join(ribo(x, y, .75) for x, y in [(520, 250), (590, 300), (540, 360), (610, 385), (470, 420), (350, 430), (250, 420), (330, 250)])
b += ''.join(poly([at(x, y, 11, 60 * k) for k in range(6)], '#fff') for x, y in [(400, 102), (400, 130), (400, 200), (425, 232)])
b += big(400, 86, 'sugar comes in', 24) + big(150, 130, 'gates', 25) + lead(170, 138, 230, 156) + big(690, 130, 'membrane', 25) + lead(690, 140, 660, 205) + big(150, 540, 'DNA', 25, RED) + lead(160, 516, 212, 365) + big(600, 540, 'ribosomes', 25) + lead(600, 514, 545, 378)
save('expl.2.0', '', big(400, 46, 'A bacterium, cut open', 34) + b)
b = virus(210, 310, 120) + big(210, 480, 'virus particle', 27)
for i, (n, ic) in enumerate([('no ribosomes', ribo(470, 185, 1.1)), ('no gates for food', rect(440, 282, 18, 52, OK, 3) + rect(480, 282, 18, 52, OK, 3)), ('no energy', poly([(478, 398), (448, 446), (468, 446), (460, 484), (494, 432), (472, 432)], GOLD))]):
    y = 190 + i * 125; b += ic + cross(470, y, 2) + big(520, y + 10, n, 27, INK, 'start')
save('expl.2.1', 'And what does a virus have?', b, 'Only the instructions and a coat')
def jam(x, y): return rect(x - 15, y - 15, 30, 30, NO, 6)
b = bact(210, 300, 330, 220, '#d9efcf') + ribo(210, 290, 3) + jam(210, 285) + lead(330, 150, 226, 274) + big(330, 140, 'antibiotic', 26, NO) + words(210, 460, ['bacterium:', 'the ribosome is jammed'], 26)
b += virus(600, 300, 95) + jam(450, 230) + words(600, 460, ['virus:', 'nothing here to jam'], 26) + arrow(470, 240, 505, 255, 4, NO)
save('expl.3.0', 'What an antibiotic (red) can jam', b)
def recep(x, y, kind, f='#7f6bc4'): # a receptor standing on a membrane at y, open at the top
    notch = f'M{x-34},{y} V{y-70} H{x-16} L{x},{y-42} L{x+16},{y-70} H{x+34} V{y} Z' if kind == 'tri' else f'M{x-34},{y} V{y-70} H{x-20} A20,20 0 0 0 {x+20},{y-70} H{x+34} V{y} Z'
    return f'<path class="o" d="{notch}" fill="{f}"/>'
def surface(y): return f'<rect x="-10" y="{y}" width="820" height="{620-y}" fill="{CELL}"/>' + rect(-10, y, 820, 24, FAT, 0)
def bigspike(x, y): return line([(x, y - 70), (x, y - 20)], 9) + poly([(x - 16, y - 26), (x + 16, y - 26), (x, y)], GOLD)
b = surface(430) + ''.join(recep(x, 434, 'tri') for x in (160, 400, 640)) + bigspike(400, 392) + virus(400, 225, 115)
save('expl.4.0', 'The spike fits the receptor', b + big(560, 320, 'spike', 27, INK, 'start') + lead(550, 312, 414, 345) + big(160, 340, 'receptor', 27) + big(400, 530, 'inside the cell', 27))
b = surface(430) + ''.join(recep(x, 434, 'round', '#c46b8b') for x in (160, 400, 640)) + bigspike(400, 330) + virus(400, 165, 112, n=24) + cross(400, 352, 1.3) + big(160, 340, 'other receptors', 26) + arrow(540, 200, 670, 140) + big(660, 250, 'drifts away', 26) + big(400, 530, 'inside the cell', 27)
save('expl.4.1', '', big(150, 50, "It doesn't fit here", 30) + b)
def panel(x, y, n, lab, body): return rect(x, y, 350, 225, '#fffdf6', 12) + body + circ(x + 28, y + 28, 20, TEAL) + big(x + 28, y + 37, str(n), 26, WHITE) + big(x + 175, y + 210, lab, 25)
def mem(x, y): return f'<rect x="{x+2}" y="{y+100}" width="346" height="80" fill="{CELL}"/>' + f'<rect x="{x+2}" y="{y+94}" width="346" height="14" fill="{FAT}" stroke="{INK}" stroke-width="3"/>'
b = panel(40, 75, 1, 'sticks to the cell', mem(40, 75) + virus(215, 128, 34, n=12)) + panel(410, 75, 2, 'is inside', mem(410, 75) + virus(585, 218, 30, n=12))
b += panel(40, 325, 3, 'the coat comes off', f'<rect x="42" y="360" width="346" height="145" fill="{CELL}"/>' + chain(150, 435, 130, 14, 3) + ''.join(g(rect(-9, -9, 18, 18, BLUE, 3), x, y, 1, r) for x, y, r in [(110, 400, 10), (130, 470, 40), (200, 385, 25), (260, 480, 60), (320, 410, 15), (330, 465, 35)]))
b += panel(410, 325, 4, 'is copied, blocks are built', f'<rect x="412" y="360" width="346" height="145" fill="{CELL}"/>' + ''.join(chain(440, 392 + k * 32, 120, 10, 3, 5) for k in range(4)) + ribo(640, 440, 1.1) + ''.join(g(rect(-9, -9, 18, 18, BLUE, 3), x, y, 1, r) for x, y, r in [(690, 390, 10), (710, 430, 40), (700, 480, 25), (735, 400, 60), (735, 470, 0), (600, 385, 30)]))
save('expl.5.0', 'The first four steps', b)
b = chain(90, 320, 190, 24, 3, 7) + ''.join(g(rect(-15, -15, 30, 30, BLUE, 5), x, y, 1, r) for x, y, r in [(70, 200, 10), (150, 170, 40), (240, 190, 25), (310, 240, 60), (330, 340, 15), (290, 430, 35), (190, 450, 5), (90, 430, 50), (60, 300, 30), (190, 245, 20)]) + arrow(370, 320, 450, 320, 9) + virus(610, 320, 120)
save('expl.5.1', '5. The coat closes around the chain', b + big(190, 530, 'blocks and a new chain', 26) + big(610, 530, 'a whole new virus', 26))
b = path('M60,320 a140,140 0 0 1 90,-130 M250,200 a140,140 0 0 1 90,120 M330,380 a140,140 0 0 1 -100,90 M150,465 a140,140 0 0 1 -85,-90', w=14, col=FAT) + ''.join(tiny(x, y, 15, sp=False) for x, y in [(200, 320), (160, 270), (250, 290), (230, 370), (150, 370), (200, 160), (110, 130), (300, 150), (40, 240), (370, 260), (385, 440), (190, 500), (70, 480)])
b += f'<rect x="450" y="340" width="330" height="170" fill="{CELL}"/>' + path('M450,340 H555 Q560,300 545,270 A62,62 0 1 1 685,270 Q670,300 675,340 H780', CELL, 14, FAT) + virus(615, 238, 44, n=14) + big(200, 548, 'it bursts', 27) + big(615, 548, 'they push out one by one', 26) + lead(520, 162, 560, 200) + words(510, 120, ['a piece of', 'the membrane'], 24)
save('expl.5.2', '6. Two ways to leave a cell', b.replace('it bursts', 'the cell bursts'))
S1, S2 = 'AUGGCAUUCGAAGC', 'AUGGCAUUAGAAGC'
b = big(400, 170, 'the genome that is copied', 27) + letters(148, 190, S1, 36, (8,)) + arrow(400, 260, 400, 330, 8) + letters(148, 350, S2, 36, (8,)) + big(400, 445, 'the copy', 27)
save('expl.6.0', 'One letter is different', b, 'C became A. This change is a mutation.')
b = ''.join(rect(95 + k * 30, 190, 26, 30, PALE, 3) for k in range(10)) + big(412, 215, '…', 40, INK, 'start') + rect(465, 190, 26, 30, NO, 3) + big(400, 275, 'a virus with RNA:', 27) + big(400, 312, '1 wrong letter in about 10,000', 30, NO)
b += ''.join(rect(95 + k * 30, 380, 26, 30, PALE, 3) for k in range(20)) + big(700, 405, '…', 40, INK, 'start')+ rect(748, 380, 26, 30, NO, 3) + big(400, 465, 'your own cells, after checking:', 27) + big(400, 502, '1 wrong letter in about 1,000,000,000', 30, OK)
save('expl.6.1', 'How often does it go wrong?', b)
b = ''
for r, n in enumerate((1, 5, 10)):
    for k in range(12): b += tiny(165 + k * 50, 160 + r * 130, 16, RED if k < n else BLUE)
    b += big(125, 168 + r * 130, ['now', 'later', 'later still'][r], 24 if r < 2 else 20, INK, 'end')
save('expl.7.0', 'A changed kind (red) becomes common', b, 'The red ones get into more cells and are copied more')
b = ''
for i, t in enumerate((['copies'], ['that differ', 'a little'], ['some copied', 'more'])):
    x = 40 + i * 250; b += rect(x, 130, 220, 380, '#fffdf6', 14) + words(x + 110, 450, t, 27)
b += ''.join(tiny(150, 200 + k * 70, 22) for k in range(3)) + tiny(400, 200, 22) + tiny(400, 270, 22, RED) + tiny(400, 340, 22, GOLD) + tiny(600, 200, 16) + tiny(700, 200, 16, GOLD) + ''.join(tiny(600 + (k % 3) * 50, 280 + k // 3 * 55, 16, RED) for k in range(6))
save('expl.7.1', 'Three things evolution needs', b)
C3 = ['#d9713c', '#2e8b57', '#4b62c8']
b = big(400, 120, 'Life is a', 32) + big(400, 168, 'self-sustaining', 40, C3[1]) + big(400, 216, 'chemical system', 40, C3[0]) + big(400, 264, 'capable of Darwinian evolution.', 40, C3[2])
for i, (t, c) in enumerate(((['its chemicals', 'act on', 'each other'], C3[0]), (['it keeps', 'itself going'], C3[1]), (['its kind can', 'change over the', 'generations'], C3[2]))): b += rect(35 + i * 248, 330, 234, 180, WHITE, 14, f'style="stroke:{c};stroke-width:7"') + words(152 + i * 248, 405 - (len(t) - 2) * 12, t, 27, c)
save('expl.8.0', "NASA's sentence", b)
def table(x0, y0, cols, rows, cw, rh, first=230):
    b = ''.join(words(x0 + first + cw * (i + .5), y0 - 12 - (len(c) - 1) * 28, c, 24) for i, c in enumerate(cols))
    for r, (n, cells) in enumerate(rows):
        y = y0 + 8 + r * rh; b += rect(x0, y, first + cw * len(cols), rh - 8, '#fffdf6', 8) + words(x0 + 16, y + rh / 2 + 4 - (len(n) - 1) * 14, n, 25, INK, 'start')
        for i, v in enumerate(cells): b += (tick if v else cross)(x0 + first + cw * (i + .5), y + rh / 2 - 4)
    return b
save('expl.9.0', 'Who passes which part?', table(40, 190, [['chemistry'], ['keeps', 'itself going'], ['can evolve']], [(['a candle flame'], (1, 1, 0)), (['a virus particle'], (1, 0, 1)), (['a curd bacterium'], (1, 1, 1))], 160, 110, 240))
def horse(x, y, s, f, ear, name): return g(el(0, 0, 70, 34, f) + ''.join(rect(k, 20, 13, 58, f, 3) for k in (-56, -34, 24, 44)) + poly([(48, -18), (78, -72), (100, -64), (126, -34), (116, -20), (92, -26), (74, 4)], f) + poly([(80, -68), (82, -68 - ear), (94, -66)], f) + dot(98, -50, 4) + path('M-68,-8 q-26,20 -18,54', w=7), x, y, s) + big(x + 10, y + 78 * s + 34, name, 26)
b = horse(200, 165, 1.05, '#9a6a45', 16, 'horse (mother)') + horse(560, 165, .9, '#a8a4a0', 40, 'donkey (father)') + arrow(290, 300, 350, 350) + arrow(510, 300, 450, 350) + horse(390, 415, 1, '#7c5a43', 32, 'mule') + arrow(535, 430, 610, 430) + cross(665, 430, 1.8) + words(665, 490, ['almost never', 'any young'], 25)
save('expl.9.1', 'A mule and the parents', b)
b = virus(400, 290, 78) + rect(30, 120, 250, 330, '#fffdf6', 14) + rect(520, 120, 250, 330, '#fffdf6', 14)
b += ribo(155, 222, 2) + words(155, 318, ['does their', 'own work'], 27) + cross(155, 408, 1.5)
b += letters(563, 210, 'AUGC', 42) + words(645, 318, ['instructions that', 'are passed on', 'and change'], 25) + tick(645, 414, 1.4) + big(400, 430, 'a virus', 27)
save('expl.10.0', 'Two tests for being alive', b, 'So what counts more?')
def bean(x, y): return el(x, y, 34, 22, '#a5523a', -20) + dot(x - 4, y - 8, 5, '#f3dcb8')
def beanplant(x, y): return path(f'M{x},{y} Q{x-12},{y-60} {x},{y-130}', w=8, col='#3f8f3f') + ''.join(el(x + dx, y + dy, 30, 16, GREEN, r) for dx, dy, r in [(-34, -50, 20), (32, -75, -20), (-32, -105, 20), (28, -132, -25)]) + ''.join(el(x + dx, y + dy, 7, 24, '#5f9f3f', r) for dx, dy, r in [(22, -38, -10), (-18, -76, 12)])
b = bean(200, 190) + arrow(290, 190, 420, 190, 8) + beanplant(570, 270) + big(200, 270, 'dry bean', 26) + big(712, 200, 'bean plant', 26) + dashed([(40, 300), (760, 300)])
b += virus(200, 410, 46, n=14) + arrow(290, 410, 420, 410, 8) + cell(570, 410, 110, 88) + ''.join(tiny(x, y, 11, sp=False) for x, y in drops(570, 410, 78, 9, 3)) + big(200, 505, 'virus particle', 26) + words(570, 530, ['cell with the virus in it'], 26)
save('expl.10.1', 'The same being, two times?', b)
ST = [('stone',), ('prion',), ('viroid',), ('virus',), ('giant', 'virus'), ('Carso-', 'nella'), ('free', 'bacterium')]
b = ''
for i, n in enumerate(ST):
    x = 14 + i * 111; y = 450 - i * 42; b += rect(x, y, 108, 600 - y, '#ecdcae', 0) + words(x + 54, y + 34, n, 20); X, Y = x + 54, y - 34
    b += [poly([(X - 34, Y + 30), (X - 26, Y - 4), (X + 4, Y - 20), (X + 32, Y + 4), (X + 36, Y + 30)], GREY), path(f'M{X-26},{Y+20} q10,-50 24,-14 q10,30 20,-10 q8,-20 18,18', w=8, col='#9a5fb5'), f'<circle cx="{X}" cy="{Y}" r="22" fill="none" stroke="{RED}" stroke-width="7"/>', virus(X, Y - 2, 27, n=10), virus(X, Y - 18, 44, n=18), el(X, Y - 12, 50, 40, CELL) + bact(X, Y - 12, 58, 32), bact(X, Y - 8, 92, 50) + line([(X - 46, Y - 8), (X - 54, Y - 24)], 4)][i]
save('expl.11.0', 'From a stone to a free bacterium', b)
b = table(30, 150, [['letters'], ['genes'], ['coat'], ['ribo-', 'somes'], ['lives', 'alone']], [(['prion'], (0, 0, 0, 0, 0)), (['viroid'], (1, 0, 0, 0, 0)), (['virus'], (1, 1, 1, 0, 0)), (['Carsonella'], (1, 1, 0, 1, 0)), (['free bacterium'], (1, 1, 0, 1, 1))], 110, 76, 190).replace('font-size:24px', 'font-size:22px')
save('expl.11.1', 'Who has what?', b)
def mimi(cx, cy, r): return ''.join(line([at(cx, cy, r * .7, k * 7.5), at(cx, cy, r, k * 7.5)], 2) for k in range(48)) + poly([at(cx, cy, r * .74, 30 + 60 * k) for k in range(6)], BLUE) + coil(cx, cy, r * .42, 6)
b = mimi(230, 290, 130) + tiny(425, 290, 18.5, sp=False) + bact(610, 290, 300, 150) + big(230, 465, 'mimivirus', 27) + big(425, 465, 'flu virus', 27) + big(620, 465, 'small bacterium', 27) + words(230, 498, ['700 nm'], 24) + words(425, 498, ['100 nm'], 24) + words(620, 498, ['800 nm'], 24)
save('expl.12.0', 'Giant virus, flu virus, bacterium', b, 'nm is short for nanometres')
def sig(pts): return molecules(pts, '#9a5fb5')
b = rect(25, 85, 750, 225, '#fffdf6', 12) + bact(350, 205, 190, 90) + ''.join(phage(x, y, .55, r) for x, y, r in [(520, 150, 30), (560, 230, 100), (180, 150, -40)]) + path('M420,160 l20,-26 M440,205 l28,0 M262,170 l-22,-20', w=6) + sig([(80, 130), (640, 275), (90, 270)]) + words(680, 180, ['few signals:', 'burst out'], 25)
b += rect(25, 325, 750, 225, '#fffdf6', 12) + bact(330, 437, 250, 110) + path('M240,437 h180', w=8, col='#3f8f3f') + line([(300, 437), (355, 437)], 11, f'stroke="{RED}"') + sig([(x, y) for x, y in scatter(26, 40, 340, 540, 190, 5, 30) if not (190 < x < 470 and 370 < y < 505)]) + words(680, 420, ['many signals:', 'stay inside'], 25)
save('expl.13.0', 'Burst out or stay?', b, 'Purple: signal pieces. Red: DNA of the phage.')
b = bact(360, 220, 620, 190, '#d9efcf') + line([(90, 220), (620, 220)], 8, 'stroke="#8d97a8"') + ''.join(rect(180 + k * 74, 198, 52, 44, c, 4) for k, c in enumerate([GOLD, BLUE, '#e48ab0', '#9a5fb5', GREEN])) + big(360, 168, 'the album: pieces of old phages', 25)
b += line([(150, 430), (600, 430)], 8, f'stroke="{RED}"') + rect(350, 408, 52, 44, BLUE, 4) + dashed([(280, 246), (376, 404)]) + big(375, 500, 'DNA of a new phage', 26) + path('M420,360 L470,420 M470,360 L420,420', w=7) + circ(412, 352, 10, WHITE) + circ(478, 352, 10, WHITE) + words(620, 360, ['it matches,', 'so it is cut'], 26)
save('expl.14.0', 'How a bacterium remembers a phage', b)
b = cell(210, 310, 160, 160) + chain(100, 290, 220, 20, 3, 6, '#8d97a8') + line([(170, 350), (230, 350)], 9, f'stroke="{RED}"') + arrow(385, 310, 470, 310, 8) + virus(610, 310, 90) + big(210, 510, 'one piece (red) comes loose', 25) + big(610, 510, 'it has got a coat', 26)
save('expl.15.0', 'Idea 1: a piece of a cell got away', b)
b = ''
for i in range(3):
    x = 145 + i * 255; b += cell(x, 300, 112, 130) + (circ(x, 300, 58, GREEN) + chain(x - 34, 300, 68, 10, 2, 5) + ''.join(ribo(x + dx, 300 + dy, .4) for dx, dy in [(-26, -30), (24, -32), (28, 28), (-26, 30)]) if i == 0 else circ(x, 300, 44, GREEN) + chain(x - 24, 300, 48, 9, 2, 5) + ribo(x + 14, 324, .4) if i == 1 else virus(x, 300, 30, n=12)) + (arrow(x + 116, 300, x + 140, 300, 6) if i < 2 else '')
save('expl.15.1', 'Idea 2: a small cell lost many parts', b + big(145, 490, 'a small cell', 25) + big(400, 490, 'fewer parts', 25) + big(655, 490, 'chain and coat', 25), 'Each time the small one lives inside a bigger cell')
b = rect(60, 100, 680, 410, '#b3a58c', 30) + ''.join(el(x, y, rx, ry, WATER) for x, y, rx, ry in [(200, 210, 110, 70), (470, 200, 130, 70), (300, 390, 150, 80), (600, 380, 100, 90)]) + ''.join(chain(x, y, 90, 9, 3, 5) + chain(x, y + 22, 90, 9, 3, 5) for x, y in [(155, 195), (380, 185), (480, 215), (210, 370), (320, 400), (555, 365)])
save('expl.15.2', 'Idea 3: first chains, then cells', b, 'Loose chains are copied in the holes of a rock')
b = f'<rect width="800" height="600" fill="#cfe9f7"/>' + path('M90,300 a70,70 0 0 1 70,-70 h70 M290,235 a70,70 0 0 1 50,60 M335,340 a70,70 0 0 1 -60,40 h-50 M170,380 a70,70 0 0 1 -75,-50', w=12, col='#4f9a4a') + ''.join(phage(x, y, .5, r) for x, y, r in [(260, 200, 20), (70, 210, -40), (380, 250, 70), (210, 300, 0), (130, 440, 200)]) + molecules(scatter(22, 120, 180, 420, 280, 8, 34), '#e08a2c')
b += ''.join(bact(x, y, 110, 52) for x, y in [(660, 190), (690, 320), (620, 440)]) + ''.join(arrow(x - 110, y + d, x - 62, y, 5) for x, y, d in [(660, 190, 20), (690, 320, 0), (620, 440, -20)]) + big(215, 520, 'a cell has burst', 27) + big(655, 520, 'others take it in', 27)
open(f'{O}/expl.16.0.svg', 'w').write(wrap(b + big(400, 55, 'Food for the others', 34) + big(400, 575, 'Orange: sugars, proteins, nitrogen, phosphorus', 25, TEAL)))
def kid(x, y, s, f): return circ(x, y - 46 * s, 24 * s, '#b97f57') + path(f'M{x-30*s},{y+50*s} Q{x-30*s},{y-18*s} {x},{y-18*s} Q{x+30*s},{y-18*s} {x+30*s},{y+50*s}Z', f)
def dna(x, y): return line([(x - 45, y), (x + 45, y)], 7, 'stroke="#8d97a8"') + line([(x - 10, y), (x + 18, y)], 11, f'stroke="{RED}"')
b = tiny(70, 200, 20, sp=False) + chain(102, 200, 46, 8, 2, 5) + cell(230, 270, 90, 90) + dna(230, 270) + arrow(335, 270, 385, 270) + kid(460, 270, 1.3, '#4b9fb5') + dna(460, 305) + arrow(540, 270, 590, 270) + kid(670, 270, 1.3, '#d9713c') + dna(670, 305) + big(230, 410, 'an egg cell', 26) + big(460, 410, 'a child', 26) + words(670, 410, ["the child's", 'child'], 26) + big(70, 250, 'virus', 25)
save('expl.17.0', 'How a virus got into our genome', b, 'Red: the letters from the virus, passed on and on')
b = ''.join(rect(215 + (k % 10) * 37, 100 + (k // 10) * 40, 33, 36, RED if k in (7, 18, 33, 41, 56, 62, 75, 89) else PALE, 4) for k in range(100))
save('expl.17.1', '8 of every 100 letters', b, 'The red ones came from viruses')
pts = scatter(30, 440, 250, 290, 210, 7, 38)
b = poly([(70, 470), (210, 320), (350, 470)], '#f4f4f4') + molecules(scatter(26, 130, 410, 160, 50, 2, 17), '#8d97a8') + glass(420, 190, 330, 300, WATER, .85) + molecules(pts[:15], '#8d97a8') + molecules(pts[15:], '#d9713c') + big(210, 530, 'dry: they lie still', 27) + big(585, 530, 'in water: they meet', 27)
save('expl.18.0', 'Why life needs a liquid', b, 'Grey: pieces of sugar. Orange: other things in the water.')
sky = '<rect width="800" height="600" fill="#e0a04e"/><rect y="90" width="800" height="200" fill="#e8b46a"/>'
b = sky + path('M0,330 Q150,250 300,300 T600,280 T800,320 V600 H0Z', '#9c6530') + path('M-10,420 Q200,360 420,400 T810,370 V610 H-10Z', '#33261f') + ''.join(line([(x, y), (x + 90, y)], 3, 'stroke="#7a6350"') for x, y in [(120, 470), (360, 450), (560, 500), (250, 540)]) + el(140, 450, 40, 16, '#cfc4b0') + el(640, 430, 30, 12, '#cfc4b0')
T18 = b + words(400, 150, ['orange haze'], 27) + big(400, 520, 'a lake of liquid methane', 29, WHITE) + lead(250, 380, 180, 442) + big(330, 372, 'ice, hard as rock', 26, WHITE)
open(f'{O}/expl.18.1.svg', 'w').write(wrap(T18 + big(400, 60, 'On Titan, 180 degrees below zero', 34)))
b = glass(70, 170, 290, 300, WATER, .8) + molecules(scatter(32, 100, 250, 230, 200, 6, 32), '#ffffff') + glass(440, 170, 290, 300, '#c98f4a', .8) + molecules([(478 + k * 19, 452 - (k % 2) * 13) for k in range(12)] + [(500 + k * 20, 428) for k in range(8)] + [(530 + k * 20, 414) for k in range(5)], '#ffffff') + big(215, 520, 'water', 30) + big(585, 520, 'liquid methane', 30)
save('expl.18.2', 'Where does the salt (white) go?', b)
def C_(x, y, r=20, s='C'): return circ(x, y, r, '#5b6475') + big(x, y + r * .4, s, r * 1.15, WHITE)
def bond(a, c): return line([a, c], 7)
def mol(ps, bs, r=18): return ''.join(bond(ps[a], ps[c]) for a, c in bs) + ''.join(C_(x, y, r) for x, y in ps)
b = ''.join(bond((190, 300), at(190, 300, 100, d)) for d in (0, 90, 180, 270)) + C_(190, 300, 44) + big(190, 450, 'holds on to four others', 25)
b += mol([(440 + k * 60, 170 + (k % 2) * 24) for k in range(6)], [(k, k + 1) for k in range(5)]) + big(590, 245, 'a chain', 26) + mol([at(480, 350, 54, 30 + 60 * k) for k in range(6)], [(k, (k + 1) % 6) for k in range(6)]) + big(480, 450, 'a ring', 26)
b += mol([(610, 400), (655, 365), (705, 385), (655, 310), (750, 355)], [(0, 1), (1, 2), (1, 3), (2, 4)]) + big(680, 450, 'a branch', 26)
save('expl.19.0', 'What you can build from carbon (C)', b)
def four(names, icons, title, foot, key):
    b = ''
    for i, n in enumerate(names): x, y = 50 + (i % 2) * 360, 90 + (i // 2) * 230; b += rect(x, y, 340, 212, '#fffdf6', 14) + g(icons[i], x + 170, y + 78) + words(x + 170, y + 166 - (len(n) - 1) * 4, n, 25)
    save(key, title, b, foot)
I4 = [glass(-50, -55, 100, 110, WATER, .7), poly([(6, -58), (-34, 10), (-6, 10), (-14, 58), (34, -12), (6, -12)], GOLD), el(0, 0, 70, 52, FAT) + el(0, 0, 58, 40, CELL), letters(-56, -66, 'AUGC', 28) + arrow(0, -30, 0, -8, 4) + letters(-56, 0, 'AUGA', 28)]
four([['a liquid to meet in'], ['energy'], ['a skin'], ['instructions, copied with', 'small mistakes']], I4, 'What life probably needs', None, 'expl.19.1')
TC = [RED, BLUE, GOLD, GREEN, '#9a5fb5', '#e48ab0']
b = rect(110, 380, 60, 60, RED, 6) + rect(170, 380, 60, 60, BLUE, 6) + ''.join(rect(370 + t * 100, 440 - 46 * (k + 1), 74, 42, TC[(k * 2 + k // 3) % 6], 5) for t in range(4) for k in range(7)) + big(170, 500, 'can be chance', 27) + big(560, 500, 'followed a recipe', 27)
save('expl.20.0', 'Two blocks, or many equal towers', b)
X = lambda n: 80 + n * 21
b = line([(80, 420), (730, 420)], 5) + ''.join(line([(X(n), 412), (X(n), 430)], 4) + big(X(n), 462, str(n), 26) for n in (0, 5, 10, 15, 20, 25, 30)) + ''.join(dot(X(n), 340, 10, '#8d97a8') for n in (2, 3, 5, 6, 8, 10, 11, 13)) + ''.join(dot(X(n), 240, 10, OK) for n in (3, 6, 9, 12, 16, 18, 20, 21, 24, 27, 29)) + dashed([(X(15), 160), (X(15), 412)], NO, 4) + big(85, 305, 'without life', 26, '#5b6475', 'start') + big(85, 205, 'from living beings', 26, OK, 'start') + big(X(15), 145, 'about 15', 27, NO) + big(400, 505, 'number of joining steps', 27)
save('expl.20.1', 'What the team measured', b, 'The dots only show the idea. They are not the real numbers.')
def soil(x, y, w=180): return f'<path d="M{x+6},{y+70} Q{x+w/2},{y+50} {x+w-6},{y+70} L{x+w-14},{y+150} L{x+14},{y+150}Z" fill="#b5532f"/>' + path(f'M{x},{y} L{x+12},{y+152} H{x+w-12} L{x+w},{y}')
b = soil(120, 300, 260) + '<path class="o" d="M250,190 q26,38 0,58 q-26,-20 0,-58Z" fill="#f2c14e"/>' + words(350, 200, ['marked', 'food'], 26) + rect(480, 150, 230, 110, GREY, 12) + big(595, 215, 'detector', 28) + arrow(390, 330, 500, 275, 5, '#8d97a8') + big(580, 340, 'will gas come?', 27) + big(250, 500, 'soil from Mars', 27)
save('expl.21.0', 'The test of the Viking robots', b)
b = soil(100, 300, 220) + soil(480, 300, 220) + ''.join(circ(x, y, 12, WHITE) for x, y in scatter(14, 130, 130, 160, 190, 3, 32)) + circ(590, 270, 12, WHITE) + words(210, 495, ['fresh soil:', 'much gas'], 27) + words(590, 495, ['heated first:', 'hardly any gas'], 27)
save('expl.21.1', 'What came out', b)
def anti(x, y, rot, s=1): return g(path('M0,0 V-34 M0,-34 L-20,-62 M0,-34 L20,-62', w=9, col=OK), x, y, s, rot)
b = surface(450) + ''.join(recep(x, 454, 'tri') for x in (160, 400, 640)) + ''.join(spike(*at(400, 230, 106, d), d, 1.5) for d in range(0, 360, 60)) + virus(400, 230, 85) + ''.join(g(path('M36,0 H6 M6,0 L-14,-17 M6,0 L-14,17', w=9, col=OK), *at(400, 230, 152, d), 1, d) for d in range(0, 360, 60)) + lead(630, 145, 568, 214) + big(606, 126, 'antibody', 27, OK, 'start') + big(160, 365, 'receptor', 26) + big(400, 545, 'inside the cell', 27)
save('expl.22.0', 'The spikes are covered', b)
b = rect(430, 300, 270, 90, GREY, 12) + ''.join(circ(x, 420, 32, '#5b6475') for x in (470, 565, 660)) + rect(610, 200, 18, 100, GREY, 4) + rect(590, 165, 64, 42, '#5b6475', 6) + circ(622, 186, 11, WATER)
b += path('M170,520 L180,300 Q190,240 245,240 Q300,240 310,300 L320,520Z', WHITE) + circ(245, 190, 56, WHITE) + el(245, 182, 34, 20, '#a9714b') + dot(234, 182, 4) + dot(256, 182, 4) + rect(208, 196, 74, 32, '#bcdcf0', 8) + path('M300,310 L400,330', w=30, col=INK) + path('M300,310 L400,330', w=23, col=WHITE) + rect(392, 308, 50, 40, GOLD, 6) + big(245, 556, 'white suit, hood and mask', 25) + big(580, 500, 'robot for Mars', 27)
save('expl.22.1', 'Nobody from Earth may fly along', b)

# ---------- flashcards
b = virus(400, 320, 170) + lead(640, 180, 522, 236) + big(650, 176, 'coat', 30, INK, 'start') + lead(640, 430, 452, 350) + big(650, 440, 'genome', 30, INK, 'start'); save('term.0', 'Virus', b)
b = circ(400, 320, 210, WATER) + ''.join(virus(x, y, 34, n=12) for x, y in [(330, 240), (470, 220), (400, 330), (300, 400), (500, 410)]) + lead(640, 160, 502, 212) + big(645, 155, 'virion', 30, INK, 'start') + big(400, 480, 'a drop of water', 28); save('term.1', 'Virion', b)
def rib(x, y, n, w=34, per=18):
    b = ''
    for k in range(n):
        r, c = divmod(k, per); X = x + (c if r % 2 == 0 else per - 1 - c) * w; b += rect(X, y + r * 52, w - 1, 28, [COL[c2] for c2 in 'AUGC'][(k * 7 + k // 3) % 4], 2)
        if c == per - 1 and k < n - 1: b += rect(X, y + r * 52 + 26, w - 1, 27, GREY, 2)
    return b
b = rib(95, 110, 108) + rib(95, 490, 4) + big(400, 450, 'yours: 3,000 million letters', 27) + big(260, 513, 'a flu virus: 13,500 letters', 27, INK, 'start'); save('term.2', 'Genome', b, 'Not to scale: yours would be far longer')
b = ''.join(rect(160 + k * 40, 180 + r * 50, 36, 46, BLUE, 5) for r in range(4) for k in range(12)) + chain(110, 285, 590, 90, 5, 8) + lead(200, 440, 240, 360) + big(200, 470, 'equal blocks of protein', 27, INK, 'middle') + lead(640, 440, 690, 300) + big(620, 470, 'genome', 27); save('term.5', 'Capsid', b)
b = virus(360, 320, 150, True, 12, 'dot') + lead(630, 200, 517, 285) + words(636, 180, ['envelope:', 'skin of fat'], 27, INK, 'start') + lead(630, 420, 536, 420) + big(636, 430, 'spike', 27, INK, 'start'); save('term.6', 'Envelope', b)
b = surface(430) + recep(400, 434, 'tri') + bigspike(400, 392) + line([(400, 200), (400, 330)], 9) + virus(400, 200, 90) + lead(560, 330, 414, 350) + big(566, 338, 'spike', 29, INK, 'start') + lead(240, 360, 364, 395) + big(232, 366, 'receptor', 29, INK, 'end') + big(400, 540, 'cell', 29); save('term.8', 'Receptor', b)
b = el(400, 370, 150, 100, '#b79be0') + el(400, 250, 110, 75, '#b79be0') + letters(148, 300, 'AUGGCAUUCGAAGC', 36) + path('M400,180 Q420,130 470,130', w=5) + ''.join(circ(470 + k * 38, 130 + (k % 2) * 16, 18, [GOLD, GREEN, '#e48ab0'][k % 3]) for k in range(6)) + big(400, 520, 'the strip is the instructions', 27) + big(700, 195, 'new protein', 26); save('term.9', 'Ribosome', b)
b = letters(140, 200, 'AUGGCAUUCGAAG', 40, (8,)) + arrow(400, 270, 400, 330, 8) + letters(140, 350, 'AUGGCAUUAGAAG', 40, (8,)) + big(400, 470, 'one letter changed', 30, NO); save('term.10', 'Mutation', b)
b = ''.join(circ(150 + k * 46, 130 + r * 88, 18, RED if k < n else BLUE) for r, n in enumerate((1, 3, 6, 9, 11)) for k in range(12)); save('term.11', 'Darwinian evolution', b, 'Row by row the red kind becomes common')
b = bact(430, 320, 480, 250, '#d9efcf') + ''.join(poly([at(x, y, 15, 60 * k) for k in range(6)], WHITE) for x, y in [(60, 290), (100, 340), (60, 380)]) + arrow(130, 325, 230, 325, 9) + ''.join(ribo(x, y, 1) for x, y in [(330, 270), (360, 390)]) + arrow(400, 320, 460, 320, 7) + ''.join(rect(x, y, 40, 40, GOLD, 6) for x, y in [(490, 250), (540, 300), (490, 350), (590, 350), (590, 250)]) + big(110, 240, 'sugar', 28) + big(560, 490, 'builds new parts', 28); save('term.12', 'Self-sustaining', b)
b = paper(130, 130, 540, 340, 0) + big(160, 220, 'Life is a system that', 34, INK, 'start') + big(160, 320, 'grows', 34, '#8d97a8', 'start') + line([(155, 310), (265, 310)], 6, f'stroke="{NO}"') + big(290, 320, 'keeps itself going', 34, TEAL, 'start') + big(160, 400, 'and can …', 34, INK, 'start') + pencil(600, 440, 1.3); save('term.13', 'Working definition', b, 'We use it now and change it when we know more')
b = bact(400, 470, 600, 130) + phage(400, 350, 1.9) + big(400, 485, 'bacterium', 29) + lead(570, 220, 455, 265) + big(576, 226, 'phage', 30, INK, 'start'); save('term.14', 'Bacteriophage', b)
b = mimi(230, 290, 130) + tiny(425, 290, 18.5, sp=False) + bact(610, 290, 300, 150) + big(230, 470, 'giant virus', 28) + big(425, 470, 'flu virus', 28) + big(620, 470, 'small bacterium', 28); save('term.15', 'Giant virus', b, 'All three drawn to the same scale')
b = f'<circle cx="220" cy="310" r="60" fill="none" stroke="{RED}" stroke-width="10"/>' + virus(560, 310, 130) + words(220, 440, ['viroid:', 'only a ring of RNA'], 27) + words(560, 490, ['virus: with a coat'], 27); save('term.16', 'Viroid', b)
b = ruler(80, 330, 640, 90) + ''.join(tiny(112 + k * 64, 290, 31, sp=False) for k in range(10)) + big(400, 220, '10 flu viruses = 1,000 nanometres', 29) + words(400, 475, ['A thousand times this length', 'is 1 millimetre.'], 28); save('term.18', 'Nanometre', b)

# ---------- things needed
IC = {
 'news': ('newspaper', rect(-50, -60, 100, 120, '#ddd9cc', 3) + big(0, -32, 'NEWS', 24) + ''.join(line([(-38, y), (38, y)], 3) for y in (-14, 4, 22, 40))),
 'paper': ('plain paper', rect(-42, -58, 84, 116, WHITE, 3)), 'ruler': ('ruler', g(ruler(-70, -18, 140, 36), 0, 0, 1, -20)), 'tapem': ('measuring tape', circ(0, 0, 42, GOLD) + circ(0, 0, 14, WHITE) + rect(38, 24, 50, 18, '#f7e3a1', 2)),
 'pen': ('pen', pencil(0, 0, 1, -35, '#4b62c8')), 'pencil': ('pencil', pencil(0, 0, 1)), 'colour': ('colour pencils', ''.join(pencil(0, -36 + k * 24, .8, 0, c) for k, c in enumerate((RED, BLUE, GREEN, GOLD)))),
 'scissors': ('scissors', path('M-44,40 L40,-44 M44,40 L-40,-44', w=9, col='#8d97a8') + circ(-50, 46, 16, RED) + circ(50, 46, 16, RED)), 'tape': ('sticky tape', circ(0, 0, 44, '#e7d9a0') + circ(0, 0, 22, '#fff6e0')),
 'string': ('string', path('M-60,10 q20,-60 50,-10 q20,50 45,0 q15,-35 35,0', w=6, col='#a9714b')), 'salt1': ('a grain of salt,', el(0, 10, 70, 30, '#39415e') + rect(-4, 4, 8, 8, WHITE, 1)),
 'bowl': ('wide bowl, water', path('M-70,-20 Q-60,50 0,50 Q60,50 70,-20Z', GREY) + el(0, -20, 70, 16, WATER)), 'pori': ('puffed rice', ''.join(el(x, y, 15, 9, WHITE, r) for x, y, r in [(-34, 10, 20), (0, -14, -20), (32, 8, 40), (-10, 24, 0), (18, 32, -30), (-32, -20, 60)])),
 'spoon': ('spoon', el(-36, 0, 26, 18, GREY) + line([(-10, 0), (62, 0)], 9, 'stroke="#8d97a8"')), 'clock': ('clock', clock(0, 0, 46)), 'note': ('notebook', rect(-42, -56, 84, 112, '#4b9fe0', 6) + rect(-30, -48, 66, 96, WHITE, 3)),
 'glasses': ('8 small glasses', ''.join(glass(-76 + k * 40, -58 + r * 62, 32, 50, WHITE, .1) for r in range(2) for k in range(4))), 'water': ('water', rect(-34, -50, 62, 100, WATER, 8) + path('M28,-26 h22 v46 h-22', w=6)), 'oil': ('cooking oil', rect(-32, -28, 64, 84, OIL, 10) + rect(-12, -58, 24, 32, RED, 4)),
 'salt': ('salt', path('M-50,10 Q0,-56 50,10Z', WHITE) + el(0, 18, 60, 16, GREY)), 'sugar': ('sugar', path('M-50,10 Q0,-56 50,10Z', WHITE) + ''.join(rect(x, y, 9, 9, PALE, 1) for x, y in [(-20, -8), (2, -18), (16, -4), (-4, 0)]) + el(0, 18, 60, 16, GREY)), 'turm': ('turmeric', path('M-50,10 Q0,-56 50,10Z', '#e6a817') + el(0, 18, 60, 16, GREY)), 'ghee': ('ghee', rect(-34, -34, 68, 84, '#fbe08a', 8) + rect(-38, -52, 76, 20, '#8d97a8', 4)), 'spoons': ('dry teaspoons', ''.join(g(el(-30, 0, 18, 12, GREY) + line([(-12, 0), (52, 0)], 7, 'stroke="#8d97a8"'), 0, -36 + k * 24) for k in range(4))),
 'cloth': ('dry cloth', rect(-50, -38, 100, 76, '#f5c6c6', 10)),
 'phone': ('phone', rect(-30, -56, 60, 112, '#39415e', 9) + rect(-23, -44, 46, 84, WATER, 2)), 'chart': ('chart paper', rect(-56, -46, 112, 92, '#fdf3d0', 3)), 'board': ('thin cardboard', rect(-56, -40, 112, 80, '#c9a06a', 3)), 'clips': ('paper clips', ''.join(path(f'M{x},30 V-20 a12,12 0 0 1 24,0 V22 a8,8 0 0 1 -16,0 V-14', w=4, col='#5b6475') for x in (-40, 10)))}
def things(key, names):
    n = len(names); per = 3 if n <= 6 else 5 if n in (9, 13) else 4; rows = math.ceil(n / per); b = ''
    for i, k in enumerate(names):
        r, c = divmod(i, per); inrow = min(per, n - r * per); x = 400 + (c - (inrow - 1) / 2) * (800 / per); y = (300 if rows == 1 else 170 + r * 245) if rows < 3 else 120 + r * 185
        lab, ic = IC[k]; b += g(ic, x, y - 15, 1.15 if rows < 3 and per < 5 else .95) + big(x, y + 85, lab, 24 if per < 5 else 22) + (big(x, y + 113, 'a dark plate', 25) if k == 'salt1' else '')
    save(key, '', b)
things('flow.a2', ['news', 'paper', 'ruler', 'tapem', 'pen', 'scissors', 'tape', 'string', 'salt1'][:8] + ['salt1']); things('flow.a3', ['bowl', 'pori', 'spoon', 'clock', 'note']); things('flow.c1', ['board', 'scissors', 'pencil', 'paper', 'tape', 'clips', 'ruler'])
things('flow.e2', ['glasses', 'water', 'oil', 'salt', 'sugar', 'turm', 'ghee', 'spoons', 'cloth', 'clock', 'paper', 'pencil', 'note']); things('flow.p1', ['note', 'pen', 'phone', 'chart', 'colour'])

# ---------- the steps
def tok(x, y, s, r=34, f=None): return circ(x, y, r, f or {'C': '#f3b08a', 'S': '#9fd3a8', 'E': '#aab8ee'}[s]) + big(x, y + r * .35, s, r)
b = ''.join(rect(350 - k * 4, 210 - k * 4, 110, 150, WHITE, 8) for k in range(5)) + big(396, 290, '?', 60, TEAL) + ''.join(tok(x + i * 84, y, c) for x, y in [(316, 130), (316, 470)] for i, c in enumerate('CSE')) + big(170, 140, 'player 1', 27) + big(170, 480, 'player 2', 27) + big(620, 295, 'pile of 20 cards', 27); save('setup.g1.0', '', b)
b = card(70, 180, 280, 210, ['the top card', '?'], WHITE, 32) + tok(520, 330, '', 34, '#dfe3ea') + tok(600, 330, '', 34, '#dfe3ea') + hand(560, 300, 2.2) + big(560, 480, 'nobody may see them yet', 26); save('setup.g1.1', 'Pick in secret', b)
b = ''.join(rect(40 + i * 185, 160, 165, 280, '#fffdf6', 12, 'stroke-dasharray="12 9"') + big(122 + i * 185, 240, str(i), 60, TEAL) + words(122 + i * 185, 300, [['parts', 'passed'], ['part', 'passed'], ['parts', 'passed'], ['parts', 'passed']][i], 26) for i in range(4)); save('setup.g1.2', 'Four heaps', b, 'Where does the cold virus go?')
b = ''.join(card(40 + (i % 4) * 150, 130 + (i // 4) * 140, 132, 112, ['VIRUS'], '#d5edfb', 25) for i in range(12)) + ''.join(rect(660 - k * 4, 250 - k * 4, 100, 120, '#9fb3c8', 8) for k in range(4)) + words(700, 420, ['hosts', 'wait here'], 24); save('setup.g2.0', 'How many of them can get into a human?', b)
b = card(70, 170, 200, 240, ['VIRUS'], '#d5edfb', 32) + card(330, 170, 200, 240, ['HOST'], '#dff2d8', 32) + q(300, 130, 80) + paper(590, 180, 160, 220, 7) + words(670, 440, ['answer sheet'], 25) + big(300, 470, 'do they belong together?', 27); save('setup.g2.1', 'Round 1', b)
b = ''.join(card(100 + c * 102, 95 + r * 115, 90, 102, (['VIRUS'] if (r, c) == (1, 2) else ['HOST'] if (r, c) == (2, 4) else ['']), ('#d5edfb' if (r, c) == (1, 2) else '#dff2d8' if (r, c) == (2, 4) else '#9fb3c8'), 23) for r in range(4) for c in range(6)); save('setup.g2.2', 'Round 2: two cards at a time', b)
b = ''.join(strip(90, 110 + k * 50, 222 if k == 0 else None, 620, None, 44) for k in range(6)) + big(520, 142, 'Original, 100 mm', 27) + ruler(90, 450, 500, 50) + pencil(660, 470); save('setup.e1.0', 'One sheet makes 6 strips', b)
def blank(x, y, n): return slip(x, y, 150, 40) + big(x - 12, y + 30, n, 25, INK, 'end')
b = big(190, 110, 'Chain A', 30, TEAL) + blank(140, 140, '') + ''.join(blank(140, 140 + k * 92, f'A{k}') + arrow(215, 90 + k * 92, 215, 134 + k * 92, 6) for k in range(1, 4)) + big(215, 170, 'original', 24) + big(215, 505, 'and on to A10', 25)
b += big(590, 110, 'Set B', 30, TEAL) + slip(420, 260, 130, 40, 'original') + ''.join(blank(640, 160 + k * 100, f'B{k+1}') + arrow(553, 280, 586, 180 + k * 100, 5) for k in range(3)) + big(650, 505, 'and on to B10', 25); save('setup.e1.1', '', b + big(400, 50, 'What is copied from what?', 32))
b = strip(60, 150, 150, 300) + big(210, 130, '1. look, count to three', 25) + arrow(210, 205, 210, 265, 7) + rect(60, 280, 300, 40, '#9fb3c8', 2) + big(210, 355, '2. turn it over', 25) + arrow(380, 300, 450, 300, 7) + strip(470, 280, None, 290, None) + pencil(560, 250, 1.2, 125) + big(615, 355, '3. draw on the next strip', 24); save('setup.e1.2', 'Look, turn, draw', b)
b = strip(50, 300, 150, 270) + big(185, 370, 'original', 27) + ''.join(strip(490, 180 + k * 120, None, 260, f'B{k+1}') + arrow(335, 320, 436, 200 + k * 120, 6) for k in range(3)); save('setup.e1.3', 'Set B: always from the original', b, 'and so on up to B10')
b = dashed([(180, 120), (180, 470)], NO, 4) + ''.join(strip(150, 170 + k * 100, 190, 500, f'copy {k+1}', 50) for k in range(3)) + rect(330, 140, 340, 310, '#dfe6ef', 10) + q(500, 340, 130) + big(200, 510, 'the lines start here', 26, NO, 'start'); save('setup.e1.4', 'Which of the three is longest?', b)
b = strip(70, 130, 300, 640, None, 50) + ruler(100, 190, 560, 56) + ''.join(rect(150 + c * 170, 300 + r * 50, 166, 46, '#dfe6ef' if r == 0 else WHITE, 2) for r in range(5) for c in range(3)) + ''.join(big(233 + c * 170, 332, t, 27) for c, t in enumerate(('chain A', 'set B', 'part 2'))); save('setup.e1.5', 'Measure and write it down', b)
def axes(xl, yl): return arrow(130, 480, 720, 480, 5) + arrow(130, 480, 130, 110, 5) + big(430, 540, xl, 27) + f'<g transform="translate(75 300) rotate(-90)">{big(0, 0, yl, 27)}</g>'
b = axes('number of the copy', 'length (mm)') + ''.join(line([(130 + k * 54, 474), (130 + k * 54, 490)], 3) + big(130 + k * 54, 512, str(k), 23) for k in range(1, 11)) + pencil(480, 260, 1.5); save('setup.e1.6', 'Draw your graph here', b)
b = ''
for r, (f, n) in enumerate(((WATER, 'water'), (OIL, 'oil'))): b += ''.join(glass(150 + k * 155, 110 + r * 180, 110, 130, f) for k in range(4)) + big(75, 190 + r * 180, n, 28)
b += ''.join(slip(140 + k * 155, 460, 130, 44, n) for k, n in enumerate(('salt', 'sugar', 'turmeric', 'ghee'))); save('setup.e2.0', 'Eight glasses', b)
b = ''.join(rect(90 + c * 210, 120 + r * 82, 204, 76, '#dfe6ef' if r == 0 or c == 0 else WHITE, 4) + (big(192 + c * 210, 168 + r * 82, t, 28) if (t := (['thing', 'water', 'oil'][c] if r == 0 else ['salt', 'sugar', 'turmeric', 'ghee'][r - 1] if c == 0 else '')) else '') for r in range(5) for c in range(3)) + pencil(700, 480, 1.1); save('setup.e2.1', 'Your guesses: tick or cross?', b)
b = glass(290, 260, 220, 250, WATER) + el(440, 190, 46, 26, GREY) + path('M400,186 Q440,140 482,186Z', WHITE) + line([(484, 184), (640, 120)], 12, 'stroke="#8d97a8"') + hand(680, 130, 1.2, -80) + big(180, 200, 'salt first', 28) + big(400, 560, 'water', 28); save('setup.e2.2', 'A quarter of a teaspoon, 30 stirs', b)
b = glass(120, 260, 200, 240, OIL) + el(230, 190, 46, 26, GREY) + line([(274, 184), (400, 130)], 12, 'stroke="#8d97a8"') + rect(430, 300, 130, 100, '#f5c6c6', 10) + big(495, 435, 'dry cloth', 26) + clock(670, 320, 70, 'write the time') + big(220, 540, 'oil', 28); save('setup.e2.3', 'Now the oil, with a dry spoon', b)
b = paper(360, 130, 250, 330) + glass(385, 220, 190, 220, '#dfe6ef', .6) + q(480, 395, 90) + path('M90,310 Q170,240 250,310 Q170,380 90,310Z', WHITE) + circ(170, 310, 30, '#6b4a2f') + dashed([(260, 310), (375, 310)]) + big(485, 505, 'white paper behind the glass', 26) + big(170, 430, 'you', 28); save('setup.e2.4', 'Look through the side', b)
open(f'{O}/setup.e2.5.svg', 'w').write(wrap(sky + path('M0,330 Q150,250 300,300 T600,280 T800,320 V600 H0Z', '#9c6530') + path('M-10,420 Q200,360 420,400 T810,370 V610 H-10Z', '#33261f') + big(400, 530, '?', 110, WHITE) + big(400, 60, 'A lake on Titan', 34)))
b = paper(50, 110, 290, 400) + big(195, 155, 'Vaccination card', 27, TEAL) + ''.join(big(75, 210 + k * 56, n, 28, INK, 'start') + line([(200, 212 + k * 56), (310, 212 + k * 56)], 3, 'stroke="#aab4c4"') for k, n in enumerate(('OPV', 'IPV', 'MR', 'Rota', 'Hep B'))) + ''.join(rect(390 + c * 128, 130, 122, 360, WHITE, 4) + words(451 + c * 128, 165, t, 22) for c, t in enumerate((['live but', 'weakened'], ['inacti-', 'vated'], ['one part'])))
save('setup.a1.0', '', b + big(400, 60, 'Who goes into which column?', 32))
b = paper(130, 110, 420, 380) + big(340, 200, 'live', 46) + big(340, 300, 'killed', 46) + big(340, 400, 'inactivated', 46) + q(660, 360, 170); save('setup.a1.1', 'Can you kill a virus?', b)
b = ''.join(slip(70 + (i % 2) * 345, 110 + (i // 2) * 88, 315, 66, w) for i, w in enumerate(('live', 'killed', 'survive', 'attack', 'particle', 'crystal', 'inactivate', 'assemble'))) + f'<ellipse cx="250" cy="510" rx="60" ry="26" fill="none" stroke="{OK}" stroke-width="6"/>' + big(325, 519, 'living', 26, OK, 'start') + f'<rect x="440" y="484" width="110" height="50" fill="none" stroke="{NO}" stroke-width="6"/>' + big(565, 519, 'chemical', 26, NO, 'start'); save('setup.a1.2', 'Ring or box?', b)
b = el(360, 330, 270, 150, '#39415e') + el(360, 320, 210, 108, '#4d5675') + rect(355, 315, 9, 9, WHITE, 1) + lead(560, 130, 372, 308) + big(565, 120, 'one grain of salt', 27) + q(700, 340, 150); save('setup.a2.0', '', b)
b = dot(90, 190, 4, NO) + words(90, 140, ['flu virus', ], 24) + big(90, 240, '1 mm', 25) + dot(230, 190, 16, '#4b9fe0') + big(230, 140, 'mimivirus', 24) + big(230, 240, '7 mm', 25) + rect(330, 170, 92, 46, GREEN, 22) + big(376, 140, 'bacterium', 24) + big(376, 250, '2 cm', 25) + circ(620, 200, 120, '#e57368') + words(620, 195, ['red blood cell', '7 and a half cm'], 23)
b += path('M60,560 A230,230 0 0 1 470,480', w=5) + dot(262, 560, 6) + line([(262, 560), (425, 398)], 4, 'stroke="#a9714b"') + pencil(430, 375, .8, 130, '#4b62c8') + big(270, 490, 'string, 30 cm', 24, INK, 'end') + words(620, 460, ['newspaper circle', 'for the cheek cell:', '60 cm across'], 25); save('setup.a2.1', '10,000 times as big', b)
b = circ(260, 330, 200, '#ddd9cc') + big(260, 220, 'cheek cell', 27) + circ(200, 340, 25, '#e57368') + '<rect x="270" y="328" width="13" height="7" rx="3" fill="#3f8f3f"/>' + dot(330, 380, 3, NO) + big(200, 400, 'blood cell', 23) + big(300, 315, 'bacterium', 23) + big(350, 420, 'virus', 23) + path('M500,440 H760', w=18, col=GOLD) + ''.join(line([(510 + k * 24, 432), (510 + k * 24, 448)], 3) for k in range(11)) + big(630, 400, '3 metres', 30) + words(630, 490, ['= one grain of salt'], 26); save('setup.a2.2', 'Lay them on the cell', b)
def bowl(grains): return el(400, 320, 300, 190, GREY) + el(400, 310, 262, 158, WATER) + ''.join(el(x, y, 12, 8, '#fffdf6', r) for x, y, r in grains)
GR = [(x, y, (i * 47) % 180) for i, (x, y) in enumerate([p for p in scatter(80, 160, 165, 480, 290, 11, 42) if ((p[0] - 400) / 240) ** 2 + ((p[1] - 310) / 138) ** 2 < 1][:30])]
save('setup.a3.0', 'About 30 grains, far apart', bowl(GR), 'Count the pieces straight away')
b = clock(150, 260, 80) + paper(330, 150, 400, 260) + ''.join(big(360, 210 + k * 80, t, 28, INK, 'start') + rect(600, 176 + k * 80, 90, 50, '#fffdf6', 4) for k, t in enumerate(('at the start', 'after 1 minute', 'after 3 minutes'))) + big(530, 460, 'number of pieces', 27); save('setup.a3.1', "Don't touch. Watch and count.", b)
save('setup.a3.2', 'Stir gently, then watch again', bowl(GR) + el(470, 330, 34, 22, '#8d97a8') + line([(490, 315), (650, 130)], 14, 'stroke="#8d97a8"') + path('M360,360 a90,60 0 0 0 160,20', w=5) + arrow(512, 392, 524, 372, 5))
b = bottle(240, 260, False, 'A') + bottle(560, 260, False, 'B') + ''.join(el(x, 160, 30, 15, GREY) + el(x, 157, 22, 9, OIL) + line([(x - 30, 160), (x - 130, 125)], 8, 'stroke="#8d97a8"') + f'<path class="o" d="M{x+26},176 q10,18 0,26 q-10,-8 0,-26Z" fill="{OIL}"/>' for x in (214, 534)) + ''.join(f'<path class="o" d="M610,{y} q12,18 0,26 q-12,-8 0,-26Z" fill="#6cc06c"/>' for y in (130, 170, 210)) + big(150, 105, 'oil', 29) + big(470, 105, 'oil', 29) + big(700, 165, 'soap,', 29) + big(700, 199, '5 drops', 29) + big(400, 410, 'water', 29) + line([(355, 402), (300, 402)], 3) + line([(445, 402), (500, 402)], 3); save('setup.a4.0', 'Oil into both, soap only into B', b, 'Where will the oil go?')
b = g(rect(-50, -90, 100, 180, '#dfe6ef', 18) + rect(-30, -118, 60, 30, RED, 5) + big(0, 15, '?', 60, TEAL), 260, 300, 1.2, 15) + hand(330, 330, 1.5, -70) + arrow(150, 250, 110, 200, 6) + arrow(140, 360, 100, 410, 6) + arrow(390, 200, 430, 160, 6) + clock(620, 290, 80, 'look for 2 minutes'); save('setup.a4.1', 'Shake each one 20 times', b)
def soapm(x, y, rot, s=1): return g(path('M0,0 q14,-10 28,0 q14,10 28,0 q14,-10 28,0', w=7, col=FAT) + circ(-10, 0, 15, '#4b9fe0'), x, y, s, rot)
b = soapm(120, 200, 0, 2) + big(110, 275, 'likes water', 26, '#2f6fb5') + big(260, 155, 'likes fat', 26, '#b8651b') + big(200, 110, 'soap', 27) + virus(560, 330, 130, True, 10, 'dot') + lead(330, 420, 426, 380) + words(215, 420, ['skin of fat'], 27) + big(560, 570, 'a flu virus', 27) + lead(340, 500, 416, 436) + big(290, 510, 'spike', 27); save('setup.a4.2', '', b)
b = circ(150, 290, 105, '#e0a04e') + el(150, 330, 60, 24, '#33261f') + circ(400, 290, 105, '#eef4fa') + '<path d="M400,290 L400,185 A105,105 0 0 1 505,290Z" fill="#2f6fb5" stroke="#1f2440" stroke-width="4"/><path d="M400,290 L400,212 A78,78 0 0 1 478,290Z" fill="#a98d6a" stroke="#1f2440" stroke-width="3"/>' + circ(650, 290, 105, '#f4e3a8') + ''.join(path(f'M{565},{y} q40,-18 85,0 t85,0', w=8, col='#d8b95e') for y in (250, 290, 330))
b += words(150, 440, ['Titan:', 'methane lakes,', '180 below zero'], 25) + words(400, 440, ['Europa:', 'a salty sea', 'under the ice'], 25) + words(650, 440, ['Venus:', 'clouds of', 'acid drops'], 25); save('setup.a5.0', 'Choose a world', b)
b = paper(50, 100, 420, 420) + big(260, 320, 'your being', 30, '#8d97a8') + ''.join(big(510, 170 + k * 95, t, 28, INK, 'start') + line([(510, 190 + k * 95), (760, 190 + k * 95)], 3) for k, t in enumerate(('liquid', 'energy', 'skin', 'instructions'))); save('setup.a5.1', 'Four things to write', b)
b = ''.join(rect(90, 160 + k * 105, 60, 60, WHITE, 6) + big(175, 200 + k * 105, t, 28, INK, 'start') for k, t in enumerate(('is there chemistry?', 'do they keep going?', 'can they evolve?'))) + rect(520, 300, 200, 75, GREY, 10) + ''.join(circ(x, 400, 26, '#5b6475') for x in (550, 620, 690)) + rect(640, 210, 14, 90, GREY, 3) + rect(615, 175, 62, 42, '#5b6475', 6) + q(560, 250, 80) + big(620, 480, 'what can I measure?', 25); save('setup.a5.2', "NASA's three questions", b)
b = ''.join(slip(50 + (i % 4) * 180, 130 + (i // 4) * 90, 155, 66, str(i + 1)) for i in range(8)) + ''.join(rect(60 + i * 350, 340, 330, 170, '#fffdf6', 12, 'stroke-dasharray="12 9"') + big(225 + i * 350, 390, t, 29, TEAL) for i, t in enumerate(('alive', 'not alive'))); save('setup.a6.0', 'Which side does each fact help?', b)
def chair(x, y, d): return path(f'M{x},{y} v-110 M{x},{y-45} h{60*d} M{x},{y} v40 M{x+60*d},{y-45} v85', w=10, col='#8a5a33')
b = rect(250, 290, 300, 24, '#c9a06a', 4) + rect(280, 314, 16, 120, '#c9a06a', 2) + rect(504, 314, 16, 120, '#c9a06a', 2) + chair(130, 394, 1) + chair(670, 394, -1) + clock(400, 225, 48) + ''.join(slip(x, 270, 44, 18) for x in (270, 484)) + path('M180,180 Q400,60 620,180', w=6, col=TEAL) + arrow(600, 168, 624, 184, 6, TEAL) + path('M620,480 Q400,560 180,480', w=6, col=TEAL) + arrow(200, 490, 178, 478, 6, TEAL) + big(400, 100, 'then swap sides', 27, TEAL) + big(130, 250, 'alive', 28) + big(670, 250, 'not alive', 28); save('setup.a6.1', '', b)
b = ''.join(paper(60 + i * 350, 150, 330, 330) + words(225 + i * 350, 200, t, 27, TEAL) + ''.join(line([(85 + i * 350, 290 + k * 50), (365 + i * 350, 290 + k * 50)], 3, 'stroke="#aab4c4"') for k in range(4)) for i, t in enumerate((['best reason for', 'alive'], ['best reason for', 'not alive']))); save('setup.a6.2', 'One reason for each side', b)
b = paper(90, 90, 620, 440) + ''.join(big(120, 140 + k * 42, t, 27, INK, 'start') for k, t in enumerate(('1. Is a virus alive?', '2. Why do you think so?', '3. Is a dry seed alive?'))) + ''.join(rect(120 + c * 187, 260 + r * 23, 184, 21, '#dfe6ef' if r == 0 else WHITE, 1) for r in range(11) for c in range(3)); save('setup.p1.0', 'Three questions, ten rows', b)
b = rect(140, 150, 180, 330, '#39415e', 24) + rect(156, 190, 148, 240, WATER, 6) + big(230, 325, 'Hello?', 30) + paper(420, 160, 270, 310, 9) + pencil(700, 420, 1.3, -55, '#4b62c8'); save('setup.p1.1', 'Ask nine more people', b)
b = arrow(90, 400, 90, 130, 5) + line([(90, 400), (430, 400)], 5) + ''.join(rect(115 + k * 105, 170, 80, 228, 'none', 3, 'stroke-dasharray="10 8"') + words(155 + k * 105, 435, t, 24) for k, t in enumerate((['alive'], ['not', 'alive'], ['not', 'sure']))) + ''.join(box(480, 120 + k * 100, 290, 84, t, WHITE, 25) for k, t in enumerate((['what it does'], ["what it's made of"], ['genes, evolves'], ['something else']))); save('setup.p1.2', 'Your chart and four kinds of reasons', b)
LOCK = lambda x, y, s=32: f'<path class="o" d="M{x},{y} h{3*s} v{s} h{s} v{s} h{2*s} v{-s} h{s} v{-s} h{3*s} v{5*s} h{-10*s}Z" fill="#c9a06a"/>'
def vkey(x, y, s=32, L=5): return f'<path class="o" d="M{x-2*s},{y-s} h{s} v{s} h{2*s} v{-s} h{s} v{-L*s} h{-4*s}Z" fill="#e57368"/>' + path(f'M{x-1.6*s},{y-3*s} l{.8*s},{-.6*s} l{.8*s},{.6*s} l{.8*s},{-.6*s} l{.8*s},{.6*s}', w=4)
def fkey(x, y, s=32, L=6): return rect(x - s, y - L * s, 2 * s, L * s, '#8cc97a', 2)
b = LOCK(50, 350, 36) + line([(158, 336), (302, 336)], 3) + big(230, 326, '4 cm', 24) + big(230, 462, '2 cm', 24) + big(345, 375, '1 cm', 24) + big(345, 411, '1 cm', 24) + big(230, 515, 'lock: 10 cm square', 25) + vkey(520, 400, 34, 6) + fkey(690, 400, 34, 7) + words(520, 440, ['virus key', '4 cm wide,', 'tip 2 cm'], 24) + words(690, 510, ['friendly key', '2 cm wide'], 24); save('setup.c1.0', 'One lock and two keys', b)
b = LOCK(60, 370, 32) + vkey(220, 300, 32, 4) + arrow(310, 220, 310, 330, 6) + LOCK(440, 370, 32) + fkey(600, 300, 32, 5) + arrow(660, 220, 660, 330, 6) + big(220, 100, 'virus key', 27) + big(600, 100, 'friendly key', 27); save('setup.c1.1', 'Keep it flat and slide', b, 'Test each key five times')
b = g(vkey(0, 130, 46, 5), 300, 245) + dashed([(217, 325), (217, 100)], NO, 5) + dashed([(383, 325), (383, 100)], NO, 5) + g(IC['scissors'][1], 560, 250, 1.6, 90) + words(300, 440, ['cut 2 mm off', 'on each side'], 28) ; save('setup.c1.2', 'The key changes a little', b)
MSG = 'AUGGCAUUCGAAGCUUACGGAUCC'
b = letters(40, 120, MSG, 30) + rect(90, 250, 180, 230, '#4b9fe0', 8) + big(180, 372, 'a book', 28, WHITE) + clock(420, 340, 80, '5 seconds') + paper(560, 290, 200, 110) + big(660, 440, 'your slip', 27); save('setup.c2.0', 'Look, cover, write', b)
b = letters(44, 170, MSG, 27, (), 9) + letters(44, 300, MSG, 27, (), 9) + pencil(220, 410, 1.3, -60) + big(400, 140, 'the copy before', 27) + big(400, 280, 'your new copy', 27) + words(520, 430, ['groups of three,', 'or compare letter by letter'], 26); save('setup.c2.1', 'Two usual ways', b)
b = ''.join(rect(60 + c * 230, 130 + r * 90, 224, 84, '#dfe6ef' if r == 0 or c == 0 else WHITE, 4) + (big(172 + c * 230, 182 + r * 90, t, 26) if (t := ([' ', 'wrong letters', 'time'][c] if r == 0 else ['no checking', 'usual way', 'my way'][r - 1] if c == 0 else '')) else '') for r in range(4) for c in range(3)); save('setup.c2.2', 'Three runs', b)

# ---------- story, things you may have seen, card game
MIX = ['#8a4b1c', '#c99a62', '#e6d2b0', '#eee6d4'] + ['#d5edfb'] * 6
b = ''.join(f'<path d="M{30+i*75},{300} h60 l-6,110 h-48Z" fill="{c}"/>' + path(f'M{24+i*75},250 L{36+i*75},412 H{84+i*75} L{96+i*75},250', w=5, col='#7a8496') + big(60 + i * 75, 450, str(i + 1), 26) for i, c in enumerate(MIX)) + el(98, 180, 24, 15, GREY) + line([(120, 176), (215, 130)], 8, 'stroke="#8d97a8"') + path('M70,210 Q96,160 126,210', w=5) + arrow(122, 200, 130, 225, 5) + rect(0, 470, 800, 130, '#c9a06a', 0); save('story.2', 'One spoonful from each to the next', b)
b = rect(190, 100, 420, 400, '#f3c6d4', 12) + big(400, 160, 'Vaccination card', 34) + ''.join(rect(220, 190 + k * 70, 360, 62, WHITE, 3) + big(240, 232 + k * 70, n, 32, TEAL, 'start') + big(560, 230 + k * 70, t, 24, INK, 'end') for k, (n, t) in enumerate((('OPV', 'drops in the mouth'), ('IPV', 'injection'), ('MR', 'injection'), ('BCG', 'injection')))); save('spot.0', '', b)
b = el(400, 330, 290, 180, GREY) + el(400, 325, 210, 125, '#dfe6ef') + el(340, 340, 90, 50, OIL) + ''.join(circ(x, y, r, WHITE) for x, y, r in [(430, 280, 22), (470, 310, 30), (440, 350, 26), (500, 360, 20), (410, 320, 18), (480, 270, 15)]) + big(200, 110, 'grease', 29) + lead(225, 122, 310, 318) + big(600, 110, 'soap', 29) + lead(590, 122, 478, 296); save('spot.2', '', b)
b = kid(190, 330, 2.1, WHITE) + path('M150,292 Q190,370 230,292', w=7, col='#5b6475') + circ(190, 352, 12, GREY) + kid(450, 360, 1.5, '#4b9fb5') + kid(640, 340, 2, '#d9713c') + rect(0, 430, 800, 170, '#c9a06a', 0) + paper(250, 395, 150, 80, 2) + big(190, 510, 'doctor', 30) + big(450, 510, 'child', 30) + big(640, 510, 'parent', 30) + big(330, 140, "“It's a virus, so no antibiotics.”", 28); save('spot.6', '', b)
open(f'{O}/card.g1.cold.svg', 'w').write(wrap(rect(40, 400, 720, 130, GOLD, 60) + ''.join(ring(x, 300, 82, 18, 26) + coil(x, 300, 52, 7) for x in (210, 400, 590))))
b = '<rect width="800" height="600" fill="#232b4a"/><path d="M0,520 L360,90 L640,420 L90,600 H0Z" fill="#fff3b0" opacity=".35"/>' + g(rect(-70, -34, 130, 68, GREY, 8) + poly([(60, -34), (100, -56), (100, 56), (60, 34)], GOLD), 70, 540, 1, -48)
def leaflet(x, y, rot, s=1): return g('<path class="o" d="M0,0 Q40,-50 100,-34 L112,-20 L132,-22 Q165,-10 180,0 Q165,10 132,24 L112,20 L100,34 Q40,50 0,0Z" fill="#a9d977"/><path d="M30,-20 Q60,-44 84,-28 Q76,-8 44,-4Z M100,8 Q126,2 146,12 Q118,24 104,20Z M104,-22 Q128,-20 140,-8 Q118,-4 106,-8Z M40,10 Q62,8 82,24 Q58,32 40,10Z" fill="#3f8f3f"/>' + line([(0, 0), (176, 0)], 3), x, y, s, rot)
b += path('M330,500 Q360,360 380,200', w=9, col='#3f8f3f') + leaflet(378, 210, -80, 1.05) + leaflet(366, 290, -20, 1.05) + leaflet(370, 290, 200, 1.05) + leaflet(352, 390, 5, .95) + leaflet(352, 390, 190, .95)
b += hand(660, 440, 2.1) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="15" fill="#6cc06c" stroke="#1f2440" stroke-width="3"/>' for x, y in [(711, 344), (758, 424)]) + big(640, 594, 'green from the sap', 26, WHITE)
open(f'{O}/story.3.svg', 'w').write(wrap(b))


# the terrace in the story: ten grow bags on bricks; Nila in teal with a bun, Kathir in yellow
from people_scene import person
def growbag(x, y, s=1, fruit=True):
    """a tomato plant with clean green leaves in a grow bag on two bricks; y is the floor"""
    b = ''.join(rect(a, -24, 34, 24, '#b5583a', 2) for a in (-40, 6)) + line([(0, -120), (-4, -190), (3, -285)], 9, 'stroke="#3f8f3f"')
    b += ''.join(g(el(30, 0, 30, 15, '#5fae4a') + line([(0, 0), (52, 0)], 2), 0, h, 1, r) for h, r in ((-165, -25), (-175, 205), (-215, -30), (-225, 215), (-262, -40), (-262, 220), (-285, -90)))
    if fruit: b += circ(-20, -192, 12, RED) + circ(24, -238, 11, '#e8753a')
    return g(b + path('M-38,-112 L38,-112 L44,-26 L-44,-26Z', '#ece7da') + el(0, -112, 38, 10, '#6a4630') + path('M-38,-98 Q0,-84 38,-98', w=3), x, y, s)
def terrace(wall, floor): return f'<rect width="800" height="600" fill="#fbe3bd"/>' + circ(690, 90, 42, '#ffd25e') + ''.join(rect(x, y, w, 400, c, 2) for x, y, w, c in ((20, 170, 110, '#e9b58c'), (250, 130, 90, '#dfa27c'), (430, 180, 130, '#e9b58c'))) + rect(-10, wall, 820, floor - wall, '#d9c3a0', 0) + rect(-10, wall, 820, 20, '#c7ab82', 0) + rect(-10, floor, 820, 620 - floor, '#cf9f78', 0)
save('story.0', '', terrace(250, 430) + person(84, 300, 1.25, '#4f9a96', ((-34, 76), (66, 6)), 'bun', skirt='#d9a13b') + ''.join(growbag(184 + k * 63, 500, .7, k % 3 != 1) + big(184 + k * 63, 536, str(k + 1), 25) for k in range(10)))
b = terrace(200, 400) + ''.join(growbag(x, 440, 1.05) + big(x, 478, n, 30) for x, n in ((430, '8'), (610, '9'), (725, '10')))
b += person(170, 260, 1.55, '#4f9a96', ((6, 62), (30, 62)), 'bun', skirt='#d9a13b') + ''.join(circ(x, y, r, WHITE) for x, y, r in ((176, 352, 14), (200, 340, 16), (226, 352, 14), (202, 364, 15), (186, 388, 7), (214, 402, 8))) + rect(240, 490, 130, 50, '#c9a06a', 4) + rect(252, 466, 50, 24, '#f6c9d6', 8) + rect(312, 438, 42, 52, GREY, 4) + path('M354,448 q20,14 0,30', w=5)
save('story.4', '', b + person(520, 375, 1.15, '#f2c14e', ((-34, 54), (34, 54))) + rect(480, 424, 80, 84, '#ffffff', 4) + line([(484, 490), (556, 490)], 5, f'stroke="{BLUE}"') + big(270, 574, 'soap', 27) + big(350, 574, 'water', 27))

def veinleaf(x, y, s, rot):
    """a bhindi leaf with the yellow net that the yellow vein virus makes"""
    T = [(-172, 150), (-130, 215), (-90, 260), (-50, 215), (-8, 150)]; d = f'M0,0'
    for k, (a, l) in enumerate(T):
        tx, ty = at(0, 0, l, a); cx1, cy1 = at(0, 0, l * .8, a - 20); cx2, cy2 = at(0, 0, l * .8, a + 20); n = at(0, 0, 128, a + 20) if k < 4 else (0, 0)
        d += f' Q{cx1:.0f},{cy1:.0f} {tx:.0f},{ty:.0f} Q{cx2:.0f},{cy2:.0f} {n[0]:.0f},{n[1]:.0f}'
    Y = 'stroke="#ffe23d"'; v = ''
    for a, l in T:
        v += line([(0, 0), at(0, 0, l * .97, a)], 8, Y)
        for t in (.3, .48, .66, .82):
            m = at(0, 0, l * t, a); v += ''.join(line([m, (m[0] + 75 * math.cos(math.radians(a + e)), m[1] + 75 * math.sin(math.radians(a + e)))], 4, Y) for e in (-48, 48))
    v += ''.join(line([at(0, 0, r + (k % 2) * 10, a) for k, a in enumerate(range(-190, 12, 10))], 3, Y) for r in (55, 85, 115, 145, 175, 205))
    return g(line([(0, 0), (6, 110)], 12, 'stroke="#4f8f3a"') + f'<clipPath id="vl"><path d="{d}Z"/></clipPath><path d="{d}Z" fill="#4c9a44"/><g clip-path="url(#vl)">{v}</g>' + path(d + 'Z', w=5), x, y, s, rot)
def bhindi(x, y, r, s=1): return g(path('M0,-16 Q70,-16 130,0 Q70,16 0,16Z', '#7fb956') + line([(6, 0), (112, 0)], 3) + rect(-14, -19, 20, 38, '#5d9440', 6) + line([(-14, 0), (-30, 0)], 9), x, y, s, r)
b = '<rect width="800" height="600" fill="#e9d6b4"/>' + el(540, 400, 220, 130, '#c08a4c') + el(540, 385, 190, 98, '#8f6233') + ''.join(bhindi(x, y, r) for x, y, r in ((430, 350, 10), (600, 330, 35), (460, 410, -14), (560, 380, 8), (540, 440, -6), (440, 385, 24), (590, 425, -20)))
save('spot.1', '', b + veinleaf(235, 360, 1.05, -12) + big(235, 560, 'a net of yellow veins', 30) + lead(235, 530, 222, 320) + big(560, 575, 'bhindi', 30))
b = '<rect width="800" height="600" fill="#a0764c"/>' + rect(90, 50, 620, 510, '#f6f3ea', 4) + big(400, 110, 'THE DAILY NEWS', 38) + line([(120, 130), (680, 130)], 4) + big(400, 205, 'New variant of flu virus', 46) + line([(120, 235), (680, 235)], 3) + ''.join(line([(130, y), (390 - (y % 3) * 20, y)], 8, 'stroke="#b9b5a8"') for y in range(275, 530, 30)) + virus(555, 390, 78, True, 12)
save('spot.5', '', b)

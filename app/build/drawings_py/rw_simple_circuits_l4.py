"""The pictures of sci.electricity.simple-circuits.L4 (bulbs in a row and side by side): opening, cards, every step, flashcards.
python3 app/build/drawings_py/rw_simple_circuits_l4.py <out dir>   writes <slot key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Blue dots are electrons: out at minus (left end of the batteries), in at plus (right end)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, poly, INK
from l45_h4 import rect, path, thin
from l5_two_strands import TEAL
from l4_battery_loops import bigbulb, g, lab, head, foot, tri, arrow, point, eline, electron, dots, wire, cross, heat, bulb, row, rowlen, led, BLUE, RED, GREY, COPPER, GREEN
def dashed(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>'
BG, PAPER, WOOD, YEL, ORANGE, SKIN = '#fff6e0', '#fffef8', '#9a6a43', '#ffe14a', '#e8731c', '#b97a4f'
BLACKW, REDW = '#4b5162', '#d2493a'

# ---------- a bulb in its holder: screws at (x - 46, y + 80) and (x + 46, y + 80) ----------
def hold(x, y, look='dark'):
    b = rect(x - 62, y + 66, 124, 28, WOOD, 7)
    b += bulb(x, y, look) if look != 'out' else rect(x - 20, y + 46, 40, 22, GREY, 4) + f'<ellipse cx="{x}" cy="{y + 47}" rx="15" ry="5" fill="{INK}"/>'
    return b + circ(x - 46, y + 80, 8, '#e8c34a') + circ(x + 46, y + 80, 8, '#e8c34a')
def box2(x, y, n=2, L=92):  # batteries one behind the other in a holder; gives the drawing and both ends
    w = rowlen([1] * n, L); l = x - w / 2; body, r = row(l, y, [1] * n, L, 42)
    return rect(l - 10, y - 32, w + 20, 64, '#d8cdb4', 9) + body, l - 10, r + 10
def up(x, y, d=-90): return tri(x, y, d, INK, 15)
def series(x, y, looks, W=420, H=230, el=False, n=2, arrows=True):
    k = len(looks); xs = [x + (i - (k - 1) / 2) * (W / k) for i in range(k)]; sy, by = y + 80, y + H; b, l, r = box2(x, by, n); L, R = x - W / 2 - 50, x + W / 2 + 50
    ps = [[(l, by), (L, by), (L, sy), (xs[0] - 46, sy)]] + [[(a + 46, sy), (c - 46, sy)] for a, c in zip(xs, xs[1:])] + [[(xs[-1] + 46, sy), (R, sy), (R, by), (r, by)]]
    o = wire(ps[0], BLACKW) + ''.join(wire(p) for p in ps[1:-1]) + wire(ps[-1], REDW)
    if el: o = ''.join(wire(p) + dots(p) for p in ps)
    if arrows: o += arrow(L - 28, by - 15, L - 28, by - 95, INK, 6, 15) + arrow(R + 28, by - 95, R + 28, by - 15, INK, 6, 15)
    return o + b + ''.join(hold(a, y, q) for a, q in zip(xs, looks))
def ladder(x, y, looks, W=340, gap=195, n=2, el=False, arrows=True, cols=None):
    L, R = x - W / 2, x + W / 2; ys = [y + i * gap + 80 for i in range(len(looks))]; by = ys[-1] + 105; b, l, r = box2(x, by, n); o = ''
    lp, rp = [(l, by), (L, by), (L, ys[0])], [(R, ys[0]), (R, by), (r, by)]
    rungs = [([(L, q), (x - 46, q)], [(x + 46, q), (R, q)]) for q in ys]
    for i, (p, q) in enumerate(rungs): c = cols[i] if cols else COPPER; o += wire(p, c) + wire(q, c) + (dots(p) + dots(q) if el else '')
    o += wire(lp, COPPER if el else BLACKW) + wire(rp, COPPER if el else REDW) + (dots(lp) + dots(rp) if el else '')
    if arrows: o += arrow(L - 30, by - 5, L - 30, by - 75, INK, 6, 15) + arrow(R + 30, by - 75, R + 30, by - 5, INK, 6, 15)
    return o + b + ''.join(hold(x, q - 80, k) for q, k in zip(ys, looks))

# ---------- signs ----------
W5 = lambda p, c=INK: eline(p, c, 6)
def sb(x, y, lit=False, r=28, f=None): return circ(x, y, r, f or (YEL if lit else '#fff')) + thin(x - r * .7, y - r * .7, x + r * .7, y + r * .7, INK, 5) + thin(x - r * .7, y + r * .7, x + r * .7, y - r * .7, INK, 5)
def sc(x, y, bg=PAPER, plus=True):  # battery sign lying in a level wire, plus on the left
    return f'<rect x="{x - 9}" y="{y - 8}" width="18" height="16" fill="{bg}"/>' + thin(x - 10, y - 34, x - 10, y + 34, INK, 6) + thin(x + 10, y - 17, x + 10, y + 17, INK, 13) + (lab(x - 34, y - 16, '+', 36, RED) if plus else '')
def ss(x, y, closed=False, bg=PAPER):
    return f'<rect x="{x - 32}" y="{y - 8}" width="64" height="16" fill="{bg}"/>' + W5([(x - 32, y), (x + 32, y) if closed else (x + 24, y - 38)]) + f'<circle cx="{x - 32}" cy="{y}" r="8" fill="{INK}"/><circle cx="{x + 32}" cy="{y}" r="8" fill="{INK}"/>'
def item(k, x, y, bg):
    return sb(x, y, k == 'B') if k in 'bB' else sc(x, y, bg) if k == 'c' else ss(x, y, k == 'S', bg)
def dia(x, y, w, rows, gap=110, bg=PAPER, bat='c'):  # rows of signs between two upright wires; the lowest row is the battery's
    b = ''; l, r = x - w / 2, x + w / 2; rows = rows + [bat]; h = gap * (len(rows) - 1)
    b += W5([(l, y), (l, y + h)]) + W5([(r, y), (r, y + h)])
    for i, rw in enumerate(rows):
        yy = y + i * gap; b += W5([(l, yy), (r, yy)]) + ''.join(item(k, l + w * (j + 1) / (len(rw) + 1), yy, bg) for j, k in enumerate(rw))
    return b
def orsw(x, y, w, a, b_, lit, bg=PAPER):  # two switches side by side, then a bulb
    l, r = x - w / 2, x + w / 2; m = l + w * .58; k = (l + 40 + m) / 2; b = W5([(l + 40, y), (l, y), (l, y + 200), (r, y + 200), (r, y), (m, y)]) + W5([(l + 40, y - 50), (m, y - 50), (m, y + 50), (l + 40, y + 50), (l + 40, y - 50)])
    return b + ss(k, y - 50, a, bg) + ss(k, y + 50, b_, bg) + sb((m + r) / 2, y, lit) + sc(x, y + 200, bg)
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 6)

# ---------- things ----------
def coin(x, y, longplus=True, lit=None, q=False, s=1, names=True):  # a coin battery seen from its edge, plus on the left; an LED sits over it
    lit = longplus if lit is None else lit; b = led(0, -140, lit); h = (70, 10) if longplus else (10, 70)
    b += thin(-14, -110, -25, -85, INK, 5) + thin(14, -110, 25, -85, INK, 5) + thin(-25, -85, -25, h[0], INK, 5) + thin(25, -85, 25, h[1], INK, 5) + rect(-20, -60, 40, 190, GREY, 8)
    if names: b += lab(-62, 122, '+', 44, RED) + lab(62, 122, '−', 44, BLUE)
    if q: b += lab(72, -130, '?', 50, RED)
    return g(b, x, y, s)
def bigled(x, y, s=1): return g(f'<path d="M-45,40 L-45,-30 Q-45,-80 0,-80 Q45,-80 45,-30 L45,40 Z" fill="#ff6a55" stroke="{INK}" stroke-width="4"/>' + rect(-56, 36, 112, 20, '#ff6a55', 4) + thin(-22, 56, -22, 220, '#7b8294', 8) + thin(22, 56, 22, 160, '#7b8294', 8), x, y, s)
def nine(x, y, s=1): return g(rect(-38, -66, 24, 18, GREY, 4) + rect(12, -66, 28, 18, GREY, 2) + rect(-50, -48, 100, 130, '#3a7d5f', 8) + lab(0, 20, '9 V', 34, '#fff') + lab(-26, -18, '+', 30, '#fff') + lab(26, -18, '−', 30, '#fff'), x, y, s)
def tray(x, y, w=420): return poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 + 40, y + 70), (x - w / 2 - 40, y + 70)], '#d5dbe6')
def bowl(x, y, s=1): return g(path('M-70,0 Q-60,75 0,75 Q60,75 70,0 Z', '#b9c3d3') + f'<ellipse cx="0" cy="0" rx="70" ry="16" fill="#8fc7ea" stroke="{INK}" stroke-width="4"/>', x, y, s)
def strand(x, y, w, col='#6d7486', sw=4): return path(f'M{x - w / 2},{y} q{w / 4},-10 {w / 2},0 t{w / 2},0', w=sw, col=col)
def peg(x, y, rot=0): return g(rect(0, -14, 110, 12, '#e0b26a', 4) + rect(0, 2, 110, 12, '#e0b26a', 4) + circ(60, 0, 8, GREY), x, y, 1, rot)
def who(x, y, shirt, tag=None, up_=False, s=1, sit=False):
    b = ''
    if not sit: b += rect(-22, 95, 20, 80, BLACKW, 8) + rect(2, 95, 20, 80, BLACKW, 8)
    for d in (-1, 1): a = [(d * 26, 18), (d * 52, -20 if up_ else 50), (d * 58, -66 if up_ else 78)]; b += eline(a, INK, 20) + eline(a, SKIN, 13)
    b += rect(-28, 0, 56, 105, shirt, 18) + circ(0, -34, 32, SKIN) + path('M-32,-34 Q-30,-72 0,-70 Q30,-72 32,-34 Q0,-56 -32,-34 Z', INK) + ''.join(f'<circle cx="{d * 11}" cy="-30" r="4" fill="{INK}"/>' for d in (-1, 1)) + path('M-9,-18 Q0,-11 9,-18', w=3)
    if tag: b += rect(-24, 20, 48, 48, '#fff', 4) + (sb(0, 44, True, 16) if tag == 'b' else thin(-6, 30, -6, 58, INK, 4) + thin(6, 37, 6, 51, INK, 8))
    return g(b, x, y, s)
def bag(x, y, n=True, s=1): return g(path('M-26,-10 Q-40,40 0,42 Q40,40 26,-10 Z', '#e0a860') + rect(-16, -22, 32, 13, '#c98f45', 4) + (lab(0, 26, '10', 26) if n else ''), x, y, s)
def top(x, y, tag, col, sit=False): return circ(x, y, 34, col) + circ(x, y, 22, INK) + lab(x, y + 66, tag, 28, RED if sit else INK)
def clipsw(x, y, on=False, s=1):  # paper clip switch on cardboard
    b = rect(-75, -45, 150, 90, '#d9b382', 8); a = 0 if on else -32
    b += g(path('M0,-10 L88,-10 Q98,0 88,10 L14,10 Q4,3 14,-3 L78,-3', w=5, col='#7b8294'), -45, 10, 1, a) + circ(-45, 10, 11, '#e8c34a') + circ(45, 10, 11, '#e8c34a')
    return g(b, x, y, s)
def mcb(x, y, off=None, n=5, s=1):
    b = rect(-n * 32 - 16, -75, n * 64 + 32, 150, '#eef1f6', 10)
    for i in range(n):
        cx = (i - (n - 1) / 2) * 64; o = i == off; b += rect(cx - 27, -58, 54, 116, '#fff', 5) + rect(cx - 15, -38, 30, 76, '#c9ced8', 4) + rect(cx - 15, 2 if o else -38, 30, 36, RED if o else GREEN, 4)
    return g(b, x, y, s)
def glass(x, y, melted): return rect(x - 110, y - 30, 220, 60, '#e6f2f7', 12) + rect(x - 130, y - 36, 44, 72, GREY, 6) + rect(x + 86, y - 36, 44, 72, GREY, 6) + (thin(x - 86, y, x - 30, y, '#7b8294', 5) + circ(x - 27, y + 2, 7, '#7b8294') + thin(x + 30, y, x + 86, y, '#7b8294', 5) + circ(x + 27, y + 2, 7, '#7b8294') if melted else thin(x - 86, y, x + 86, y, '#7b8294', 5))
def pencil(x, y, w=420, bare=0):
    return rect(x, y - 22, w, 44, '#2f8b6b', 6) + poly([(x + w, y - 22), (x + w + 50, y), (x + w, y + 22)], '#f3dcb6') + poly([(x + w + 34, y - 7), (x + w + 50, y), (x + w + 34, y + 7)], '#4b5162') + (rect(x, y - 24, bare, 22, '#f3dcb6', 2) + rect(x, y - 14, bare, 12, '#4b5162', 2) if bare else '')
def clip(x, y, c): return poly([(x - 8, y), (x + 8, y), (x + 15, y - 46), (x - 15, y - 46)], c)
def lead(x, y, d, look, W=560, marks=False):  # clip 1 at the start of the lead, clip 2 after d centimetres; 30 px is 1 cm
    a, c = x - 190, x - 190 + d * 30; by = y + 215; b, l, r = box2(x - 120, by); bx = x + 200
    o = wire([(l, by), (a - 50, by), (a - 50, y - 75), (a, y - 75), (a, y - 50)], BLACKW) + wire([(c, y - 50), (c, y - 75), (bx + 105, y - 75), (bx + 105, by), (bx + 46, by)], BLUE) + wire([(r, by), (bx - 46, by)], REDW)
    o += pencil(x - 190, y, 390, 360) + clip(a, y - 8, '#4b5162') + clip(c, y - 8, BLUE) + b + hold(bx, by - 80, look)
    if marks: o += ''.join(thin(x - 190 + k * 30, y + 4, x - 190 + k * 30, y + 22, '#fff', 5) + lab(x - 190 + k * 30, y + 56, str(k), 28) for k in (2, 5, 8, 11))
    return o

O = {}
def d(k, *b): O[k] = ''.join(b)
def q(x, y, s=70): return lab(x, y, '?', s, RED)

# ---------- opening ----------
d('hook', g(series(0, 0, ['bright'], 190, 220, arrows=False), 195, 200), g(series(0, 0, ['dull', 'dull'], 270, 220, arrows=False), 570, 200), q(570, 130), lab(195, 510, 'one bulb: bright', 32), lab(570, 510, 'two bulbs: both dim', 32))
two = g(series(0, 0, ['dark', 'dark'], 270, 300, arrows=False), 205, 185, .95) + g(ladder(0, 0, ['dark', 'dark'], 250, arrows=False), 610, 125, .95)
d('intro.1', two, lab(205, 560, 'in a row', 34, TEAL), lab(610, 560, 'side by side', 34, TEAL)); O['summary'] = O['intro.1']

# ---------- cards ----------
d('expl.0.0', series(400, 170, ['bright'], 380, 270, True, 1), lab(400, 530, 'battery', 30), lab(560, 180, 'bulb', 30), lab(160, 560, 'out at minus', 28, BLUE), lab(650, 560, 'in at plus', 28, BLUE))
s0 = series(400, 170, ['dark'], 380, 270, True, 1, False) + f'<rect x="615" y="300" width="50" height="76" fill="{BG}"/>'
d('expl.0.1', s0, lab(725, 346, 'a gap', 32, RED), lab(400, 540, 'Nothing moves, and the bulb is dark.', 32))
d('expl.1.0', row(330, 170, [1], 140, 62)[0], arrow(475, 100, 335, 100, BLUE, 11, 26), lab(230, 182, '1.5 V', 44, TEAL, 'end'), row(250, 400, [1, 1], 140, 62)[0], arrow(545, 330, 255, 330, BLUE, 11, 26), lab(210, 412, '3 V', 44, TEAL, 'end'), lab(400, 510, 'The blue arrow shows how hard the electrons are pushed,|and which way: out at the minus end.', 28))
def eye(x, y): return path(f'M{x - 34},{y} Q{x},{y - 30} {x + 34},{y} Q{x},{y + 30} {x - 34},{y} Z', '#fff') + circ(x, y, 12, '#6b4a2b')
def flow(y, n, s):
    b = rect(70, y - 34, 660, 68, '#f0c49a', 30) + dashed(400, y - 60, 400, y + 60) + eye(400, y - 92)
    return b + ''.join(electron(100 + (i + .5) * 600 / n, y + (0 if n < 5 else (-14, 12)[i % 2]), 11) for i in range(n)) + arrow(600, y + 62, 720, y + 62, BLUE, 7, 18) + lab(250, y + 72, s, 30)
d('expl.1.1', flow(170, 3, 'small current'), flow(430, 9, 'large current'))
d('expl.2.0', g(bulb(0, 0, 'faint'), 400, 230, 4), eline([(329, 400), (360, 364), (344, 230)], GREEN, 9), eline([(344, 230), (364, 186), (388, 234), (412, 186), (436, 234), (456, 230)], GREEN, 9), eline([(456, 230), (440, 364), (400, 470), (400, 535)], GREEN, 9), lab(660, 130, 'filament', 34), point(590, 135, 440, 180), lab(150, 300, 'stiff wire', 34), point(225, 300, 335, 300), lab(660, 440, 'metal base', 34), point(570, 430, 475, 410))
def atoms(x, y, nx, ny, dx, dy, shake): return ''.join(circ(x + i * dx, y + j * dy, 17, '#c9ced8') + (path(f'M{x + i * dx - 27},{y + j * dy - 12} q-7,12 0,24', w=4, col=RED) + path(f'M{x + i * dx + 27},{y + j * dy - 12} q7,12 0,24', w=4, col=RED) if shake else '') for i in range(nx) for j in range(ny))
d('expl.2.1', lab(400, 52, 'thick copper wire: room for everyone, slow', 30), rect(40, 75, 720, 215, '#f0c49a', 20), atoms(95, 120, 7, 2, 100, 125, False), ''.join(electron(145 + i * 100, 182, 12) + arrow(162 + i * 100, 182, 190 + i * 100, 182, BLUE, 5, 13) for i in range(6)),
  lab(400, 372, 'thin filament: no room, fast, hard bumps', 30), rect(40, 405, 720, 90, '#ffb347', 20), atoms(115, 450, 5, 1, 142, 0, True), ''.join(electron(160 + i * 142, 450, 12) + arrow(176 + i * 142, 450, 230 + i * 142 - 8, 450, BLUE, 7, 17) for i in range(4)), lab(400, 550, 'blue: electrons, grey: atoms, red lines: shaking', 28, TEAL))
d('expl.3.0', series(400, 180, ['dull', 'dull'], 420, 260), lab(400, 90, 'one path through both bulbs', 34))
d('expl.3.1', ''.join(g(series(0, 0, [l] * n, 128 * n, 150, arrows=False), x, y, .62) + lab(tx, y + 62, v, 31, TEAL, 'start') for n, l, x, y, tx, v in ((1, 'bright', 180, 65, 330, '3 volts for one bulb'), (2, 'dull', 180, 250, 330, '1.5 volts for each bulb'), (3, 'faint', 190, 435, 365, '1 volt for each bulb'))))
d('expl.3.2', series(400, 180, ['out', 'dark'], 420, 260, arrows=False), g(bulb(0, 0, 'dark'), 195, 110, .9, -20), lab(325, 130, 'taken out', 30), lab(630, 190, 'dark too', 32, RED))
d('expl.4.0', g(series(0, 0, ['bright', 'faint'], 250, 210, arrows=False), 200, 190, .95), cross(200, 270, 120), g(series(0, 0, ['dull', 'dull'], 250, 210, arrows=False), 600, 190, .95), eline([(540, 480), (580, 520), (670, 440)], GREEN, 16), lab(200, 560, 'not like this', 32, RED), lab(600, 560, 'this is what you see', 32, GREEN))
def am(x, y): return circ(x, y, 46, '#fff') + lab(x, y + 10, '0.2 A', 28, TEAL)
d('expl.4.1', series(400, 190, ['dull', 'dull'], 420, 250, arrows=False), am(140, 360), am(400, 270), am(660, 360), lab(400, 90, 'the same number at all three places', 32), lab(400, 560, 'round: meters that count the current in amperes (A)', 28))
d('expl.5.0', ladder(400, 105, ['bright', 'bright'], 400), lab(700, 195, 'branch 1', 30, TEAL), lab(700, 390, 'branch 2', 30, TEAL))
d('expl.5.1', ladder(400, 105, ['bright', 'bright'], 440, el=True), lab(85, 300, 'they|split', 30, BLUE), lab(718, 300, 'they|join', 30, BLUE), arrow(215, 158, 285, 158, INK, 6, 15), arrow(215, 353, 285, 353, INK, 6, 15), arrow(515, 158, 585, 158, INK, 6, 15), arrow(515, 353, 585, 353, INK, 6, 15))
d('expl.5.2', ladder(400, 105, ['out', 'bright'], 400), g(bulb(0, 0, 'dark'), 310, 90, .9, -20), lab(185, 80, 'taken out', 30), lab(700, 300, 'still|bright', 32, GREEN))
def pair(y, pic, sign, name): return pic + sign + lab(700, y + 10, name, 32)
symb = pair(85, row(110, 85, [1], 130, 56)[0], thin(390, 85, 510, 85, INK, 6) + sc(450, 85, BG), 'battery') + pair(220, g(bulb(0, 0, 'dark'), 175, 200, .95), thin(390, 220, 510, 220, INK, 6) + sb(450, 220, r=32), 'bulb') + pair(370, clipsw(175, 360, False, .9), thin(370, 380, 530, 380, INK, 6) + ss(450, 380, False, BG), 'switch') + pair(510, wire([(90, 530), (150, 495), (200, 535), (260, 500)], RED), thin(380, 515, 520, 515, INK, 6), 'wire')
d('expl.6.0', symb); O['setup.a1.0'] = O['expl.6.0']
d('expl.6.1', sheet(30, 70, 355, 400), sheet(415, 70, 355, 400), dia(207, 190, 250, ['bb'], 180), dia(592, 150, 250, ['b', 'b'], 110), lab(207, 530, 'in a row', 34, TEAL), lab(592, 530, 'side by side', 34, TEAL))
d('expl.7.0', sheet(25, 40, 540, 245), sheet(25, 315, 540, 245), dia(295, 100, 460, ['sSb'], 130), dia(295, 375, 460, ['SSB'], 130), lab(680, 150, 'one open:|dark', 32), lab(680, 425, 'both closed:|light', 32, GREEN))
d('expl.7.1', sheet(120, 50, 560, 430), orsw(400, 190, 440, False, True, True), lab(400, 540, 'one closed: light', 34, GREEN))
d('expl.8.0', wire([(250, 300), (170, 300), (170, 130), (630, 130), (630, 300), (560, 300)]), dots([(250, 300), (170, 300), (170, 130), (630, 130), (630, 300), (560, 300)], 17), row(255, 300, [1], 290, 110)[0], ''.join(heat(x, 105) for x in (250, 400, 550)), ''.join(heat(x, 235) for x in (340, 460)), cross(400, 440, 36), lab(400, 540, 'Never do this!', 38, RED))
d('expl.8.1', series(400, 210, ['dark'], 380, 250, True, 1), wire([(354, 290), (354, 345), (446, 345), (446, 290)]), dots([(354, 290), (354, 345), (446, 345), (446, 290)], 16), lab(400, 130, 'the bulb is dark', 32), lab(400, 392, 'bare wire', 28, RED))
d('expl.9.0', glass(210, 270, False), glass(590, 270, True), lab(210, 380, 'whole', 34), lab(590, 380, 'melted', 34, RED), lab(400, 130, 'the thin wire inside is the fuse', 32), point(330, 145, 235, 260))
d('expl.9.1', mcb(400, 260, 3, 5, 1.7), lab(400, 480, 'green and up: on', 32, GREEN), lab(400, 530, 'red and down: off', 32, RED))
def arrows(t=''): return sheet(60, 40, 680, 490) + dia(400, 140, 460, ['B'], 290) + arrow(130, 400, 130, 170, RED, 12, 28) + arrow(480, 95, 640, 95, RED, 12, 28) + ''.join(electron(x, 168, 10) for x in range(200, 360, 32)) + arrow(330, 205, 210, 205, BLUE, 8, 20) + ''.join(electron(602, y, 10) for y in range(210, 400, 34)) + arrow(568, 390, 568, 240, BLUE, 8, 20) + lab(300, 90, 'drawn arrow', 30, RED) + lab(440, 300, 'electrons', 30, BLUE) + lab(430, 480, '−', 44, BLUE)
d('expl.10.0', arrows())
d('expl.11.0', bigled(400, 190, 1.35), lab(200, 430, 'long leg|plus', 34, RED), point(270, 420, 355, 420), lab(600, 360, 'short leg|minus', 34, BLUE), point(520, 350, 445, 350), lab(600, 130, 'it shines here', 30), point(500, 135, 455, 145))
d('expl.11.1', coin(210, 290, True, s=1.35), coin(590, 290, False, s=1.35), lab(210, 530, 'long leg on plus', 32, GREEN), lab(590, 530, 'long leg on minus', 32, RED))
def fan(x, y): return ''.join(g(f'<ellipse cx="42" cy="0" rx="36" ry="13" fill="#9fc3e0" stroke="{INK}" stroke-width="4"/>', x, y, 1, a) for a in (30, 150, 270)) + circ(x, y, 13, INK)
def sock(x, y): return rect(x - 42, y - 42, 84, 84, '#fff', 8) + circ(x, y - 18, 9, INK) + circ(x - 18, y + 14, 7, INK) + circ(x + 18, y + 14, 7, INK)
def house():
    b = thin(50, 90, 750, 90, RED, 9) + thin(50, 480, 750, 480, BLUE, 9)
    for x, th, on in ((170, sb(170, 370, False, 42), False), (400, fan(400, 370), True), (630, sock(630, 370), True)): b += W5([(x, 90), (x, 480)]) + f'<rect x="{x - 14}" y="175" width="40" height="70" fill="{BG}"/>' + W5([(x, 245), (x, 175) if on else (x + 38, 185)]) + circ(x, 175, 8, INK) + circ(x, 245, 8, INK) + th
    return b + lab(250, 215, 'off', 30, RED) + lab(465, 215, 'on', 30, GREEN) + lab(695, 215, 'on', 30, GREEN) + lab(82, 380, 'lamp', 28) + lab(318, 380, 'fan', 28) + lab(528, 380, 'socket', 28, INK)
d('expl.12.0', house(), lab(400, 60, 'supply wire', 28, RED), lab(400, 525, 'supply wire', 28, BLUE))
d('expl.13.0', ''.join(''.join(g(bulb(0, 0, 'bright'), 80 + i * 110, 105 + k * 170, .7) for i in range(k + 1)) + rect(400, 80 + k * 170, w, 54, '#7cc8bb', 6) + lab(415 + w, 118 + k * 170, h, 32, INK, 'start') for k, (w, h) in enumerate(((240, '6 hours'), (120, '3 hours'), (80, '2 hours')))))
d('expl.14.0', g(lead(0, 0, 2, 'bright'), 400, 75, .78), g(lead(0, 0, 11, 'dull'), 400, 365, .78))
def marbles(x0, x1, y, r=27): return rect(x0, y - r - 7, x1 - x0, 2 * r + 14, '#dcecf5', 8) + ''.join(circ(x, y, r, ('#5b8fd0', '#e8a317', '#4fa87a')[i % 3]) for i, x in enumerate(range(int(x0 + r + 3), int(x1 - r + 6), 2 * r)))
d('expl.15.0', marbles(150, 640, 270), circ(112, 270, 27, '#e0417a'), eline([(20, 330), (60, 285)], INK, 40) + eline([(20, 330), (62, 284)], SKIN, 30), circ(690, 320, 27, '#4fa87a'), arrow(40, 200, 130, 200, INK, 8, 20), arrow(650, 200, 740, 200, INK, 8, 20), lab(150, 150, 'one goes in here', 30), lab(630, 150, 'one comes out here', 30), lab(400, 430, 'pipe full of marbles', 30, TEAL))
d('expl.16.0', rect(60, 130, 680, 70, '#f0c49a', 30), ''.join(electron(x, 165, 11) for x in range(100, 720, 70)), ''.join(arrow(x + 15, 165, x + 52, 165, '#e8a317', 7, 17) for x in range(100, 680, 140)), lab(400, 95, 'energy inside the wire', 32), rect(60, 400, 680, 50, '#f0c49a', 25), ''.join(electron(x, 425, 10) for x in range(100, 720, 70)), ''.join(arrow(x, y, x + 90, y, '#e8a317', 8, 20) for x in range(90, 660, 190) for y in (370, 480)), lab(400, 325, 'energy in the space around the wire', 32), lab(400, 550, 'yellow arrows: energy, blue dots: electrons', 28, TEAL))

# ---------- steps ----------
def table(x, y, rows, w=300, h=50): return sheet(x, y, w, h * len(rows)) + ''.join(thin(x, y + i * h, x + w, y + i * h, '#9aa3b5', 3) for i in range(1, len(rows))) + ''.join(lab(x + 14, y + i * h + 34, r, 24, INK, 'start') for i, r in enumerate(rows))
bb = box2(220, 430)
d('setup.e1.0', g(hold(0, 0, 'dark'), 220, 130, 1.5), lab(75, 130, 'screw', 30), point(75, 145, 145, 235), lab(365, 130, 'screw', 30), point(365, 145, 297, 235), wire([(bb[1], 430), (70, 430), (70, 520)], BLACKW), wire([(bb[2], 430), (370, 430), (370, 520)], REDW), bb[0], lab(220, 500, '2 batteries', 30), table(440, 90, ['My guess (0 to 5)', 'one bulb: 5', '2 in a row:', '3 in a row:', '2 side by side:', '3 side by side:'], 310, 62))
d('setup.e1.1', series(400, 190, ['bright'], 380, 250, arrows=False), lab(400, 90, 'score 5', 40, TEAL))
d('setup.e1.2', series(400, 180, ['dark', 'dark'], 420, 260, arrows=False), q(295, 110), q(505, 110), lab(400, 90, 'one path', 34, TEAL))
d('setup.e1.3', series(400, 180, ['dark'] * 3, 540, 260, arrows=False), q(220, 120), q(400, 120), q(580, 120), lab(400, 50, 'still one path', 34, TEAL))
d('setup.e1.4', ladder(400, 105, ['dark', 'dark'], 400, arrows=False), q(470, 125), q(470, 320), lab(105, 235, 'left|screws', 30), lab(695, 235, 'right|screws', 30))
d('setup.e1.5', g(series(0, 0, ['out', 'dark'], 270, 300, arrows=False), 205, 185, .95), g(ladder(0, 0, ['out', 'dark'], 250, arrows=False), 610, 125, .95), q(275, 130), q(665, 290), lab(205, 560, 'in a row', 34, TEAL), lab(610, 560, 'side by side', 34, TEAL))
def psk(x, kind):
    if kind == 'row': return eline([(x - 110, 400), (x - 110, 200), (x + 110, 200), (x + 110, 400), (x - 110, 400)], GREEN, 9) + circ(x - 50, 200, 26, YEL) + circ(x + 50, 200, 26, YEL) + rect(x - 45, 380, 90, 40, '#7cc8bb', 5)
    return eline([(x - 110, 250), (x + 110, 250)], GREEN, 9) + eline([(x - 110, 420), (x - 110, 140), (x + 110, 140), (x + 110, 420), (x - 110, 420)], ORANGE, 9) + eline([(x - 97, 407), (x - 97, 250)], GREEN, 9) + eline([(x + 97, 407), (x + 97, 250)], GREEN, 9) + circ(x, 140, 26, YEL) + circ(x, 250, 26, YEL) + rect(x - 45, 395, 90, 40, '#7cc8bb', 5)
d('setup.e1.6', sheet(30, 70, 355, 420), sheet(415, 70, 355, 420), psk(207, 'row'), psk(592, 's'), lab(207, 545, 'one path', 34, GREEN), lab(592, 545, 'two paths', 34, ORANGE))
d('setup.e2.0', g(series(0, 0, ['dark'], 200, 220, arrows=False), 190, 170), lab(190, 500, 'torch bulb', 32), bigled(460, 190, .9), lab(460, 500, 'LED', 32), circ(670, 250, 70, GREY), circ(670, 250, 56, '#dfe4ee'), lab(670, 265, '+', 50), lab(670, 380, 'coin battery:', 28), lab(670, 415, 'grown-ups only', 28, RED))
def swapped(x, sw):
    b, l, r = box2(x, 430); L, R = x - 120, x + 120
    if not sw: o = wire([(l, 430), (L, 430), (L, 270), (x - 46, 270)], BLACKW) + wire([(r, 430), (R, 430), (R, 270), (x + 46, 270)], REDW)
    else: o = wire([(l, 430), (L, 430), (L, 365), (R, 325), (R, 270), (x + 46, 270)], BLACKW) + wire([(r, 430), (R, 430), (R, 365), (L, 325), (L, 270), (x - 46, 270)], REDW)
    return o + b + hold(x, 190, 'dark') + q(x + 70, 180)
d('setup.e2.1', swapped(200, False), swapped(600, True), lab(200, 530, 'first', 32), lab(600, 530, 'wires swapped', 32, TEAL))
d('setup.e2.2', coin(400, 310, True, False, True, 1.7), lab(150, 420, 'long leg on|the plus side', 32, RED), point(245, 400, 350, 400), lab(645, 300, 'short leg on|the other side', 32, BLUE), point(545, 300, 450, 300))
d('setup.e2.3', coin(400, 310, False, False, True, 1.7), lab(150, 300, 'short leg on|the plus side', 32, BLUE), point(245, 300, 350, 300), lab(645, 420, 'long leg on|the other side', 32, RED), point(545, 410, 450, 410))
def duo(x, y):  # the coin battery's face, two LEDs over its upper edge
    b = circ(x, y + 40, 130, GREY) + circ(x, y + 40, 108, '#dfe4ee') + lab(x, y + 130, '+', 60, RED)
    for dx, long_ in ((-55, True), (55, False)): b += led(x + dx, y - 160, False) + thin(x + dx, y - 130, x + dx, y + (70 if long_ else 10), INK, 6) + rect(x + dx - 32, y - 40, 64, 30, '#f6eebc', 2)
    return b
d('setup.e2.4', duo(400, 280), lab(140, 340, 'long leg|on plus', 32, RED), point(215, 335, 335, 335), lab(660, 300, 'short leg|on plus', 32, BLUE), point(580, 285, 465, 285), q(345, 80), q(455, 80), lab(400, 540, 'the other two legs are behind the battery', 28))
d('setup.e2.5', sheet(90, 60, 620, 440), g(bulb(0, 0, 'dark'), 250, 220, 1.6), g(led(0, 0, False), 550, 235, 1.8), lab(250, 400, 'bulb', 34), lab(550, 400, 'LED', 34), q(250, 465, 50), q(550, 465, 50), lab(400, 550, 'Which ways can the current go?', 32))
d('setup.a1.1', ''.join(sheet(20 + i * 260, 110, 240, 330) for i in range(3)), dia(140, 210, 170, ['b'], 150), dia(400, 210, 180, ['bb'], 150), dia(660, 180, 170, ['b', 'b'], 95), *(lab(140 + i * 260, 495, t, 30, TEAL) for i, t in enumerate(('one bulb', 'two in a row', 'two side by side'))))
d('setup.a1.2', sheet(25, 120, 300, 340), dia(175, 190, 200, ['b', 'b'], 100), arrow(345, 300, 415, 300, INK, 12, 28), g(ladder(0, 0, ['dark', 'dark'], 250, arrows=False), 605, 85, 1), lab(175, 520, 'the drawing', 32, TEAL), lab(605, 560, 'the real thing', 32, TEAL))
d('setup.a2.0', pencil(110, 260, 520, 400), thin(110, 190, 510, 190, INK, 4), thin(110, 176, 110, 204, INK, 4), thin(510, 176, 510, 204, INK, 4), lab(310, 165, '12 centimetres', 34), lab(310, 375, 'the grey stick is graphite', 32), point(310, 340, 310, 265), lab(640, 400, 'wood', 32), point(640, 365, 590, 290))
d('setup.a2.1', g(lead(0, 0, 5, 'dark', marks=True), 400, 170, 1), lab(195, 70, 'clip 1', 30), lab(375, 70, 'clip 2', 30, BLUE), arrow(430, 62, 560, 62, BLUE, 8, 20), lab(400, 510, 'The numbers are centimetres from clip 1.', 30))
O['setup.a2.2'] = O['expl.14.0']
def nineset(x, y): return tray(x, y, 370) + nine(x - 80, y - 50, .95)
d('setup.a3.0', nineset(240, 360), strand(310, 385, 120), strand(320, 400, 120), strand(330, 415, 120), lab(270, 480, 'metal tray', 30), peg(330, 350, 0), bowl(545, 375, .8), lab(545, 480, 'water', 30), who(670, 150, '#e0417a', s=.85), who(745, 190, '#2f8b6b', s=.7), dashed(612, 110, 620, 330), lab(470, 130, 'two big steps|away', 30, RED))
d('setup.a3.1', tray(400, 440, 460), nine(400, 330, 1.7), strand(405, 212, 130, '#6d7486', 7), q(400, 160), peg(465, 208, -12), eline([(640, 160), (570, 185)], INK, 44) + eline([(640, 160), (570, 185)], SKIN, 34), eline([(740, 120), (640, 160)], INK, 58) + eline([(740, 120), (640, 160)], '#2f6fb5', 48), lab(190, 190, 'thin steel|strand', 32), point(260, 190, 335, 207))
d('setup.a3.2', rect(420, 90, 330, 250, '#e7dcc6', 8), mcb(585, 215, None, 4, 1), lab(585, 385, 'trip switches', 32), who(170, 260, '#e0417a'), dashed(290, 150, 290, 480), lab(290, 530, 'look, but don\'t touch', 32, RED))
d('setup.a4.0', who(110, 200, '#e0417a', 'c'), *(who(270 + i * 130, 200, c, 'b') for i, c in enumerate(('#e8a317', '#2f8b6b', '#2f6fb5'))), bag(640, 330, s=1.25), bag(735, 330, s=1.25), lab(110, 430, 'battery', 32), lab(400, 430, 'three bulbs', 32), lab(688, 430, '10 beans each', 28))
def ring(sit):
    P = [(400, 110), (620, 280), (400, 450), (180, 280)]; c = ('#e0417a', '#e8a317', '#2f8b6b', '#2f6fb5'); t = ('battery', 'bulb', 'bulb', 'bulb')
    b = ''.join(top(x, y, n, k) for (x, y), n, k in zip(P, t, c))
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]): a = math.atan2(y2 - y1, x2 - x1); b += arrow(x1 + 75 * math.cos(a) + 18 * math.sin(a), y1 + 75 * math.sin(a) - 18 * math.cos(a), x2 - 70 * math.cos(a) + 18 * math.sin(a), y2 - 70 * math.sin(a) - 18 * math.cos(a), TEAL, 8, 20)
    return b + bag(545, 145) + lab(400, 290, 'one path', 34, TEAL)
d('setup.a4.1', ring(False))
d('setup.a4.2', top(400, 290, 'battery', '#e0417a'), top(110, 290, 'bulb', '#e8a317'), top(690, 290, 'bulb', '#2f8b6b'), arrow(340, 245, 165, 245, TEAL, 8, 20), arrow(165, 335, 340, 335, TEAL, 8, 20), arrow(460, 245, 635, 245, TEAL, 8, 20), arrow(635, 335, 460, 335, TEAL, 8, 20), bag(250, 195), bag(550, 195), lab(250, 430, 'path 1', 34, TEAL), lab(550, 430, 'path 2', 34, TEAL))
def pdia(x, y, w):
    l, r, by = x - w / 2, x + w / 2, y + 285
    return W5([(l, y), (l, by), (r, by), (r, y)]) + ''.join(W5([(l, y + i * 95), (r, y + i * 95)]) + sb(x, y + i * 95) for i in range(3)) + sc(x + 70, by, plus=False) + ss(x - 95, by)
d('setup.p1.0', sheet(110, 50, 580, 460), pdia(400, 110, 420), lab(305, 470, 'switch', 30), lab(480, 470, 'battery', 30))
def board(out=None, lit='bright'):
    b = rect(215, 75, 560, 400, '#e3c08d', 8); xs = (330, 495, 660); bx = box2(110, 420, 2, 70)
    b += wire([(xs[0], 130), (xs[2], 130)], REDW) + wire([(xs[0], 420), (xs[2], 420)], BLACKW)
    for i, x in enumerate(xs): b += wire([(x, 130), (x, 180)], REDW) + wire([(x, 345), (x, 420)], BLACKW) + rect(x - 30, 165, 60, 200, WOOD, 7) + g((bulb(0, 0, lit) if i != out else circ(0, 50, 22, INK)), x, 245 if i != out else 210, .9) + circ(x, 180, 8, '#e8c34a') + circ(x, 350, 8, '#e8c34a')
    return b
def boardwire(on): return wire([(45, 300), (45, 130), (130, 130)], REDW) + clipsw(165, 130, on, .7) + wire([(200, 137), (330, 130)], REDW) + wire([(45, 300), (45, 420), (330, 420)], BLACKW) + g(box2(0, 0, 2, 74)[0], 45, 300, .85, -90)
d('setup.p1.1', board(None, 'dark'), boardwire(False), lab(495, 106, 'joins all the upper screws', 27), lab(495, 460, 'joins all the lower screws', 27), lab(165, 215, 'switch', 28))
d('setup.p1.2', board(1, 'dark'), q(390, 260), q(720, 260), boardwire(True), lab(495, 530, 'the middle bulb is out', 32))
d('setup.p1.3', g(ladder(0, 0, ['dark'] * 3, 250, arrows=False), 200, 55, .78), g(series(0, 0, ['dark'] * 3, 390, 250, arrows=False), 585, 190, .78), q(280, 75), q(585, 130), lab(200, 562, 'side by side', 32, TEAL), lab(585, 562, 'in a row', 32, TEAL))
def door(x, t): return rect(x - 45, 220, 90, 170, '#b97a4f', 4) + circ(x + 28, 310, 7, '#e8c34a') + circ(x + 75, 300, 13, RED) + lab(x, 430, t, 28)
d('setup.c1.0', door(90, 'front door'), door(300, 'back door'), path('M160,150 Q160,80 205,80 Q250,80 250,150 Z', '#e8c34a') + circ(205, 158, 11, '#e8c34a'), lab(200, 500, 'front OR back', 34, TEAL), rect(490, 200, 250, 200, '#9aa3b5', 10), *(circ(x, 290, 22, '#fff') + circ(x, 284, 7, INK) + rect(x - 4, 286, 8, 18, INK, 1) for x in (560, 670)), g(bulb(0, 0, 'dark'), 615, 110), lab(560, 360, 'key 1', 28), lab(670, 360, 'key 2', 28), lab(615, 500, 'key 1 AND key 2', 34, TEAL))
def parts(a, b_, t): return g(box2(0, 0)[0], 190, 130) + hold(560, 80, 'dark') + clipsw(190, 320, False, 1.2) + clipsw(560, 320, False, 1.2) + lab(190, 420, a, 30) + lab(560, 420, b_, 30) + q(375, 250, 90) + lab(400, 530, t, 32, TEAL)
d('setup.c1.1', parts('front button', 'back button', 'How do you join them for the bell?'))
d('setup.c1.2', g(box2(0, 0)[0], 190, 110, .9), hold(190, 190, 'dark'), clipsw(110, 390, False, .9), clipsw(290, 390, False, .9), lab(110, 480, 'key 1', 30), lab(290, 480, 'key 2', 30), table(420, 110, [''] * 5, 350, 70), *(lab(x, 155 + i * 70, t, 26) for i, w in enumerate((('key 1', 'key 2', 'light?'), ('open', 'open'), ('closed', 'open'), ('open', 'closed'), ('closed', 'closed'))) for x, t in zip((480, 600, 712), w)))
d('setup.c1.3', sheet(90, 80, 620, 400), lab(400, 160, 'The light comes on when', 34), lab(400, 240, '_______  AND  _______', 38, TEAL), lab(400, 320, 'or', 32), lab(400, 400, '_______  OR  _______', 38, ORANGE))
def cards_(x, y, n=5): return ''.join(rect(x + i * 7, y - i * 7, 170, 230, PAPER if i == n - 1 else '#cfe3dd', 10) for i in range(n))
def score(x, y, f=False): return sheet(x, y, 250, 300) + lab(x + 125, y + 45, 'Points', 32) + ''.join(thin(x + 20, y + 110 + i * 60, x + 230, y + 110 + i * 60, '#9aa3b5', 3) + (lab(x + 125, y + 100 + i * 60, 'IIII  '[: 4 - i], 32) if f else '') for i in range(3))
def pen(x, y, rot=-60): return g(rect(0, -9, 130, 18, '#f6c744', 3) + poly([(130, -9), (158, 0), (130, 9)], '#f3dcb6') + poly([(149, -3), (158, 0), (149, 3)], INK), x, y, 1, rot)
d('setup.g1.0', cards_(150, 190), lab(262, 300, '?', 90, TEAL), lab(262, 470, '24 cards', 32), score(470, 120), pen(440, 470, -70))
d('setup.g1.1', who(150, 220, '#2f6fb5'), who(650, 220, '#e0417a'), rect(310, 130, 190, 250, PAPER, 10), lab(405, 185, '2 bulbs|in a row', 28), lab(405, 260, 'One is out.', 26), q(405, 350), lab(150, 470, 'answer', 32, TEAL), lab(650, 470, 'and reason', 32, TEAL), lab(405, 470, 'the card', 30))
d('setup.g1.2', sheet(30, 70, 355, 420), sheet(415, 70, 355, 420), dia(207, 190, 250, ['bb'], 200), dia(592, 150, 250, ['b', 'b'], 120), lab(207, 545, 'in a row', 34, TEAL), lab(592, 545, 'side by side', 34, TEAL))
d('setup.g1.3', score(110, 130, True), cards_(490, 230, 3), lab(590, 350, '?', 90, TEAL), lab(590, 510, 'try again', 32))

# ---------- things you need ----------
def wires_(x, y, n=3): return ''.join(wire([(x - 60, y - 40 + i * 34), (x - 20, y - 55 + i * 34), (x + 20, y - 25 + i * 34), (x + 60, y - 40 + i * 34)], (RED, BLACKW, GREEN)[i % 3], 6) for i in range(n))
I = {'bat': lambda x, y: g(box2(0, 0, 2, 74)[0], x, y, .85), 'hold': lambda x, y: g(hold(0, 0), x, y - 25, .9), 'bulb': lambda x, y: g(bulb(0, 0), x, y - 10, .9), 'wires': wires_, 'paper': lambda x, y: sheet(x - 55, y - 60, 90, 120) + pen(x + 20, y + 55, -75), 'ruler': lambda x, y: rect(x - 80, y - 16, 160, 34, '#f6dd8a', 3) + ''.join(thin(x - 70 + i * 14, y - 16, x - 70 + i * 14, y - (2 if i % 5 else -4), INK, 3) for i in range(11)),
  'coin': lambda x, y: circ(x, y, 46, GREY) + circ(x, y, 36, '#dfe4ee') + lab(x, y + 14, '+', 40), 'led': lambda x, y: bigled(x - 30, y - 30, .42) + bigled(x + 35, y - 30, .42), 'tape': lambda x, y: circ(x, y, 50, '#f0e2a0') + circ(x, y, 28, BG), 'pencil': lambda x, y: g(pencil(-90, 0, 130), x, y), 'knife': lambda x, y: rect(x - 80, y - 14, 95, 28, '#e8731c', 8) + poly([(x + 15, y - 10), (x + 80, y - 10), (x + 65, y + 10), (x + 15, y + 10)], '#d5dbe6'),
  'wool': lambda x, y: ''.join(strand(x, y - 35 + i * 12, 130 - abs(i - 3) * 14, '#7b8294', 3) for i in range(7)), 'nine': lambda x, y: nine(x, y, .8), 'tray': lambda x, y: g(tray(0, 0, 170), x, y - 30, .8), 'bowl': lambda x, y: bowl(x, y - 25, .9), 'peg': lambda x, y: peg(x - 55, y, -15), 'people': lambda x, y: who(x - 48, y - 15, '#e0417a', s=.5) + who(x, y - 15, '#e8a317', s=.5) + who(x + 48, y - 15, '#2f6fb5', s=.5), 'beans': lambda x, y: ''.join(f'<ellipse cx="{x - 52 + (i % 5) * 26}" cy="{y - 40 + (i // 5) * 26}" rx="11" ry="7" fill="#8a3b2a" stroke="{INK}" stroke-width="2"/>' for i in range(20)), 'bags': lambda x, y: bag(x - 40, y, False) + bag(x + 40, y, False),
  'card': lambda x, y: rect(x - 75, y - 50, 150, 100, '#e3c08d', 5), 'switch': lambda x, y: clipsw(x, y, False, .95), 'cards': lambda x, y: g(cards_(-90, -90, 4), x, y, .5)}
def need(items):
    c = 4 if len(items) > 6 else 3; w = 800 / c; rows = math.ceil(len(items) / c); hh = 600 / rows; b = ''
    for i, (k, t) in enumerate(items):
        r = i // c; n = min(c, len(items) - r * c); x = 400 + (i % c - (n - 1) / 2) * w; y = hh * (r + .42); b += I[k](x, y) + lab(x, y + 105, t, 27 if c == 3 else 25)
    return b
BA, HO, PA = ('bat', '2 AA batteries|in a holder'), ('hold', '3 bulbs in|holders'), ('paper', 'paper, pencil')
NEED = {'e1': [BA, HO, ('wires', '6 clip wires'), ('bulb', '1 or 2|spare bulbs'), PA], 'e2': [BA, ('hold', 'bulb in a holder'), ('coin', '1 coin battery'), ('led', '2 red LEDs'), ('tape', 'sticky tape'), PA], 'a1': [PA, ('ruler', 'ruler'), BA, ('hold', '2 bulbs|in holders'), ('wires', 'clip wires')],
  'a2': [('pencil', 'soft pencil|4B or 6B'), BA, ('hold', 'bulb in a holder'), ('wires', '2 clip wires'), ('knife', 'craft knife|(grown-up)'), ('ruler', 'ruler')], 'a3': [('wool', 'fine steel wool'), ('nine', '9 volt battery'), ('tray', 'metal tray'), ('bowl', 'bowl of water'), ('peg', 'pliers or peg')], 'a4': [('people', '4 or 5 people'), ('beans', '20 dry beans'), ('bags', '2 small bags')],
  'p1': [BA, HO, ('card', 'cardboard'), ('wires', '8 clip wires'), ('tape', 'sticky tape'), ('switch', 'switch'), PA, ('ruler', 'ruler')], 'c1': [BA, ('hold', 'bulb in a holder'), ('wires', '5 clip wires'), ('switch', '2 switches'), PA], 'g1': [('cards', '24 cards'), PA]}
for k, v in NEED.items(): d('flow.' + k, need(v))

# ---------- flashcards, spotted, roots ----------
O['term.0'], O['term.1'], O['term.6'] = O['expl.1.1'], O['expl.1.0'], O['expl.2.1']
d('term.2', series(400, 190, ['faint'] * 3, 540, 250)); d('term.3', ladder(400, 105, ['bright', 'bright'], 400))
d('term.4', ladder(400, 105, ['bright', 'bright'], 400, cols=(GREEN, ORANGE), arrows=False), lab(700, 195, 'branch', 32, GREEN), lab(700, 390, 'branch', 32, ORANGE))
d('term.5', g(bulb(0, 0, 'faint'), 360, 230, 3.6), lab(660, 130, 'filament', 36), point(590, 135, 405, 205))
d('term.7', sheet(100, 60, 600, 440), dia(400, 170, 440, ['Sbb'], 220))
d('term.8', sheet(40, 110, 720, 340), *(thin(x - 55, 260, x + 55, 260, INK, 6) + s + lab(x, 390, n, 32) for x, s, n in ((140, sc(140, 260), 'battery'), (315, sb(315, 260, r=32), 'bulb'), (490, ss(490, 260), 'switch'), (665, '', 'wire'))))
O['term.9'], O['term.10'], O['term.11'] = O['expl.8.0'], O['expl.9.0'], O['expl.11.0']
d('term.12', rect(40, 130, 720, 300, '#f0c49a', 30), atoms(120, 200, 5, 2, 140, 160, False), ''.join(electron(x, y, 12) + arrow(x - 16, y, x - 50, y, BLUE, 5, 13) for x, y in ((190, 170), (330, 285), (200, 385), (470, 180), (610, 290), (480, 390), (690, 165), (700, 395))), lab(400, 90, 'inside a copper wire', 34), lab(400, 500, 'grey: atoms, they stay in place', 30), lab(400, 545, 'blue: electrons, they can move', 30, BLUE))
O['term.13'] = O['expl.10.0']
d('roots.0', g(series(0, 0, ['bright'], 120, 210, arrows=False), 135, 200, .85), g(series(0, 0, ['dull', 'dull'], 250, 210, arrows=False), 400, 200, .75), g(series(0, 0, ['dark'], 120, 210, arrows=False) + f'<rect x="88" y="110" width="44" height="55" fill="{BG}"/>', 660, 200, .85), lab(400, 480, 'the same bulb in three loops', 34, TEAL))

# ---------- worksheets: empty boxes for the names ----------
def askbox(x, y, x1, y1, x2, y2, w=170, h=50): return thin(x1, y1, x2, y2, INK, 3) + f'<circle cx="{x2}" cy="{y2}" r="6" fill="{INK}"/>' + rect(x, y, w, h, '#ffffff', 8)
d('ws.ws-core.13', W5([(230, 170), (570, 170), (570, 450), (230, 450), (230, 170)]), ss(400, 170, bg=BG), sb(570, 310, r=38), sc(400, 450, BG, False), askbox(315, 50, 400, 75, 400, 128), askbox(620, 285, 620, 310, 612, 310, 160), askbox(315, 525, 400, 550, 400, 490))
d('ws.ws-stretch.11', W5([(170, 170), (170, 480), (630, 480), (630, 170)]), W5([(170, 170), (630, 170)], '#d9760b'), W5([(170, 330), (630, 330)], '#2f8f5b'), ''.join(f'<circle cx="{x}" cy="330" r="10" fill="{INK}"/>' for x in (170, 630)), sb(510, 170), sb(510, 330), sc(400, 480, BG, False), *[askbox(x, y - 125, x + 80, y - 100, x + 80, y - (32 if x > 400 else 8), 160) for y in (170, 330) for x in (220, 430)], askbox(315, 535, 400, 540, 400, 516))
d('ws.ws-challenge.11', bigbulb(), askbox(30, 70, 200, 95, 290, 130), askbox(600, 110, 600, 135, 422, 176), askbox(30, 270, 200, 295, 346, 260), thin(200, 295, 449, 300, INK, 3), f'<circle cx="449" cy="300" r="6" fill="{INK}"/>', askbox(600, 370, 600, 395, 440, 395))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in O.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))
    print(len(O))

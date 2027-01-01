"""The pictures of the atoms lesson (sci.the-very-small.atoms.L5): the hook, one for every step the cards describe, and one
for each step of its activities. python3 app/build/drawings_py/l5_atoms.py <out dir>   writes <key>.svg (800 x 600);
render with render_svg.js and add with app/build/add_drawing.py. Red is a proton, white a neutron, black an electron, as
in the lesson's beads."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
INK, RED, WH, BLK, CLOUD, GOLD, SKIN, WOOD, GREY, BAD = '#1f2440', '#e0453a', '#ffffff', '#1f2440', '#cfe2f7', '#f2c14e', '#e8b48f', '#c99a63', '#c9ced8', '#b3261e'
PINK, BLUE, PAPER = '#f48fb1', '#4aa3df', '#fffdf5'
n_grad = [0]

def tx(x, y, s, size=26, col=INK, a='middle'):
    fit = lambda z: (lambda w: (x - w / 2 if a == 'middle' else x if a == 'start' else x - w, w))(0.54 * z * len(s))
    while size > 23 and not (fit(size)[0] > 4 and sum(fit(size)) < 796): size -= 1
    l, w = fit(size)
    assert l > 2 and l + w < 798 and size >= 23, (s, l, l + w, size)
    return big(x, y, s, size, col, a)
def save(key, title, body, foot='', fy=568, good=True):
    b = (tx(400, 48, title, 32) if title else '') + body + (tx(400, fy, foot, 26, TEAL if good else BAD) if foot else '')
    open(f'{O}/{key}.svg', 'w').write(wrap(b))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d))
    c = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, c) + line([p(.5), (x2, y2), p(-.5)], w, c)
def sign(x, y, s, size, col): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {size}px sans-serif;fill:{col}">{s}</text>'
def pr(x, y, r=20, s=True): return circ(x, y, r, RED) + (sign(x, y + r * .42, '+', r * 1.3, WH) if s else '')
def ne(x, y, r=20): return circ(x, y, r, WH)
def el(x, y, r=10, s=False): return circ(x, y, r, BLK) + (sign(x, y + r * .4, '−', r * 1.4, WH) if s else '')
def ring(x, y, r, col='#9aa3b5'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="7 8"/>'
def cloud(x, y, r, col='#8db7ea', mid=.75, edge=0):
    n_grad[0] += 1; i = f'g{n_grad[0]}'
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{mid}"/><stop offset="1" stop-color="{col}" stop-opacity="{edge}"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')
def flat(x, y, r, col=CLOUD, op=.9): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity="{op}" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="7 8"/>'
def on(x, y, r, n, off=0): return [(x + r * math.cos(math.radians(off + k * 360 / n)), y + r * math.sin(math.radians(off + k * 360 / n))) for k in range(n)]
def nucleus(x, y, p, n, r=14, s=False):
    """p red and n white balls packed round (x, y), mixed"""
    tot = p + n; kinds = []; a = b = 0
    for k in range(tot):
        if a * tot <= k * p and a < p or b >= n: kinds.append(1); a += 1
        else: kinds.append(0); b += 1
    pts = [(x + r * 1.28 * math.sqrt(k + .35) * math.cos(k * 2.39996), y + r * 1.28 * math.sqrt(k + .35) * math.sin(k * 2.39996)) for k in range(tot)]
    if tot == 1: pts = [(x, y)]
    if tot == 2: pts = [(x - r, y), (x + r, y)]
    if tot == 4: pts = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]; kinds = [1, 0, 1, 0]
    return ''.join(pr(px, py, r, s) if k else ne(px, py, r) for (px, py), k in reversed(list(zip(pts, kinds))))
def key3(y=560, x=110):
    return pr(x, y, 14, False) + tx(x + 24, y + 9, 'proton', 25, INK, 'start') + ne(x + 210, y, 14) + tx(x + 234, y + 9, 'neutron', 25, INK, 'start') + el(x + 430, y, 10) + tx(x + 450, y + 9, 'electron', 25, INK, 'start')
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>'
def person(x, y, s=1, c='#4caf7a'): return f'<g transform="translate({x} {y}) scale({s})">' + circ(0, -70, 22, SKIN) + rect(-26, -46, 52, 70, c, 14) + line([(-12, 24), (-12, 70)], 9) + line([(12, 24), (12, 70)], 9) + '</g>'
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 6)

# ---- the hook
b = ''
for k, (cx, name) in enumerate(((150, 'rice'), (400, 'water'), (650, 'gold'))):
    b += tx(cx, 262, name, 28) + lead(cx, 274, cx, 300) + f'<circle class="o" cx="{cx}" cy="400" r="98" fill="{PAPER}"/>'
    for j, (px, py) in enumerate(on(cx, 400, 58, 9, 20 * k)): b += (pr(px, py, 15, False), ne(px, py, 15), el(px, py, 11))[j % 3]
    b += (pr(cx, 400, 15, False), ne(cx, 400, 15), el(cx, 400, 11))[k]
b += f'<ellipse class="o" cx="150" cy="160" rx="52" ry="20" fill="#fbf3dc" transform="rotate(-18 150 160)"/>'
b += f'<path class="o" d="M400,86 C428,128 440,146 440,162 A40,40 0 0 1 360,162 C360,146 372,128 400,86Z" fill="{BLUE}"/>'
b += f'<circle cx="650" cy="156" r="42" fill="none" stroke="{INK}" stroke-width="22"/><circle cx="650" cy="156" r="42" fill="none" stroke="{GOLD}" stroke-width="14"/>'
save('hook', 'Three things, made of the same three pieces', b, 'Look closely: the same three kinds of piece in each', 545)

# ---- card 1: two kinds of charge
def balloon(x, y, c, s='−'):
    return f'<ellipse class="o" cx="{x}" cy="{y}" rx="68" ry="84" fill="{c}"/>' + poly([(x - 9, y + 96), (x + 9, y + 96), (x, y + 82)], c) + ''.join(sign(x + dx, y + dy, s, 40, INK) for dx, dy in ((-28, -22), (24, -30), (-6, 18), (30, 34), (-34, 44)))
b = line([(400, 96), (244, 290)], 3) + line([(400, 96), (556, 290)], 3) + rect(374, 70, 52, 30, SKIN, 10) + balloon(240, 384, '#9ec9f0') + balloon(560, 384, '#9ec9f0')
b += arrow(160, 384, 80, 384) + arrow(640, 384, 720, 384)
save('expl.1.0', 'Same kind of charge: they push apart', b, 'Both balloons are negative (−)', 550)
b = circ(230, 400, 100, SKIN) + circ(262, 395, 8, INK) + path('M250,445 Q275,462 300,448', w=5)
for k in range(11):
    x0 = 140 + k * 18; y0 = 345 - 45 * math.sin((k + .5) / 11 * math.pi)
    b += path(f'M{x0},{y0} Q{x0 + 40},{y0 - 120} {420 + k * 4},{150 + k * 9}', w=5, col='#3b2a20')
b += ''.join(sign(x, y, '+', 40, RED) for x, y in ((150, 250), (250, 175), (345, 150)))
b += balloon(560, 210, '#9ec9f0') + arrow(395, 318, 438, 284, 7, TEAL) + arrow(505, 232, 462, 266, 7, TEAL)
b += tx(420, 440, 'hair: positive (+)', 26, RED, 'start') + tx(575, 350, 'balloon: negative (−)', 26)
save('expl.1.1', 'Different kinds: they pull together', b, 'The hair lifts towards the balloon', 575)
def ball(x, y, s): return circ(x, y, 42, '#f8cfc6' if s == '+' else CLOUD) + sign(x, y + 18, s, 56, RED if s == '+' else INK)
b = ''
for y, (s1, s2, apart, words) in zip((150, 300, 450), (('+', '+', 1, 'push apart'), ('−', '−', 1, 'push apart'), ('+', '−', 0, 'pull together'))):
    b += ball(200, y, s1) + ball(400, y, s2) + tx(620, y + 10, words, 30, BAD if apart else TEAL)
    b += (arrow(150, y, 80, y) + arrow(450, y, 520, y)) if apart else (arrow(250, y, 292, y) + arrow(350, y, 308, y))
save('expl.1.2', 'The rule for charges', b, 'Same kinds push apart. Different kinds pull together.', 555)
b = f'<g transform="rotate(-8 400 130)">{rect(200, 105, 400, 44, BLUE, 20)}{"".join(sign(x, 142, "−", 44, WH) for x in range(250, 580, 55))}</g>'
b += sheet(250, 300, 300, 150) + ''.join(sign(x, 345, '+', 40, RED) for x in range(290, 530, 55)) + ''.join(sign(x, 432, '−', 40, INK) for x in range(290, 530, 55))
b += arrow(400, 292, 400, 185, 9, TEAL, 24) + arrow(400, 458, 400, 500, 6, BAD)
b += tx(425, 245, 'strong pull (near)', 25, TEAL, 'start') + tx(425, 492, 'weak push (far)', 25, BAD, 'start')
b += tx(120, 136, 'pen', 26) + tx(130, 385, 'one bit', 26) + tx(130, 415, 'of paper', 26)
save('expl.1.3', 'Why neutral paper is pulled', b, 'The pull on the near side wins, so the paper goes up', 560)

# ---- card 2: how small
b = rect(60, 110, 680, 80, '#f6d98a', 6)
for k in range(35):
    x = 80 + k * 19 + 0; b += line([(x, 110), (x, 150 if k % 10 == 0 else 140 if k % 5 == 0 else 130)], 3)
b += ''.join(tx(80 + k * 190 + (30 if k == 0 else 0), 180, f'{k} cm', 23) for k in range(4))
b += rect(270, 104, 19, 46, 'none', 2, f'style="stroke:{BAD};stroke-width:5"') + tx(279, 88, '1 mm', 25, BAD)
b += lead(270, 192, 150, 300) + lead(289, 192, 650, 300) + rect(150, 300, 500, 130, PAPER, 10)
b += ''.join(circ(178 + k * 32, 358, 16, '#b9c3d3') for k in range(15))
b += tx(400, 412, 'atoms of iron, side by side', 25)
save('expl.2.0', '', b, 'About 40 lakh iron atoms in a row make 1 millimetre', 490)

# ---- card 3: three pieces
b = flat(300, 310, 215) + nucleus(300, 310, 2, 2, 24, True) + el(150, 210, 12, True) + el(445, 425, 12, True)
b += lead(324, 286, 560, 150) + tx(568, 145, 'proton (+)', 26, INK, 'start') + tx(568, 175, 'positive', 23, RED, 'start')
b += lead(324, 334, 560, 262) + tx(568, 258, 'neutron', 26, INK, 'start') + tx(568, 288, 'no charge', 23, INK, 'start')
b += lead(457, 425, 560, 400) + tx(568, 396, 'electron (−)', 26, INK, 'start') + tx(568, 426, 'negative', 23, INK, 'start')
b += lead(300, 362, 300, 470) + tx(300, 498, 'nucleus', 26)
save('expl.3.0', 'A helium atom', b, 'The real nucleus is far smaller than this', 560)
b = cloud(400, 310, 230, '#5b8fd6', .95) + pr(400, 310, 20) + lead(420, 300, 560, 170) + tx(568, 165, 'the proton', 26, INK, 'start')
b += lead(270, 400, 170, 470) + tx(60, 500, 'the one electron,', 26, INK, 'start') + tx(60, 532, 'spread out like a cloud', 26, INK, 'start')
save('expl.3.1', 'A hydrogen atom', b)

# ---- card 4: counting protons
def atom(x, y, p, n, e, R=78, r=9):
    return ring(x, y, R) + nucleus(x, y, p, n, r) + ''.join(el(px, py, 8) for px, py in on(x, y, R, e, 30))
b = atom(140, 270, 1, 0, 1, 70, 14) + atom(390, 270, 6, 6, 6, 100, 12) + rect(560, 175, 200, 190, PAPER, 12)
b += pr(595, 215, 12, False) + tx(618, 224, '79', 28, INK, 'start') + ne(595, 270, 12) + tx(618, 279, '118', 28, INK, 'start') + el(595, 325, 10) + tx(618, 334, '79', 28, INK, 'start')
b += tx(140, 420, 'hydrogen', 28) + tx(140, 454, '1, 0, 1', 25, TEAL) + tx(390, 420, 'carbon', 28) + tx(390, 454, '6, 6, 6', 25, TEAL) + tx(660, 420, 'gold', 28) + tx(660, 454, '79, 118, 79', 25, TEAL)
save('expl.4.0', 'Only the numbers change', b + key3(540, 130))
b = ''
for x, p, name in ((140, 6, 'carbon'), (400, 7, 'nitrogen'), (660, 8, 'oxygen')):
    b += nucleus(x, 270, p, p, 15) + tx(x, 400, name, 30) + tx(x, 436, f'{p} protons', 26, RED)
b += arrow(225, 270, 310, 270) + arrow(490, 270, 575, 270) + tx(268, 240, '+1', 28, RED) + tx(532, 240, '+1', 28, RED)
save('expl.4.1', 'One more proton, a different element', b, 'Red balls are protons. Count them.', 540)
rows = [('hydrogen', 1, 0, 1), ('helium', 2, 2, 2), ('lithium', 3, 4, 3), ('beryllium', 4, 5, 4), ('boron', 5, 6, 5), ('carbon', 6, 6, 6), ('nitrogen', 7, 7, 7), ('oxygen', 8, 8, 8), ('fluorine', 9, 10, 9), ('neon', 10, 10, 10)]
b = rect(70, 70, 660, 500, PAPER, 10) + rect(70, 70, 660, 52, '#f6d98a', 10) + tx(100, 106, 'atom', 25, INK, 'start') + pr(345, 96, 12, False) + tx(365, 106, 'protons', 24, INK, 'start') + ne(485, 96, 12) + tx(505, 106, 'neutrons', 24, INK, 'start') + el(632, 96, 9) + tx(646, 106, 'electr.', 24, INK, 'start')
for k, (nm, p, n, e) in enumerate(rows):
    y = 154 + k * 44; b += tx(100, y, nm, 25, INK, 'start') + tx(400, y, str(p), 26, RED) + tx(545, y, str(n), 26) + tx(675, y, str(e), 26)
    if k: b += f'<line x1="80" y1="{y - 30}" x2="720" y2="{y - 30}" stroke="#d9cfae" stroke-width="2"/>'
save('expl.4.2', 'The first ten atoms', b)

# ---- card 5: oil drops
def plate(y, s): return rect(170, y, 400, 22, GREY, 5) + tx(120, y + 22, s, 40, RED if s == '+' else INK)
b = plate(130, '+') + plate(440, '−') + line([(570, 141), (700, 141), (700, 255)], 6) + line([(570, 451), (700, 451), (700, 335)], 6) + rect(640, 255, 120, 80, '#8fd0c6', 8) + tx(700, 304, 'battery', 24)
b += circ(370, 295, 32, GOLD) + sign(358, 306, '−', 34, INK) + sign(382, 306, '−', 34, INK) + arrow(370, 258, 370, 172, 8, TEAL, 22) + arrow(370, 332, 370, 418, 8, BAD, 22)
b += tx(395, 215, 'pull of the plates', 24, TEAL, 'start') + tx(395, 385, 'weight of the drop', 24, BAD, 'start') + tx(230, 305, 'oil drop', 25)
save('expl.5.0', 'Holding one drop still', b, 'When the pull up equals the weight, the drop hangs still', 540)
b = ''
for k, n in enumerate((1, 2, 3, 7)):
    x = 100 + k * 130; b += circ(x, 260, 48, GOLD) + ''.join(sign(x + dx, 260 + dy, '−', 40, INK) for dx, dy in [(0, 12), (-22, -10), (22, -10), (-14, 32), (14, 32), (0, -26), (0, 42)][:n]) + tx(x, 350, str(n), 34, TEAL)
b += circ(660, 260, 48, '#eee3c0') + tx(660, 350, '2½', 34, BAD) + line([(610, 210), (710, 310)], 8, f'stroke="{BAD}"') + line([(710, 210), (610, 310)], 8, f'stroke="{BAD}"')
b += tx(295, 420, 'found: whole numbers only', 28, TEAL) + tx(660, 420, 'never found', 26, BAD)
save('expl.5.1', 'The charge on each drop', b, 'Each − is the charge of one electron', 520)

# ---- card 6: ions
def shells(x, y, z, counts, lab, rr=(46, 82, 122)):
    g = ''.join(ring(x, y, r) for r, c in zip(rr, counts) if c) + circ(x, y, 26, RED) + sign(x, y + 9, lab, 24, WH)
    return g + ''.join(el(px, py, 8) for r, c in zip(rr, counts) for px, py in on(x, y, r, c, 90 if c < 3 else 20))
def ion(key, title, z, before, after, name, foot, out):
    b = shells(200, 250, z, before, f'{z}+') + shells(600, 250, z, after, f'{z}+') + arrow(350, 250, 440, 250, 7)
    eb, ea = sum(before), sum(after)
    b += el(395, 175, 10) + tx(395, 150, 'one electron' + (' leaves' if out else ' joins'), 24, BAD if out else TEAL)
    b += tx(200, 420, f'{z} protons, {eb} electrons', 25) + tx(200, 456, 'charge 0', 28, TEAL) + tx(600, 420, f'{z} protons, {ea} electrons', 25) + tx(600, 456, f'charge {"+1" if out else "−1"}: {"a sodium ion" if out else "a chloride ion"}', 28, BAD)
    save(key, title, b, foot, 530)
ion('expl.6.0', 'Sodium loses one electron', 11, (2, 8, 1), (2, 8, 0), 'sodium', 'The protons stay 11, so it is still sodium', True)
ion('expl.6.1', 'Chlorine takes one electron', 17, (2, 8, 7), (2, 8, 8), 'chlorine', 'The protons stay 17, so it is still chlorine', False)
b = ''
for r in range(4):
    for c in range(6):
        x, y = 175 + c * 90, 130 + r * 90; na = (r + c) % 2 == 0
        if c < 5: b += f'<line x1="{x + 30}" y1="{y}" x2="{x + 60}" y2="{y}" stroke="#9aa3b5" stroke-width="5"/>'
        if r < 3: b += f'<line x1="{x}" y1="{y + 30}" x2="{x}" y2="{y + 60}" stroke="#9aa3b5" stroke-width="5"/>'
        b += circ(x, y, 22 if na else 34, '#f6b26b' if na else '#a8d5a2') + sign(x, y + 11, '+' if na else '−', 32, INK)
b += circ(150, 510, 20, '#f6b26b') + sign(150, 520, '+', 30, INK) + tx(180, 519, 'sodium ion', 25, INK, 'start') + circ(440, 510, 28, '#a8d5a2') + sign(440, 521, '−', 30, INK) + tx(478, 519, 'chloride ion', 25, INK, 'start')
save('expl.6.2', 'Inside a grain of salt', b, 'Every plus is pulled by the minuses around it', 572)

# ---- card 7: mass
def balance(lx, rx, tilt=0, y=300):
    dy = 120 * math.sin(math.radians(tilt))
    return poly([(400, y - 6), (360, y + 170), (440, y + 170)], GREY) + line([(lx, y + dy), (rx, y - dy)], 9) + rect(lx - 80, y + dy, 160, 14, WOOD, 5) + rect(rx - 80, y - dy, 160, 14, WOOD, 5)
b = balance(200, 600) + pr(200, 268, 30) + tx(200, 200, 'one proton', 28)
import random
random.seed(4); b += ''.join(f'<circle cx="{600 + random.gauss(0, 1) * 34:.0f}" cy="{296 - abs(random.gauss(0, 1)) * 26 - 4:.0f}" r="3" fill="{INK}"/>' for k in range(330))
b += tx(600, 150, 'about 1,836', 28) + tx(600, 184, 'electrons', 28)
save('expl.7.0', 'One proton balances a heap of electrons', b, 'Nearly all the mass of an atom is in its nucleus', 540)
b = person(150, 300, 1.5) + person(400, 300, 1.5) + rect(432, 270, 34, 26, GOLD, 4)
b += f'<g transform="translate(650 330)"><ellipse class="o" cx="0" cy="0" rx="34" ry="24" fill="#a9794a"/>{circ(30, -18, 15, "#a9794a")}{poly([(43, -20), (60, -15), (43, -10)], GOLD)}<circle cx="34" cy="-21" r="3" fill="{INK}"/>{line([(-30, -4), (-62, -16)], 8)}{line([(-4, 24), (-4, 42)], 4)}{line([(8, 24), (8, 42)], 4)}</g>'
b += tx(150, 455, 'proton', 28, RED) + tx(150, 490, '60 kg', 26) + tx(400, 455, 'neutron', 28) + tx(400, 490, '60 kg and 80 g', 26) + tx(650, 455, 'electron', 28) + tx(650, 490, '33 g, a sparrow', 26)
save('expl.7.1', 'If a proton weighed as much as a grown-up', b, 'Not the real weights. Only how they compare.', 550)

# ---- card 8: a speck in a hall
random.seed(7)
b = rect(70, 150, 660, 240, '#eef4fb', 4) + ''.join(f'<circle cx="{random.uniform(80, 720):.0f}" cy="{random.uniform(160, 380):.0f}" r="2.5" fill="#6f9fdc"/>' for k in range(420))
b += person(110, 318, .8, '#e8743b') + circ(400, 270, 5, RED) + lead(400, 278, 400, 392) + lead(400, 392, 560, 440)
b += tx(400, 136, 'the electron’s cloud fills the whole hall', 25, '#2f5fa8')
b += arrow(130, 412, 72, 412, 4) + arrow(300, 412, 358, 412, 4) + line([(130, 412), (300, 412)], 4) + tx(215, 448, '8 metres', 26) + tx(600, 468, 'the proton: 0.08 mm', 25, RED)
b += tx(400, 515, '8,000 mm ÷ 1,00,000 = 0.08 mm', 28, TEAL)
save('expl.8.0', 'A hydrogen atom as big as a hall', b, 'The speck is drawn bigger than it should be', 560)
b = ''
for c in range(3):
    for r in range(6):
        x, y = 360 + c * 70, 120 + r * 70; b += flat(x, y, 33, '#f6e3a1', .9) + f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>'
for y in (138, 208, 418, 488):
    b += arrow(90, y, 700, y, 5, TEAL)
b += line([(90, 330), (346, 330)], 5, f'stroke="{BAD}"') + arrow(346, 330, 100, 268, 5, BAD)
b += tx(230, 100, 'fast particles', 25) + tx(200, 378, 'one bounces back', 24, BAD) + tx(645, 300, 'most go', 24, TEAL, 'start') + tx(645, 330, 'through', 24, TEAL, 'start')
b += tx(400, 560, 'a thin sheet of gold: each dot is a nucleus', 24)
save('expl.8.1', 'How the nucleus was found', b)

# ---- card 9: room
S = 26; X0, Y0 = 150, 200
b = ''
for i in range(10):
    for j in range(10):
        c = '#f6a6a0' if j == 9 else '#fde9b8'
        b += f'<rect x="{X0 + i * S}" y="{Y0 + j * S}" width="{S}" height="{S}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
D = 9
for i in range(11):
    b += f'<line x1="{X0 + i * S}" y1="{Y0}" x2="{X0 + i * S + 10 * D}" y2="{Y0 - 10 * D}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<line x1="{X0 + 10 * S}" y1="{Y0 + i * S}" x2="{X0 + 10 * S + 10 * D}" y2="{Y0 + i * S - 10 * D}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<line x1="{X0 + i * D}" y1="{Y0 - i * D}" x2="{X0 + 10 * S + i * D}" y2="{Y0 - i * D}" stroke="{INK}" stroke-width="1.5"/><line x1="{X0 + 10 * S + i * D}" y1="{Y0 - i * D}" x2="{X0 + 10 * S + i * D}" y2="{Y0 + 10 * S - i * D}" stroke="{INK}" stroke-width="1.5"/>'
b += tx(280, 498, 'a cube 1 cm wide', 25)
b += tx(520, 250, 'red row: 10', 26, BAD, 'start') + tx(520, 310, 'front layer:', 26, INK, 'start') + tx(520, 342, '10 rows = 100', 26, INK, 'start') + tx(520, 402, '10 layers:', 26, TEAL, 'start') + tx(520, 434, '10 × 100 = 1,000', 26, TEAL, 'start')
save('expl.9.0', 'How many small cubes fill the big one?', b, 'Each small cube is 1 mm wide', 550)
b = tx(400, 150, '1,00,000 × 1,00,000 × 1,00,000', 38) + tx(400, 225, '= 1 followed by 15 zeros', 34, TEAL) + tx(400, 310, '1,000,000,000,000,000', 40, RED) + tx(400, 390, '= 10 crore crore', 36, TEAL)
save('expl.9.1', '', b, 'The nucleus fills 1 part in 10 crore crore of its atom', 490)

# ---- card 10: hand and table
def catom(x, y, col): return flat(x, y, 56, col, .85) + ''.join(sign(px, py + 9, '−', 26, INK) for px, py in on(x, y, 40, 6, 15)) + circ(x, y, 7, RED)
b = rect(40, 380, 260, 40, WOOD, 6) + f'<path class="o" d="M130,150 L130,330 A40,48 0 0 0 210,330 L210,150" fill="{SKIN}"/>' + f'<circle cx="170" cy="380" r="16" fill="none" stroke="{BAD}" stroke-width="5"/>'
b += lead(184, 372, 350, 200) + lead(184, 388, 350, 480) + f'<circle class="o" cx="540" cy="340" r="220" fill="{PAPER}"/>'
b += catom(478, 262, '#f3c9ae') + catom(602, 262, '#f3c9ae') + catom(478, 418, '#d9b98c') + catom(602, 418, '#d9b98c')
b += arrow(540, 322, 540, 290, 6, BAD, 14) + arrow(540, 358, 540, 390, 6, BAD, 14) + tx(540, 349, 'gap', 24, BAD)
b += tx(540, 190, 'atoms of your skin', 24) + tx(540, 506, 'atoms of the table', 24) + tx(170, 460, 'finger on a table', 24)
save('expl.10.0', 'Where your finger meets the table', b, 'The − clouds push each other away', 585)

# ---- card 11: no crowding
b = ring(330, 310, 80) + ring(330, 310, 185) + circ(330, 310, 30, RED) + sign(330, 320, '3+', 26, WH) + el(250, 310, 12, True) + el(410, 310, 12, True) + el(330 + 185 * math.cos(-.6), 310 + 185 * math.sin(-.6), 12, True)
b += lead(387, 253, 552, 160) + tx(560, 140, 'nearest place:', 25, INK, 'start') + tx(560, 172, 'full with 2', 25, BAD, 'start')
b += lead(492, 218, 580, 300) + tx(560, 332, 'the third one has', 25, INK, 'start') + tx(560, 364, 'to go further out', 25, INK, 'start')
save('expl.11.0', 'Lithium has 3 electrons', b, 'A place that is full cannot take one more', 550)
b = ''
for x in (270, 530):
    b += flat(x, 300, 128, CLOUD, .8) + circ(x, 300, 22, RED) + ''.join(el(px, py, 10) for px, py in on(x, 300, 90, 8, 22)) + tx(x, 265, 'full', 26, BAD)
b += arrow(40, 300, 128, 300, 12, INK, 26) + arrow(760, 300, 672, 300, 12, INK, 26) + line([(384, 284), (416, 316)], 8, f'stroke="{BAD}"') + line([(416, 284), (384, 316)], 8, f'stroke="{BAD}"')
b += lead(400, 326, 400, 455) + tx(400, 485, 'no free place here', 26, BAD)
save('expl.11.1', 'Two atoms pressed together', b, 'The electrons of one cannot move into the other', 550)

# ---- card 12: field
def rays(x, y, r1, r2, n, off=0, col='#7d8bb0'): return ''.join(f'<line x1="{x + r1 * math.cos(a):.0f}" y1="{y + r1 * math.sin(a):.0f}" x2="{x + r2 * math.cos(a):.0f}" y2="{y + r2 * math.sin(a):.0f}" stroke="{col}" stroke-width="3"/>' for a in [math.radians(off + k * 360 / n) for k in range(n)])
b = f'<clipPath id="c"><rect x="20" y="70" width="760" height="460"/></clipPath><g clip-path="url(#c)">{rays(330, 300, 50, 520, 20, 9)}</g>' + f'<g transform="rotate(-35 330 300)">{rect(262, 280, 136, 40, BLUE, 18)}{"".join(sign(x, 314, "−", 40, WH) for x in (295, 330, 365))}</g>'
b += sheet(395, 395, 34, 24) + arrow(395, 392, 362, 352, 6, TEAL) + sheet(560, 170, 34, 24) + arrow(556, 186, 532, 200, 4, TEAL, 12) + sheet(700, 425, 34, 24)
b += rect(520, 84, 250, 74, '#fff6e0', 8, 'style="stroke:none"') + tx(535, 112, 'near the pen:', 24, INK, 'start') + tx(535, 144, 'a strong pull', 24, TEAL, 'start') + lead(520, 130, 430, 395) + rect(545, 462, 230, 68, '#fff6e0', 8, 'style="stroke:none"') + tx(558, 488, 'far away:', 24, INK, 'start') + tx(558, 518, 'hardly any pull', 24, BAD, 'start')
save('expl.12.0', 'The field around a rubbed pen', b, 'The white bits are paper. The lines show the field.', 572)
b = cloud(400, 310, 240, '#8db7ea', .55, .15) + f'<clipPath id="d"><circle cx="400" cy="310" r="236"/></clipPath><g clip-path="url(#d)">{rays(400, 310, 26, 240, 16, 11)}</g>' + pr(400, 310, 22) + el(250, 200, 12, True) + el(560, 420, 12, True)
b += lead(545, 215, 640, 150) + tx(600, 110, 'the field of', 25, INK, 'start') + tx(600, 142, 'the nucleus', 25, INK, 'start') + lead(238, 200, 150, 200) + tx(40, 170, 'electron', 25, INK, 'start')
save('expl.12.2', 'Inside the atom there is field everywhere', b, 'It reaches from the nucleus out to the electrons', 580)

# ---- card 13: two states that should be level
def lvl(x, y, w=150): return line([(x, y), (x + w, y)], 7)
def round_cloud(x, y): return cloud(x, y, 34, '#5b8fd6', .95)
def bell(x, y): return cloud(x - 24, y, 26, '#e89a3c', .95) + cloud(x + 24, y, 26, '#e89a3c', .95)
b = line([(400, 100), (400, 400)], 3, 'stroke="#9aa3b5" stroke-dasharray="8 8"') + tx(200, 115, 'what the theory said', 27) + tx(600, 115, 'what was measured', 27)
b += lvl(50, 330, 140) + lvl(220, 330, 140) + round_cloud(120, 285) + bell(290, 285) + tx(200, 385, 'the same energy', 25, TEAL)
b += lvl(430, 300, 140) + lvl(600, 330, 140) + round_cloud(500, 255) + bell(670, 285) + line([(585, 300), (585, 330)], 5, f'stroke="{BAD}"') + tx(585, 385, 'a tiny gap', 25, BAD) + lead(585, 334, 585, 360)
b += arrow(60, 480, 60, 420, 5) + tx(80, 460, 'more energy is higher up', 24, INK, 'start')
save('expl.13.0', 'Two states of hydrogen', b, 'Blue and orange: two shapes of the electron’s cloud', 545)

# ---- card 14: white dwarf
b = rect(40, 110, 340, 340, PAPER, 10) + rect(420, 110, 340, 340, PAPER, 10) + tx(210, 95, 'in a stone', 28) + tx(590, 95, 'in a white dwarf', 28)
for x, y in ((125, 195), (295, 195), (125, 365), (295, 365)): b += flat(x, y, 82) + circ(x, y, 6, RED)
for r in range(6):
    for c in range(6):
        x, y = 465 + c * 50, 150 + r * 52
        b += circ(x, y, 6, RED) + f'<circle cx="{x + 25}" cy="{y + 26}" r="4" fill="{INK}"/>'
b += circ(150, 500, 6, RED) + tx(170, 509, 'nucleus', 25, INK, 'start') + f'<circle cx="420" cy="500" r="5" fill="{INK}"/>' + tx(438, 509, 'electron', 25, INK, 'start')
save('expl.14.0', '', b, 'Pale blue: the electron clouds of ordinary atoms', 560)
b = f'<clipPath id="s"><rect x="0" y="70" width="800" height="420"/></clipPath><g clip-path="url(#s)"><circle class="o" cx="-330" cy="280" r="620" fill="{GOLD}"/></g>'
b += circ(480, 280, 28, BLUE) + circ(660, 280, 28, WH) + tx(140, 290, 'the Sun', 30) + tx(140, 326, '14 lakh km wide', 25)
b += tx(480, 350, 'the Earth', 27) + tx(480, 384, '12,700 km', 25) + tx(660, 350, 'a white dwarf', 27) + tx(660, 384, 'about the same', 25)
save('expl.14.1', 'A white dwarf is about as wide as the Earth', b, 'The Sun is far too big to fit: only its edge is here', 545)

# ---- card 15: neutron star
b = el(70, 250, 14, True) + pr(230, 250, 26) + arrow(95, 250, 190, 250, 7) + arrow(330, 250, 268, 250, 7) + arrow(230, 300, 230, 360, 6) + ne(230, 400, 26)
b += tx(230, 180, 'pressed together', 25) + tx(230, 465, 'a neutron, no charge', 25)
b += ''.join(ne(480 + c * 44 + (22 if r % 2 else 0), 180 + r * 38, 22) for r in range(7) for c in range(6)) + tx(600, 475, 'a neutron star is', 25) + tx(600, 507, 'nearly all neutrons', 25)
save('expl.15.0', 'How a star becomes neutrons', b)
b = rect(60, 90, 680, 400, '#e6efd9', 8)
for k in range(1, 9): b += f'<line x1="{60 + k * 76}" y1="90" x2="{60 + k * 76}" y2="490" stroke="#c4cfb4" stroke-width="5"/>'
for k in range(1, 6): b += f'<line x1="60" y1="{90 + k * 67}" x2="740" y2="{90 + k * 67}" stroke="#c4cfb4" stroke-width="5"/>'
b += path('M60,400 C200,350 300,430 420,380 S640,300 740,330', w=14, col='#8cc3ea') + f'<circle cx="400" cy="290" r="170" fill="#ffffff" fill-opacity=".7" stroke="{INK}" stroke-width="5"/>'
b += arrow(400, 290, 232, 290, 4) + arrow(400, 290, 568, 290, 4) + tx(400, 272, '20 km', 30) + tx(400, 345, 'a neutron star', 27)
save('expl.15.1', 'A neutron star laid over a city', b, 'About 20 km wide, with more mass than the whole Sun', 545)
b = poly([(250, 250), (760, 120), (760, 190)], '#fff2a8') + poly([(250, 250), (40, 300), (40, 360)], '#fff2a8') + circ(250, 250, 42, WH)
b += path('M200,190 A78,78 0 0 1 305,195', w=5) + poly([(305, 195), (286, 186), (296, 208)], INK) + tx(250, 160, 'it spins', 25)
b += circ(700, 150, 46, BLUE) + tx(690, 245, 'the Earth, with', 24) + tx(690, 275, 'a radio telescope', 24)
b += tx(330, 300, 'beam of radio waves', 24, INK, 'start') + lead(440, 276, 460, 210) + tx(210, 350, 'neutron star', 25)
b += line([(80, 470)] + [p for k in range(6) for p in ((120 + k * 110, 470), (130 + k * 110, 410), (140 + k * 110, 470))] + [(730, 470)], 5)
save('expl.15.2', 'A pulsar', b, 'One blip for each turn of the star', 530)

# ---- card 16: isotopes
b = ''
for x, n in ((140, 6), (400, 7), (660, 8)):
    b += nucleus(x, 250, 6, n, 17) + tx(x, 385, f'carbon-{6 + n}', 30) + tx(x, 425, f'6 + {n} = {6 + n}', 27, TEAL)
b += pr(230, 490, 14, False) + tx(254, 499, 'proton', 25, INK, 'start') + ne(450, 490, 14) + tx(474, 499, 'neutron', 25, INK, 'start')
save('expl.16.0', 'Three isotopes of carbon', b, 'Always 6 protons. The neutrons are 6, 7 or 8.', 560)

# ---- card 17: strong force
P4 = [(330, 230, 1), (470, 230, 0), (470, 370, 1), (330, 370, 0)]
b = ''.join((pr(x, y, 52, False) + sign(x - 22 if x < 400 else x + 22, y - 12 if y < 300 else y + 30, '+', 34, WH)) if k else ne(x, y, 52) for x, y, k in P4)
for x1, y1, x2, y2 in ((352, 230, 448, 230), (352, 370, 448, 370), (330, 252, 330, 348), (470, 252, 470, 348)):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = (5, 0) if y1 == y2 else (0, 5)
    b += arrow(x1, y1, mx - dx, my - dy, 7, TEAL, 13) + arrow(x2, y2, mx + dx, my + dy, 7, TEAL, 13)
b += arrow(285, 185, 170, 110, 4, BAD, 16) + arrow(515, 415, 630, 490, 4, BAD, 16) + tx(40, 170, 'electric push', 26, BAD, 'start') + tx(610, 425, 'electric push', 26, BAD, 'start')
b += lead(520, 300, 575, 240) + tx(580, 180, 'strong force:', 26, TEAL, 'start') + tx(580, 212, 'pulls neighbours', 26, TEAL, 'start') + tx(580, 244, 'together', 26, TEAL, 'start')
save('expl.17.0', 'Inside a helium nucleus', b, 'Thick arrows: the strong force. Thin arrows: the push.', 560)
b = pr(150, 190, 44) + pr(238, 190, 44) + arrow(176, 260, 106, 260, 4, BAD, 14) + arrow(212, 260, 282, 260, 4, BAD, 14) + arrow(120, 120, 180, 120, 10, TEAL, 18) + arrow(268, 120, 208, 120, 10, TEAL, 18)
b += tx(330, 180, 'almost touching:', 27, INK, 'start') + tx(330, 216, 'the strong pull wins', 27, TEAL, 'start')
b += pr(90, 420, 44) + pr(300, 420, 44) + arrow(60, 490, 20, 490, 4, BAD, 14) + arrow(330, 490, 370, 490, 4, BAD, 14)
b += tx(400, 410, 'a little apart:', 27, INK, 'start') + tx(400, 446, 'only the push is left', 27, BAD, 'start')
save('expl.17.1', 'The strong force has a very short reach', b, 'Green: strong pull. Red: electric push.', 560)

# ---- card 18: missing mass
b = balance(200, 600, 6, 250) + ''.join((pr(x, 240, 20, False) if k == 1 else ne(x, 240, 20) if k == 0 else el(x, 250, 9)) for x, k in ((140, 1), (182, 1), (224, 0), (266, 0), (112, 2), (294, 2)))
b += nucleus(600, 212, 2, 2, 14) + el(560, 226, 8) + el(640, 226, 8)
b += tx(200, 150, 'six separate pieces', 26) + tx(200, 184, '4.0330 units', 26, BAD) + tx(600, 130, 'one helium atom', 26) + tx(600, 164, '4.0026 units', 26, TEAL)
b += tx(400, 470, '2 protons 2.0146 + 2 neutrons 2.0173', 25) + tx(400, 504, '+ 2 electrons 0.0011 = 4.0330', 25)
save('expl.18.0', 'The pieces weigh more than the atom', b, 'Joined, they weigh 0.0304 units less', 552)
b = pr(130, 170, 24) + ne(130, 390, 24) + pr(330, 390, 24) + ne(330, 170, 24) + arrow(160, 195, 205, 245, 5) + arrow(160, 365, 205, 315, 5) + arrow(300, 365, 255, 315, 5) + arrow(300, 195, 255, 245, 5)
b += arrow(370, 280, 450, 280, 7) + nucleus(570, 280, 2, 2, 24)
for a in range(0, 360, 45):
    if a == 180: continue
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    b += line([(570 + (70 + t * 8) * ca - 9 * math.sin(t * 1.3) * sa, 280 + (70 + t * 8) * sa + 9 * math.sin(t * 1.3) * ca) for t in range(13)], 5, f'stroke="{GOLD}"')
b += tx(230, 480, 'four pieces come together', 25) + tx(570, 490, 'light and heat go out,', 25) + tx(570, 522, 'and 0.03 units of mass with them', 25)
save('expl.18.1', 'Where the missing mass goes', b)

# ---- card 19: the free neutron
b = ne(130, 260, 40) + tx(130, 340, 'neutron', 27) + tx(130, 374, 'charge 0', 25) + arrow(200, 260, 320, 260, 7) + pr(420, 260, 40) + tx(420, 340, 'proton', 27) + tx(420, 374, '+1', 27, RED)
b += arrow(470, 225, 570, 160, 4) + el(590, 148, 13, True) + tx(680, 120, 'electron, −1', 25)
b += arrow(470, 295, 570, 360, 4) + circ(588, 372, 8, '#e8e2cf') + tx(680, 420, 'antineutrino, 0', 25)
b += tx(400, 490, '0 = +1 − 1 + 0', 36, TEAL)
save('expl.19.0', 'A neutron by itself changes', b, 'The charge is the same before and after', 550)
b = ''
for k, (t, w) in enumerate((('start', 40), ('10 min', 20), ('20 min', 10), ('30 min', 5))):
    x = 40 + k * 185; b += rect(x, 130, 165, 270, PAPER, 8) + tx(x + 82, 112, t, 27) + tx(x + 82, 440, f'{w} left', 26, TEAL)
    for j in range(40):
        cx, cy = x + 22 + (j % 5) * 30, 155 + (j // 5) * 31; b += pr(cx, cy, 11, False) if (j * 7 + 3 * k) % 40 >= w else ne(cx, cy, 11)
b += ne(150, 500, 12) + tx(172, 509, 'still a neutron', 25, INK, 'start') + pr(450, 500, 12, False) + tx(472, 509, 'now a proton', 25, INK, 'start')
save('expl.19.1', 'Half of them change every 10 minutes', b)

# ---- card 20: quarks
QP = [(430, 235), (500, 330), (410, 365)]
b = flat(450, 300, 170, '#f8d5cf', .8) + ''.join(circ(x, y, 12, INK) for x, y in QP) + tx(450, 105, 'a proton', 28)
for y in (190, 290, 430): b += line([(40, y), (450, y)], 5, f'stroke="{TEAL}"') + arrow(450, y, 760, y - 16, 5, TEAL)
b += line([(40, 235), (416, 235)], 5, f'stroke="{BAD}"') + arrow(416, 235, 250, 130, 5, BAD) + line([(40, 365), (396, 365)], 5, f'stroke="{BAD}"') + arrow(396, 365, 240, 490, 5, BAD)
b += tx(30, 150, 'fast electrons', 25, INK, 'start') + lead(512, 336, 640, 480) + tx(650, 510, 'a hard point', 25)
save('expl.20.0', 'What the bounce tests found', b, 'Green: turned a little. Red: bounced off sharply.', 565)
def quark(x, y, up, r=38): return circ(x, y, r, PINK if up else BLUE) + tx(x, y - 2, 'up' if up else 'down', 23) + tx(x, y + 24, '+⅔' if up else '−⅓', 23)
def trio(x, y, kinds, name, R=150): return flat(x, y, R, PAPER, 1) + ''.join(quark(px, py, k) for (px, py), k in zip(on(x, y, 72, 3, -90), kinds)) + tx(x, y - R - 16, name, 30)
b = trio(210, 290, (1, 1, 0), 'proton') + trio(590, 290, (1, 0, 0), 'neutron') + tx(210, 490, '⅔ + ⅔ − ⅓ = 1', 30, TEAL) + tx(590, 490, '⅔ − ⅓ − ⅓ = 0', 30, TEAL)
save('expl.20.1', '', b, 'Pink: an up quark. Blue: a down quark.', 550)

# ---- card 21
def hoop(x, y): return f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="{BAD}" stroke-width="6" stroke-dasharray="10 7"/>'
L, Rr = on(190, 290, 64, 3, -90), on(610, 290, 64, 3, -90)
b = flat(190, 290, 135, PAPER, 1) + ''.join(quark(px, py, k, 34) for (px, py), k in zip(L, (1, 0, 0))) + hoop(*L[1]) + tx(190, 135, 'neutron', 30)
b += flat(610, 290, 135, PAPER, 1) + ''.join(quark(px, py, k, 34) for (px, py), k in zip(Rr, (1, 1, 0))) + hoop(*Rr[1]) + tx(610, 135, 'proton', 30)
b += arrow(340, 290, 460, 290, 8) + tx(400, 265, 'weak force', 25) + arrow(400, 310, 360, 440, 4) + el(356, 458, 12, True) + tx(250, 500, 'electron −1', 25) + arrow(400, 310, 450, 440, 4) + circ(455, 456, 7, '#e8e2cf') + tx(560, 500, 'antineutrino', 25)
save('expl.21.0', 'One down quark becomes an up quark', b, 'The red ring marks the quark that changes', 560)
b = quark(150, 170, 0, 44) + arrow(210, 170, 300, 170, 7) + quark(360, 170, 1, 44) + tx(430, 180, 'up by one whole amount', 27, TEAL, 'start')
b += el(150, 310, 16, True) + tx(210, 320, 'the electron carries −1 away', 27, INK, 'start')
b += tx(400, 420, 'before: 0', 34) + tx(400, 480, 'after: +1 − 1 = 0', 34, TEAL)
save('expl.21.1', 'The charge still adds up', b)

# ---- card 22
def q(x, y, anti=False, r=24, c='#f6b26b'):
    g = circ(x, y, r, c)
    if anti: g += ''.join(f'<line x1="{x - 18 + k * 12 - 6}" y1="{y + 12}" x2="{x - 18 + k * 12 + 6}" y2="{y - 12}" stroke="{INK}" stroke-width="4"/>' for k in range(4))
    return g
b = ''
for x, name, n, anti, words in ((130, 'pion', 2, 1, '1 quark, 1 antiquark'), (400, 'proton', 3, 0, '3 quarks'), (670, 'pentaquark', 5, 1, '4 quarks, 1 antiquark')):
    b += flat(x, 280, 108, PAPER, 1) + ''.join(q(px, py, anti and k == 0) for k, (px, py) in enumerate(on(x, 280, 34 if n == 2 else 44 if n == 3 else 62, n, -90))) + tx(x, 150, name, 30) + ''.join(tx(x, 425 + j * 30, w_, 24) for j, w_ in enumerate(words.split(', ')))
b += q(250, 530) + tx(284, 539, 'quark', 25, INK, 'start') + q(450, 530, True) + tx(484, 539, 'antiquark', 25, INK, 'start')
save('expl.22.0', 'Quarks in a two, a three and a five', b)
b = flat(190, 290, 110, PAPER, 1) + ''.join(q(px, py, k == 0) for k, (px, py) in enumerate(on(190, 290, 52, 5, -90))) + tx(190, 150, 'one tight bag?', 28)
b += ring(540, 290, 86, INK) + ''.join(q(px, py) for px, py in on(540, 290, 40, 3, -90)) + ring(684, 290, 58, INK) + q(684, 263) + q(684, 317, True) + tx(590, 150, 'or a three and a pair?', 28) + tx(375, 312, '?', 70, BAD)
save('expl.22.1', 'Five quarks: held in which way?', b, 'Nobody knows yet which is right', 520)

# ---- card 23
b = circ(190, 280, 110, RED) + tx(190, 130, 'not like this', 30, BAD) + tx(190, 440, 'a hard ball with an edge', 25) + cloud(570, 280, 190, '#e0453a', 1) + tx(570, 100, 'like this', 30, TEAL)
b += line([(570, 280), (650, 280)], 5) + line([(650, 266), (650, 294)], 5) + lead(612, 284, 600, 470) + tx(570, 500, 'radius: about 0.84 femtometres', 25)
save('expl.23.0', 'A proton has no edge', b, 'The charge fades away outwards, like smoke', 560)

# ---- card 24
b = poly([(20, 500), (250, 170), (400, 90), (560, 190), (780, 500)], '#b7a58f') + rect(300, 300, 200, 180, '#bfe3f5', 14)
b += ''.join(circ(x, y, 9, GOLD) for x in range(318, 500, 33) for y in (316, 464)) + ''.join(circ(x, y, 9, GOLD) for y in range(353, 440, 37) for x in (318, 483))
b += poly([(395 + 26 * math.cos(math.radians(a)) * (1 if k % 2 == 0 else .4), 390 + 26 * math.sin(math.radians(a)) * (1 if k % 2 == 0 else .4)) for k, a in enumerate(range(0, 360, 30))], '#fff2a8') + tx(440, 402, '?', 34, BAD)
b += arrow(400, 200, 400, 110, 4) + arrow(400, 200, 400, 292, 4) + tx(386, 215, '1 km of rock', 25, INK, 'end')
b += lead(307, 349, 285, 349) + tx(280, 357, 'sensors', 24, INK, 'end') + tx(360, 445, 'water', 24, INK, 'start')
save('expl.24.0', 'A tank of water deep under a mountain', b, 'A proton falling apart would make a flash like this', 550)

# ---- cards 25 and 26: light
def wave_col(nm):
    stops = [(400, (130, 60, 200)), (440, (70, 70, 230)), (490, (40, 190, 220)), (530, (60, 200, 80)), (580, (245, 225, 50)), (610, (245, 150, 40)), (700, (220, 40, 40))]
    for (a, ca), (b_, cb) in zip(stops, stops[1:]):
        if a <= nm <= b_:
            t = (nm - a) / (b_ - a); return '#%02x%02x%02x' % tuple(round(ca[i] + t * (cb[i] - ca[i])) for i in range(3))
def sx(nm, x0=100, w=600): return x0 + (nm - 400) / 300 * w
def strip(y, lines, h=70, rainbow=False, x0=100, w=600):
    if rainbow:
        g = ''.join(f'<rect x="{x0 + k * w / 60:.1f}" y="{y}" width="{w / 60 + 1:.1f}" height="{h}" fill="{wave_col(400 + k * 5 + 2)}"/>' for k in range(60)) + ''.join(f'<rect x="{sx(nm, x0, w) - 3:.1f}" y="{y}" width="6" height="{h}" fill="{INK}"/>' for nm in lines)
    else:
        g = f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="{INK}"/>' + ''.join(f'<rect x="{sx(nm, x0, w) - 3:.1f}" y="{y}" width="6" height="{h}" fill="{wave_col(nm)}"/>' for nm in lines)
    return g + f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
def scale(y, x0=100, w=600): return ''.join(lead(sx(nm, x0, w), y, sx(nm, x0, w), y + 10) + tx(sx(nm, x0, w), y + 36, str(nm), 23) for nm in (400, 500, 600, 700))
HY, HE, NA = (410, 434, 486, 656), (447, 502, 588, 668), (589,)
def wavy(x, y, n, col, k=1.1): return line([(x + t * 3, y + 12 * math.sin(t * k)) for t in range(n)], 6, f'stroke="{col}"')
b = ''.join(line([(160, 470 - h), (480, 470 - h)], 6) + tx(150, 479 - h, f'step {k + 1}', 25, INK, 'end') for k, h in enumerate((0, 140, 215, 265, 300)))
b += arrow(40, 470, 40, 150, 5) + tx(30, 120, 'more energy', 24, INK, 'start')
b += el(260, 243, 12) + arrow(260, 259, 260, 322, 5, BAD, 12) + wavy(500, 245, 44, '#dc2828', .3) + tx(650, 210, 'small drop:', 25, INK) + tx(650, 295, 'red light', 25, '#dc2828')
b += el(390, 158, 12) + arrow(390, 174, 390, 322, 5, '#823cc8', 12) + wavy(500, 400, 44, '#823cc8', .52) + tx(650, 365, 'big drop:', 25) + tx(650, 450, 'violet light', 25, '#823cc8')
save('expl.25.0', 'An electron drops, and light comes out', b, 'Red light has longer waves than violet light', 550)
b = ''
for k, (nm, ln) in enumerate((('hydrogen', HY), ('helium', HE), ('sodium', NA))):
    b += tx(100, 88 + k * 125, nm, 27, INK, 'start') + strip(100 + k * 125, ln, 62)
save('expl.25.1', '', b + scale(420) + tx(400, 500, 'wavelength of the light, in nanometres', 24), 'Each element has its own set of lines', 550)
b = tx(400, 90, 'light from a hydrogen lamp', 27) + strip(105, HY, 90) + strip(290, HY, 90, True) + tx(440, 270, 'light from the Sun', 27)
b += ''.join(f'<line x1="{sx(nm):.0f}" y1="195" x2="{sx(nm):.0f}" y2="290" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' for nm in HY)
save('expl.26.0', '', b + scale(385) + tx(400, 465, 'wavelength, in nanometres', 24), 'The dark lines are where hydrogen’s bright lines are', 540)
b = f'<clipPath id="u"><rect x="0" y="80" width="800" height="430"/></clipPath><g clip-path="url(#u)"><circle cx="120" cy="300" r="330" fill="#f6a23c" stroke="{INK}" stroke-width="4"/><circle cx="120" cy="300" r="270" fill="#ffe27a"/></g>'
b += arrow(150, 300, 640, 300, 9, '#c77d00', 24) + rect(670, 270, 90, 60, GREY, 8) + tx(715, 370, 'telescope', 24)
b += tx(40, 200, 'hot inside:', 25, INK, 'start') + tx(40, 232, 'gives every colour', 25, INK, 'start') + lead(418, 210, 470, 160) + tx(450, 112, 'cooler gas outside:', 25, INK, 'start') + tx(450, 144, 'takes out a few colours', 25, INK, 'start')
save('expl.26.1', 'Why sunlight has dark lines', b, 'A cut through the Sun, not to scale', 550)

# ---- the steps of the activities
def beadatom(x, y, p, n, e, R=120, r=11, inner=46):
    return f'<circle class="o n" cx="{x}" cy="{y}" r="{R}"/><circle class="o n" cx="{x}" cy="{y}" r="{inner}"/>' + nucleus(x, y, p, n, r) + ''.join(el(px, py, 9) for px, py in on(x, y, R, e, 15))
b = sheet(60, 90, 430, 430) + beadatom(275, 305, 6, 6, 6, 190, 13, 62) + tx(640, 200, 'carbon', 32) + pr(580, 260, 13, False) + tx(610, 270, '6 inside', 26, INK, 'start') + ne(580, 320, 13) + tx(610, 330, '6 inside', 26, INK, 'start') + el(580, 380, 10) + tx(610, 390, '6 outside', 26, INK, 'start')
save('setup.e1.1', '', b, 'Small circle 3 cm wide, big circle 18 cm wide', 565)
b = ''
for x, nm, p, n in ((135, 'nitrogen', 7, 7), (400, 'oxygen', 8, 8), (665, 'fluorine', 9, 10)):
    b += beadatom(x, 270, p, n, p, 105, 8, 50) + tx(x, 425, nm, 28) + tx(x, 460, f'{p}, {n}, {p}', 26, TEAL)
b += arrow(248, 270, 286, 270, 6) + arrow(514, 270, 552, 270, 6)
save('setup.e1.2', 'Change each atom into the next', b, 'Add one red and one black each time, then check the white', 545)
def cup(x, y): return poly([(x - 15, y - 18), (x + 15, y - 18), (x + 11, y + 18), (x - 11, y + 18)], '#e6ecf5')
b = ''
for k, (nm, cups, left, tot, f) in enumerate((('red', 7, 9, 79, lambda x, y: pr(x, y, 8, False)), ('white', 11, 8, 118, lambda x, y: ne(x, y, 8)), ('black', 7, 9, 79, lambda x, y: el(x, y, 8)))):
    y = 140 + k * 125; b += tx(30, y + 8, nm, 26, INK, 'start') + ''.join(cup(140 + c * 38, y) for c in range(cups)) + ''.join(f(150 + cups * 38 + (j % 5) * 19, y - 10 + (j // 5) * 20) for j in range(left)) + tx(770, y + 10, str(tot), 32, TEAL, 'end')
    b += tx(140, y + 56, f'{cups} cups of ten, and {left} more', 24, INK, 'start')
b += tx(400, 530, '79 + 118 + 79 = 276 beads', 30, TEAL)
save('setup.e1.3', 'Gold: count each colour in tens', b)
b = sheet(40, 100, 420, 420) + beadatom(250, 310, 11, 12, 10, 180, 10, 70) + el(560, 200, 12) + arrow(445, 235, 538, 206, 5, BAD) + tx(630, 130, 'one black bead', 25) + tx(630, 162, 'taken away', 25)
b += tx(630, 320, '11 red', 28, RED) + tx(630, 362, '10 black', 28) + tx(630, 420, '11 − 10 = +1', 30, TEAL)
save('setup.e1.4', 'Sodium with one electron gone', b)
b = poly([(40, 330), (760, 330), (760, 380), (40, 380)], WOOD) + line([(40, 120), (40, 380)], 8) + line([(760, 120), (760, 380)], 8) + rect(40, 318, 720, 16, GOLD, 3) + ''.join(lead(40 + k * 90, 318, 40 + k * 90, 334) for k in range(9))
b += ''.join(tx(min(max(40 + k * 90, 64), 730), 300, ('0', '', '2 m', '', '4 m', '', '6 m', '', '8 m')[k], 24) for k in range(0, 9, 2)) + person(140, 208, .9, '#e8743b')
b += tx(400, 450, '8 m = 8,000 mm', 30) + tx(400, 500, '8,000 mm ÷ 1,00,000 = 0.08 mm', 30, TEAL)
save('setup.e1.5', 'Measure the room from wall to wall', b)
b = rect(40, 150, 720, 120, GOLD, 0) + ''.join(f'<line x1="{200 + k * 4}" y1="146" x2="{200 + k * 4}" y2="274" stroke="#3b2a20" stroke-width="2.5"/>' for k in range(31))
b += rect(150, 300, 500, 70, '#f6d98a', 4) + ''.join(lead(200 + k * 50, 300, 200 + k * 50, 328) + tx(200 + k * 50, 358, str(k), 24) for k in range(9)) + ''.join(lead(200 + k * 5, 300, 200 + k * 5, 312) for k in range(81)) + tx(690, 345, 'mm', 24)
b += line([(200, 120), (200, 136)], 4, f'stroke="{BAD}"') + line([(320, 120), (320, 136)], 4, f'stroke="{BAD}"') + line([(200, 128), (320, 128)], 4, f'stroke="{BAD}"') + tx(330, 110, '30 turns of one hair', 25, BAD)
b += tx(560, 215, 'a pencil, seen close up', 24) + tx(400, 440, 'this coil is 2.4 mm long', 28) + tx(400, 490, '2.4 mm ÷ 30 = 0.08 mm for one hair', 30, TEAL)
save('setup.e1.6', 'How thick is one hair?', b, 'Push the turns close together before you measure', 550)
b = sheet(150, 80, 500, 470) + ''.join(tx(180, 135 + k * 150, t, 28, TEAL, 'start') + ''.join(f'<line x1="180" y1="{170 + k * 150 + j * 38}" x2="620" y2="{170 + k * 150 + j * 38}" stroke="#9aa3b5" stroke-width="2"/>' for j in range(3)) for k, t in enumerate(('What I thought', 'What I saw', 'Why')))
save('setup.e1.7', '', b)
# quark necklaces
def bead(x, y, k, r=40): return circ(x, y, r, (PINK, BLUE, BLK)[k]) + (tx(x, y + 8, ('up', 'down')[k], 23) if k < 2 and r >= 40 else '')
def string(x, y, kinds, gap=92): return line([(x - 60, y), (x + gap * (len(kinds) - 1) + 60, y)], 4) + ''.join(bead(x + j * gap, y, k) for j, k in enumerate(kinds))
b = string(105, 220, (0, 0, 1)) + sheet(420, 110, 340, 300) + tx(440, 165, 'up: +2 thirds', 26, INK, 'start') + tx(440, 215, 'down: −1 third', 26, INK, 'start') + tx(440, 300, '2 + 2 − 1', 30, TEAL, 'start') + tx(440, 350, '= 3 thirds = 1', 30, TEAL, 'start') + tx(190, 320, 'a proton', 28)
save('setup.a1.0', 'Up, up, down', b, 'Pink is an up quark, blue is a down quark', 520)
b = string(280, 220, (0, 1, 1), 120) + tx(400, 330, 'a neutron', 28) + tx(400, 420, '2 − 1 − 1 = 0', 36, TEAL)
save('setup.a1.1', 'Up, down, down', b)
b = line([(170, 300), (530, 300)], 4) + bead(230, 300, 0) + bead(350, 300, 1) + bead(470, 300, 0) + tx(470, 375, 'goes on', 25, TEAL) + bead(620, 170, 1) + arrow(520, 255, 585, 200, 5, BAD) + tx(645, 115, 'comes off', 25, BAD)
b += bead(250, 450, 2, 22) + tx(290, 459, 'the electron: −3 thirds', 26, INK, 'start')
save('setup.a1.2', 'Swap one down for an up', b)
b = sheet(60, 90, 680, 440)
for k, (kinds, t, nm) in enumerate((((0, 0, 1), '+1', 'proton'), ((0, 1, 1), '0', 'neutron'), ((0, 0, 1), '+1', 'proton'))):
    x = 180 + k * 220; b += line([(x - 80, 230), (x + 80, 230)], 3) + ''.join(bead(x - 50 + j * 50, 230, kk, 22) for j, kk in enumerate(kinds)) + tx(x, 310, t, 34, TEAL) + tx(x, 160, nm, 26)
b += bead(620, 380, 2, 16) + tx(620, 450, '−1', 34, TEAL)
save('setup.a1.3', '', b, 'Draw the three necklaces and write the charge under each', 570)
# star strips
def cm_strip(y, lines, name, x0=100, w=600, h=66, colour=False):
    g = (''.join(f'<rect x="{x0 + k * w / 60:.1f}" y="{y}" width="{w / 60 + 1:.1f}" height="{h}" fill="{wave_col(400 + k * 5 + 2)}" fill-opacity=".45"/>'.replace(f'width="{w / 60 + 1:.1f}"', f'width="{w / 60:.1f}"') for k in range(60)) if colour else f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="{PAPER}"/>')
    g += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<rect x="{sx(nm, x0, w) - 3:.1f}" y="{y}" width="6" height="{h}" fill="{INK}"/>' for nm in lines)
    return g + (tx(x0, y - 10, name, 26, INK, 'start') if name else '')
b = cm_strip(180, (), '', colour=True) + ''.join(lead(100 + k * 100, 180, 100 + k * 100, 246) + tx(100 + k * 100, 166, str(400 + k * 50), 24) for k in range(7))
b += rect(90, 300, 620, 56, '#f6d98a', 4) + ''.join(lead(100 + k * 10, 300, 100 + k * 10, 324 if k % 10 == 0 else 312) + (tx(100 + k * 10 + (12 if k == 0 else -12 if k == 60 else 0), 348, str(k // 10), 23) if k % 10 == 0 else '') for k in range(61))
b += tx(150, 420, 'violet', 26, '#823cc8') + tx(400, 420, 'green', 26, '#2e8b3d') + tx(650, 420, 'red', 26, '#dc2828') + tx(400, 490, '1 cm on the strip is 50 on the scale', 26)
save('setup.a2.0', 'A strip 6 cm long, from 400 to 700', b)
b = cm_strip(130, HY, 'hydrogen') + cm_strip(270, HE, 'helium') + cm_strip(410, NA, 'sodium')
save('setup.a2.1', 'One strip for each atom', b, 'Hydrogen has 4 lines, helium 4 others, sodium 1', 545)
MY = (410, 434, 447, 486, 502, 588, 656, 668)
b = cm_strip(170, HY, 'hydrogen') + cm_strip(300, MY, '') + ''.join(f'<line x1="{sx(nm):.0f}" y1="236" x2="{sx(nm):.0f}" y2="300" stroke="{TEAL}" stroke-width="3" stroke-dasharray="6 5"/>' + tx(sx(nm) + (10 if nm == 434 else -10 if nm == 410 else 0), 400, '✓', 30, TEAL) for nm in HY)
b += tx(100, 470, 'mystery star: a tick under each line that matches', 25, INK, 'start')
save('setup.a2.2', 'Which lines match?', b)
b = sheet(80, 140, 640, 300) + tx(110, 215, 'The star has ............', 28, INK, 'start') + tx(110, 290, 'and ............ because', 28, INK, 'start') + tx(110, 365, '..............................', 28, INK, 'start') + poly([(560, 480), (740, 410), (750, 434), (570, 504)], GOLD) + poly([(560, 480), (570, 504), (538, 504)], '#f3d9b1')
save('setup.a2.3', 'Write what you found', b)
# oil drop numbers
NUM = ('3.2', '4.8', '6.4', '8.0', '9.6', '11.2', '12.8')
def column(x, title, vals, y0=170, col=INK, gap=52): return tx(x, 110, title, 26) + ''.join(tx(x, y0 + k * gap, v, 30, col) for k, v in enumerate(vals))
b = sheet(250, 70, 300, 450) + column(400, 'charge', NUM)
save('setup.a3.0', '', b, 'Smallest at the top', 565)
b = sheet(150, 70, 500, 450) + column(290, 'charge', NUM) + column(510, 'gap', ['1.6'] * 6, 196, TEAL) + f'<ellipse cx="510" cy="186" rx="52" ry="28" fill="none" stroke="{BAD}" stroke-width="5"/>'
save('setup.a3.1', '', b, '4.8 − 3.2 = 1.6, and the same all the way down', 565)
b = sheet(60, 70, 440, 450) + column(170, 'charge', NUM) + column(380, '÷ 1.6', [str(k) for k in range(2, 9)], 170, TEAL) + sheet(540, 200, 230, 180) + tx(655, 250, 'a new drop', 26) + tx(655, 305, '2.4 ÷ 1.6', 30) + tx(655, 355, '= ?', 34, BAD)
save('setup.a3.2', '', b, 'Every answer so far is a whole number', 565)
# beans
def bean(x, y, dot, a=0): return f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})"><ellipse class="o" cx="{x:.0f}" cy="{y:.0f}" rx="17" ry="11" fill="#e9d3a8"/>' + (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{INK}"/>' if dot else '') + '</g>'
random.seed(11)
def beans(x0, y0, w, h, n, dots=.5):
    pts = []
    while len(pts) < n:
        x, y = random.uniform(x0, x0 + w), random.uniform(y0, y0 + h)
        if all((x - a) ** 2 + (y - c) ** 2 > 38 ** 2 for a, c in pts): pts.append((x, y))
    return ''.join(bean(x, y, (k / n) < dots, random.uniform(-60, 60)) for k, (x, y) in enumerate(pts))
b = beans(50, 130, 270, 300, 24, 1) + f'<ellipse class="o" cx="570" cy="290" rx="200" ry="175" fill="#e6ecf5"/>' + beans(450, 180, 240, 220, 20, .5) + tx(190, 490, 'a dot on one side', 26) + tx(570, 510, 'toss 20: about 10 dot-up?', 26)
save('setup.p1.0', 'Get the beans ready', b)
b = f'<ellipse class="o" cx="400" cy="335" rx="340" ry="170" fill="#e6ecf5"/>' + line([(400, 170), (400, 500)], 3, 'stroke="#9aa3b5" stroke-dasharray="8 8"') + beans(125, 245, 235, 170, 14, 1) + beans(440, 245, 235, 170, 14, 0) + tx(230, 140, 'dot up: take away', 25, BAD) + tx(570, 140, 'dot down: count', 25, TEAL)
save('setup.p1.1', 'Toss, take away, count', b, 'Write down how many are left after each round', 560)
def table(x, y, cols, rows, cw=150, rh=50, first=120):
    W_ = first + cw * (len(cols) - 1); g = sheet(x, y, W_, rh * (len(rows) + 1)) + ''.join(f'<line x1="{x}" y1="{y + rh * (k + 1)}" x2="{x + W_}" y2="{y + rh * (k + 1)}" stroke="{INK}" stroke-width="2"/>' for k in range(len(rows)))
    xs = [x + first / 2] + [x + first + cw * (k + .5) for k in range(len(cols) - 1)]
    g += ''.join(f'<line x1="{x + first + cw * k}" y1="{y}" x2="{x + first + cw * k}" y2="{y + rh * (len(rows) + 1)}" stroke="{INK}" stroke-width="2"/>' for k in range(len(cols) - 1))
    return g + ''.join(tx(cx, y + 35, c, 25) for cx, c in zip(xs, cols)) + ''.join(tx(cx, y + 35 + rh * (r + 1), v, 26, TEAL if j else INK) for r, row in enumerate(rows) for j, (cx, v) in enumerate(zip(xs, row)) if v)
b = table(115, 90, ('round', 'run 1', 'run 2', 'average'), [('0', '100', '100', '100')] + [(str(k), '', '', '') for k in range(1, 7)])
save('setup.p1.2', '', b, 'Two runs, and the average of the two for each round', 555)
def graph(extra=''):
    gx, gy = lambda r: 150 + r * 95, lambda n: 470 - n * 3.4
    g = ''.join(f'<line x1="{gx(r)}" y1="{gy(0)}" x2="{gx(r)}" y2="{gy(100)}" stroke="#c9d6ea" stroke-width="2"/>' + tx(gx(r), 505, str(r), 24) for r in range(7)) + ''.join(f'<line x1="{gx(0)}" y1="{gy(n)}" x2="{gx(6)}" y2="{gy(n)}" stroke="#c9d6ea" stroke-width="2"/>' + tx(138, gy(n) + 8, str(n), 24, INK, 'end') for n in range(0, 101, 25))
    g += line([(gx(0), gy(100)), (gx(0), gy(0)), (gx(6), gy(0))], 5) + extra + line([(gx(t / 10), gy(100 * .5 ** (t / 10))) for t in range(61)], 6, f'stroke="{BAD}"') + ''.join(circ(gx(r), gy(100 * .5 ** r), 7, BAD) for r in range(7))
    return g + tx(435, 548, 'round', 25) + tx(30, 100, 'beans left', 25, INK, 'start'), gx, gy
g, gx, gy = graph(); save('setup.p1.3', '', g + tx(560, 200, '100, 50, 25, 12 ...', 26, BAD))
g, gx, gy = graph(f'<path d="M{gx(0)},{gy(12.5)} L{gx(3)},{gy(12.5)} L{gx(3)},{gy(0)}" fill="none" stroke="{TEAL}" stroke-width="5" stroke-dasharray="10 8"/>')
save('setup.p1.4', '', g + tx(560, 170, 'down to 12: 3 rounds', 26, TEAL) + tx(560, 215, '3 × 5,730', 28) + tx(560, 260, '= 17,190 years', 28, TEAL))
# the scale challenge
b = sheet(60, 110, 680, 380) + line([(150, 300), (650, 300)], 8) + line([(150, 280), (150, 320)], 6) + line([(650, 280), (650, 320)], 6) + tx(400, 250, 'the atom: 20 cm', 28) + lead(400, 306, 400, 380) + tx(400, 415, 'the proton: 0.002 mm', 27, BAD) + tx(400, 452, 'too small to draw', 27, BAD)
save('setup.ch1.0', 'An atom drawn on paper', b, '200 mm ÷ 1,00,000 = 0.002 mm', 555)
b = rect(60, 90, 680, 400, '#e6efd9', 8) + path('M60,400 C220,370 330,450 460,400 S660,340 740,360', w=14, col='#8cc3ea') + ''.join(rect(x, y, 60, 44, '#f3c9ae', 4) for x, y in ((250, 120), (520, 130), (600, 420), (300, 430)))
b += line([(140, 290), (660, 240)], 6, f'stroke="{BAD}"') + circ(140, 290, 12, BAD) + circ(660, 240, 12, BAD) + circ(400, 265, 20, GOLD) + tx(400, 225, 'a coin: 2 cm', 26) + tx(400, 330, '2 km', 30, BAD) + tx(140, 340, 'home', 25) + tx(660, 200, 'temple', 25)
save('setup.ch1.2', 'An atom 2 km wide', b, '2 km = 20,00,000 mm, and ÷ 1,00,000 = 20 mm', 550)
b = sheet(100, 110, 600, 380) + ''.join(tx(130, 190 + k * 110, t, 28, INK, 'start') for k, t in enumerate(('My atom is ............', 'My proton is ............', 'atom ÷ proton = ............')))
save('setup.ch1.3', 'Your own way', b)
# the card game
def card(x, y, p, n, e, w=120, h=170, a=0, back=False):
    g = f'<g transform="rotate({a} {x + w / 2} {y + h / 2})">' + rect(x, y, w, h, '#8fd0c6' if back else PAPER, 12)
    if not back: g += pr(x + 34, y + 38, 12, False) + ne(x + 34, y + 86, 12) + el(x + 34, y + 134, 10) + ''.join(tx(x + 60, y + 48 + k * 48, str(v), 28, INK, 'start') for k, v in enumerate((p, n, e)))
    return g + '</g>'
b = sheet(50, 100, 400, 400) + ''.join(f'<rect x="{70 + c * 125}" y="{120 + r * 125}" width="110" height="110" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>' + pr(100 + c * 125, 150 + r * 125, 9, False) + ne(100 + c * 125, 178 + r * 125, 9) + el(100 + c * 125, 204 + r * 125, 8) for r in range(3) for c in range(3))
b += card(500, 100, 6, 6, 6, a=6) + card(640, 130, 8, 8, 10, a=-5) + sheet(480, 360, 280, 150) + tx(500, 410, '1 red: hydrogen', 25, INK, 'start') + tx(500, 450, '6 red: carbon', 25, INK, 'start') + tx(500, 490, '8 red: oxygen', 25, INK, 'start') + tx(620, 345, 'the key', 25)
save('setup.g1.0', 'Cut out the 36 cards and the key', b)
b = ''.join(card(40 + k * 62, 90, 0, 0, 0, 100, 140, back=True) for k in range(5)) + ''.join(card(450 + k * 62, 400, 0, 0, 0, 100, 140, back=True) for k in range(5))
b += card(250, 235, 0, 0, 0, 110, 150, back=True) + card(256, 229, 0, 0, 0, 110, 150, back=True) + card(440, 225, 7, 7, 7, 110, 160) + tx(310, 425, 'draw pile', 25) + tx(495, 210, 'discard pile', 25) + tx(560, 150, 'five cards each', 26) + tx(230, 500, 'five cards each', 26)
save('setup.g1.1', 'Deal the cards', b)
b = card(90, 110, 6, 6, 6, 160, 220) + card(320, 110, 6, 7, 6, 160, 220) + card(550, 110, 6, 6, 5, 160, 220)
b += ''.join(tx(x, 380 + j * 34, t, 25, TEAL if j else INK) for x, ts in ((170, ('carbon-12', 'neutral')), (400, ('carbon-13', 'neutral')), (630, ('carbon-12', 'a positive ion'))) for j, t in enumerate(ts))
save('setup.g1.2', 'Three cards with the same red number', b, 'Lay them down and name each one', 520)
b = table(175, 110, ('round', 'player 1', 'player 2'), [('1', '3', '5'), ('2', '6', '2'), ('3', '4', '4'), ('total', '13', '11')], 165, 62, 120)
save('setup.g1.3', 'Add up the points', b, 'These points are only an example', 520)

# ---- the opening: a rubbed comb over bits of paper
random.seed(5)
b = rect(30, 450, 740, 70, WOOD, 6) + f'<g transform="rotate(-6 400 190)">{rect(170, 150, 460, 46, BLUE, 10)}' + ''.join(rect(190 + k * 22, 196, 10, 58, BLUE, 3) for k in range(20)) + '</g>'
for k in range(9):
    x = 220 + k * 42 + random.uniform(-8, 8); y = random.choice((268, 300, 350, 400)) if k % 3 else 262
    b += f'<g transform="rotate({random.uniform(-40, 40):.0f} {x:.0f} {y})">{sheet(x - 14, y - 10, 28, 20)}</g>' + (arrow(x, y - 22, x, y - 52, 4, TEAL, 10) if y > 290 else '')
b += ''.join(f'<g transform="rotate({random.uniform(-30, 30):.0f} {x} 490)">{sheet(x - 14, 466, 28, 20)}</g>' for x in (120, 200, 330, 470, 560, 690))
b += tx(690, 120, 'a rubbed comb', 26) + tx(130, 380, 'bits of paper', 26) + sheet(286, 340, 28, 20) + arrow(300, 330, 300, 300, 4, TEAL, 10) + lead(215, 368, 282, 352)
save('intro.0', '', b, 'The bits jump up before the comb touches them', 570)

# ---- card 12: iron filings over a bar magnet
random.seed(9)
def fld(x, y):
    fx = fy = 0
    for px, sgn in ((290, 1), (510, -1)):
        dx, dy = x - px, y - 300; d3 = (dx * dx + dy * dy) ** 1.5 + 1; fx += sgn * dx / d3; fy += sgn * dy / d3
    return math.atan2(fy, fx)
b = sheet(40, 80, 720, 440)
for k in range(1500):
    x, y = random.uniform(55, 745), random.uniform(95, 505)
    if 270 < x < 530 and 270 < y < 330: continue
    d = min(math.hypot(x - 290, y - 300), math.hypot(x - 510, y - 300))
    if random.random() > min(1, 170 / (d + 20)): continue
    a = fld(x, y); b += f'<line x1="{x - 7 * math.cos(a):.0f}" y1="{y - 7 * math.sin(a):.0f}" x2="{x + 7 * math.cos(a):.0f}" y2="{y + 7 * math.sin(a):.0f}" stroke="#3a3f55" stroke-width="2.5"/>'
b += rect(270, 270, 130, 60, RED, 4) + rect(400, 270, 130, 60, BLUE, 4) + tx(335, 310, 'N', 30, WH) + tx(465, 310, 'S', 30, WH)
save('expl.12.1', 'Iron filings around a bar magnet', b, 'Each small line is a filing. They lie along the field.', 565)

# ---- step 1 of the bead investigation: one colour in each bowl
def bowl(x, y, f, name):
    g = f'<path class="o" d="M{x - 90},{y} A90,70 0 0 0 {x + 90},{y} Z" fill="{GREY}"/><ellipse class="o" cx="{x}" cy="{y}" rx="90" ry="24" fill="#eef1f6"/>'
    return g + ''.join(f(x - 56 + (k % 5) * 28 + (14 if k >= 5 else 0) * 0, y - 6 + (k // 5) * 12) for k in range(10)) + tx(x, y + 110, name, 25)
b = bowl(130, 170, lambda x, y: pr(x, y, 11, False), 'red: protons') + bowl(400, 170, lambda x, y: ne(x, y, 11), 'white: neutrons') + bowl(670, 170, lambda x, y: el(x, y, 10), 'black: electrons')
b += sheet(250, 320, 300, 240) + f'<circle class="o n" cx="400" cy="440" r="105"/><circle class="o n" cx="400" cy="440" r="18"/>' + tx(130, 420, 'small circle:', 24) + tx(130, 450, '3 cm wide', 24) + lead(215, 436, 384, 440) + tx(670, 420, 'big circle:', 24) + tx(670, 450, '18 cm wide', 24) + lead(590, 436, 506, 440)
save('setup.e1.0', '', b)

# ---- pictures for the flashcards
b = ''
for k, (cx, name) in enumerate(((150, 'a grain of rice'), (400, 'a drop of water'), (650, 'a gold ring'))):
    b += tx(cx, 262, name, 26) + lead(cx, 274, cx, 300) + f'<circle class="o" cx="{cx}" cy="400" r="98" fill="{PAPER}"/>'
    for j, (px, py) in enumerate(on(cx, 400, 58, 9, 20 * k)): b += (pr(px, py, 15, False), ne(px, py, 15), el(px, py, 11))[j % 3]
    b += (pr(cx, 400, 15, False), ne(cx, 400, 15), el(cx, 400, 11))[k]
b += f'<ellipse class="o" cx="150" cy="160" rx="52" ry="20" fill="#fbf3dc" transform="rotate(-18 150 160)"/>'
b += f'<path class="o" d="M400,86 C428,128 440,146 440,162 A40,40 0 0 1 360,162 C360,146 372,128 400,86Z" fill="{BLUE}"/>'
b += f'<circle cx="650" cy="156" r="42" fill="none" stroke="{INK}" stroke-width="22"/><circle cx="650" cy="156" r="42" fill="none" stroke="{GOLD}" stroke-width="14"/>'
save('term.4', 'Atoms are made of the same three pieces', b + key3(545, 130))
b = nucleus(200, 280, 1, 0, 26) + nucleus(560, 280, 79, 0, 9) + tx(200, 440, 'hydrogen: 1 proton', 28) + tx(560, 440, 'gold: 79 protons', 28)
save('term.5', 'Count the protons', b, 'Only the protons are drawn here', 530)
b = nucleus(220, 270, 8, 8, 17) + nucleus(580, 270, 8, 10, 17) + tx(220, 410, '8 protons, 8 neutrons', 26) + tx(580, 410, '8 protons, 10 neutrons', 26) + tx(400, 470, 'both are oxygen', 30, TEAL) + pr(250, 530, 13, False) + tx(272, 539, 'proton', 25, INK, 'start') + ne(450, 530, 13) + tx(472, 539, 'neutron', 25, INK, 'start')
save('term.9', 'Oxygen: always 8 protons', b)
def na(x, e): return ring(x, 270, 60) + ring(x, 270, 105) + (ring(x, 270, 150) if e == 11 else '') + nucleus(x, 270, 11, 12, 8) + ''.join(el(px, py, 8) for r, c in ((60, 2), (105, 8), (150, e - 10)) for px, py in on(x, 270, r, c, 90 if c < 3 else 20))
b = na(200, 11) + na(600, 10) + arrow(365, 270, 450, 270, 7) + el(408, 200, 9) + tx(408, 170, 'one leaves', 24, BAD)
b += tx(200, 460, '11 protons, 11 electrons', 25) + tx(200, 494, 'sodium atom: charge 0', 26, TEAL) + tx(600, 460, '11 protons, 10 electrons', 25) + tx(600, 494, 'sodium ion: charge +1', 26, BAD)
save('term.13', 'An atom loses an electron and becomes an ion', b, 'The nucleus has 11 protons (red) and 12 neutrons (white)', 555)
b = nucleus(220, 260, 6, 6, 18) + nucleus(580, 260, 6, 8, 18) + tx(220, 400, 'carbon-12', 30) + tx(220, 436, '6 protons, 6 neutrons', 25) + tx(580, 400, 'carbon-14', 30) + tx(580, 436, '6 protons, 8 neutrons', 25) + pr(250, 510, 13, False) + tx(272, 519, 'proton', 25, INK, 'start') + ne(450, 510, 13) + tx(472, 519, 'neutron', 25, INK, 'start')
save('term.22', 'Isotopes: same protons, different neutrons', b)
save('term.28', 'The quarks inside a proton', trio(400, 310, (1, 1, 0), ''), 'A proton is two up quarks and one down quark', 530)
save('term.29', 'Up quark: plus two-thirds', trio(400, 300, (1, 1, 0), '') + tx(400, 500, 'in a proton: ⅔ + ⅔ − ⅓ = 1', 28, TEAL), 'The pink ones are the up quarks', 550)
save('term.30', 'Down quark: minus one-third', trio(400, 300, (1, 0, 0), '') + tx(400, 500, 'in a neutron: ⅔ − ⅓ − ⅓ = 0', 28, TEAL), 'The blue ones are the down quarks', 550)
b = flat(190, 290, 135, PAPER, 1) + ''.join(quark(px, py, k, 34) for (px, py), k in zip(L, (1, 0, 0))) + hoop(*L[1]) + tx(190, 135, 'neutron', 30)
b += flat(610, 290, 135, PAPER, 1) + ''.join(quark(px, py, k, 34) for (px, py), k in zip(Rr, (1, 1, 0))) + hoop(*Rr[1]) + tx(610, 135, 'proton', 30) + arrow(340, 290, 460, 290, 8) + tx(400, 265, 'weak force', 25)
save('term.31', 'The weak force changes a quark', b, 'A down quark (blue) has become an up quark (pink)', 540)
b = cloud(400, 300, 210, '#e0453a', 1) + line([(400, 300), (490, 300)], 5) + line([(490, 286), (490, 314)], 5) + tx(445, 285, 'radius', 25)
save('term.36', 'The radius of a proton', b, 'A proton has no sharp edge, so its radius is a rough number', 555)
b = nucleus(200, 280, 6, 8, 17) + ''.join(line([(200 + 95 * math.cos(a), 280 + 95 * math.sin(a)), (200 + 120 * math.cos(a), 280 + 120 * math.sin(a))], 4) for a in (2.4, 3.1, 3.9)) + arrow(275, 235, 335, 200, 5, BAD) + el(350, 192, 9)
b += nucleus(600, 280, 6, 6, 17) + tx(200, 110, 'its nucleus can change', 25) + tx(200, 440, 'carbon-14', 30) + tx(200, 476, '6 protons, 8 neutrons', 24) + tx(200, 510, 'radioactive', 26, BAD) + tx(600, 110, 'its nucleus stays as it is', 25) + tx(600, 440, 'carbon-12', 30) + tx(600, 476, '6 protons, 6 neutrons', 24) + tx(600, 510, 'steady', 26, TEAL)
b += tx(400, 290, 'an electron', 24) + tx(400, 320, 'flies out', 24) + lead(385, 268, 356, 202)
save('term.40', '', b)
# a kolam: fifteen dots, joined by one long line of flour
KD = [(160 + c * 120, 180 + r * 120) for r in range(3) for c in (range(5) if r % 2 == 0 else range(4, -1, -1))]
b = rect(40, 70, 720, 460, '#6b5f57', 10) + line(KD, 9, 'stroke="#fffdf5"') + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#fffdf5"/>' for x, y in KD)
open(f'{O}/term.47.svg', 'w').write(wrap(b + tx(400, 572, 'Fifteen dots of rice flour, joined by one long line', 26, TEAL)))
open(f'{O}/story.2.svg', 'w').write(wrap(b + tx(400, 572, 'Fifteen dots of rice flour, joined by one long line', 26, TEAL)))
def carbon(x, y): return ring(x, y, 85) + ring(x, y, 135) + nucleus(x, y, 6, 6, 11) + ''.join(el(px, py, 9) for r, c, a in ((85, 2, 0), (135, 4, 45)) for px, py in on(x, y, r, c, a))
save('term.3', 'Carbon: neutral', carbon(400, 270) + tx(400, 450, '6 protons (+) and 6 electrons (−)', 28) + tx(400, 495, 'the charges balance: 0', 30, TEAL) + key3(545, 130))
save('term.6', 'Carbon: 6 protons, 6 neutrons', nucleus(400, 280, 6, 6, 30) + ne(250, 480, 15) + tx(278, 490, 'neutron: no charge', 28, INK, 'start'), 'The white ones are the neutrons', 550)
save('term.7', 'Electrons: 6 around carbon', carbon(400, 280) + el(250, 480, 11) + tx(274, 490, 'electron: charge −1', 28, INK, 'start'), 'A neutral atom has as many electrons as protons', 550)
def hkind(x, n, name):
    pts = [(x, 270)] if n == 0 else [(x - 26, 270), (x + 26, 270)] if n == 1 else [(x, 240), (x - 30, 292), (x + 30, 292)]
    return pr(*pts[0], 28, False) + ''.join(ne(px, py, 28) for px, py in pts[1:]) + tx(x, 380, name, 28) + tx(x, 416, f'1 proton, {n} neutron{"" if n == 1 else "s"}', 23)
PN = pr(250, 510, 13, False) + tx(272, 519, 'proton', 25, INK, 'start') + ne(450, 510, 13) + tx(472, 519, 'neutron', 25, INK, 'start')
save('term.23', 'Deuterium: hydrogen with one neutron', hkind(220, 0, 'hydrogen') + hkind(580, 1, 'deuterium') + PN)
save('term.24', 'Three kinds of hydrogen', hkind(140, 0, 'hydrogen') + hkind(400, 1, 'deuterium') + hkind(660, 2, 'tritium') + PN)
b = nucleus(400, 280, 2, 2, 42) + tx(400, 140, 'a helium nucleus', 28) + tx(400, 440, 'The two protons push each other apart,', 25) + tx(400, 474, 'and the strong force holds all four together', 25)
save('term.25', 'The strong force holds a nucleus together', b + PN)
b = flat(250, 290, 110, PAPER, 1) + q(205, 290, False, 34) + q(295, 290, True, 34) + tx(250, 150, 'a pion', 30) + tx(250, 440, 'one quark, one antiquark', 25)
b += q(520, 250, False, 34) + tx(570, 260, 'quark', 27, INK, 'start') + q(520, 340, True, 34) + tx(570, 350, 'antiquark', 27, INK, 'start')
save('term.32', 'Antiquark: the opposite twin of a quark', b, 'Same mass, opposite charge', 530)

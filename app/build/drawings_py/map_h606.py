"""Code-drawn set-up and 'spot it' pictures (batch h606): single objects, simple tools, set-ups, tables and plans.
python3 app/build/drawings_py/map_h606.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

RED, ORG, YEL, PURPLE, BLUE = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df'
GREEN, TAN, SAND, BROWN, W, CREAM = '#5fae4a', '#e3d3a0', '#ece3c8', '#a0693a', '#ffffff', '#fff6e0'
WATER, STEEL, DSTEEL, WOOD, PAPER, GREY, DARK = '#bfe3f5', '#cfd5df', '#8d96a8', '#c9a36a', '#fffdf5', '#b9b4a6', '#2b3050'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def st(sw): return f' style="stroke-width:{sw}"' if sw else ''
def R(x, y, w, h, f, rx=0, sw=None, ex=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"{st(sw)} {ex}/>'
def C(x, y, r, f, sw=None, ex=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}"{st(sw)} {ex}/>'
def E(x, y, rx, ry, f, sw=None, rot=0, ex=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})"{st(sw)} {ex}/>'
def P(ps, f, sw=None, ex=''): return f'<polygon class="o" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}"{st(sw)} {ex}/>'
def L(x1, y1, x2, y2, sw=None, col=None, dash=None):
    s = (f'stroke-width:{sw};' if sw else '') + (f'stroke:{col};' if col else '')
    return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="{s}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def Pa(d, f='none', sw=None, col=None, dash=None, ex=''):
    s = (f'stroke-width:{sw};' if sw else '') + (f'stroke:{col};' if col else '')
    return f'<path class="o" d="{d}" fill="{f}" style="{s}"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>'
def TX(x, y, s, c='s', a='middle', extra=''): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" {extra}>{s}</text>'
def title(s): return TX(400, 40, s, 't')
def arrow(x1, y1, x2, y2, col=INK, sw=4):
    a = math.atan2(y2 - y1, x2 - x1); Ln = 12 + sw * 1.5
    h = [(x2, y2), (x2 - Ln * math.cos(a - .45), y2 - Ln * math.sin(a - .45)), (x2 - Ln * math.cos(a + .45), y2 - Ln * math.sin(a + .45))]
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - Ln * .6 * math.cos(a):.1f}" y2="{y2 - Ln * .6 * math.sin(a):.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
def lbl(x, y, s, a='middle'): return TX(x, y, s, 's', a if a in ('start', 'end') else 'middle')
def sun(x, y, r=34):
    rays = ''.join(f'<line x1="{x + math.cos(k * math.pi / 6) * (r + 8):.0f}" y1="{y + math.sin(k * math.pi / 6) * (r + 8):.0f}" x2="{x + math.cos(k * math.pi / 6) * (r + 24):.0f}" y2="{y + math.sin(k * math.pi / 6) * (r + 24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for k in range(12))
    return rays + C(x, y, r, '#ffd84a')
def die(x, y, n, s=70, f=RED):
    pos = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return R(x - s / 2, y - s / 2, s, s, f, 10) + ''.join(f'<circle cx="{x + a * s * .26}" cy="{y + b * s * .26}" r="{s * .075}" fill="{W}" stroke="{INK}" stroke-width="1.5"/>' for a, b in pos)
def paper(x, y, w, h, lines=0, gap=30):
    s = R(x, y, w, h, PAPER, 4)
    for k in range(lines): s += f'<line x1="{x + 8}" y1="{y + 40 + k * gap}" x2="{x + w - 8}" y2="{y + 40 + k * gap}" stroke="#c3d6ef" stroke-width="2"/>'
    return s
def tumbler(x, y, w, h, f=STEEL):  # steel tumbler seen from side, top-left x,y
    return P([(x, y), (x + w, y), (x + w - 10, y + h), (x + 10, y + h)], f)
def wallbg(): return R(0, 0, 800, 600, '#fff6e0', 0, 0)

# ===== liquids-up-close L5 spot.4: froth, three films meet =====
U = 'sci.states.liquids-up-close.L5'
b = R(60, 400, 300, 22, '#e7e2d4', 8) + P([(100, 230), (320, 230), (300, 395), (120, 395)], STEEL) + E(210, 230, 110, 18, '#7a4a2a')
rn = random.Random(4)
b = R(60, 400, 300, 22, '#e7e2d4', 8) + P([(100, 230), (320, 230), (300, 395), (120, 395)], STEEL) + E(210, 230, 110, 18, '#7a4a2a')
b += E(210, 228, 100, 14, '#e8d5b0', 3)
for _ in range(26): b += C(130 + rn.random() * 160, 224 + rn.random() * 10, 4 + rn.random() * 5, '#fbf1da', 2)
b += lbl(210, 455, 'Filter coffee with froth') + lbl(210, 485, 'steel tumbler and davara', 's')
cx, cy = 590, 290
b += C(cx, cy, 150, '#f4ead2', 5)
b += f'<clipPath id="z"><circle cx="{cx}" cy="{cy}" r="146"/></clipPath><g clip-path="url(#z)">'
for ang in (90, 210, 330):
    a = math.radians(ang); b += Pa(f'M{cx},{cy} L{cx + 150 * math.cos(a):.0f},{cy - 150 * math.sin(a):.0f}', sw=6, col='#7a4a2a')
b += '</g>' + C(cx, cy, 8, '#e8593b') + C(cx, cy, 150, 'none', 5)
for ang in (90, 210, 330):
    a = math.radians(ang); b += lbl(cx + 105 * math.cos(a) * 1.0, cy - 105 * math.sin(a) + (6 if ang != 90 else 12), '120°' if ang == 90 else '')
b += lbl(cx, 492, 'Close-up: three bubble walls meet') + lbl(cx, 522, 'at a point, at equal angles', 's')
put(U, 'spot.4', b + title('Look where three walls meet'))

# ===== liquids-up-close L5 setup.a3.1: a drop on four surfaces =====
def cap(cx, base, w, ang, f=WATER):
    th = math.radians(ang); r = (w / 2) / math.sin(th); yc = base + r * math.cos(th) if ang < 90 else base - (-r * math.cos(th))
    yc = base + r * math.cos(th)
    big = 1 if ang > 90 else 0
    return f'<path class="o" d="M{cx - w / 2},{base} A{r:.1f},{r:.1f} 0 {big} 1 {cx + w / 2},{base}Z" fill="{f}"/>'
b = ''
spec = [('Steel plate', 70, 120, STEEL, 'bun'), ('Waxed paper', 105, 84, '#e9eef5', ''), ('Waxy leaf', 135, 66, '#8fc57a', ''), ('Plain paper', 14, 150, PAPER, 'soaks in')]
for i, (n, ang, w, f, note) in enumerate(spec):
    x = 110 + i * 193
    b += R(x - 85, 360, 170, 26, f, 4) + cap(x, 360, w, ang)
    b += lbl(x, 430, n)
b += lbl(110 + 3 * 193, 462, 'wet patch grows', 's')
b += lbl(400, 520, 'A drop seen from the side', 's') + lbl(400, 552, 'shapes are only a rough guide', 's')
put('sci.states.liquids-up-close.L5', 'setup.a3.1', b + title('One drop, four surfaces'))

# ===== melting-and-solidifying L2 spot.2: two jars of ghee =====
def jar(x, f, lidf='#c9503a'):
    return (R(x - 78, 190, 156, 38, lidf, 8) + Pa(f'M{x - 70},232 L{x + 70},232 L{x + 78},250 L{x + 78},400 Q{x + 78},430 {x + 48},430 L{x - 48},430 Q{x - 78},430 {x - 78},400 L{x - 78},250Z', '#f3f6f9')
            + Pa(f'M{x - 70},262 L{x + 70},262 L{x + 70},400 Q{x + 70},422 {x + 46},422 L{x - 46},422 Q{x - 70},422 {x - 70},400Z', f, 3))
b = jar(200, '#f4ecc8') + jar(600, '#f0b521')
b += '<g stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".7"><line x1="560" y1="290" x2="560" y2="380"/></g>'
b += '<g stroke="#e8d9a0" stroke-width="3" opacity=".9">' + ''.join(f'<line x1="{150 + k * 20}" y1="{280 + (k % 3) * 20}" x2="{160 + k * 20}" y2="{286 + (k % 3) * 20}"/>' for k in range(5)) + '</g>'
b += lbl(200, 480, 'Cold month: pale and solid') + lbl(600, 480, 'Summer: clear and golden')
put('sci.states.melting-and-solidifying.L2', 'spot.2', b + title('The same ghee, two seasons'))

# ===== particles L4 spot.6: foggy mirror =====
b = R(150, 90, 500, 420, '#f0d9a8', 24) + R(180, 120, 440, 360, '#d9eef9', 14)
b += R(180, 120, 220, 360, '#eef2f5', 14, 0) + R(380, 120, 20, 360, '#eef2f5', 0, 0)
rn = random.Random(7)
for _ in range(40): b += C(190 + rn.random() * 200, 130 + rn.random() * 340, 2.5 + rn.random() * 2, '#ffffff', 1.5)
for x in (230, 300, 350): b += f'<path d="M{x},140 L{x},{300 + x % 70}" stroke="#d9eef9" stroke-width="8" stroke-linecap="round"/>'
b += '<g stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".8"><line x1="470" y1="170" x2="560" y2="260"/><line x1="480" y1="260" x2="540" y2="320"/></g>'
b += lbl(290, 545, 'Foggy: tiny water drops') + lbl(510, 545, 'Clear')
put('sci.states.particles.L4', 'spot.6', b + title('Half foggy, half clear'))

# ===== phase-maps L5 setup.a2.0: table of five places =====
b = paper(150, 80, 500, 440)
rows = [('Chennai', '0'), ('Bengaluru', '920'), ('Ooty', '2,240'), ('Leh', '3,500'), ('Mount Everest top', '8,849')]
b += L(160, 150, 640, 150, 4) + L(430, 90, 430, 500, 3) + lbl(290, 132, 'Place', 'middle').replace('class="s"', 'class="t"') + lbl(535, 132, 'Metres', 'middle').replace('class="s"', 'class="t"')
for i, (p, h) in enumerate(rows):
    y = 205 + i * 62; b += L(160, y + 20, 640, y + 20, 2, '#c3d6ef') + lbl(175, y, p, 'start') + lbl(620, y, h, 'end')
put('sci.states.phase-maps.L5', 'setup.a2.0', b + title('Five places and their heights'))

# ===== solids-liquids-gases L5 spot.0: top of a gas cylinder =====
b = Pa('M150,570 L150,400 Q150,300 250,300 L550,300 Q650,300 650,400 L650,570Z', '#d63a2a', 5)
b += R(340, 150, 120, 40, '#e0b13a', 8) + R(375, 190, 50, 60, '#e0b13a', 8) + R(310, 120, 180, 30, '#d0d4de', 8) + C(500, 135, 14, '#8d96a8')
b += Pa('M270,300 L270,215 Q270,200 285,200 L515,200 Q530,200 530,215 L530,300Z', '#b02a1d', 5)
b += E(400, 200, 130, 22, '#e24a38', 4)
b += TX(400, 280, '14.2', 't', 'middle', 'style="font-size:50px;fill:#fff;stroke:#5a140c;stroke-width:6px"')
b += arrow(590, 215, 535, 245, INK, 3) + lbl(560, 150, 'Number painted on', 'start') + lbl(560, 178, 'the top ring', 'start')
b += lbl(190, 470, 'It is the weight of the', 'start') + lbl(190, 500, 'empty cylinder in kg', 'start').replace('class="s"', 'class="s" style="fill:#fff;stroke:#5a140c;stroke-width:5px"')
b = b.replace(lbl(190, 470, 'It is the weight of the', 'start'), lbl(190, 470, 'It is the weight of the', 'start').replace('class="s"', 'class="s" style="fill:#fff;stroke:#5a140c;stroke-width:5px"'))
b += lbl(400, 592, 'Example number only', 's')
put('sci.states.solids-liquids-gases.L5', 'spot.0', b + title('Top of a cooking-gas cylinder'))

# ===== dark-matter L5 setup.p1.2: clip floating under a magnet =====
b = R(0, 470, 800, 130, '#e3d3a0', 0, 0) + L(0, 470, 800, 470, 4)
b += R(500, 340, 190, 130, '#6fa8dc', 4) + R(500, 340, 190, 26, '#5a8fc4', 4) + R(480, 292, 260, 18, '#d9d9d9', 4)
b += R(560, 310, 60, 30, '#7d3b2a', 3) + R(520, 374, 150, 92, '#c9503a', 4)  # books stack
b = R(0, 470, 800, 130, '#e3d3a0', 0, 0) + L(0, 470, 800, 470, 4)
b += R(430, 300, 230, 40, '#6fa8dc', 4) + R(440, 340, 210, 50, '#e9b43a', 4) + R(430, 390, 230, 80, '#c9503a', 4)
b += R(150, 270, 285, 22, '#d9d9d9', 4) + lbl(520, 290, '', 's')
b += P([(190, 292), (270, 292), (270, 322), (190, 322)], '#e8593b', 4) + R(190, 292, 40, 30, '#2b6cb0', 4) + TX(210, 313, 'N', 's', 'middle', 'style="fill:#fff;stroke:none;font-size:18px"') + TX(250, 313, 'S', 's', 'middle', 'style="fill:#fff;stroke:none;font-size:18px"')
b = b.replace('<rect class="o" x="190" y="292" width="40" height="30" rx="0" fill="#2b6cb0"', '<rect class="o" x="190" y="292" width="40" height="30" rx="0" fill="#2b6cb0"')
cx = 230
b += f'<path d="M{cx},322 L{cx},392" stroke="#4aa3df" stroke-width="3" stroke-dasharray="6 7" fill="none"/>'
b += L(cx, 468, cx, 420, 3) + Pa(f'M{cx - 12},392 L{cx - 12},425 Q{cx - 12},434 {cx - 6},434 Q{cx},434 {cx},425 L{cx},400 Q{cx},394 {cx + 5},394 Q{cx + 11},394 {cx + 11},400 L{cx + 11},428 Q{cx + 11},444 {cx - 2},444 Q{cx - 18},444 {cx - 18},426 L{cx - 18},392 Q{cx - 18},386 {cx - 12},386 Q{cx - 6},386 {cx - 6},392', '#d0d4de', 3)
b += R(cx - 38, 462, 76, 12, '#f4efe0', 2, 2)
b += lbl(110, 352, 'Magnet', 'start').replace('x="110"', 'x="70"') + lbl(180, 460, 'Paper clip', 'end') + lbl(180, 495, 'floats, held', 'end') + lbl(180, 522, 'by the thread', 'end')
b += lbl(540, 270, 'Ruler on books')
put('sci.story-of-universe.dark-matter-and-energy.L5', 'setup.p1.2', b + title('A clip held up by a pull you cannot see'))

# ===== atoms L3 setup.a1.1: 50 dots around a bindi =====
b = paper(120, 70, 560, 480)
rn = random.Random(11); pts = []
while len(pts) < 50:
    x, y = rn.gauss(400, 52), rn.gauss(310, 52)
    if abs(x - 400) < 6 and abs(y - 310) < 6: continue
    if 150 < x < 650 and 100 < y < 520: pts.append((x, y))
b += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="#3b3b44"/>' for x, y in pts)
b += C(400, 310, 9, RED, 3) + lbl(400, 535, '50 pencil dots: most close to the bindi', 's')
b += arrow(600, 150, 420, 296, INK, 3) + lbl(600, 140, 'bindi')
put('sci.the-very-small.atoms.L3', 'setup.a1.1', b + title('Fifty dots make a cloud'))

# ===== inside-the-atom L4 setup.ch1.1: stack of paper before torch =====
b = R(0, 430, 800, 170, '#e9d6a8', 0, 0) + L(0, 430, 800, 430, 4)
b += R(60, 360, 120, 66, '#d63a2a', 10) + P([(180, 372), (230, 340), (230, 446), (180, 414)], '#f0c35a') + R(80, 340, 70, 20, '#2b2b34', 4)
b += P([(230, 340), (470, 270), (470, 520), (230, 446)], '#fff3b0', 0, 'opacity=".55" style="stroke:none"')
b += P([(230, 352), (460, 330), (460, 440), (230, 434)], '#fff3b0', 0, 'opacity=".5" style="stroke:none"')
for i in range(9): b += R(450 + i * 9, 330, 6, 100, PAPER, 1, 2.5)
b += P([(540, 372), (600, 360), (600, 400), (540, 392)], '#fff3b0', 0, 'opacity=".25" style="stroke:none"')
b += C(580, 380, 10, '#fff3b0', 2, 'opacity=".5"')
b += lbl(130, 480, 'Torch') + lbl(500, 480, 'Stack of sheets') + lbl(610, 330, 'glow almost', 's') + lbl(610, 356, 'gone', 's')
b += lbl(330, 300, 'Bright beam', 's')
put('sci.the-very-small.inside-the-atom.L4', 'setup.ch1.1', b + title('How many sheets hide the glow?'))

# ===== light-as-particles L5 setup.p1.0: two dice and a tally sheet =====
b = E(260, 360, 230, 150, '#c9a36a', 5) + E(260, 360, 200, 125, '#ddbb86', 3)
b += die(205, 345, 3, 82, RED) + die(325, 385, 5, 82, BLUE)
b += paper(520, 100, 240, 400) + L(520, 160, 760, 160, 3) + L(640, 100, 640, 500, 3)
b += TX(580, 140, 'double', 's', 'middle', 'style="font-size:17px"') + TX(700, 140, 'not double', 's', 'middle', 'style="font-size:17px"')
def tally(x, y, n):
    s = ''
    for k in range(n // 5): s += ''.join(f'<line x1="{x + j * 10}" y1="{y}" x2="{x + j * 10}" y2="{y + 24}" stroke="{INK}" stroke-width="3"/>' for j in range(4)) + f'<line x1="{x - 6}" y1="{y + 20}" x2="{x + 36}" y2="{y + 4}" stroke="{INK}" stroke-width="3"/>'
    return s
b += tally(545, 190, 5) + tally(545, 235, 5) + tally(660, 190, 5) + tally(660, 235, 5) + tally(660, 280, 5)
b += lbl(260, 530, 'Two dice on a tray') + lbl(640, 540, 'Tally sheet', 's')
put('sci.the-very-small.light-as-particles.L5', 'setup.p1.0', b + title('Toss, then mark a tally'))

# ===== molecules L4 setup.a4.0: salt on a dark plate under a magnifier =====
b = E(330, 400, 280, 120, '#2b3050', 5) + E(330, 395, 235, 90, '#3a4170', 3)
rn = random.Random(3)
for _ in range(38):
    a, r = rn.random() * 6.28, rn.random() ** .6 * 90; x, y = 260 + r * math.cos(a) * 1.5, 395 + r * math.sin(a) * .6; s = 6 + rn.random() * 6
    b += f'<rect x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s:.0f}" fill="#ffffff" stroke="#9aa3c8" stroke-width="1" transform="rotate({rn.random() * 40:.0f} {x:.0f} {y:.0f})"/>'
b += L(540, 260, 600, 170, 14, '#8a5a2a') + L(540, 260, 600, 170, 8, '#c9a36a')
b += C(450, 250, 98, '#e6f4fb', 7, 'fill-opacity=".85"')
for (x, y, s, r) in [(420, 235, 54, 12), (480, 270, 40, -15), (455, 200, 28, 25), (400, 285, 26, 30)]:
    b += f'<rect x="{x - s / 2}" y="{y - s / 2}" width="{s}" height="{s}" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round" transform="rotate({r} {x} {y})"/>'
b += lbl(330, 555, 'Coarse salt on a dark plate') + lbl(630, 150, 'Magnifier', 'start').replace('x="630"', 'x="600"')
put('sci.the-very-small.molecules.L4', 'setup.a4.0', b + title('Look closely at salt'))

# ===== molecules L5 setup.p1.2: bar chart on squared paper =====
b = R(100, 80, 600, 460, PAPER, 4)
for k in range(0, 600, 30): b += f'<line x1="{100 + k}" y1="80" x2="{100 + k}" y2="540" stroke="#c3d6ef" stroke-width="1.5"/>'
for k in range(0, 460, 30): b += f'<line x1="100" y1="{80 + k}" x2="700" y2="{80 + k}" stroke="#c3d6ef" stroke-width="1.5"/>'
b += L(150, 120, 150, 440, 5) + L(150, 440, 670, 440, 5)
bars = [('Rice', '30 s', 60, '#f0e0a0'), ('Rice', '2 min', 150, '#f0e0a0'), ('Roti', '2 min', 90, '#d9a45a'), ('Potato', '2 min', 30, '#c9a36a')]
for i, (n, t, h, f) in enumerate(bars):
    x = 190 + i * 125; b += R(x, 440 - h * 1.8, 80, h * 1.8, f, 2) + lbl(x + 40, 466, n) + lbl(x + 40, 490, t)
b += lbl(125, 285, 'Sweetness 0–5', 's').replace('<text', '<text transform="rotate(-90 125 285)"')
b += lbl(400, 528, 'Example only: yours will differ')
put('sci.the-very-small.molecules.L5', 'setup.p1.2', b + title('A bar for each food and time'))

# ===== nucleus L4 spot.2: granite counter and brick wall with a spark =====
def spark(x, y, s=1):
    pp = []
    for k in range(16):
        r = (26 if k % 2 == 0 else 10) * s; a = k * math.pi / 8; pp.append((x + r * math.cos(a), y + r * math.sin(a)))
    return P(pp, '#ffd84a', 3)
b = P([(60, 260), (370, 260), (400, 320), (30, 320)], '#8e8680') + R(30, 320, 370, 26, '#6b655f', 3) + R(60, 346, 40, 160, '#c9b79b', 2) + R(330, 346, 40, 160, '#c9b79b', 2)
rn = random.Random(2)
for _ in range(90):
    x, y = 40 + rn.random() * 350, 266 + rn.random() * 50
    b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{1.5 + rn.random() * 2:.1f}" fill="{rn.choice(["#f4e9e0", "#4b4540", "#d49a8a"])}"/>'
b += spark(215, 290)
b += R(430, 220, 330, 290, '#c9503a', 4)
for r_ in range(6):
    y = 220 + r_ * 48
    b += L(430, y, 760, y, 3)
    for k in range(0, 330, 82): b += L(430 + (k + (41 if r_ % 2 else 0)) % 330 or 430, y, 430 + (k + (41 if r_ % 2 else 0)) % 330 or 430, y + 48, 3) if 430 + (k + (41 if r_ % 2 else 0)) % 330 < 760 else ''
b += spark(600, 360, 1.2)
b += lbl(215, 560, 'Granite counter') + lbl(595, 560, 'Brick wall') + lbl(400, 90, 'A tiny spark of radiation inside each', 's')
put('sci.the-very-small.nucleus.L4', 'spot.2', b + title('Rocks hold a little uranium and thorium'))

# ===== climate L5 setup.ch1.2: sketch of a cool roof =====
b = paper(60, 80, 680, 460)
b += sun(150, 170, 30)
b += P([(280, 440), (280, 330), (400, 250), (560, 330), (560, 440)], '#f1e2c4') + P([(250, 340), (400, 235), (590, 340), (570, 350), (400, 262), (270, 350)], '#ffffff') + R(380, 380, 40, 60, '#a0693a', 3)
for (x0, y0, x1, y1, x2, y2) in [(190, 200, 300, 270, 400, 150), (225, 185, 340, 242, 440, 170)]:
    b += arrow(x0, y0, x1, y1, '#f2a516', 4) + arrow(x1, y1, x2, y2, '#f2a516', 4)
b += lbl(130, 250, 'Sunlight', 'start') + lbl(560, 190, 'Bounces away', 'start') + lbl(600, 285, 'White roof', 'start').replace('x="600"', 'x="590"') + lbl(400, 485, 'My next idea: a bright roof', 's')
put('sci.weather.climate-science.L5', 'setup.ch1.2', b + title('Sketch: sunlight bounces off'))

# ===== forecasting L3 spot.2: fishing boats high on the beach =====
b = R(0, 0, 800, 330, '#b9c0c9', 0, 0) + E(160, 120, 110, 40, '#9aa3ad', 3) + E(540, 90, 140, 46, '#9aa3ad', 3) + E(360, 170, 100, 34, '#a7afb8', 3)
b += R(0, 330, 800, 40, '#8fb6cc', 0, 0) + L(0, 330, 800, 330, 4) + R(0, 370, 800, 230, '#ecd9a0', 0, 0) + L(0, 370, 800, 370, 4)
for i in range(7): b += f'<path d="M{20 + i * 120},352 q15,-12 30,0 q15,12 30,0" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
def boat(x, y, f, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="o" d="M-120,-30 L120,-30 Q105,18 70,22 L-70,22 Q-105,18 -120,-30Z" fill="{f}"/><path class="o" d="M-120,-30 L120,-30 L116,-18 L-116,-18Z" fill="#ffffff"/>'
            f'<line class="o" x1="-40" y1="-30" x2="-40" y2="-95"/><path class="o" d="M-120,-30 L-142,-62" fill="none"/><path class="o" d="M120,-30 L136,-52" fill="none"/></g>')
b += boat(220, 480, '#e8593b', 1) + boat(580, 440, '#4aa3df', .9) + boat(440, 540, '#f6c744', .8)
b += lbl(400, 592, 'Boats pulled up beyond the waves', 's')
put('sci.weather.forecasting.L3', 'spot.2', b + title('A storm warning: boats come ashore'))

# ===== ice-ages L5 setup.a3.0: spinning top with flag =====
b = R(0, 470, 800, 130, '#e6dcc4', 0, 0) + L(0, 470, 800, 470, 4)
b += E(400, 482, 70, 12, '#c9bfa6', 3)
tp = '<g transform="rotate(8 400 470)">' + P([(400, 470), (330, 330), (470, 330)], '#e8593b') + E(400, 330, 70, 20, '#f6c744') + R(386, 230, 28, 100, '#f0c27b', 4)
tp += L(400, 230, 400, 140, 4) + P([(400, 140), (460, 158), (400, 178)], '#4aa3df', 3) + '</g>'
b += tp + Pa('M300,300 Q315,255 365,238', col=DSTEEL, sw=4) + Pa('M500,300 Q485,255 435,238', col=DSTEEL, sw=4)
b += lbl(570, 160, 'Small flag on the', 'start') + lbl(570, 188, 'top end of the axis', 'start') + arrow(560, 175, 470, 158, INK, 3)
b += lbl(150, 540, 'Smooth, flat floor', 's') + lbl(200, 330, 'spinning', 's')
put('sci.weather.ice-ages.L5', 'setup.a3.0', b + title('A top with a flag on its top end'))

# ===== weather L3 spot.2: digital sign 46 degrees =====
b = R(0, 0, 800, 480, '#9fd6f0', 0, 0) + R(0, 480, 800, 120, '#6c6f78', 0, 0) + L(0, 480, 800, 480, 4)
for k in range(6): b += R(40 + k * 130, 505, 70, 10, '#f4efe0', 2, 0)
b += sun(660, 110, 44)
b += R(190, 230, 16, 250, DSTEEL, 3) + R(230, 230, 16, 250, DSTEEL, 3) if False else R(386, 250, 28, 232, DSTEEL, 4)
b += R(220, 120, 360, 160, '#1c1c24', 12) + R(232, 132, 336, 136, '#0a0a10', 6, 2)
b += TX(400, 235, '46 °C', 't', 'middle', 'style="font-size:96px;fill:#ffb02e;stroke:#ffb02e;stroke-width:1px;paint-order:normal"')
b += lbl(400, 570, 'A road junction in bright sun', 's')
put('sci.weather.weather.L3', 'spot.2', b + title('A tall sign: 46 °C'))

# ===== wind-and-air L5 setup.a4.2: cooling line graph =====
b = paper(70, 80, 660, 450)
b += L(150, 130, 150, 460, 5) + L(150, 460, 690, 460, 5)
b += Pa('M160,170 Q300,260 420,330 T680,400', sw=6, col=BLUE) + Pa('M160,200 Q290,330 400,380 T680,440', sw=6, col=ORG)
b += C(160, 170, 6, BLUE) + C(160, 200, 6, ORG)
b += L(470, 150, 520, 150, 6, BLUE) + lbl(535, 157, 'Water', 'start') + L(470, 190, 520, 190, 6, ORG) + lbl(535, 197, 'Sand', 'start') + lbl(420, 500, 'Time (minutes)', 's') + lbl(105, 300, 'Temperature', 's').replace('<text', '<text transform="rotate(-90 105 300)"')
b += lbl(260, 110, 'Shape of an example result')
put('sci.weather.wind-and-air.L5', 'setup.a4.2', b + title('Which line falls faster?'))

# ===== cells-divide L4 spot.7: money plant cutting in a bottle =====
b = R(0, 480, 800, 120, '#e2cfa0', 0, 0) + L(0, 480, 800, 480, 4)
b += Pa('M350,250 L450,250 L450,300 Q520,330 520,400 L520,470 Q520,490 500,490 L300,490 Q280,490 280,470 L280,400 Q280,330 350,300Z', '#eaf6fc', 5)
b += Pa('M283,380 L517,380 L517,470 Q517,486 500,486 L300,486 Q283,486 283,470Z', WATER, 3)
b += Pa('M400,130 Q410,220 400,400', col=GREEN, sw=7)
for (x, y, r) in [(398, 400, -20), (402, 400, 25), (400, 395, 5)]: pass
for (dx, dy) in [(-30, 440), (-12, 456), (14, 450), (34, 436), (4, 468)]: b += Pa(f'M400,400 Q{400 + dx * .6},{(400 + dy) / 2} {400 + dx},{dy}', col='#ffffff', sw=7)
for (dx, dy) in [(-30, 440), (-12, 456), (14, 450), (34, 436), (4, 468)]: b += Pa(f'M400,400 Q{400 + dx * .6},{(400 + dy) / 2} {400 + dx},{dy}', col='#f4f4f0', sw=3)
def heart(x, y, s, rot, f=GREEN):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path class="o" d="M0,0 C-45,-30 -45,-80 0,-60 C45,-80 45,-30 0,0Z" fill="{f}"/><line class="o" x1="0" y1="-4" x2="0" y2="-52" style="stroke-width:2.5"/></g>'
b += heart(400, 150, 1.5, 10) + heart(398, 220, 1.2, -60) + heart(404, 260, 1.2, 70) + heart(399, 190, 1.0, -130)
b += lbl(200, 330, 'Money plant', 'end') + lbl(200, 358, 'cutting', 'end') + arrow(210, 345, 350, 300, INK, 3) + lbl(640, 440, 'White roots', 'start').replace('x="640"', 'x="540"') + arrow(570, 410, 440, 440, INK, 3)
put('sci.what-is-life.cells-divide.L4', 'spot.7', b + title('New roots grow from the stem'))

# ===== cells L4 spot.1: salted mango bowl cut open =====
b = Pa('M120,260 L680,260 Q680,470 560,510 L240,510 Q120,470 120,260Z', STEEL, 5) + E(400, 260, 280, 28, '#aeb6c4', 4)
b += Pa('M142,420 L658,420 Q650,480 560,500 L240,500 Q150,480 142,420Z', WATER, 3)
rn = random.Random(9)
for i in range(11):
    x = 175 + (i % 6) * 85 + (i // 6) * 40; y = 305 + (i // 6) * 55 + rn.random() * 6
    b += Pa(f'M{x},{y} q30,-26 62,0 q-6,30 -31,36 q-26,-6 -31,-36Z', '#f6b73c', 3)
for _ in range(16): b += f'<rect x="{180 + rn.random() * 440:.0f}" y="{290 + rn.random() * 100:.0f}" width="4" height="4" fill="#ffffff" stroke="#9aa3c8" stroke-width="1"/>'
b += lbl(400, 200, 'Steel bowl of salted mango pieces') + lbl(400, 455, 'Water at the bottom', 's') + lbl(400, 560, 'bowl drawn cut open, to see inside', 's')
put('sci.what-is-life.cells.L4', 'spot.1', b + title('Salt on mango: a pool appears'))

# ===== air-around-us L4 spot.1: suction hook with a towel =====
b = R(0, 0, 800, 600, '#e9f2f7', 0, 0)
for x in range(0, 800, 160): b += L(x, 0, x, 600, 4, '#c4d4de')
for y in range(60, 600, 160): b += L(0, y, 800, y, 4, '#c4d4de')
b += E(400, 200, 62, 62, '#e1b0a0', 4) + C(400, 200, 40, '#d99a8a', 3)
b += Pa('M400,215 L400,300 Q400,322 420,322 Q450,322 450,292', sw=10, col='#8d96a8')
b += Pa('M400,215 L400,300 Q400,322 420,322 Q450,322 450,292', sw=4, col='#d0d4de')
b += R(340, 330, 150, 200, '#4aa3df', 8) + ''.join(f'<line x1="340" y1="{355 + k * 40}" x2="490" y2="{355 + k * 40}" stroke="#ffffff" stroke-width="6"/>' for k in range(4))
b += R(340, 330, 150, 200, 'none', 8, 4)
b += lbl(250, 190, 'Rubber cup', 'end') + arrow(256, 192, 335, 200, INK, 3) + lbl(630, 440, 'Small towel', 'start').replace('x="630"', 'x="520"') 
b += lbl(400, 575, 'Suction hook on a white tile', 's')
put('sci.air.air-around-us.L4', 'spot.1', b + title('A hook that sticks to the tile'))

# ===== air-around-us L5 setup.a3.0: tumbler brim-full with a card =====
b = R(0, 470, 800, 130, '#e0e0da', 0, 0) + L(0, 470, 800, 470, 4) + E(400, 480, 220, 40, '#cfd5df', 5) + E(400, 480, 190, 28, '#a9b3c4', 3)
b += Pa('M310,200 L490,200 L470,450 Q470,462 456,462 L344,462 Q330,462 330,450Z', '#e6f4fb', 5) + f'<path d="M312,204 L488,204 L468,448 Q468,458 456,458 L344,458 Q332,458 332,448Z" fill="{WATER}"/>'
b += R(280, 180, 240, 18, '#f0c27b', 3)
b += lbl(150, 180, 'Flat card', 'end') + arrow(158, 178, 270, 188, INK, 3) + lbl(640, 300, 'Water to', 'start') + lbl(640, 330, 'the very brim', 'start') + arrow(630, 318, 495, 205, INK, 3)
b += lbl(400, 540, 'Over a sink or a big bowl', 's')
put('sci.air.air-around-us.L5', 'setup.a3.0', b + title('Fill it to the top, then the card'))

# ===== fresh-air L5 spot.5: looking up at a courtyard =====
b = R(0, 0, 800, 600, '#e9d8b4', 0, 0)
b += P([(0, 0), (800, 0), (800, 600), (0, 600)], '#e9d8b4', 0, 'style="stroke:none"')
inner = (290, 190, 510, 380)
for ps, f in [([(0, 0), (800, 0), (510, 190), (290, 190)], '#d9a98a'), ([(800, 0), (800, 600), (510, 380), (510, 190)], '#e6c9a0'), ([(0, 600), (800, 600), (510, 380), (290, 380)], '#d9a98a'), ([(0, 0), (0, 600), (290, 380), (290, 190)], '#e6c9a0')]:
    b += P(ps, f, 4)
b += R(290, 190, 220, 190, '#8fd0f0', 0, 5)
b += E(350, 235, 44, 14, '#ffffff', 2) + E(450, 262, 36, 12, '#ffffff', 2)
b += P([(40, 80), (110, 100), (110, 220), (40, 260)], '#8a5a3a', 3) + P([(690, 100), (760, 80), (760, 260), (690, 220)], '#8a5a3a', 3)
b += P([(120, 500), (250, 440), (250, 410), (120, 430)], '#4b7a9a', 3) + P([(550, 440), (680, 500), (680, 430), (550, 410)], '#4b7a9a', 3)
b += P([(330, 80), (470, 80), (460, 150), (340, 150)], '#8a5a3a', 3) + P([(340, 520), (460, 520), (470, 580), (330, 580)], '#8a5a3a', 3)
b += lbl(400, 340, 'Open to the sky')
b += lbl(130, 560, 'Rooms open on to the courtyard', 'start').replace('x="130"', 'x="20"') if False else ''
b += lbl(400, 575, '', 's')
put('sci.air.fresh-air-in-the-house.L5', 'spot.5', b + title('Looking up from a courtyard'))

# ===== gut-and-bladder-health L4 setup.a1.1: six packets in order =====
b = R(60, 470, 680, 16, WOOD, 4)
hs = [210, 170, 135, 100, 65, 35]
cols = ['#e9b43a', '#c9503a', '#4aa3df', '#5fae4a', '#8a4fb3', '#f28c28']
for i, h in enumerate(hs):
    x = 90 + i * 110
    b += R(x, 520 - 120, 84, 120, cols[i], 8) + R(x + 10, 440 - 0, 64, 4, '#ffffff', 0, 0) + R(x + 12, 440, 60, 34, '#ffffff', 4, 2.5) + R(x + 30, 355 + 0, 24, 0.1, 'none', 0, 0)
    b += R(x + 18, 330 - h + 40, 48, h, '#5fae4a', 4)
b = R(60, 520, 680, 14, WOOD, 4)
for i, h in enumerate(hs):
    x = 90 + i * 110
    b += R(x, 400, 84, 120, cols[i], 8) + R(x + 12, 440, 60, 40, '#ffffff', 4, 2.5)
    b += f'<line x1="{x + 22}" y1="{455}" x2="{x + 62}" y2="{455}" stroke="{INK}" stroke-width="3"/><line x1="{x + 22}" y1="{467}" x2="{x + 52}" y2="{467}" stroke="{INK}" stroke-width="3"/>'
    b += R(x + 20, 385 - h, 44, h, '#7bc65a', 3)
b += arrow(110, 130, 690, 130, INK, 4) + lbl(110, 110, 'most fibre', 'start') + lbl(690, 110, 'least fibre', 'end') + lbl(400, 575, 'Bar = grams of dietary fibre in 100 g (made-up heights)', 's')
put('sci.body.gut-and-bladder-health.L4', 'setup.a1.1', b + title('Packets in order of fibre'))

# ===== keeping-balance L5 setup.g2.1: die and counter moved 10 to 8 =====
b = ''
for i in range(21):
    x = 40 + i * 34
    b += R(x, 350, 34, 50, '#bde3a6' if i == 10 else PAPER, 0, 3) + TX(x + 17, 382, str(i), 's', 'middle', 'style="font-size:14px;stroke:none"')
b += C(40 + 10 * 34 + 17, 322, 15, '#bde3a6', None, 'stroke-dasharray="6 5"') + C(40 + 8 * 34 + 17, 322, 15, '#e8593b') + arrow(40 + 10 * 34 + 2, 322, 40 + 8 * 34 + 38, 322, INK, 4)
b += C(40 + 10 * 34 + 17, 300, 0.1, 'none', 0)
b += lbl(40 + 10 * 34 + 17, 440, 'start', 's') + lbl(40 + 8 * 34 + 17, 440, 'now', 's')
b += die(200, 170, 2, 100, '#f6c744') + lbl(330, 170, 'Rolled 2: move', 'start') + lbl(330, 200, 'down by 2', 'start')
b += lbl(400, 520, 'Counter moved from 10 to 8', 's')
put('sci.body.keeping-balance.L5', 'setup.g2.1', b + title('Roll the die, move the counter'))

# ===== kidneys L4 setup.a4.2: two dried plates =====
b = E(210, 320, 170, 105, '#8d96a8', 5) + E(210, 316, 145, 82, '#b9c1d0', 3) + E(590, 320, 170, 105, '#8d96a8', 5) + E(590, 316, 145, 82, '#b9c1d0', 3)
rn = random.Random(5)
for _ in range(120):
    a, r = rn.random() * 6.28, rn.random() ** .55; b += f'<circle cx="{210 + r * 130 * math.cos(a):.0f}" cy="{316 + r * 70 * math.sin(a):.0f}" r="{2 + rn.random() * 3:.1f}" fill="#ffffff"/>'
for _ in range(6): b += f'<circle cx="{590 + (rn.random() - .5) * 200:.0f}" cy="{316 + (rn.random() - .5) * 100:.0f}" r="1.6" fill="#e8ebf0"/>'
b += lbl(210, 470, 'Salty water: white crust') + lbl(590, 470, 'Plain water: almost clean') + lbl(400, 540, 'Both plates after drying', 's')
put('sci.body.kidneys-and-waste.L4', 'setup.a4.2', b + title('What is left behind?'))

# ===== electrochemistry L5 spot.6: shop shelf, heavy and light batteries =====
b = R(0, 0, 800, 600, '#f4ead6', 0, 0) + R(40, 440, 720, 24, WOOD, 4) + R(60, 464, 20, 110, '#8d96a8', 3) + R(720, 464, 20, 110, '#8d96a8', 3)
b += R(110, 230, 330, 210, '#2d3a8c', 8) + R(110, 230, 330, 36, '#232d6e', 8) + R(150, 200, 40, 32, '#8d96a8', 4) + R(360, 200, 40, 32, '#8d96a8', 4)
b += TX(150, 217, '+', 's', 'middle', 'style="stroke:none;font-size:30px"').replace('x="150"', 'x="170"') + TX(380, 222, '–', 's', 'middle', 'style="stroke:none;font-size:30px"')
b += lbl(275, 350, 'Lead and acid', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + lbl(275, 380, 'inverter battery', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
b += R(520, 340, 180, 100, '#b9bcc4', 14) + Pa('M570,340 Q570,300 610,300 Q650,300 650,340', sw=8, col='#8d96a8') + R(540, 366, 140, 12, '#8d96a8', 3) + R(545, 394, 130, 8, '#9aa0ac', 3)
b += lbl(275, 495, 'Heavy') + lbl(610, 495, 'Light') + lbl(610, 240, 'Scooter pack') + lbl(610, 270, 'lithium-ion') + lbl(400, 575, 'On a shop shelf', 's')
put('sci.chemistry.electrochemistry.L5', 'spot.6', b + title('Two kinds of battery'))

# ===== equilibrium L5 setup.g1.0: sixteen cards and three labels =====
b = R(30, 70, 740, 470, '#5b8a5c', 18) + R(30, 70, 740, 470, 'none', 18)
for i in range(8): b += f'<g transform="translate({150 + i * 3} {170 - i * 3}) rotate({-6 + i * 1.2})">{R(-70, -50, 140, 100, PAPER, 8, 3)}</g>'
b += lbl(165, 300, '16 cards', 's').replace('class="s"', 'class="s"')
for i, (t, f) in enumerate([('More product', '#f6c744'), ('Less product', '#4aa3df'), ('No change', '#f2f2ea')]):
    x = 100 + i * 230; b += R(x, 380, 200, 90, f, 8) + lbl(x + 100, 435, t)
b += lbl(500, 180, 'draw a card', 's') + lbl(500, 210, 'then lay it by a label', 's')
put('sci.chemistry.equilibrium.L5', 'setup.g1.0', b + title('Cards and three labels'))

# ===== metals-and-colours L5 setup.a2.1: four pentagons in a ring =====
def pent(cx, cy, r, rot, f):
    return P([(cx + r * math.cos(math.radians(rot + k * 72)), cy + r * math.sin(math.radians(rot + k * 72))) for k in range(5)], f, 4)
b = ''
for i, ang in enumerate([270, 0, 90, 180]):
    a = math.radians(ang); b += pent(400 + 125 * math.cos(a), 300 + 125 * math.sin(a), 90, ang + 144, '#7bc65a')
b += C(400, 300, 46, '#fff6e0', 4) + C(400, 300, 28, '#e8593b', 3)
b += lbl(400, 535, 'Four pieces glued in a ring', 's') + lbl(620, 300, 'Hole for', 'start') + lbl(620, 328, 'a button', 'start') + arrow(610, 312, 470, 300, INK, 3)
put('sci.chemistry.metals-and-colours.L5', 'setup.a2.1', b + title('Glue them into a ring'))

# ===== phones-and-internet L2 setup.a4.2: two boxes of slips =====
b = R(0, 440, 800, 160, '#e3d3a0', 0, 0) + L(0, 440, 800, 440, 4)
for x, f, t in [(80, '#7bc65a', 'Believe'), (430, '#f6c744', 'Check first')]:
    b += P([(x, 300), (x + 290, 300), (x + 260, 440), (x + 30, 440)], f)
    for k, (dx, dy, r) in enumerate([(60, 250, -8), (130, 232, 6), (195, 255, -4)]): b += f'<g transform="translate({x + dx} {dy}) rotate({r})">{R(0, 0, 70, 90, PAPER, 3, 3)}<line x1="10" y1="22" x2="58" y2="22" stroke="{INK}" stroke-width="3"/><line x1="10" y1="40" x2="52" y2="40" stroke="{INK}" stroke-width="3"/></g>'
    b = b  # slips in front of box back
    b += P([(x, 330), (x + 290, 330), (x + 260, 440), (x + 30, 440)], f) + lbl(x + 145, 395, t, 't')
b += lbl(400, 500, 'Put each slip in a box', 's') + lbl(400, 530, 'after asking: who says this?', 's')
put('sci.community.phones-and-internet.L2', 'setup.a4.2', b + title('Believe it or check it?'))

# ===== transport L3 spot.1: no-horn sign at a hospital gate =====
b = R(0, 0, 800, 600, '#cfe8f6', 0, 0) + R(0, 480, 800, 120, '#7c7f88', 0, 0) + L(0, 480, 800, 480, 4)
b += R(60, 150, 70, 335, '#e9d6b4', 4) + R(670, 150, 70, 335, '#e9d6b4', 4) + R(45, 130, 100, 28, '#d9bf90', 4) + R(655, 130, 100, 28, '#d9bf90', 4)
b += R(130, 178, 540, 60, '#f2f2ea', 4) + R(382, 188, 36, 36, '#ffffff', 4) + R(397, 192, 6, 28, RED, 0, 0) + R(386, 203, 28, 6, RED, 0, 0)
b += TX(250, 220, 'HOSPITAL', 's', 'middle', 'style="font-size:22px"') if False else lbl(250, 220, 'Hospital') + lbl(560, 220, 'Hospital')
b += R(393, 400, 14, 82, DSTEEL, 3) + C(400, 335, 70, W, 7, 'stroke="#d63a2a"')
b += P([(377, 322), (399, 322), (419, 305), (419, 365), (399, 348), (377, 348)], '#2b3050', 3) + L(355, 375, 445, 295, 9, '#d63a2a')
b += R(480, 330, 14, 150, DSTEEL, 3) if False else ''
b += lbl(400, 560, 'A "no horn" sign by the gate', 's')
put('sci.community.transport-and-communication.L3', 'spot.1', b + title('Please do not honk here'))

# ===== transport L4 setup.a1.0: twelve slips with six digits =====
nums = ['110021', '110045', '110077', '400012', '400058', '411004', '600001', '600034', '600089', '700015', '700102', '560038']
b = ''
for i, n in enumerate(nums):
    x = 60 + (i % 4) * 175; y = 90 + (i // 4) * 150
    b += f'<g transform="translate({x} {y}) rotate({(-3, 2, -1, 3)[(i + i // 4) % 4]})">{R(0, 0, 150, 90, PAPER, 6, 3)}' + TX(75, 58, n, 't', 'middle', 'style="font-size:30px;stroke:none"') + '</g>'
b += lbl(400, 560, 'Twelve slips with made-up six-digit numbers', 's')
put('sci.community.transport-and-communication.L4', 'setup.a1.0', b + title('Write a number on each slip'))

# ===== biodiversity L4 setup.a4.1: ten fields =====
b = ''
for i in range(10):
    x = 100 + (i % 5) * 120; y = 150 + (i // 5) * 130; farm = i < 6
    b += R(x, y, 100, 100, '#7bc65a' if farm else W, 6) + (TX(x + 50, y + 58, '10 sacks', 's', 'middle', 'style="font-size:18px"') if farm else '')
b += lbl(250, 450, 'Green: farmed') + lbl(550, 450, 'White: left wild') + lbl(400, 520, 'Six fields give the 60 sacks', 's').replace('Six fields give the 60 sacks', 'Six fields of ten make 60 sacks')
put('sci.ecology.biodiversity.L4', 'setup.a4.1', b + title('Farm hard, spare four fields'))

# ===== levels-of-life L4 setup.a1.1: five rings =====
b = ''
for r, f in [(230, '#e9f2e0'), (190, '#f4f1d0'), (150, '#e6e0f2'), (110, '#dff0f6'), (70, '#fff6e0')]: b += C(400, 310, r, f, 4)
b += lbl(400, 322, 'Neem', 't') + lbl(400, 352, 'organism', 's')
b += lbl(400, 560, 'Five rings, one inside the other', 's')
put('sci.ecology.levels-of-life.L4', 'setup.a1.1', b.replace('cy="310"', 'cy="305"') + title('Five rings round one neem tree'))

# ===== populations L4 setup.a1.2: Fibonacci table =====
b = paper(120, 60, 560, 500)
g, y_ = 1, 0; rows = []
for m in range(13): rows.append((m, g, y_, g + y_)); g, y_ = g + y_, g
cx_ = [210, 330, 450, 580]
for j, h in enumerate(['Month', 'Grown', 'Young', 'All pairs']): b += TX(cx_[j], 104, h, 's', 'middle', 'style="font-size:19px"')
b += L(130, 118, 670, 118, 3)
for i, r in enumerate(rows):
    y = 144 + i * 30; b += L(130, y + 8, 670, y + 8, 1.5, '#c3d6ef')
    for j, v in enumerate(r): b += TX(cx_[j], y, str(v), 's', 'middle', 'style="font-size:19px;stroke:none"')
b += lbl(400, 592, 'Pairs grow faster each month', 's')
put('sci.ecology.populations.L4', 'setup.a1.2', b + title('Rabbit pairs, month by month'))

def LBLW(x, y, s, a='middle', fill='#fff', halo=INK): return TX(x, y, s, 's', a, f'style="fill:{fill};stroke:{halo};stroke-width:5px"')
def rays(x, y, r1, r2, n=8, col='#f2a516'): return ''.join(f'<line x1="{x + math.cos(k * 2 * math.pi / n) * r1:.0f}" y1="{y + math.sin(k * 2 * math.pi / n) * r1:.0f}" x2="{x + math.cos(k * 2 * math.pi / n) * r2:.0f}" y2="{y + math.sin(k * 2 * math.pi / n) * r2:.0f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for k in range(n))

# ===== circuits L5 spot.3: torch on in a dim room =====
b = R(0, 0, 800, 600, '#2b3050', 0, 0) + R(0, 440, 800, 160, '#3a3f66', 0, 0) + L(0, 440, 800, 440, 4)
b += P([(250, 360), (700, 150), (700, 440), (250, 395)], '#fff3b0', 0, 'opacity=".5" style="stroke:none"')
b += E(660, 300, 60, 100, '#fff3b0', 0, 0, 'opacity=".6" style="stroke:none"')
b += R(60, 350, 140, 50, '#d63a2a', 12) + P([(200, 356), (250, 330), (250, 420), (200, 394)], '#f0c35a') + R(90, 330, 50, 22, '#1f2440', 4)
b += LBLW(130, 470, 'Torch') + LBLW(640, 480, 'Beam on the wall') + LBLW(400, 575, 'A dim room')
put('sci.electricity.circuits.L5', 'spot.3', b + TX(400, 40, 'A torch lights the wall', 't', 'middle', 'style="fill:#fff;stroke:#2b3050"'))

# ===== current-and-resistance L5 setup.ch1.1: three branches =====
b = L(140, 160, 650, 160, 5) + L(140, 440, 650, 440, 5) + L(140, 160, 140, 280, 5) + L(140, 320, 140, 440, 5) + L(110, 280, 170, 280, 5) + L(125, 320, 155, 320, 9) + lbl(95, 306, 'Cells', 'end')
for i, x in enumerate((300, 460, 620)):
    b += L(x, 160, x, 260, 5) + L(x, 340, x, 440, 5) + C(x, 300, 40, '#fff3b0', 5) + L(x - 28, 272, x + 28, 328, 4) + L(x + 28, 272, x - 28, 328, 4) + lbl(x, 505, f'Branch {i + 1}') + C(x, 160, 7, INK, 0) + C(x, 440, 7, INK, 0)
b += lbl(460, 120, 'Wire at the top') + lbl(460, 560, 'Wire at the bottom')
put('sci.electricity.current-and-resistance.L5', 'setup.ch1.1', b + title('Every bulb gets its own path'))

# ===== microcontrollers L5 setup.a1.2: washing machine flowchart + three what-ifs =====
def box(x, y, w, h, t, f='#ffffff', fs=17): return R(x - w / 2, y - h / 2, w, h, f, 8, 3) + TX(x, y + 6, t, 's', 'middle', f'style="font-size:{fs}px;stroke:none"')
def dia(x, y, w, h, t, f='#ffffff', fs=16, col=None):
    pp = ' '.join(f'{px},{py}' for px, py in [(x, y - h / 2), (x + w / 2, y), (x, y + h / 2), (x - w / 2, y)])
    return f'<polygon class="o" points="{pp}" fill="{f}" style="stroke-width:3;stroke:{col or INK}"/>' + TX(x, y + 6, t, 's', 'middle', f'style="font-size:{fs}px;stroke:none"')
def ar(x1, y1, x2, y2, col=INK): return arrow(x1, y1, x2, y2, col, 3)
b = E(110, 70, 55, 22, '#d6efc9', 3) + TX(110, 76, 'START', 's', 'middle', 'style="font-size:17px;stroke:none"')
b += ar(110, 92, 110, 122) + dia(110, 170, 160, 90, 'Door shut?', '#ffffff', 17)
b += ar(110, 215, 110, 248) + TX(128, 238, 'yes', 's', 'start', 'style="font-size:14px;stroke:none"')
b += ar(190, 170, 246, 170) + TX(218, 160, 'no', 's', 'middle', 'style="font-size:14px;stroke:none"') + box(300, 170, 108, 44, 'Close door', '#fff3c0', 15) + Pa('M300,148 L300,122 L110,122', col=INK, sw=3)
for i, t in enumerate(['Fill with water', 'Turn the drum', 'Pump water out', 'Spin fast', 'Beep']):
    y = 270 + i * 62; b += box(110, y, 150, 42, t)
    if i < 4: b += ar(110, y + 21, 110, y + 41)
b += ar(110, 270 + 4 * 62 + 21, 110, 270 + 4 * 62 + 29) if False else ''
b += E(300, 270 + 4 * 62, 45, 18, '#f3c9c0', 3) + TX(300, 270 + 4 * 62 + 6, 'END', 's', 'middle', 'style="font-size:15px;stroke:none"') + ar(185, 270 + 4 * 62, 253, 270 + 4 * 62)
col = '#e8593b'
for i, (q, a_) in enumerate([('Door opened in the spin?', 'Stop the spin'), ('No water in 5 min?', 'Show an error'), ('Drum shakes?', 'Spread the load')]):
    y = 150 + i * 150
    b += dia(520, y, 270, 110, q, '#ffe3dc', 15, col) + f'<line x1="655" y1="{y}" x2="672" y2="{y}" stroke="{col}" stroke-width="3"/><rect x="672" y="{y - 24}" width="112" height="48" rx="8" fill="#ffe3dc" stroke="{col}" stroke-width="3"/>' + TX(728, y + 5, a_, 's', 'middle', 'style="font-size:14px;stroke:none"')
b += lbl(560, 575, 'Orange: the three "what if" branches')
put('sci.electricity.microcontrollers.L5', 'setup.a1.2', b)

# ===== simple-circuits L4 spot.5: tower with bulbs =====
b = R(0, 0, 800, 600, '#243060', 0, 0) + R(0, 520, 800, 80, '#33384f', 0, 0)
b += ''.join(f'<circle cx="{(k * 97) % 800}" cy="{(k * 53) % 200 + 20}" r="2" fill="#fff"/>' for k in range(30))
bx = 400
for hw, ytop, ybot, f in [(210, 440, 520, '#d4a06a'), (170, 370, 440, '#c98f5a'), (135, 305, 370, '#d4a06a'), (102, 245, 305, '#c98f5a'), (72, 190, 245, '#d4a06a'), (46, 140, 190, '#c98f5a')]:
    b += P([(bx - hw, ybot), (bx - hw + 12, ytop), (bx + hw - 12, ytop), (bx + hw, ybot)], f, 4)
    n = int(hw / 12)
    for k in range(n + 1): b += C(bx - hw + 22 + k * (2 * hw - 44) / n, ytop + 14, 4.5, '#ffe066', 1.5) + C(bx - hw + 22 + k * (2 * hw - 44) / n, ybot - 14, 4.5, '#ffe066', 1.5)
b += P([(bx - 34, 140), (bx + 34, 140), (bx + 20, 100), (bx - 20, 100)], '#d4a06a', 4) + P([(bx - 12, 100), (bx + 12, 100), (bx, 60)], '#e0b13a', 3)
b += R(bx - 24, 462, 48, 58, '#2b2b34', 4) + LBLW(400, 570, 'A temple tower lit with small bulbs', halo='#243060')
put('sci.electricity.simple-circuits.L4', 'spot.5', b + TX(400, 40, 'A tower of small bulbs', 't', 'middle', 'style="fill:#fff;stroke:#243060"'))

# ===== simple-circuits L4 spot.7: pylons at sunset =====
b = R(0, 0, 800, 380, '#f9b872', 0, 0) + R(0, 0, 800, 150, '#f48b6b', 0, 0) + R(0, 380, 800, 220, '#7fae5c', 0, 0) + L(0, 380, 800, 380, 4)
b += f'<circle cx="560" cy="350" r="55" fill="#ffd84a"/>' + R(0, 380, 800, 220, '#7fae5c', 0, 0) + L(0, 380, 800, 380, 4)
for y in (430, 490, 550): b += f'<path d="M0,{y} L800,{y}" stroke="#5a8a3f" stroke-width="3" fill="none"/>'
def pylon(x, base, h, w):
    top = base - h
    s = f'<g stroke="{INK}" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="M{x - w / 2},{base} L{x - 6},{top} L{x + 6},{top} L{x + w / 2},{base}"/>'
    for k in range(1, 6):
        t = k / 6; y = top + h * t; hw = 6 + (w / 2 - 6) * t; s += f'<line x1="{x - hw:.0f}" y1="{y:.0f}" x2="{x + hw:.0f}" y2="{y:.0f}"/>'
    s += f'<line x1="{x - w * .6}" y1="{top + h * .15}" x2="{x + w * .6}" y2="{top + h * .15}"/><line x1="{x - w * .5}" y1="{top + h * .3}" x2="{x + w * .5}" y2="{top + h * .3}"/></g>'
    return s
pl = [(150, 470, 330, 120), (460, 440, 250, 90), (680, 420, 190, 70)]
b += ''.join(pylon(*p) for p in pl)
for dy, lxs in [(.15, (-.6, .6)), (.3, (-.5, .5))]:
    for lx in lxs:
        pp = [(x + lx * w, base - h + h * dy) for (x, base, h, w) in pl]
        d = f'M{pp[0][0]},{pp[0][1]}'
        for i in range(2):
            (x0, y0), (x1, y1) = pp[i], pp[i + 1]; d += f' Q{(x0 + x1) / 2},{max(y0, y1) + 34} {x1},{y1}'
        b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3"/>'
b += LBLW(400, 580, 'Cables on tall pylons cross the fields', halo='#3f6a2a')
put('sci.electricity.simple-circuits.L4', 'spot.7', b + title('Power lines at sunset'))

# ===== storing-charge L5 setup.ch1.1: capacitor, 330 ohm resistor and LED =====
b = Pa('M180,200 L180,150 L300,150', sw=5) + Pa('M440,150 L640,150 L640,205', sw=5) + Pa('M640,325 L640,430 L180,430 L180,290', sw=5)
b += Pa('M300,150 L312,150 L322,128 L342,172 L362,128 L382,172 L392,150 L440,150', sw=5) + lbl(370, 108, '330 Ω') + lbl(370, 205, 'resistor')
b += C(640, 265, 55, '#ffb3a3', 5) + P([(620, 240), (620, 290), (668, 265)], '#e8593b', 4) + L(670, 238, 670, 292, 5) + rays(640, 265, 66, 84, 8, '#f6c744') if False else ''
b += C(640, 265, 55, '#ffb3a3', 5) + P([(620, 240), (620, 290), (668, 265)], '#e8593b', 4) + L(670, 238, 670, 292, 5)
b += '<g stroke="#f2a516" stroke-width="5" stroke-linecap="round"><line x1="570" y1="205" x2="540" y2="185"/><line x1="560" y1="265" x2="520" y2="265"/><line x1="570" y1="325" x2="540" y2="345"/></g>'
b += lbl(640, 370, 'LED, glowing') + L(180, 200, 180, 245, 5) + L(135, 245, 225, 245, 8) + L(150, 285, 210, 285, 8) + L(180, 285, 180, 290, 5)
b += lbl(250, 270, 'Capacitor', 'start') + lbl(250, 300, '4,700 µF', 'start') + TX(110, 252, '+', 's', 'middle') + TX(110, 300, '–', 's', 'middle')
b += lbl(400, 520, 'The stored charge flows through the resistor and the LED')
put('sci.electricity.storing-charge.L5', 'setup.ch1.1', b + title('Spend the charge through 330 Ω'))

# ===== switches L4 spot.5: staircase with a switch at the foot and top =====
b = R(0, 0, 800, 600, '#f1e6cf', 0, 0) + R(0, 480, 800, 120, '#cfc3a8', 0, 0) + L(0, 480, 800, 480, 4)
for k in range(8): b += R(130 + k * 70, 480 - (k + 1) * 44, 700 - 130 - k * 70 + 100, 44, '#c9b79b', 2, 3)
b += R(660, 90, 36, 54, W, 5) + R(671, 102, 14, 28, '#c9c9c9', 2, 2.5) + lbl(678, 74, 'Switch at the top', 'end')
b += R(60, 330, 36, 54, W, 5) + R(71, 342, 14, 28, '#c9c9c9', 2, 2.5) + lbl(60, 420, 'Switch at the foot', 'start')
b += L(380, 0, 380, 60, 4) + C(380, 84, 24, '#fff3b0', 4) + rays(380, 84, 34, 48, 8) + lbl(230, 150, 'One light, two switches')
put('sci.electricity.switches.L4', 'spot.5', b + title('A switch at each end of the stairs'))

# ===== switches L4 setup.ch1.2: tub with float and bulb =====
b = R(0, 500, 800, 100, '#e3d3a0', 0, 0) + L(0, 500, 800, 500, 4)
b += f'<path d="M233,330 L233,470 Q233,486 250,486 L430,486 Q447,486 447,470 L447,330Z" fill="{WATER}"/>'
b += Pa('M230,260 L230,470 Q230,490 250,490 L430,490 Q450,490 450,470 L450,260', 'none', 5) + L(233, 330, 447, 330, 3, '#4aa3df')
b += E(320, 322, 28, 9, '#f6c744', 3) + R(316, 232, 8, 90, '#f0c27b', 2, 3) + R(290, 222, 62, 12, '#f0c27b', 3)
b += R(290, 206, 20, 8, '#d0d4de', 1, 2) + R(332, 206, 20, 8, '#d0d4de', 1, 2) + R(290, 214, 20, 8, '#d0d4de', 1, 2) + R(332, 214, 20, 8, '#d0d4de', 1, 2) if False else R(292, 214, 20, 8, '#d0d4de', 1, 2) + R(330, 214, 20, 8, '#d0d4de', 1, 2)
jx = 90
b += P([(jx, 120), (jx + 90, 112), (jx + 80, 190), (jx + 14, 196)], '#c9d6df', 4) + Pa(f'M{jx + 90},122 Q{jx + 124},124 {jx + 120},150 Q{jx + 116},172 {jx + 82},174', sw=5, col=INK)
b += f'<path d="M{jx + 14},190 Q{jx - 6},240 {jx + 40},300 L{jx + 50},330" fill="none" stroke="{WATER}" stroke-width="8" stroke-linecap="round"/>' + lbl(jx + 40, 100, 'Jug of water')
b += Pa('M302,214 L302,150 L560,150 L560,210', sw=4) + Pa('M340,214 L340,120 L480,120 L480,430 L560,430', sw=4) + Pa('M560,280 L560,410', sw=4)
b += C(560, 245, 34, '#fff3b0', 5) + rays(560, 245, 44, 62, 8) + L(540, 272, 580, 218, 3) + L(580, 272, 540, 218, 3)
b += R(520, 410, 90, 40, '#e9b43a', 6) + lbl(565, 438, 'Cells')
b += lbl(340, 540, 'The float lifts the foil contacts to close the gap') + lbl(340, 570, 'and the bulb glows', 's')
put('sci.electricity.switches.L4', 'setup.ch1.2', b + title('A tank-full alarm'))

# ===== heat-moves L4 spot.7: agarbatti smoke =====
b = R(0, 0, 800, 600, '#fff6e0', 0, 0) + R(0, 480, 800, 120, '#e3d3a0', 0, 0) + L(0, 480, 800, 480, 4)
b += R(180, 460, 130, 22, '#a0693a', 6) + R(220, 428, 50, 34, '#c9a36a', 4)
b += L(245, 440, 300, 190, 6, '#c9a36a') + C(300, 186, 5, '#f26a1b', 3)
b += Pa('M300,180 C305,140 280,120 295,90 C310,62 360,90 410,74 C470,56 540,80 610,64', sw=7, col='#9aa3b5')
b += lbl(250, 530, 'Holder') + lbl(220, 215, 'Glowing tip', 'end') + lbl(560, 130, 'Smoke rises, then bends') + lbl(560, 560, 'An agarbatti in its holder', 's')
put('sci.energy.heat-moves.L4', 'spot.7', b + title('Watch the smoke curl'))

# ===== sources-and-saving L4 setup.a1.2: third paper chain =====
b = ''
for i, t in enumerate(['lamp', 'wire', 'nuclear station', 'uranium', 'older star']):
    y = 110 + i * 100
    b += R(275, y - 28, 250, 56, '#fff3b0', 28, 4) + TX(400, y + 7, t, 's', 'middle', 'style="font-size:22px;stroke:none"')
    if i < 4: b += R(388, y + 22, 24, 56, 'none', 12, 5)
b += arrow(640, 480, 640, 140, INK, 4) + TX(670, 300, 'and before', 's', 'start') + TX(670, 328, 'that?', 's', 'start')
put('sci.energy.sources-and-saving.L4', 'setup.a1.2', b + title('A chain for a nuclear-powered lamp'))

# ===== stored-energy L3 spot.0: roof water tanks =====
b = R(0, 0, 800, 600, '#cfe8f6', 0, 0) + R(0, 540, 800, 60, '#7c7f88', 0, 0)
for (x, w, h, f) in [(40, 220, 260, '#e9d6b4'), (290, 220, 330, '#e6b8a0'), (540, 220, 230, '#d8e0c4')]:
    top = 540 - h; b += R(x, top, w, h, f, 4) + ''.join(R(x + 30 + j * 62, top + 50 + i * 70, 34, 36, '#7fb3d3', 3) for j in range(3) for i in range(int((h - 70) // 70)))
    tx = x + w / 2
    b += R(tx - 48, top - 44, 96, 34, '#3b3b44', 0, 4) + E(tx, top - 10, 48, 13, '#3b3b44') + E(tx, top - 44, 48, 13, '#51515c', 4) + R(tx - 12, top - 58, 24, 8, '#3b3b44', 2, 3)
b += LBLW(400, 580, 'Black water tanks on flat roofs', halo='#555a66')
put('sci.energy.stored-energy.L3', 'spot.0', b + title('Water stored up on the roof'))

# ===== stored-energy L5 setup.a3.0: four-column page =====
b = paper(60, 90, 680, 430)
for x in (230, 400, 570): b += L(x, 100, x, 510, 3)
b += L(70, 160, 730, 160, 4)
for i, t in enumerate(['Store', 'Force', 'Trigger', 'What comes out']): b += TX([145, 315, 485, 650][i], 138, t, 's', 'middle', 'style="font-size:17px"')
for k in range(1, 8): b += L(70, 160 + k * 49, 730, 160 + k * 49, 2, '#c3d6ef')
b += lbl(400, 560, 'One row for each store you find')
put('sci.energy.stored-energy.L5', 'setup.a3.0', b + title('The Trigger Hunt table'))

# ===== using-the-sun L3 setup.ch2.1: bottles on foil facing the Sun =====
b = R(0, 500, 800, 100, '#e3d3a0', 0, 0) + L(0, 500, 800, 500, 4) + sun(110, 110, 36)
b += '<g transform="translate(420 400) rotate(-14)">' + R(-270, 50, 540, 26, '#c9a36a', 4) + R(-270, 30, 540, 20, '#d0d4de', 3)
for x in (-140, 0, 140): b += f'<g transform="translate({x} 0)">' + R(-90, -34, 180, 62, '#e6f4fb', 8) + R(-84, -6, 168, 30, WATER, 4) + R(-102, -22, 14, 34, '#e6f4fb', 3) + R(-112, -18, 10, 26, '#e8593b', 2) + '</g>'
b += '</g>'
for k in range(3): b += arrow(180 + k * 14, 150 + k * 40, 300, 290 + k * 30, '#f2a516', 4)
b += LBLW(640, 190, 'Foil under the bottles', 'middle', '#1f2440', '#fff6e0') + LBLW(640, 222, 'on a tilted board', 'middle', '#1f2440', '#fff6e0') + lbl(400, 570, 'The bottles face the Sun')
put('sci.energy.using-the-sun.L3', 'setup.ch2.1', b + title('Three bottles in the Sun'))

# ===== family-tree-of-life L4 spot.1: batter bowl and yeast =====
b = Pa('M60,330 L360,330 Q350,470 260,495 L160,495 Q70,470 60,330Z', '#e9eef5', 5) + E(210, 330, 150, 26, '#f4efe0', 4) + E(210, 322, 140, 18, '#fbf7ea', 3)
rn = random.Random(8)
for _ in range(14): b += C(100 + rn.random() * 220, 318 + rn.random() * 10, 4 + rn.random() * 6, '#fffaf0', 2)
b += lbl(210, 540, 'Risen idli batter')
b += Pa('M360,325 L440,285', col=INK, sw=3, dash='8 6') + C(580, 280, 150, '#f4ead2', 5)
for (x, y) in [(520, 230), (610, 220), (570, 330), (500, 310), (600, 275), (540, 275)]: b += E(x, y, 34, 30, '#ffe9a8', 3) + C(x, y - 2, 8, '#d9b84a', 2)
b += C(676, 270, 12, '#ffe9a8', 3) + E(650, 300, 34, 30, '#ffe9a8', 3) + C(650, 298, 8, '#d9b84a', 2)
b += lbl(580, 480, 'Magnified: round yeast cells') + lbl(580, 510, 'one is budding', 's')
put('sci.evolution.family-tree-of-life.L4', 'spot.1', b + title('Bubbles made by living cells'))

# ===== human-origins L4 setup.p1.2: three sums =====
b = paper(130, 80, 540, 440)
b += TX(400, 130, 'Route of 10,000 km (an example)', 's', 'middle', 'style="font-size:21px"') + L(140, 150, 660, 150, 3)
for i, (km, g) in enumerate([(10, 1000), (25, 400), (50, 200)]):
    y = 230 + i * 100
    b += TX(160, y, f'10,000 ÷ {km} = {g:,}', 's', 'start', 'style="font-size:26px;stroke:none"') + TX(160, y + 32, 'generations', 's', 'start', 'style="font-size:17px;stroke:none"') + L(140, y + 50, 660, y + 50, 2, '#c3d6ef')
    b += TX(500, y, f'× 25 = {g * 25:,}', 's', 'start', 'style="font-size:26px;stroke:none"') + TX(500, y + 32, 'years', 's', 'start', 'style="font-size:17px;stroke:none"')
b += lbl(400, 560, 'Steps of 10, 25 and 50 km a generation')
put('sci.evolution.human-origins.L4', 'setup.p1.2', b + title('How many generations?'))

# ===== natural-selection L5 spot.5: lichen on a trunk =====
b = R(0, 0, 800, 600, '#dfe6e3', 0, 0) + E(120, 140, 160, 50, '#eef2f0', 0, 0, 'style="stroke:none"') + E(660, 100, 200, 40, '#eef2f0', 0, 0, 'style="stroke:none"')
b += P([(250, 600), (300, 330), (290, 0), (510, 0), (500, 330), (560, 600)], '#6b5240', 5)
rn = random.Random(6)
for k in range(10):
    x = 330 + k * 14 + rn.random() * 6; b += f'<path d="M{x:.0f},0 Q{x + rn.random() * 24 - 12:.0f},300 {x - 10 + rn.random() * 20:.0f},600" fill="none" stroke="#4a382a" stroke-width="3"/>'
for (x, y, rx, ry) in [(360, 130, 48, 30), (450, 230, 38, 26), (390, 340, 56, 34), (470, 440, 42, 28), (350, 500, 40, 26), (430, 70, 30, 20)]:
    pp = [(x + rx * (1 + .12 * math.sin(a_ * .3) + .08 * rn.random()) * math.cos(math.radians(a_)), y + ry * (1 + .12 * math.sin(a_ * .3) + .08 * rn.random()) * math.sin(math.radians(a_))) for a_ in range(0, 360, 20)]
    b += P(pp, '#a9bd9c', 3) + C(x - rx * .2, y, 3, '#d4e0c8', 1) + C(x + rx * .25, y + 6, 3, '#d4e0c8', 1)
b += lbl(130, 320, 'Flat grey-green') + lbl(130, 350, 'lichen patches') + arrow(200, 335, 335, 340, INK, 3) + lbl(660, 480, 'Old tree trunk') + lbl(660, 510, 'in a cool hill town', 's')
put('sci.evolution.natural-selection.L5', 'spot.5', b + title('A fungus and an alga living as one'))

# ===== balanced-forces L5 setup.ch1.0: strip over a table edge =====
b = R(0, 380, 480, 40, '#c9a36a', 4) + R(30, 420, 40, 180, '#a0793e', 4) + R(320, 352, 320, 28, '#f0c27b', 3) + C(480, 366, 5, INK, 0)
b += L(480, 300, 480, 380, 3, DSTEEL, '6 6') + L(480, 400, 480, 490, 3, DSTEEL, '6 6') + L(640, 380, 640, 490, 3, DSTEEL, '6 6') + arrow(560, 470, 636, 470, INK, 3) + arrow(560, 470, 484, 470, INK, 3)
b += lbl(400, 330, 'Card strip') + TX(540, 290, 'Table edge', 's', 'start') + arrow(545, 300, 486, 385, INK, 3) + lbl(560, 520, 'Reach: measure it with a ruler')
b += lbl(400, 575, 'Slide the strip out until it just starts to tip', 's').replace('x="400"', 'x="400"')
put('sci.forces.balanced-forces.L5', 'setup.ch1.0', b + title('How far can one strip reach?'))

# ===== direction-and-size L4 spot.2: sagging clothes line =====
b = R(0, 0, 800, 600, '#cfe8f6', 0, 0) + R(0, 520, 800, 80, '#8fbf6c', 0, 0) + L(0, 520, 800, 520, 4) + R(90, 160, 22, 360, DSTEEL, 4) + R(690, 160, 22, 360, DSTEEL, 4)
b += f'<path d="M101,175 Q401,330 701,175" fill="none" stroke="{INK}" stroke-width="5"/>'
def qy(t): return (1 - t) ** 2 * 175 + 2 * (1 - t) * t * 330 + t * t * 175
def qx(t): return (1 - t) ** 2 * 101 + 2 * (1 - t) * t * 401 + t * t * 701
for t, w, h, f in [(.25, 90, 110, '#4aa3df'), (.5, 120, 130, '#f6c744'), (.75, 80, 110, '#e8593b')]:
    x, y = qx(t), qy(t); b += P([(x - w / 2, y - 4), (x + w / 2, y - 4), (x + w / 2 - 6, y + h), (x - w / 2 + 6, y + h)], f, 4) + C(x - w / 2 + 14, y - 2, 6, '#fff', 2.5) + C(x + w / 2 - 14, y - 2, 6, '#fff', 2.5)
    b += E(x - w / 4, y + h + 26, 5, 8, WATER, 2.5) + E(x + w / 5, y + h + 32, 5, 8, WATER, 2.5)
b += lbl(400, 570, 'The line sags where the wet clothes hang')
put('sci.forces.direction-and-size.L4', 'spot.2', b + title('A line bent by the load'))

# ===== direction-and-size L4 setup.a4.2: arrows at a wider angle =====
u = 50; ox, oy = 150, 400; ang = math.radians(120)
p1 = (ox + 4 * u, oy); p2 = (p1[0] + 3 * u * math.cos(ang), p1[1] - 3 * u * math.sin(ang))
b = paper(60, 90, 680, 440)
b += arrow(ox, oy, p1[0] - 2, oy, '#4aa3df', 6) + arrow(p1[0], p1[1], p2[0], p2[1], '#e8593b', 6) + arrow(ox, oy, p2[0], p2[1], '#2b9a4f', 5)
b += lbl((ox + p1[0]) / 2, oy + 38, '4 cm = 4 newtons') + TX(p1[0] + 24, (p1[1] + p2[1]) / 2 + 40, '3 cm = 3 newtons', 's', 'start') + TX(p2[0] + 10, p2[1] - 20, 'closing line: shorter', 's', 'start')
b += lbl(400, 560, 'A wider angle between the arrows shortens the closing line')
put('sci.forces.direction-and-size.L4', 'setup.a4.2', b + title('Arrows tip to tail, wider angle'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

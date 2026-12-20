"""Code-drawn set-up pictures for Science L4 units (batch h383).
python3 app/build/drawings_py/l45_h383.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WOOD, WHITE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#d9a066', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def ground(y, f='#e9d3a4'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def paper(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 4)
def grid(x, y, w, h, n, m, col='#9fc3de'):
    b = ''
    for i in range(n + 1): b += thin(x + w * i / n, y, x + w * i / n, y + h, col, 1.5)
    for j in range(m + 1): b += thin(x, y + h * j / m, x + w, y + h * j / m, col, 1.5)
    return b
def tumbler(x, y, w, h, lev=.6, col='#9fd3f0', lab=None):
    """x,y = top-left. lev = fraction filled."""
    top = y + h * (1 - lev)
    b = f'<path d="M{x+4},{top} L{x+w*.12},{y+h} L{x+w*.88},{y+h} L{x+w-4},{top}Z" fill="{col}"/>'
    b += f'<path class="o n" d="M{x},{y} L{x+w*.1},{y+h} L{x+w*.9},{y+h} L{x+w},{y}"/>'
    return b + thin(x + 4, top, x + w - 4, top, INK, 3)
def jar(x, y, w, h, body='', lid=True):
    b = rect(x, y, w, h, '#eaf6fb', 14) + body
    if lid: b += rect(x - 4, y - 16, w + 8, 20, '#c9ced8', 6)
    return b
def bowl(cx, cy, rx, ry, f=STEEL, inner='#e6e9ef'):
    return f'<path class="o" d="M{cx-rx},{cy} A{rx},{ry} 0 0 0 {cx+rx},{cy}Z" fill="{f}"/>' + f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry*.25}" fill="{inner}"/>'
def coin(cx, cy, r=18, f='#e6c34a', lab=''): return circ(cx, cy, r, f) + circ(cx, cy, r * .7, f) .replace('class="o"', 'class="o" style="stroke-width:1.5"') + (T(cx, cy + 6, lab, 's') if lab else '')
def marble(cx, cy, r=12, f=BLUE): return circ(cx, cy, r, f) + f'<circle cx="{cx-r*.3}" cy="{cy-r*.3}" r="{r*.3}" fill="#fff" opacity=".8"/>'
def ruler(x, y, L, tick=20, f='#f6c744'):
    b = rect(x, y, L, 34, f, 3)
    for i in range(0, int(L / tick) + 1): b += thin(x + i * tick, y, x + i * tick, y + (16 if i % 5 == 0 else 9), INK, 2)
    return b
def die(cx, cy, n, s=44):
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return rect(cx - s / 2, cy - s / 2, s, s, WHITE, 8) + ''.join(dot(cx + a * s * .25, cy + b * s * .25, s * .07) for a, b in pips)
def chair(x, y, s=1):
    return sc(rect(0, -90, 14, 90, WOOD, 3) + rect(0, -50, 90, 14, WOOD, 3) + thin(8, -36, 8, 70, INK, 7) + thin(80, -36, 80, 70, INK, 7) + rect(-4, -110, 30, 16, WOOD, 3), x, y, s)
def balloon(cx, cy, rx, ry, f=RED):
    return el(cx, cy, rx, ry, f) + poly([(cx + rx - 4, cy - 8), (cx + rx + 22, cy - 14), (cx + rx + 22, cy + 14), (cx + rx - 4, cy + 8)], f) + f'<ellipse cx="{cx-rx*.4}" cy="{cy-ry*.4}" rx="{rx*.18}" ry="{ry*.25}" fill="#fff" opacity=".6"/>'
def car(x, y, s=1, f=RED):
    return sc(rect(-40, -26, 80, 24, f, 8) + rect(-20, -44, 40, 22, f, 8) + circ(-22, 0, 12, INK) + circ(22, 0, 12, INK) + circ(-22, 0, 4, GREY) + circ(22, 0, 4, GREY), x, y, s)
def peg(x, y, rot=0): return sc(rect(-8, -26, 16, 52, WOOD, 3) + thin(0, -26, 0, 4, INK, 3), x, y, 1, rot)
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def clock(x, y, r, frac):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)
def sun(x, y, r=40): return circ(x, y, r, '#f6c744') + ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)])
def tallyrows(x, y, n, w, rh=34, marks=None):
    b = ''
    for i in range(n): b += thin(x, y + (i + 1) * rh, x + w, y + (i + 1) * rh, '#9fc3de', 2)
    return b
def star(cx, cy, r, f=YEL):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36); rr = r if k % 2 == 0 else r * .45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, f)
def cup(cx, cy, w=70, h=80, f=STEEL): return f'<path class="o" d="M{cx-w/2},{cy-h/2} L{cx-w*.38},{cy+h/2} L{cx+w*.38},{cy+h/2} L{cx+w/2},{cy-h/2}Z" fill="{f}"/>' + f'<ellipse class="o" cx="{cx}" cy="{cy-h/2}" rx="{w/2}" ry="9" fill="#e6e9ef"/>'
def pencil(x, y, L=120, rot=0): return sc(rect(0, -7, L, 14, YEL, 3) + poly([(L, -7), (L + 22, 0), (L, 7)], '#f2d3a4') + rect(-14, -7, 14, 14, PINK, 3), x, y, 1, rot)

# ---------- brain-habits ----------
U = 'sci.mind.brain-habits.L4'
put(U, 'setup.e2.0', ground(450) + paper(90, 150, 290, 270) + star(160, 230, 22) + star(240, 300, 22) + star(150, 350, 22) + star(310, 220, 22)
    + paper(450, 150, 270, 270) + star(585, 285, 100) + T(235, 475, 'small stars', 's') + T(585, 475, 'one big star', 's') + pencil(120, 530, 150))

# ---------- speed ----------
U = 'sci.motion.speed.L4'
ang = math.degrees(math.atan(155 / 570))
put(U, 'setup.e1.0', ground(470, '#e8e1cf') + ''.join(thin(i * 100, 470, i * 100 - 40, 600, '#b9b09a', 2) for i in range(10))
    + rect(50, 400, 170, 70, '#4aa3df', 4) + rect(60, 350, 160, 50, '#e8593b', 4) + rect(70, 310, 150, 40, '#f6c744', 4)
    + sc(rect(0, 0, 600, 16, WOOD, 3), 60, 300, 1, ang)
    + thin(185, 322, 215, 346, RED, 6) + T(240, 290, 'start line', 's')
    + sc(car(0, 0, 1), 160, 296, .8, ang) + ruler(520, 540, 200, 20) + T(620, 592, '5 to 8 cm high', 's'))

# ---------- cause-and-effect ----------
U = 'sci.order-chaos.cause-and-effect.L4'
def twochairs(): return ground(470) + chair(50, 470, 1.2) + chair(690, 470, 1.2).replace('scale(1.2)', 'scale(-1.2 1.2)') .replace('translate(690', 'translate(750')
chairs = ground(470) + sc(rect(0, -110, 16, 110, WOOD, 3) + rect(0, -60, 100, 14, WOOD, 3) + thin(10, -46, 10, 0, INK, 7) + thin(90, -46, 90, 0, INK, 7), 40, 470) \
    + sc(rect(-16, -110, 16, 110, WOOD, 3) + rect(-100, -60, 100, 14, WOOD, 3) + thin(-10, -46, -10, 0, INK, 7) + thin(-90, -46, -90, 0, INK, 7), 760, 470)
def straw(x, y, L=90, f=RED): return rect(x, y - 8, L, 16, f, 8)
put(U, 'setup.e2.0', chairs + thin(56, 345, 744, 345, INK, 3) + straw(330, 345) + T(375, 300, 'straw', 's') + T(400, 540, 'pull the string tight', 's')
    + circ(58, 345, 7, '#fff') + circ(742, 345, 7, '#fff'))
put(U, 'setup.e2.1', chairs + thin(56, 345, 744, 345, INK, 3) + balloon(330, 380, 70, 50) + straw(290, 345, 120, '#f6c744') + peg(405, 384, 90) + T(330, 260, 'balloon taped to straw', 's') + T(430, 440, 'peg', 's', 'start')
    + rect(250, 340, 20, 12, '#fff', 2) + rect(340, 340, 20, 12, '#fff', 2))
put(U, 'setup.e2.2', chairs + thin(56, 345, 744, 345, INK, 3) + balloon(520, 390, 52, 36) + straw(500, 345, 90, '#f6c744') + arrow(600, 300, 660, 300)
    + sc(rect(0, 0, 640, 24, '#f6c744', 3) + ''.join(thin(i * 20, 0, i * 20, 14 if i % 5 == 0 else 8, INK, 2) for i in range(33)), 80, 500) + T(400, 575, 'measure the run', 's'))
def towel(x, y, w, h, f='#7fc4d8'):
    return rect(x, y, w, h, f, 10) + ''.join(thin(x + 14, y + 16 + k * (h - 32) / 3, x + w - 14, y + 16 + k * (h - 32) / 3, '#fff', 3) for k in range(4))
def tray(x, y, w, h): return rect(x, y, w, h, '#c9ced8', 10)
def tablet(f='#e9d3a4'): return rect(-10, 380, 820, 240, f, 0)

# ---------- chance ----------
U = 'sci.order-chaos.chance.L4'
put(U, 'setup.e1.0', ground(300) + tray(150, 290, 500, 220) + towel(175, 310, 450, 180)
    + sc(path('M-34,0 Q-34,-40 0,-40 Q34,-40 34,0 Z', '#e8593b') + el(0, 0, 34, 9, '#f4a6a0'), 400, 410) + T(400, 560, 'cap: open side up', 's') + T(400, 100, 'towel in a tray', 't'))
rows = ''.join(thin(130, 150 + k * 32, 670, 150 + k * 32, '#9fc3de', 2) for k in range(10))
def tallymarks(x, y, n): return ''.join(thin(x + i * 12, y - 10, x + i * 12, y + 10, INK, 3) for i in range(min(n, 4))) + (thin(x - 4, y + 8, x + 40, y - 8, INK, 3) if n >= 5 else '')
put(U, 'setup.e1.2', paper(100, 60, 600, 490) + rows + ''.join(tallymarks(150, 134 + k * 32, 5) if k < 3 else '' for k in range(10)) + ''.join(thin(130 + 0, 118 + k * 32, 670, 118 + k * 32, '#9fc3de', 2) for k in range(1))
    + ''.join(T(640, 140 + k * 32, '?', 's') for k in range(2)) + T(560, 140, '_ / 10', 's') + T(560, 172, '_ / 20', 's') + T(400, 580, 'tally, then a fraction', 's'))
put(U, 'setup.e2.0', ground(380) + cup(180, 300, 110, 130) + die(165, 215, 4, 40).replace('<rect', '<rect', 1) + die(205, 225, 6, 40)
    + towel(300, 330, 200, 140) + paper(540, 150, 220, 340) + grid(540, 150, 220, 340, 2, 6, '#9fc3de') + ''.join(T(595 + (k % 2) * 110, 188 + (k // 2) * 56, str(2 + k), 's') for k in range(11)) + T(180, 400, 'cup + 2 dice', 's'))
put(U, 'setup.e2.2', T(400, 50, 'sum of two dice', 't') + paper(150, 80, 500, 500) + ''.join(
    rect(190 + (c) * 70, 120 + r * 70, 70, 70, (YEL if r + c + 2 == 7 else WHITE), 0) + T(225 + c * 70, 163 + r * 70, str(r + c + 2), 's') for r in range(6) for c in range(6)))

# ---------- entropy ----------
U = 'sci.order-chaos.entropy.L4'
put(U, 'setup.e1.0', ground(400) + ''.join(paper(60 + k * 118, 230, 100, 100) + T(110 + k * 118, 285, str(k + 1), 't') + coin(110 + k * 118, 330, 24) for k in range(6)) + T(400, 150, 'coin heads up on each square', 't'))
put(U, 'setup.e1.2', paper(80, 60, 640, 480) + grid(110, 90, 580, 400, 12, 8, '#9fc3de') + thin(110, 90, 110, 490, INK, 4) + thin(110, 490, 690, 490, INK, 4)
    + ''.join(T(92, 495 - k * 50 + 0, str(k), 's', 'end') for k in (0, 2, 4, 6)).replace('495 - 0', '495')
    + '<polyline points="' + ' '.join(f'{110 + i * 58},{490 - h * 50}' for i, h in enumerate([6, 4, 5, 3, 4, 3, 2, 4, 3, 3, 4])) + '" fill="none" stroke="#e8593b" stroke-width="6" stroke-linejoin="round"/>'
    + T(400, 580, 'heads after each roll', 's') + T(100, 84, 'heads', 's', 'start'))
def drop_(x, y, s=1, f='#2f6fd0'): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
put(U, 'setup.e2.0', ground(430) + tumbler(150, 220, 200, 210, .75, '#cfeaf7') + tumbler(450, 220, 200, 210, .75, '#f9c9a8') + T(250, 190, 'cool', 't') + T(550, 190, 'warm', 't') + T(400, 520, 'same level in both', 's'))
def dropper(x, y, s=1): return sc(rect(-9, -160, 18, 60, '#e8593b', 8) + rect(-6, -100, 12, 90, '#eaf6fb', 3) + poly([(-6, -10), (6, -10), (0, 14)], '#eaf6fb'), x, y, s)
put(U, 'setup.e2.1', ground(480) + tumbler(250, 280, 300, 200, .8, '#cfeaf7') + dropper(400, 230, 1.2) + drop_(400, 290, .7) + T(400, 560, 'one drop in the middle, no stirring', 's'))
def tum2(x, y, k, lab):
    b = tumbler(x, y, 100, 120, .8, '#cfeaf7')
    if k == 0: b += thin(x + 50, y + 40, x + 50, y + 100, '#2f6fd0', 5)
    if k == 1: b += el(x + 50, y + 70, 28, 28, '#4a8fe0') .replace('class="o"', 'class="n"').replace(' class="n"', ' opacity=".6"')
    if k == 2: b += f'<path d="M{x+6},{y+30} L{x+14},{y+120} L{x+86},{y+120} L{x+94},{y+30}Z" fill="#7ab4ee" opacity=".7"/>'
    return b
put(U, 'setup.e2.2', ''.join(tum2(40 + c * 245, 100 + r * 220, c, '') for c in range(3) for r in range(2))
    + T(90, 80, 'start', 's') + T(335, 80, 'later', 's') + T(580, 80, 'next morning', 's') + T(400, 590, 'cool (top) and warm (bottom)', 's').replace('590', '580'))

# ---------- order-and-chaos ----------
U = 'sci.order-chaos.order-and-chaos.L4'
def sectors(cx, cy, r, n=8):
    b = ''
    for k in range(n):
        a = math.radians(k * 360 / n + 22.5); b += thin(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), '#9fc3de', 2)
    return b
def topview(cx, cy, mk=False):
    b = circ(cx, cy, 170, '#f2e4c4').replace('class="o"', 'class="o" style="stroke-width:3;stroke-dasharray:8 7"') + sectors(cx, cy, 185)
    b += circ(cx, cy, 112, '#7fc4d8') + circ(cx, cy, 80, '#c9ced8') + circ(cx, cy, 48, '#e6e9ef').replace('class="o"', 'class="o" style="stroke-width:2"')
    return b
put(U, 'setup.e1.0', paper(110, 100, 580, 420) + topview(400, 310) + T(400, 85, 'paper in 8 sectors', 's') + T(400, 560, 'kadai upside down, towel ring round it', 's'))
put(U, 'setup.e1.1', paper(110, 100, 580, 420) + topview(400, 310) + marble(400, 310, 14, '#e8593b') + path('M400,310 L525,255 A135,135 0 0 1 534,300Z', YEL, extra='opacity=".7"')
    + T(400, 85, 'marble on the very top', 's') + T(400, 560, 'mark the sector it leaves by', 's'))
put(U, 'setup.e1.2', ground(480) + towel(120, 450, 560, 110) + path('M190,180 A210,210 0 0 0 610,180Z', STEEL) + ''.join(marble(x, y - 14, 13, c) for x, y, c in ((222, 292, YEL), (278, 340, GREEN), (326, 372, BLUE)))
    + marble(400, 374, 14, '#e8593b')
    + T(400, 150, 'let go from low, middle, high', 's') + T(150, 250, 'high', 's') + T(210, 360, 'middle', 's', 'end').replace('210', '232') + T(280, 405, 'low', 's'))
put(U, 'setup.e1.3', paper(50, 70, 340, 470) + paper(410, 70, 340, 470) + T(220, 110, 'dome: sector', 't') + T(580, 110, 'bowl', 't')
    + ''.join(thin(50, 130 + k * 51, 390, 130 + k * 51, '#9fc3de', 2) + T(90, 168 + k * 51 - 12, str(k + 1), 's') for k in range(8)) + ''.join(tallymarks(150, 143 + k * 51, [3, 1, 4, 2, 0, 5, 2, 1][k]) for k in range(8))
    + thin(580, 130, 580, 540, '#9fc3de', 2) + thin(410, 190, 750, 190, '#9fc3de', 2) + T(495, 168, 'yes', 's') + T(665, 168, 'no', 's') + tallymarks(470, 225, 4) + tallymarks(640, 225, 2) + T(580, 250, 'stays at the bottom?', 's'))
def bean(x, y, rot=0): return el(x, y, 26, 16, '#a0522d', rot) + thin(x - 12, y, x + 12, y, '#6b3410', 2) .replace(f'x1="{x-12}"', f'x1="{x-12}"') if False else el(x, y, 26, 16, '#a0522d', rot)
def rice(x0, y0, w, h, seed=3):
    import random
    r = random.Random(seed); b = ''
    for _ in range(int(w * h / 260)):
        b += f'<ellipse cx="{x0 + r.random() * w:.0f}" cy="{y0 + r.random() * h:.0f}" rx="7" ry="3.5" fill="#fffaf0" stroke="#bdb59f" stroke-width="1.5" transform="rotate({r.randint(0, 180)} {x0 + r.random() * w:.0f} {y0 + r.random() * h:.0f})"/>'
    return b
def rice_clip(x0, y0, w, h, seed=3):
    import random
    r = random.Random(seed); b = ''
    for _ in range(int(w * h / 220)):
        cx, cy = x0 + 10 + r.random() * (w - 20), y0 + 6 + r.random() * (h - 12)
        b += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="7" ry="3.5" fill="#fffaf0" stroke="#bdb59f" stroke-width="1.5" transform="rotate({r.randint(0, 180)} {cx:.0f} {cy:.0f})"/>'
    return b
U = 'sci.order-chaos.order-and-chaos.L4'
JX, JY, JW, JH = 270, 120, 260, 400
put(U, 'setup.e2.0', ground(520) + jar(JX, JY, JW, JH, rect(JX + 6, JY + 130, JW - 12, JH - 136, '#f3ead0', 8) + rice_clip(JX + 6, JY + 130, JW - 12, 250 - 10) + ''.join(bean(JX + 40 + k * 60, JY + JH - 30, k * 12 - 20) for k in range(4))) 
    + dashed([(JX + JW + 30, JY + 130), (JX + JW + 30, JY + 380)], INK, 3) + T(JX + JW + 40, JY + 255, '5 cm', 's', 'start') + T(180, 300, 'beans at', 's') + T(180, 328, 'the bottom', 's') + T(400, 580, 'rice poured over, lid taped', 's'))
put(U, 'setup.e2.2', ground(520) + jar(JX, JY, JW, JH, rect(JX + 6, JY + 130, JW - 12, JH - 136, '#f3ead0', 8) + rice_clip(JX + 6, JY + 138, JW - 12, 250) + ''.join(bean(JX + 40 + k * 60, JY + 150 + (k % 2) * 6, k * 12 - 20) for k in range(4)))
    + T(400, 580, 'beans came up to the top', 's'))
put(U, 'setup.e2.3', ground(520) + jar(JX, JY, JW, JH, rect(JX + 6, JY + 130, JW - 12, JH - 136, '#f3ead0', 8) + rice_clip(JX + 6, JY + 175, JW - 12, 210) + ''.join(bean(JX + 40 + k * 60, JY + 150 + (k % 2) * 6, k * 12 - 20) for k in range(4)))
    + T(400, 90, '?', 't').replace('class="t"', 'class="t" style="font-size:64px"') + T(400, 580, 'beans start on top. Do they stay?', 's'))

# ---------- zero-sum ----------
U = 'sci.order-chaos.zero-sum.L4'
put(U, 'setup.e1.2', paper(60, 70, 680, 460) + ''.join(thin(60 + k * 170 + 0, 110, 60 + k * 170, 530, '#9fc3de', 2) for k in (1, 2, 3)) + ''.join(T(145 + k * 170, 100, h, 's') for k, h in enumerate(['A', 'B', 'A + B', 'sum']) if False)
    + T(145, 102, 'A pile', 's') + T(315, 102, 'B pile', 's') + T(485, 102, 'A + B', 's') + T(655, 102, 'total', 's') + ''.join(thin(60, 125 + k * 56, 740, 125 + k * 56, '#9fc3de', 2) for k in range(7))
    + ''.join(T(145 + c * 170, 165 + r * 56, str(v), 's') for r, row in enumerate([(7, 5, 12), (9, 3, 12), (4, 8, 12)]) for c, v in enumerate(row))
    + ''.join(T(655, 165 + r * 56, '12', 's') for r in range(3)) + circ(655, 300, 1, 'none').replace('class="o"', 'class="n"')
    + f'<rect x="590" y="105" width="130" height="415" rx="40" fill="none" stroke="{RED}" stroke-width="5"/>')

# ---------- landforms ----------
U = 'sci.planet-earth.landforms.L4'
edge = 'M110,150 C150,120 190,190 230,150 C270,110 290,200 340,170 C380,140 400,215 450,180 C500,145 520,230 570,195 C610,170 640,200 690,170'
put(U, 'setup.e1.3', paper(60, 80, 680, 190, '#f2e4c4') .replace('rx="4"', 'rx="4"') + path(edge, 'none', 5, RED) + f'<path d="{edge}" fill="none" stroke="#7a1f0e" stroke-width="2" stroke-dasharray="1 7" stroke-linecap="round"/>'
    + thin(110, 150, 110, 120, INK, 3) + thin(690, 170, 690, 140, INK, 3)
    + path('M110,350 C150,325 190,385 230,350 C270,320 290,385 340,360 C380,335 400,390 450,365 C500,340 520,400 570,375 C610,355 640,375 690,360', 'none', 5, '#2f6fd0') + T(400, 320, 'thread laid in every bend', 's')
    + thin(110, 470, 690, 470, '#2f6fd0', 5) + circ(110, 470, 6, '#fff') + circ(690, 470, 6, '#fff') + ruler(80, 520, 640, 20) + T(400, 440, 'straightened beside the ruler', 's'))

# ---------- rocks ----------
U = 'sci.planet-earth.rocks.L4'
def leafprint(cx, cy, s=1, f='#e9c88a'):
    b = el(cx, cy, 52 * s, 30 * s, f, -25) + thin(cx - 46 * s, cy + 22 * s, cx + 46 * s, cy - 22 * s, '#a07840', 3)
    for k in (-24, -8, 8, 24): b += thin(cx + k * s * .9, cy - k * s * .5, cx + k * s * .9 + 14 * s, cy - k * s * .5 - 22 * s, '#a07840', 2) + thin(cx + k * s * .9, cy - k * s * .5, cx + k * s * .9 - 14 * s, cy - k * s * .5 + 22 * s, '#a07840', 2)
    return b
def plate(cx, cy, r=130): return circ(cx, cy, r, STEEL) + circ(cx, cy, r * .78, '#e6e9ef')
put(U, 'setup.e1.0', ground(480) + plate(230, 320) + circ(230, 320, 95, '#e9c88a') + sc(el(0, 0, 55, 30, '#7ab648', -25) + thin(-48, 22, 48, -22, '#4d8a2a', 3), 230, 310)
    + arrow(300, 200, 480, 200) + plate(590, 320, 120) + circ(590, 320, 88, '#e9c88a') + leafprint(590, 320, 1.1) + T(230, 510, 'press the leaf', 's') + T(590, 510, 'lift it off: a print', 's') + T(400, 90, 'same leaf, three rounds', 't').replace('t"', 't"'))
def printplate(cx, cy, mode):
    b = plate(cx, cy, 110) + circ(cx, cy, 78, '#e9c88a') + leafprint(cx, cy, .9)
    if mode == 'A': b += circ(cx, cy, 78, '#fff').replace('fill="#fff"', 'fill="#fffaf0" opacity=".85"')
    if mode == 'C': b += ''.join(drop_(cx - 40 + k * 40, cy - 90 + (k % 2) * 20, .6) for k in range(3))
    return b
put(U, 'setup.e1.1', ground(500) + printplate(150, 330, 'A') + printplate(400, 330, 'B') + printplate(650, 330, 'C') + T(150, 140, 'A: covered', 't') + T(400, 140, 'B: left open', 't') + T(650, 140, 'C: water drops', 't') + T(150, 490, 'flour + dough', 's') + T(650, 490, 'sprinkled 3 times', 's'))
def torch(x, y, rot=0): return sc(rect(-70, -20, 110, 40, '#e8593b', 8) + rect(40, -30, 36, 60, '#f6c744', 6), x, y, 1, rot)
put(U, 'setup.e1.2', ground(470) + rect(170, 440, 470, 28, STEEL, 6) + rect(190, 400, 430, 44, '#e9c88a', 6)
    + poly([(150, 385), (620, 400), (620, 330)], '#fff3b0').replace('<polygon', '<polygon opacity=".6" ') + torch(90, 385)
    + ''.join(poly([(250 + k * 70, 400), (270 + k * 70, 372), (290 + k * 70, 400)], '#e9c88a') + poly([(290 + k * 70, 400), (330 + k * 70, 400), (290 + k * 70, 376)], '#a07840') for k in range(5))
    + T(400, 180, 'torch along the print from the side', 's') + T(400, 540, 'ridges throw shadows: look at the veins', 's'))

# ---------- structure of earth ----------
U = 'sci.planet-earth.structure-of-earth.L4'
def spoon(x, y, rot=0): return sc(el(0, 0, 26, 16, STEEL) + rect(24, -5, 90, 10, STEEL, 4), x, y, 1, rot)
put(U, 'setup.e1.0', ground(400) + rect(60, 360, 680, 190, '#c9ced8', 14) + bowl(260, 440, 140, 90, STEEL) + path('M125,440 Q260,425 395,440 Q260,470 125,440Z', '#fffaf0').replace('class="o"', 'class="o" style="stroke-width:3"') + spoon(250, 428, -8)
    + cup(520, 440, 90, 110, '#e6e9ef') + path('M478,425 L562,425 L555,490 L485,490Z', '#fffaf0') + cup(660, 460, 60, 70, '#e6e9ef') + path('M636,450 L684,450 L680,490 L640,490Z', '#9fd3f0')
    + T(520, 345, 'cornflour', 's') + T(660, 400, 'water', 's') + T(260, 340, 'cornflour + water', 's'))
put(U, 'setup.e1.3', ground(420) + bowl(300, 340, 170, 100, STEEL) + coin(300, 340, 26) + circ(300, 330, 5, '#fff').replace('<circle class="o"', '<circle style="display:none" class="o"')
    + clock(600, 250, 80, .75) + T(600, 370, 'time to sink', 's') + T(300, 500, 'coin on the mix', 's'))
put(U, 'setup.e2.0', ground(430) + ''.join(rect(40 + k * 190, 270, 150, 160, '#eaf6fb', 12) + rect(36 + k * 190, 250, 158, 28, ['#e8593b', '#4aa3df', '#7ab648', '#f6c744'][k], 6) + rect(90 + k * 190, 240, 50, 20, '#fff', 3).replace('class="o"', 'class="o" style="stroke-width:2" opacity=".85"') + T(115 + k * 190, 360, 'ABCD'[k], 't') for k in range(4))
    + T(400, 150, 'four tubs, lids taped shut', 't') + T(400, 520, 'label A, B, C, D', 's'))

# ---------- volcanoes ----------
U = 'sci.planet-earth.volcanoes-and-earthquakes.L4'
def shoebox(x, y, w=300, h=140, tied=True):
    b = rect(x, y, w, h, '#d9a066', 6) + rect(x - 8, y - 14, w + 16, 30, '#c58a4e', 6)
    if tied: b += thin(x + w * .35, y - 14, x + w * .35, y + h, '#fff', 8) + thin(x + w * .65, y - 14, x + w * .65, y + h, '#fff', 8)
    return b
def bands(x, y, n=2): return ''.join(el(x + k * 38, y, 26, 11, '#f4a6b8') + el(x + k * 38, y, 14, 4, '#fff6e0') for k in range(n))
put(U, 'setup.e1.0', ground(400) + shoebox(200, 250) + thin(500, 330, 590, 330, INK, 5) + bands(560, 330, 2).replace('x', 'x') + circ(500, 330, 6, '#fff') + T(400, 190, 'box tied with string', 's') + T(580, 380, 'rubber-band chain', 's')
    + T(330, 450, 'packet inside', 's').replace('450', '430'))
put(U, 'setup.e1.1', ground(330, '#c9d6ef').replace('class="o"', 'class="o"') + ground(330, '#c9d6ef') + ''.join(thin(40, 340 + k * 40, 760, 340 + k * 40, '#a6b7d9', 2) for k in range(6)) + shoebox(110, 270, 260, 110, False) + ruler(50, 440, 700, 20).replace('<rect', '<rect', 1)
    + ''.join(T(50 + k * 100, 500, str(k * 5), 's') for k in range(0, 8)) + T(110, 540, 'front at 0', 's').replace('110', '120') + thin(110, 380, 110, 440, RED, 4) + T(400, 150, 'bedsheet on the floor, tape beside it', 's'))
put(U, 'setup.e1.3', ground(330, '#c9d6ef') + shoebox(300, 250, 260, 110, False) + ruler(50, 410, 700, 20) + ''.join(T(50 + k * 100, 470, str(k * 5), 's') for k in range(8)) + thin(300, 360, 300, 410, RED, 4) + arrow(110, 300, 260, 300)
    + paper(560, 40, 200, 170, WHITE) + T(620, 75, 'count', 's') + T(710, 75, 'place', 's') + thin(560, 90, 760, 90, '#9fc3de', 2) + thin(665, 40, 665, 210, '#9fc3de', 2)
    + T(620, 125, '1', 's') + T(710, 125, '15', 's') + T(620, 165, '2', 's') + T(710, 165, '20', 's') + T(300, 120, 'box moved: write the place', 's'))
def straw2(x, y, f=RED): return sc(rect(-5, -150, 10, 190, f, 3), x, y, 1, 10)
put(U, 'setup.e2.0', ground(450) + tumbler(120, 230, 220, 220, .5, '#9fd3f0') + tumbler(460, 230, 220, 220, .5, '#fff3d0') + straw2(240, 400) + straw2(580, 400, GREEN) + T(230, 190, 'water', 't') + T(570, 190, 'thick batter', 't') + T(400, 540, 'half full, a straw in each', 's'))
put(U, 'setup.e2.2', ground(420) + rect(70, 410, 300, 20, STEEL, 6) + rect(430, 410, 300, 20, STEEL, 6) + path('M80,410 Q220,390 360,410Z', '#7fc4ec') + path('M520,410 Q580,320 640,410Z', '#fff3d0')
    + thin(80, 470, 360, 470, INK, 4) + thin(80, 460, 80, 480, INK, 3) + thin(360, 460, 360, 480, INK, 3) + thin(520, 470, 640, 470, INK, 4) + thin(520, 460, 520, 480, INK, 3) + thin(640, 460, 640, 480, INK, 3)
    + T(220, 530, 'wide, flat', 's') + T(580, 530, 'narrow, tall', 's') + T(220, 360, 'water', 't') + T(580, 270, 'batter', 't'))

# ---------- inside plants ----------
U = 'sci.plants.inside-plants.L4'
def leafshape(cx, cy, rot=0, s=1, f='#5fae4a'): return sc(el(0, 0, 70, 38, f) + thin(-62, 0, 62, 0, '#2f6b24', 3) + ''.join(thin(k * 14, 0, k * 14 + 12, -16, '#2f6b24', 2) + thin(k * 14, 0, k * 14 + 12, 16, '#2f6b24', 2) for k in range(-3, 3)), cx, cy, s, rot)
def tag(x, y, t, rot=0): return sc(rect(-62, -17, 124, 34, '#fff', 4) + T(0, 7, t, 's'), x, y, 1, rot)
put(U, 'setup.e1.0', ground(0, '#e9d3a4') + ''.join(leafshape(200 + (k % 2) * 400, 170 + (k // 2) * 230, [-10, 8, 6, -8][k], 1.6) + tag(200 + (k % 2) * 400, 260 + (k // 2) * 230, ['bare', 'top', 'underside', 'both'][k]) for k in range(4)))
CH = lambda x, f: sc(rect(0, -110, 16, 110, WOOD, 3) + rect(0, -60, 100, 14, WOOD, 3) + thin(10, -46, 10, 0, INK, 7) + thin(90, -46, 90, 0, INK, 7), x, 530, 1.5).replace('scale(1.5)', f'scale({1.5*f} 1.5)')
put(U, 'setup.e1.2', ground(530) + CH(30, 1) + CH(770, -1) + thin(48, 368, 752, 368, INK, 4) + ''.join(thin(190 + k * 140, 368, 190 + k * 140, 395, INK, 3) + leafshape(190 + k * 140, 445, 90, .8) + tag(190 + k * 140, 505, ['bare', 'top', 'under', 'both'][k]) for k in range(4)) + T(400, 150, 'thread between two chairs', 't') + T(400, 210, 'away from direct sun', 's'))
tbl = paper(60, 70, 680, 470) + ''.join(thin(60, 130 + k * 82, 740, 130 + k * 82, '#9fc3de', 2) for k in range(5)) + ''.join(thin(200 + k * 135, 70, 200 + k * 135, 540, '#9fc3de', 2) for k in range(5))
put(U, 'setup.e1.3', tbl + ''.join(T(130 + 0, 182 + r * 82, 'day ' + str(r + 1), 's') for r in range(4)) + ''.join(T(267 + c * 135, 108, h, 's') for c, h in enumerate(['bare', 'top', 'under', 'both']))
    + ''.join(T(267 + c * 135, 182, '3', 't') for c in range(4))
    + '')

# ---------- plant senses ----------
U = 'sci.plants.plant-senses.L4'
def moong(x, y, rot=0): return el(x, y, 9, 6, '#6fa84a', rot)
put(U, 'setup.e1.0', ground(430) + bowl(400, 330, 200, 130, STEEL, '#9fd3f0') + ''.join(moong(300 + (k * 37) % 200, 322 + (k * 11) % 20, k * 40) for k in range(24)) + f'<ellipse cx="400" cy="330" rx="200" ry="30" fill="none"/>'
    + sc(f'<path d="M0,0 A40,40 0 1 0 40,40 A30,30 0 1 1 0,0Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>', 640, 90, 1.3) + T(400, 520, 'moong soaking in water overnight', 's') + T(400, 120, 'Day 1, evening', 't'))
def sproutcup(cx, cy, n=5, lean=0):
    b = f'<path class="o" d="M{cx-45},{cy-50} L{cx-35},{cy+40} L{cx+35},{cy+40} L{cx+45},{cy-50}Z" fill="#eaf6fb"/>' + f'<path d="M{cx-42},{cy-30} L{cx-34},{cy+36} L{cx+34},{cy+36} L{cx+42},{cy-30}Z" fill="#f3ead0"/>'
    for k in range(n): b += thin(cx - 28 + k * 14, cy - 28, cx - 28 + k * 14 + lean, cy - 70 - (k % 2) * 10, '#f2f2d0', 5) + circ(cx - 28 + k * 14 + lean, cy - 72 - (k % 2) * 10, 5, '#6fa84a')
    return b
put(U, 'setup.e1.1', rect(40, 90, 720, 440, '#3a3550', 12) + ''.join(sproutcup(170 + k * 230, 400, 5, 0) for k in range(3)) + rect(90, 160, 620, 28, '#c9ced8', 6) + T(400, 130, 'plate on top: dark cupboard', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3a3550"') + T(400, 570, '3 cups, days 2 to 4', 's'))
def cbox(cx, cy, film, lab):
    return rect(cx - 90, cy - 70, 180, 140, '#d9a066', 8) + rect(cx - 40, cy - 30, 80, 50, film, 4) + T(cx, cy + 105, lab, 's')
put(U, 'setup.e1.2', ground(430) + cbox(140, 300, '#e8593b', 'red film') .replace('class="o" x="100"', 'class="o" x="100"') + cbox(400, 300, '#4aa3df', 'blue film') + cbox(660, 300, '#eaf6fb', 'clear plastic') + T(400, 120, 'a window cut in each box', 't'))
put(U, 'setup.e1.3', rect(0, 0, 800, 380, '#bfe3f5', 0).replace('class="o"', 'class="n"') + sun(660, 90) + rect(0, 380, 800, 30, '#c9b17a', 0) + rect(0, 410, 800, 190, '#7a5a3a', 0).replace('class="o"', 'class="n"')
    + ''.join(rect(90 + k * 230, 270, 180, 110, '#d9a066', 8) + rect(190 + k * 230, 300, 70, 50, ['#e8593b', '#4aa3df', '#eaf6fb'][k], 4) + T(180 + k * 230, 450, ['red', 'blue', 'clear'][k], 's') for k in range(3)) + T(300, 200, 'windows face the light', 's').replace('300', '400'))

# ---------- pollination ----------
U = 'sci.seeds-and-life-cycles.pollination.L4'
def tapes(x0, y0, cols, rows, dx=62, dy=90, w=48, h=26, f='#e8f4fb'): return ''.join(rect(x0 + c * dx, y0 + r * dy, w, h, f, 3) for r in range(rows) for c in range(cols))
put(U, 'setup.e1.0', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + paper(60, 80, 680, 440) + tapes(92, 190, 8, 2, 72, 130, 56, 30) + ''.join(rect(90 + k * 80 - 0, 180, 10, 50, '#fff', 0).replace('class="o"', 'class="n"') for k in range(0)) + T(400, 140, '2 rows of 8 tape pieces, sticky side up', 's') + T(400, 490, 'stigmas of 16 flowers', 's')
    + ''.join(T(131 + c * 80, 175 if False else 262 + 0, '', 's') for c in range(0)))
def cotton(x, y, rot=0, tip='#fff6e0'): return sc(rect(0, -4, 140, 8, '#f2e4c4', 3) + el(0, 0, 18, 12, tip), x, y, 1, rot)
put(U, 'setup.e1.1', ground(500) + sc(path('M-80,0 L-70,-60 L70,-60 L80,0Z', STEEL) + el(0, 0, 80, 14, '#f6c744') + el(0, -6, 50, 8, '#f2a516'), 330, 380, 1.1) + cotton(300, 270, 70, '#f6c744') + T(330, 450, 'bottle cap = anther', 's') + T(560, 200, 'bee A', 't')
    + T(560, 240, 'cotton bud + haldi', 's') + T(330, 550, 'dip once', 's'))
put(U, 'setup.e1.2', paper(60, 80, 680, 440) + tapes(92, 300, 8, 1, 72, 0, 56, 30) + ''.join(f'<ellipse cx="{120 + c * 72}" cy="315" rx="{22 - c * 1.8:.1f}" ry="9" fill="#f2a516" opacity="{1 - c * .11:.2f}"/>' + T(120 + c * 72, 365, str(c + 1), 's') for c in range(8))
    + cotton(110, 200, 28, '#f6c744') + arrow(230, 150, 400, 150) + T(400, 120, 'one dab each, in order', 's') + T(400, 440, 'yellow gets lighter along the row', 's'))
put(U, 'setup.e2.0', paper(60, 80, 680, 440) + ''.join(tapes(220, 130 + r * 100, 6, 1, 78, 0, 60, 30) + T(130, 152 + r * 100, 'bee ' + 'ABCD'[r], 't') for r in range(4)) + '')
def toolbox(): pass
put(U, 'setup.e2.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + cotton(80, 230, 0, '#fff6e0') + T(170, 290, 'cotton', 's') + sc(el(0, 0, 40, 28, STEEL) + rect(34, -7, 120, 14, STEEL, 5), 480, 230) + T(560, 290, 'spoon', 's')
    + sc(rect(0, -9, 150, 18, '#f6c744', 6) + ''.join(thin(100 + k * 9, -9, 100 + k * 9, -26, '#ffffff', 3) for k in range(7)) + ''.join(thin(100 + k * 9, -9, 100 + k * 9, -26, INK, 1) for k in range(7)), 80, 410) + T(160, 470, 'toothbrush', 's')
    + sc(rect(0, -7, 170, 14, '#4aa3df', 7), 480, 410) + T(565, 470, 'straw', 's') + T(400, 100, 'four bees, four tools', 't'))

# ---------- seed dispersal ----------
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
def seeds(cx, cy, n, spread, seed=1):
    import random
    r = random.Random(seed); return ''.join(el(cx + r.uniform(-spread, spread), cy + r.uniform(-spread * .5, spread * .5), 8, 5, '#6b4a2a', r.randint(0, 180)) for _ in range(n))
put(U, 'setup.e1.3', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(80, 120, 640, 380, '#9fb8e8', 6) + ''.join(thin(80 + k * 80, 120, 80 + k * 80, 500, '#7d97cf', 2) for k in range(1, 8)) + thin(400, 300, 400, 330, RED, 5) + thin(385, 315, 415, 315, RED, 5)
    + seeds(400, 320, 26, 34) + T(400, 85, 'bedsheet, folded', 's') + T(400, 545, 'seeds stay in a small heap', 's'))
def clip(x, y, rot=0): return sc('<rect x="-14" y="-26" width="28" height="52" rx="14" fill="none" stroke="#8f8f98" stroke-width="5"/><rect x="-7" y="-14" width="14" height="40" rx="7" fill="none" stroke="#8f8f98" stroke-width="4"/>', x, y, 1, rot)
put(U, 'setup.e2.0', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(110, 120, 120, 330, '#fffaf0', 3) + thin(170, 120, 170, 260, INK, 4) + T(170, 90, 'cut half way down', 's')
    + rect(330, 250, 80, 200, '#fffaf0', 3) + poly([(330, 250), (250, 200), (250, 130), (330, 190)], '#fffaf0') + poly([(410, 250), (490, 200), (490, 130), (410, 190)], '#fffaf0') + thin(370, 250, 370, 300, INK, 3) + clip(370, 415) + T(370, 90, 'folded opposite ways', 's') + T(370, 500, 'clip at the foot', 's')
    + arrow(540, 290, 600, 290))
def crumple(cx, cy, r, seed=2):
    import random
    rr = random.Random(seed); pts = []
    for k in range(14):
        a = k * 2 * math.pi / 14; q = r * rr.uniform(.8, 1.1); pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    return poly(pts, '#fffaf0') + ''.join(thin(cx + rr.uniform(-r * .5, r * .5), cy + rr.uniform(-r * .5, r * .5), cx + rr.uniform(-r * .6, r * .6), cy + rr.uniform(-r * .6, r * .6), '#bdb59f', 2) for _ in range(9))
put(U, 'setup.e2.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(80, 260, 280, 60, '#fffaf0', 3) + clip(90, 290, 90) + arrow(380, 290, 460, 290) + crumple(580, 290, 90) + clip(580, 400, 0) + T(220, 220, 'second strip', 's') + T(580, 170, 'crumpled round the clip', 's') + T(580, 500, 'a ball', 's') + T(400, 80, 'no wings this time', 't'))

# ---------- birth of solar system ----------
U = 'sci.sky.birth-of-solar-system.L4'
put(U, 'setup.e1.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(60, 330, 680, 40, STEEL, 12) + ''.join(el(100 + (k * 23) % 600, 322 + (k % 3) * 3, 9, 6, '#fff3d0', (k * 40) % 180) for k in range(28)) + ruler(100, 410, 600, 24) + ''.join(T(100 + k * 120, 470, str(k * 5), 's') for k in range(6))
    + thin(100, 300, 100, 340, RED, 4) + thin(700, 300, 700, 340, RED, 4) + T(400, 280, 'about 25 cm, one piece deep', 's') + T(400, 160, 'puffed rice on a plate', 't') + T(400, 540, 'centimetres', 's'))

# ---------- other worlds ----------
U = 'sci.sky.other-worlds.L4'
def pencil_end(x, y): return poly([(x - 18, y), (x + 18, y), (x, y - 34)], '#f6c744')
def rl(x, y, L=560): return rect(x, y, L, 30, '#f6c744', 3) + ''.join(thin(x + i * L / 28, y, x + i * L / 28, y + (14 if i % 5 == 0 else 8), INK, 2) for i in range(29))
put(U, 'setup.e1.0', ground(440) + rl(120, 350) + rect(380, 380, 40, 60, '#f6c744', 3) + coin(176, 335, 20) + thin(120, 280, 400, 280, INK, 3) + thin(120, 270, 120, 290, INK, 3) + thin(400, 270, 400, 290, INK, 3) + T(260, 255, '12 cm', 's') + T(400, 500, 'pencil under the middle', 's') + T(400, 140, 'balance the empty ruler', 't'))
put(U, 'setup.e1.1', ground(440) + rl(120, 350) + rect(380, 380, 40, 60, '#f6c744', 3) + coin(176, 335, 20) + coin(560, 332, 20) + coin(560, 310, 20) + arrow(640, 250, 570, 250) + T(520, 290, 'stack', 's') + T(400, 140, 'slide the stack until level', 't') + T(400, 500, 'ruler level, flat', 's'))
put(U, 'setup.e1.2', thin(60, 70, 740, 70, GREY, 6) + thin(400, 70, 400, 250, INK, 3) + sc(rect(-280, -15, 560, 30, '#f6c744', 3) + ''.join(thin(i * 20 - 280, -15, i * 20 - 280, -2 if i % 5 else 0, INK, 2) for i in range(29)), 400, 250, 1, -1.5) + coin(155, 225, 22) + coin(430, 270, 22) + coin(430, 292, 22) + curve('M620,200 Q660,260 590,300').replace('class="o n"', 'class="o n" style="stroke-width:3"') + T(190, 330, 'one coin far out', 's') + T(540, 380, 'stack near the middle', 's') + T(400, 540, 'thread at the balance mark, turning gently', 's'))
put(U, 'setup.e2.0', ground(420) + coin(180, 320, 30) + circ(400, 320, 44, '#e8593b') + circ(400, 320, 30, '#e8593b') + rect(560, 295, 120, 8, '#e8593b', 0).replace('class="o"', 'class="n"') + circ(610, 320, 52, '#4aa3df') + ruler(100, 450, 600, 20) + T(180, 380, 'coin', 's') + T(400, 380, 'bottle cap', 's') + T(610, 395, 'lid', 's') + T(400, 120, 'three round things', 't') + T(400, 560, 'measure each width in cm', 's'))
put(U, 'setup.e2.1', paper(80, 70, 640, 460) + grid(130, 110, 540, 360, 15, 10) + circ(330, 290, 110, 'none').replace('fill="none"', 'fill="#fff3b0" fill-opacity=".6"').replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:5"') + ''.join(f'<path d="M{330+x},{290+y} l6,8 l12,-14" fill="none" stroke="{INK}" stroke-width="3"/>' for x, y in ((-30, -20), (10, 10), (-50, 40), (40, -50), (0, -70))) + T(400, 560, 'trace, then tick each square inside', 's'))
put(U, 'setup.e2.2', paper(70, 80, 660, 440) + ''.join(thin(70, 150 + k * 90, 730, 150 + k * 90, '#9fc3de', 2) for k in range(4)) + ''.join(thin(70 + k * 165, 80, 70 + k * 165, 520, '#9fc3de', 2) for k in range(1, 4)) + ''.join(T(152 + c * 165, 125, h, 's') for c, h in enumerate(['thing', 'width', 'squares', 'sq / (w x w)']))
    + ''.join(T(152, 205 + r * 90, n, 's') for r, n in enumerate(['coin', 'cap', 'lid'])) + f'<rect x="565" y="85" width="160" height="430" rx="20" fill="none" stroke="{RED}" stroke-width="5"/>' + ''.join(T(647, 205 + r * 90, '?', 't') for r in range(3)))

# ---------- stars and galaxies ----------
U = 'sci.sky.stars-and-galaxies.L4'
def torchfront(x, y, rot=0): return sc(rect(-60, -22, 110, 44, '#e8593b', 8) + rect(50, -30, 30, 60, '#f6c744', 6), x, y, 1, rot)
def beam(x1, y1, x2, ya, yb, o=.55): return f'<polygon points="{x1},{y1} {x2},{ya} {x2},{yb}" fill="#fff3b0" opacity="{o}"/>'
wallx = 640
put(U, 'setup.e1.0', rect(wallx, 60, 120, 400, '#e6e9ef', 0) + paper(660, 160, 100, 140) + ground(460) + torchfront(170, 340) + rect(100, 365, 150, 60, '#4aa3df', 4) + rect(120, 395, 140, 45, '#e8593b', 4).replace('<rect', '<rect', 1)
    + ''.join(thin(wallx - d, 480, wallx - d, 520, INK, 5) for d in (190, 380, 570)) + T(wallx - 190, 545, '50', 's') + T(wallx - 380, 545, '100', 's') + T(wallx - 570, 545, '150', 's') + T(400, 100, 'torch aimed at paper on the wall', 't') + T(400, 592, 'floor marks, cm from the wall', 's') + beam(250, 340, wallx, 270, 190, .5))
put(U, 'setup.e1.1', rect(0, 0, 800, 600, '#e6e9ef', 0) .replace('class="o"', 'class="n"') + paper(120, 60, 560, 480, '#f2f2f2').replace('class="o"', 'class="n"') + circ(400, 300, 160, '#fff3b0') + circ(400, 300, 160, 'none').replace('class="o"', 'class="n" stroke-dasharray="3 12" stroke="#1f2440" stroke-width="5"')
    + ''.join(dot(400 + 160 * math.cos(a), 300 + 160 * math.sin(a), 6, INK) for a in [k * math.pi / 5 for k in range(10)]) + ruler(240, 480, 320, 20) + T(400, 580, 'mark the edge where the light fades', 's') + T(400, 50, 'bright patch on the wall', 't'))
put(U, 'setup.e1.2', rect(0, 0, 800, 600, '#e6e9ef', 0).replace('class="o"', 'class="n"') + ''.join(circ(cx, 290, r, '#fff3b0').replace('class="o"', f'class="o" style="opacity:{op}"') + T(cx, 290 + r + 40, lab, 's') for cx, r, op, lab in ((130, 55, 1, '50 cm'), (380, 95, .75, '100 cm'), (645, 110, .5, '150 cm'))).replace('r="118"', 'r="118"') + T(400, 60, 'farther away: wider patch, dimmer', 't'))
put(U, 'setup.e1.3', ground(500) + torchfront(110, 320) + beam(190, 320, 600, 250, 390, .5) + torchfront(110, 430).replace('translate(110 430)', 'translate(430 440) rotate(0)').replace('rotate(0) scale(1)', 'rotate(0) scale(.8)') + rect(640, 120, 120, 380, '#e6e9ef', 0) + circ(700, 320, 66, '#fff3b0') + circ(700, 440, 40, '#fff3b0') + beam(520, 440, 640, 400, 480, .5) + T(200, 210, 'far, bright light', 's') + T(500, 530, 'near, dim light', 's') + T(400, 80, 'two lights, patches that look alike', 't'))
BIG = ((200, 200), (400, 330), (600, 200)); MED = ((160, 400), (300, 160), (500, 440), (640, 340), (300, 300), (520, 260)); SML = ((250, 450), (350, 220), (450, 170), (560, 380), (680, 450), (150, 300), (220, 280), (430, 260), (360, 410), (620, 150), (700, 260), (140, 160))
put(U, 'setup.e2.0', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(110, 110, 580, 400, '#d9a066', 10) + ''.join(circ(110 + x * .72 + 25, 110 + y * .72 + 55 - 20, 24, INK) for x, y in BIG) + ''.join(circ(110 + x * .72 + 25, 110 + y * .72 + 35, 13, INK) for x, y in MED) + ''.join(dot(110 + x * .72 + 25, 110 + y * .72 + 35, 5) for x, y in SML) + T(400, 80, 'lid: big, medium and small holes', 't') + T(400, 560, '3 big, 6 medium, 12 small', 's'))
put(U, 'setup.e2.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + rect(100, 220, 600, 260, '#d9a066', 10) + rect(80, 190, 640, 40, '#c58a4e', 8) + rect(260, 320, 250, 70, '#fffaf0', 14) + poly([(510, 335), (560, 320), (560, 390), (510, 375)], '#fff3b0') + T(400, 130, 'torch wrapped in white paper', 't') + T(400, 540, 'then lid on: light leaks only from the holes', 's'))

# ---------- sun, moon, stars ----------
U = 'sci.sky.sun-moon-stars.L4'
def yearbox(x, y, lab, red=(), lefts=0, cell=14):
    b = ''
    for r in range(18):
        for c in range(20):
            k = r * 20 + c
            if k < 360 or True:
                b += f'<rect x="{x + c * cell}" y="{y + r * cell}" width="{cell}" height="{cell}" fill="{"#e8593b" if k in red else "#fff"}" stroke="#9fc3de" stroke-width="1"/>'
    b += f'<rect x="{x}" y="{y}" width="{20 * cell}" height="{18 * cell}" fill="none" stroke="{INK}" stroke-width="4"/>'
    b += ''.join(f'<rect x="{x + c * cell}" y="{y + 18 * cell + 8}" width="{cell}" height="{cell}" fill="#fff" stroke="#9fc3de" stroke-width="1"/>' for c in range(5))
    return b + T(x + 10 * cell, y - 12, lab, 's')
put(U, 'setup.e1.0', ''.join(yearbox(30 + k * 260, 130, 'Year ' + str(k + 1), (), 0, 11) for k in range(3)) + T(400, 60, 'three boxes of 365 squares', 't') + T(400, 520, '20 across, 18 down, and 5 more squares underneath', 's'))
mm = [0, 30, 59, 89, 118, 148, 177, 207, 236, 266, 295, 325]
put(U, 'setup.e1.1', yearbox(250, 110, 'one year', set(mm), 0, 15) + T(400, 60, 'first square of each Moon month in red', 't') + T(520, 520, '30, 29, 30, 29 ... squares', 's') + T(130, 250, 'count 30,', 's') + T(130, 280, 'then 29,', 's') + T(130, 310, 'then 30', 's'))
put(U, 'setup.e1.2', ''.join(yearbox(30 + k * 260, 130, 'Year ' + str(k + 1), set(m for m in mm if m < 360), 0, 11) + f'<rect x="{30 + k * 260 + 14 * 11 - 3}" y="{130 + 17 * 11 - 3}" width="{6 * 11 + 6}" height="{11 + 6}" fill="none" stroke="{RED}" stroke-width="4"/><rect x="{30 + k * 260 - 3}" y="{130 + 18 * 11 + 5}" width="{5 * 11 + 6}" height="{11 + 6}" fill="none" stroke="{RED}" stroke-width="4"/>' for k in range(3)) + T(400, 60, 'circle the squares left over', 't') + T(400, 520, 'then write them in the table', 's'))
def phase(cx, cy, r, ph):
    b = circ(cx, cy, r, '#2a2f45')
    if ph == 4: return circ(cx, cy, r, '#fff3b0')
    q = ph if ph < 4 else 8 - ph
    if q:
        lit = f'<path d="M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r}Z" fill="#fff3b0"/>'
        if q == 1: lit += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .55}" ry="{r}" fill="#2a2f45"/>'
        if q == 3: lit += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .55}" ry="{r}" fill="#fff3b0"/>'
        b += lit if ph < 4 else f'<g transform="translate({2 * cx} 0) scale(-1 1)">{lit}</g>'
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
put(U, 'setup.e2.2', ''.join(phase(130 + (k % 4) * 180, 190 + (k // 4) * 230, 62, k) + T(130 + (k % 4) * 180, 290 + (k // 4) * 230, str(k + 1), 's') for k in range(8)) + T(400, 60, 'the lit part at each of eight places', 't'))

# ---------- doppler ----------
U = 'sci.sound.doppler-and-shock.L4'
def phone(x, y, rot=0, s=1, scr='#4aa3df'): return sc(rect(-22, -40, 44, 80, '#2a2f45', 8) + rect(-16, -32, 32, 56, scr, 3), x, y, s, rot)
def waves(x, y, n=3, r0=40, step=26, a0=-40, a1=40):
    return ''.join(f'<path d="M{x + math.cos(math.radians(a0)) * (r0 + k * step):.0f},{y + math.sin(math.radians(a0)) * (r0 + k * step):.0f} A{r0 + k * step},{r0 + k * step} 0 0 1 {x + math.cos(math.radians(a1)) * (r0 + k * step):.0f},{y + math.sin(math.radians(a1)) * (r0 + k * step):.0f}" fill="none" stroke="#4aa3df" stroke-width="5" stroke-linecap="round"/>' for k in range(n))
put(U, 'setup.e1.0', thin(400, 60, 400, 190, INK, 5) + path('M320,190 Q400,170 480,190 L500,350 Q400,420 300,350Z', '#d9a066') + rect(360, 172, 80, 26, '#c58a4e', 6) + rect(374, 230, 52, 100, '#f4a6b8', 20) + phone(400, 280, 0, .7) + waves(470, 280, 3, 50, 28) + waves(330, 280, 3, 50, 28, 140, 220) + T(400, 480, 'phone in a sock, in a cloth bag', 's') + T(400, 520, 'bag tied to a strong cord, tone playing', 's'))
def circtop(cx, cy, r, lab): return circ(cx, cy, r, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 8;stroke-width:3"') + thin(cx, cy, cx + r * .7, cy - r * .7, INK, 4) + circ(cx + r * .7, cy - r * .7, 18, '#d9a066') + circ(cx, cy, 7, INK) + T(cx, cy + r + 40, lab, 's')
put(U, 'setup.e1.2', circtop(210, 290, 130, 'long cord, slower') + circtop(590, 290, 70, 'short cord, faster') + T(400, 80, 'two swings seen from above', 't'))
put(U, 'setup.e1.3', circ(400, 300, 170, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 8;stroke-width:3"') + thin(400, 300, 520, 180, INK, 4) + circ(520, 180, 18, '#d9a066') + phone(400, 300, 0, .45, '#e8593b') + T(400, 355, 'at the centre', 's') + phone(610, 440, 0, .6, '#e8593b') + T(610, 515, "at the listener's spot", 's') + T(400, 80, 'two phones recording', 't'))

# ---------- music ----------
U = 'sci.sound.music.L4'
def bucket(cx, cy, w=160, h=190, lev=0): 
    b = f'<path d="M{cx-w/2},{cy-h/2} L{cx-w*.38},{cy+h/2} L{cx+w*.38},{cy+h/2} L{cx+w/2},{cy-h/2}Z" fill="#cfd6e4"/>'
    if lev:
        top = cy + h / 2 - h * lev
        b += f'<path d="M{cx-w*.5+ (w*.12)*(1-lev*0)*(1-lev) -0:.0f},{top:.0f} L{cx-w*.38},{cy+h/2} L{cx+w*.38},{cy+h/2} L{cx+w*.5-(w*.12)*(1-lev):.0f},{top:.0f}Z" fill="#7fc4ec"/>'
    return b + f'<path class="o n" d="M{cx-w/2},{cy-h/2} L{cx-w*.38},{cy+h/2} L{cx+w*.38},{cy+h/2} L{cx+w/2},{cy-h/2}"/>' + f'<ellipse class="o n" cx="{cx}" cy="{cy-h/2}" rx="{w/2}" ry="12"/>'
def jug(x, y, rot=0): return sc(path('M-50,-60 L50,-60 L40,70 L-40,70Z', '#eaf6fb') + path('M-40,-10 L40,-10 L36,66 L-36,66Z', '#7fc4ec') + path('M50,-40 Q90,-30 80,10', 'none', 8), x, y, 1, rot)
put(U, 'setup.e2.1', ground(500) + bucket(560, 400, 200, 220, .33) + jug(300, 190, -35) + path('M356,130 Q410,170 470,245', 'none', 8, '#7fc4ec') + T(300, 300, 'jug', 's') + T(560, 540, 'bucket, water a third up', 's') + T(400, 80, 'add water, then sing again', 't').replace("'t'", "'t'"))

# ---------- sound moves ----------
U = 'sci.sound.sound-moves.L4'
def tapper(x, y): return pencil(x, y, 90, -50)
put(U, 'setup.e2.2', ground(420) + rect(60, 340, 200, 40, WOOD, 6) + tapper(110, 270) + T(160, 460, 'wooden board', 's')
    + f'<path class="o" d="M310,300 A80,60 0 0 0 470,300Z" fill="{PINK if False else "#9fd3f0"}"/>' + '<ellipse class="o" cx="390" cy="300" rx="80" ry="16" fill="#cfeaf7"/>' + tapper(380, 220) + T(390, 460, 'plastic bowl', 's')
    + f'<path class="o" d="M560,340 A70,40 0 0 0 700,340Q680,310 630,305 Q580,310 560,340Z" fill="#c4713b"/>' + '<ellipse class="o" cx="630" cy="335" rx="70" ry="12" fill="#8a4a24"/>' + tapper(620, 250) + T(630, 460, 'clay diya', 's') + T(400, 90, 'tap each in the same way', 't'))
# ---------- dimensions ----------
U = 'sci.space-time.dimensions.L4'
put(U, 'setup.e2.2', paper(60, 60, 680, 480) + thin(60, 130, 740, 130, '#9fc3de', 3) + ''.join(thin(60, 130 + k * 41, 740, 130 + k * 41, '#9fc3de', 2) for k in range(1, 10)) + thin(220, 60, 220, 540, '#9fc3de', 3) + thin(480, 60, 480, 540, '#9fc3de', 2) + T(140, 108, 'try', 's') + T(350, 108, 'yes', 's') + T(610, 108, 'no', 's')
    + ''.join(T(140, 162 + k * 41, str(k + 1), 's') + rect(310, 142 + k * 41, 80, 26, '#fff', 3) + rect(570, 142 + k * 41, 80, 26, '#fff', 3) for k in range(10)) + T(400, 575, 'one box ticked after each try', 's'))

# ---------- relativity ----------
U = 'sci.space-time.relativity.L4'
SA, SB, SC = (170, 450), (630, 450), (400, 130)
def sat(p, lab): return circ(p[0], p[1], 22, '#4aa3df') + T(p[0], p[1] + 8, lab, 's') .replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"')
def arcp(p, r, col, w=4): return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r:.0f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def clipbox(body): return '<clipPath id="pg"><rect x="70" y="70" width="660" height="460"/></clipPath><g clip-path="url(#pg)">' + body + '</g>'
POINT = (420, 330)
dA, dB, dC = (math.dist(POINT, p) for p in (SA, SB, SC))
put(U, 'setup.e1.0', paper(70, 70, 660, 460) + sat(SA, 'A') + sat(SB, 'B') + sat(SC, 'C') + sc(rect(0, 0, 210, 30, '#f2d3a4', 4) + circ(14, 15, 4, INK) + circ(196, 15, 4, INK) + ''.join(circ(30 + k * 25, 15, 3, INK) for k in range(1, 6)), 480, 500, 1, -8)
    + T(400, 560, 'three satellites on the paper, and a card compass', 's'))
put(U, 'setup.e1.1', paper(70, 70, 660, 460) + clipbox(arcp(SA, dA, RED) + arcp(SB, dB, BLUE) + arcp(SC, dC, GREEN)) + sat(SA, 'A') + sat(SB, 'B') + sat(SC, 'C') + dot(POINT[0], POINT[1], 8, INK) + T(400, 560, 'three arcs cross at one point', 's'))
put(U, 'setup.e1.2', paper(70, 70, 660, 460) + clipbox(arcp(SA, dA, '#c9ced8', 3) + arcp(SB, dB, '#c9ced8', 3) + arcp(SC, dC, '#c9ced8', 3) + arcp(SA, dA + 22, ORG, 5) + arcp(SB, dB + 22, '#9b59b6', 5) + arcp(SC, dC + 22, '#2a9d8f', 5)) + sat(SA, 'A') + sat(SB, 'B') + sat(SC, 'C')
    + T(400, 560, 'every time 2 ticks too long: no single crossing', 's'))

# ---------- space ----------
U = 'sci.space-time.space.L4'
def tri(pts, f): return poly(pts, f)
t1 = [(120, 180), (330, 200), (210, 90)]
put(U, 'setup.e1.0', paper(50, 50, 700, 500) + tri([(80, 260), (230, 260), (150, 110)], '#fff3b0') + tri([(310, 250), (500, 270), (330, 120)], '#fff3b0') + tri([(560, 260), (730, 240), (690, 110)], '#fff3b0') + T(400, 320, 'three different triangles', 's') + thin(120, 480, 680, 480, INK, 4)
    + ''.join(path(f'M{x},480 L{x+70*math.cos(math.radians(a0))},{480-70*math.sin(math.radians(a0))} A70,70 0 0 0 {x+70*math.cos(math.radians(a1))},{480-70*math.sin(math.radians(a1))}Z', c) for x, a0, a1, c in ((260, 0, 60, '#e8593b'), (260, 60, 130, '#4aa3df'), (260, 130, 180, '#7ab648')))
    + T(560, 440, 'tear off corners,', 's') + T(560, 468, 'put the points together', 's') + T(260, 520, 'a straight edge?', 's'))
BX, BY, BR = 400, 320, 180
def ball(extra=''):
    b = circ(BX, BY, BR, '#bfe3f5') + f'<path class="o n" d="M{BX-BR},{BY} A{BR},{50} 0 0 0 {BX+BR},{BY}" style="stroke-width:3"/>' + f'<path d="M{BX-BR},{BY} A{BR},{50} 0 0 1 {BX+BR},{BY}" fill="none" stroke="#7ba5c0" stroke-width="2" stroke-dasharray="6 6"/>'
    return b + extra + dot(BX, BY - BR + 14, 8, RED)
put(U, 'setup.e1.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + ball('<path class="o n" d="M262,250 Q400,330 538,250" style="stroke:#e8593b;stroke-width:4;stroke-dasharray:3 9"/>') + T(400, 90, 'dot at the top', 's')
    + path('M60,520 L260,520 M60,505 L60,535 M110,505 L110,535 M160,505 L160,535 M210,505 L210,535 M260,505 L260,535', 'none', 4) + T(160, 570, 'string folded in four', 's') + T(620, 120, 'string round', 's') + T(620, 150, 'the middle', 's'))
mer = lambda a: f'<path class="o n" d="M{BX + BR * math.sin(math.radians(a)):.0f},{BY + 50 * math.cos(math.radians(a)):.0f} Q{BX + BR * math.sin(math.radians(a)) * 1.08:.0f},{BY - 150} {BX},{BY - BR + 14}" style="stroke:#e8593b;stroke-width:5"/>'
put(U, 'setup.e1.2', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + ball(mer(-10) + mer(10)) + T(400, 90, 'two tight threads from the middle band', 's') + T(400, 570, 'side by side at the band, meeting at the top', 's') + T(400, 120, '', 's'))
put(U, 'setup.e1.3', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + ball(f'<polygon points="{BX},{BY-BR+14} {BX-90},{BY+46} {BX+90},{BY+46}" fill="#f6c744" opacity=".55" stroke="{RED}" stroke-width="4"/>') + sc(poly([(0, 0), (60, 0), (60, 4), (4, 4), (4, 60), (0, 60)], '#fffaf0'), 690, 430, 1) + sc(rect(-40, -40, 80, 80, '#fffaf0', 2) .replace('class="o"', 'class="o"'), 690, 400, .0)
    + T(400, 90, 'top corner at the dot, others on the band', 's') + sc(path('M0,0 L90,0 L0,-90Z', '#fffaf0'), 640, 540) + T(690, 565, 'paper corner', 's') + T(400, 575, 'does it fit each corner?', 's').replace('575', '580'))
def barset(rows, unit=25, x0=100):
    b = ''
    for y, L, dots, lab in rows:
        b += rect(x0, y - 18, L * unit, 36, '#f6c744', 4) + ''.join(thin(x0 + k * unit, y - 18, x0 + k * unit, y - 6 - (6 if k % 5 == 0 else 0) + 0, INK, 2) for k in range(L + 1)) + T(x0 - 12, y + 8, lab, 's', 'end')
        for d, col in dots: b += circ(x0 + d * unit, y, 11, col)
    return b
put(U, 'setup.e2.1', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + barset([(250, 10, [(3, RED)], '10 cm')]) + arrow(100 + 3 * 25 - 0, 330, 100 + 3 * 25 + 0, 300).replace('<line', '<line style="display:none"') + thin(100, 300, 175, 300, RED, 5) + T(137, 290, '3 cm', 's') + T(400, 120, 'the ant after her first walk', 't') + T(400, 480, 'shortest bar: dot 3 cm from the left', 's'))
put(U, 'setup.e2.2', ground(0, '#e9d3a4').replace('class="o"', 'class="n"') + barset([(170, 10, [(3, RED)], '10 cm'), (320, 20, [(6, RED), (9, GREEN)], '20 cm')], 25, 100)
    + thin(250, 360, 325, 360, GREEN, 5) + T(287, 395, 'next 3 cm', 's') + T(400, 100, 'same fraction of the way, then 3 cm more', 's') + T(400, 520, 'red dot: first stop. green dot: after the next walk', 's'))

# ---------- time ----------
U = 'sci.space-time.time.L4'
def gr(x0, y0, n, m, cell): return grid(x0, y0, n * cell, m * cell, n, m)
def mirrors():
    return paper(70, 60, 660, 480) + gr(100, 110, 20, 15, 30) + rect(100, 140, 600, 8, '#c9ced8', 2) + rect(100, 590 - 140 - 8 + 0, 0, 0, 'none') + rect(100, 410, 600, 8, '#c9ced8', 2) + T(140, 130, 'top mirror', 's') + T(140, 440, 'bottom mirror', 's')
G = paper(70, 60, 660, 480) + grid(100, 100, 600, 420, 10, 7, '#9fc3de') + rect(100, 160, 600, 8, '#c9ced8', 2) + rect(100, 400, 600, 8, '#c9ced8', 2)
LAB = T(190, 148, 'top mirror', 's') + T(200, 438, 'bottom mirror', 's')
RA = lambda x1, y1, x2, y2: arrow(x1, y1, x2, y2).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:5"')
put(U, 'setup.e1.0', G + LAB + dot(280, 400, 8, RED) + RA(280, 400, 280, 172) + T(300, 290, '4 squares', 's', 'start') + T(400, 570, 'light goes straight up', 's'))
put(U, 'setup.e1.1', G + LAB + dot(280, 400, 8, RED) + thin(280, 400, 280, 172, '#9fc3de', 3) + RA(280, 400, 456, 172) + thin(280, 164, 460, 164, GREEN, 6) + T(400, 135, '3 squares across', 's') + T(400, 570, 'the clock moves 3 squares: the light takes a slant', 's'))
put(U, 'setup.e1.2', G + dot(280, 400, 8, RED) + thin(280, 400, 460, 160, RED, 5) + sc(rect(-8, -8, 316, 16, '#f2d3a4', 3), 280, 400, 1, -53.13) + sc(rect(-8, -8, 256, 16, '#f2d3a4', 3), 650, 408, 1, -90)
    + T(200, 300, 'strip on the slant', 's') + T(625, 320, 'then along', 's', 'end') + T(625, 348, 'a grid line', 's', 'end') + T(400, 570, 'mark the ends, then count squares on the grid line', 's'))
put(U, 'setup.e2.2', paper(70, 60, 660, 480) + ''.join(thin(70, 130 + k * 66, 730, 130 + k * 66, '#9fc3de', 2) for k in range(7)) + ''.join(thin(70 + k * 165, 60, 70 + k * 165, 540, '#9fc3de', 2) for k in range(1, 4)) + ''.join(T(152 + c * 165, 105, h, 's') for c, h in enumerate(['try', 'idle or busy', 'seconds', 'note']))
    + ''.join(T(152, 172 + r * 66, str(r + 1), 's') + T(317, 172 + r * 66, 'idle' if r < 3 else 'busy', 's') for r in range(6)) + T(400, 575, 'real seconds for each try', 's'))

# ---------- states ----------
U = 'sci.states.expanding-when-hot.L4'
def bottle(cx, cy, lev=.9, col='#e8593b', h=230, straw=0, strawtop=0):
    b = f'<path class="o" d="M{cx-60},{cy+h/2} L{cx-60},{cy-h/2+60} Q{cx-60},{cy-h/2+40} {cx-22},{cy-h/2+30} L{cx-22},{cy-h/2-10} L{cx+22},{cy-h/2-10} L{cx+22},{cy-h/2+30} Q{cx+60},{cy-h/2+40} {cx+60},{cy-h/2+60} L{cx+60},{cy+h/2}Z" fill="#eaf6fb"/>'
    b += f'<path d="M{cx-57},{cy+h/2-3} L{cx-57},{cy-h/2+70} Q{cx-57},{cy-h/2+45} {cx-20},{cy-h/2+36} L{cx+20},{cy-h/2+36} Q{cx+57},{cy-h/2+45} {cx+57},{cy-h/2+70} L{cx+57},{cy+h/2-3}Z" fill="{col}" opacity=".85"/>'
    return b
put(U, 'setup.e1.0', ground(520) + bottle(320, 390) + rect(314, 120, 12, 300, '#fff', 3) .replace('class="o"', 'class="o" style="stroke-width:3"') + '<rect x="317" y="190" width="6" height="228" fill="#e8593b"/>' + el(320, 255, 44, 14, '#e8c28a') + thin(300, 190, 346, 190, INK, 4)
    + thin(350, 190, 420, 190, INK, 3) + T(500, 195, 'water level in the straw', 's') + thin(350, 255, 420, 255, INK, 3) + T(500, 260, 'dough seal', 's') + T(400, 80, 'brim-full bottle, straw in a dough seal', 't') + T(320, 570, 'coloured water, level marked', 's'))

U = 'sci.states.melting-and-solidifying.L4'
def ice(x, y, s=1): return sc(rect(-26, -26, 52, 52, '#d6f0fb', 8) + thin(-14, -14, -2, -18, '#fff', 4), x, y, s)
put(U, 'setup.e1.3', ground(430) + bowl(180, 330, 130, 80, STEEL, '#e6e9ef') + ice(150, 322, .8) + ice(205, 330, .8) + sc(el(0, 0, 40, 26, STEEL) + rect(36, -6, 120, 12, STEEL, 5), 260, 250, 1, 25)
    + tumbler(520, 290, 120, 140, .5, '#cfeaf7') + path('M300,300 Q420,260 540,300', 'none', 6, '#7fc4ec') + sc(el(0, 0, 20, 12, STEEL) + rect(16, -4, 60, 8, STEEL, 4), 690, 400, 1, -20) + T(690, 440, 'teaspoon', 's')
    + T(180, 450, 'ice held back', 's').replace('450', '470') + T(580, 470, 'meltwater', 's') + T(400, 110, 'pour off the meltwater, count teaspoons', 't').replace("'t'", "'s'"))
def thermo(x, y, lev=.5, neg=False):
    return rect(x - 14, y - 150, 28, 300, '#fff', 14) + f'<rect x="{x-6}" y="{y+150-300*lev}" width="12" height="{300*lev-6}" fill="#e8593b"/>' + circ(x, y + 150, 26, '#e8593b')
put(U, 'setup.e2.2', ground(500) + tumbler(120, 290, 180, 210, .55, '#cfeaf7') + sc(el(0, 0, 30, 18, STEEL) + rect(26, -5, 80, 10, STEEL, 4) + el(0, -6, 20, 8, '#fff'), 250, 215, 1, 150) + ''.join(dot(226 + k * 7, 300 - k * 9, 3, '#fff') for k in range(4)) + thermo(450, 300, .25)
    + rect(520, 200, 200, 120, '#2a2f45', 14) + T(620, 280, '-', 't').replace('class="t"', 'class="t" style="font-size:80px;fill:#7fe0a0;stroke:none"') + T(670, 280, '_ C', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#7fe0a0;stroke:none"')
    + T(210, 540, 'salt stirred in', 's') + T(400, 110, '2 teaspoons of salt into tumbler A, then read again', 's') + T(620, 360, 'thermometer screen', 's'))

U = 'sci.states.plasma.L4'
def cd(cx, cy, r=170): return circ(cx, cy, r, '#dfe3ea') + circ(cx, cy, r * .28, '#fff6e0') + circ(cx, cy, r * .09, '#8f8f98')
def rainbow(cx, cy, smooth=True):
    cols = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#6b4fa0']
    b = ''
    for k, c in enumerate(cols): b += f'<path d="M{cx-50+k*0},{cy-90-k*14} A{170},{170} 0 0 1 {cx+130},{cy+60-k*20}" fill="none" stroke="{c}" stroke-width="12" opacity=".9"/>' if False else ''
    if smooth:
        for k, c in enumerate(cols): b += f'<path d="M{cx+40},{cy-110+k*13} Q{cx+120},{cy-60+k*13} {cx+150},{cy+60+k*13}" fill="none" stroke="{c}" stroke-width="13" stroke-linecap="butt"/>'
    else:
        for k, c in enumerate(['#e8593b', '#7ab648', '#4aa3df', '#6b4fa0']): b += f'<path d="M{cx+30+k*30},{cy-120+k*10} Q{cx+70+k*30},{cy-40+k*12} {cx+50+k*30},{cy+70+k*12}" fill="none" stroke="{c}" stroke-width="9"/>'
    return b
put(U, 'setup.e1.1', cd(300, 320) + rainbow(300, 320, True) + circ(250, 250, 22, '#fff').replace('class="o"', 'class="n"') + '<circle cx="230" cy="250" r="26" fill="#fff" opacity=".95"/>' + T(540, 260, 'one smooth', 's') + T(540, 290, 'rainbow', 's') + T(540, 380, 'torch light', 's') + T(400, 70, 'close view of a CD', 't'))
put(U, 'setup.e1.2', cd(300, 320) + rainbow(300, 320, False) + '<rect x="205" y="215" width="50" height="14" rx="6" fill="#fff" opacity=".95"/>' + T(560, 260, 'a few separate', 's') + T(560, 290, 'bands of colour', 's') + T(540, 380, 'tube light', 's') + T(400, 70, 'close view of a CD', 't'))
put(U, 'setup.e1.3', paper(70, 80, 660, 440) + ''.join(rect(110, 130, 580, 50, '#fff', 0) .replace('fill="#fff"', 'fill="#fff"') for k in range(0)) + T(400, 125, 'torch: smooth rainbow strip', 's')
    + '<defs><linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="#e8593b"/><stop offset=".2" stop-color="#f28c28"/><stop offset=".4" stop-color="#f6c744"/><stop offset=".6" stop-color="#7ab648"/><stop offset=".8" stop-color="#4aa3df"/><stop offset="1" stop-color="#6b4fa0"/></linearGradient></defs>' + rect(110, 140, 580, 70, 'url(#rb)', 0)
    + T(400, 300, 'tube light: dark strip, four bright lines', 's') + rect(110, 315, 580, 70, '#1f2440', 0) + ''.join(thin(x, 315, x, 385, c, 8) for x, c in ((180, '#6b4fa0'), (300, '#4aa3df'), (470, '#7ab648'), (620, '#e8593b'))) + T(400, 440, 'sort the strips into two groups', 's') + T(260, 490, 'group 1', 's') + T(540, 490, 'group 2', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

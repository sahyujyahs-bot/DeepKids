"""The pictures of the water cycle lesson (sci.water.water-cycle.L3): inside the cards, the opening and the steps.
python3 app/build/drawings_py/l3_water_cycle.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, sun, drop, wl, sine
from l5_two_strands import big, TEAL
O = sys.argv[1]
os.makedirs(O, exist_ok=True)
INK, RED, SKY, SEA, WAT, LAND, SOIL = '#1f2440', '#d23c2a', '#d9eef9', '#5a9fd6', '#9fd0f0', '#8cc063', '#b98a5a'
STEEL, WOOD, SKIN, SPECK, VAP, AMB = '#cdd2dc', '#e6bd84', '#c98f63', '#7a5230', '#7aa7c7', '#e8a317'
def save(key, title, body, foot='', bg=''):
    t = big(400, 48, title, 33) if title else ''
    f = big(400, 580, foot, 26, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(bg + body + t + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d))
    c = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, c) + line([p(.55), (x2, y2), p(-.55)], w, c)
def bend(d, x, y, ang, w=6, col=INK):
    a = math.radians(ang); p = lambda e: (x - 18 * math.cos(a + e), y - 18 * math.sin(a + e))
    return path(d, w=w, col=col) + line([p(.55), (x, y), p(-.55)], w, f'stroke="{col}"')
def up(x, y, h=90, col=VAP, w=6):
    return path(f'M{x},{y} q-14,{-h/4} 0,{-h/2} t0,{-h/2}', w=w, col=col) + line([(x - 12, y - h + 14), (x, y - h - 2), (x + 12, y - h + 14)], w, f'stroke="{col}"')
def mol(x, y, rot=0, s=1):
    h = lambda d: (x + 17 * s * math.cos(math.radians(rot + d)), y + 17 * s * math.sin(math.radians(rot + d)))
    return circ(*h(52), 8 * s, '#cfe3f8') + circ(*h(-52), 8 * s, '#cfe3f8') + circ(x, y, 13 * s, '#e5533f')
def mols(pts, s=1): return ''.join(mol(x, y, (k * 77) % 360, s) for k, (x, y) in enumerate(pts))
def cloud(x, y, s=1, f='#ffffff'):
    c = ((-70, 8, 38), (-28, -22, 48), (32, -26, 52), (78, 6, 38), (0, 14, 42))
    return ''.join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{r*s+2.5}" fill="{INK}"/>' for a, b, r in c) + ''.join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{r*s-2}" fill="{f}"/>' for a, b, r in c)
def rain(x, y, w, h, n=7, rows=2, col='#3f86c6'):
    return ''.join(line([(x + w * (k + (r % 2) * .5) / n, y + h * r / rows), (x + w * (k + (r % 2) * .5) / n - 8, y + h * r / rows + h / rows * .6)], 5, f'stroke="{col}"') for r in range(rows) for k in range(n))
def sky(y=600): return f'<rect width="800" height="{y}" fill="{SKY}"/>'
def table(y=470): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def sea(x, y, w): return f'<path class="o" d="M{x},{y} ' + ''.join(f'q{w/16},-14 {w/8},0 ' for _ in range(8)) + f'L{x+w},620 L{x},620 Z" fill="{SEA}"/>'
def num(x, y, n): return circ(x, y, 24, '#ffffff') + big(x, y + 11, str(n), 31, RED)
def tag(x, y, s, size=25, col=INK, f='#ffffff'):
    w = len(s) * size * .58 + 24
    return rect(x - w / 2, y - size * .95, w, size * 1.45, f, 8) + big(x, y + size * .1, s, size, col)
def panel(x, y, w, h, f='#ffffff'): return rect(x, y, w, h, f, 10)
def tumbler(x, y, w=130, h=190, f=STEEL): return path(f'M{x-w/2},{y} L{x+w/2},{y} L{x+w*.38},{y+h} L{x-w*.38},{y+h} Z', f) + line([(x - w * .36, y + 16), (x - w * .28, y + h - 18)], 5, 'stroke="#ffffff"')
def ice(x, y, s=34): return rect(x - s / 2, y - s / 2, s, s, '#e3f4fd', 6) + line([(x - s / 4, y - s / 5), (x + s / 8, y - s / 5)], 3, 'stroke="#9fd0f0"')
def plate(x, y, rx=90, f=STEEL, wet=0): return el(x, y, rx, rx * .24, f) + (el(x, y - 2, wet, wet * .2, WAT) if wet else '')
def jar(x, y, w=170, h=230, water=60, f='#eef6fb', lid=False):
    b = rect(x - w / 2, y, w, h, f, 22)
    if water: b += f'<path d="M{x-w/2+3},{y+h-water} L{x+w/2-3},{y+h-water} L{x+w/2-3},{y+h-20} Q{x+w/2-3},{y+h-3} {x+w/2-20},{y+h-3} L{x-w/2+20},{y+h-3} Q{x-w/2+3},{y+h-3} {x-w/2+3},{y+h-20} Z" fill="{WAT}"/>'
    return b + (rect(x - w / 2 - 6, y - 24, w + 12, 28, '#8d93a3', 6) if lid else '')
def icy(x, y, rx=110): return ice(x - 42, y - 20) + ice(x, y - 26) + ice(x + 42, y - 20) + el(x, y, rx, 13, STEEL)
def mist(x, y, n, w=120, h=80, seed=3):
    r = random.Random(seed); return ''.join(f'<circle cx="{x-w/2+r.random()*w:.0f}" cy="{y+r.random()*h:.0f}" r="4.5" fill="#ffffff" stroke="#6f9dbd" stroke-width="1.5"/>' for _ in range(n))
def hand(x, y, ang=0, col='#e8743b'):
    a = math.radians(ang); return line([(x - 130 * math.cos(a), y - 130 * math.sin(a)), (x - 26 * math.cos(a), y - 26 * math.sin(a))], 44) + line([(x - 130 * math.cos(a), y - 130 * math.sin(a)), (x - 26 * math.cos(a), y - 26 * math.sin(a))], 36, f'stroke="{col}"') + circ(x, y, 24, SKIN)
def kid(x, y, c='#e8743b', s=1, la=(-50, 40), ra=(50, 40), face='smile'):
    p = lambda a, b: (x + a * s, y + b * s)
    b = line([p(-14, 110), p(-14, 160)], 14 * s) + line([p(14, 110), p(14, 160)], 14 * s)
    for sg, e in ((-1, la), (1, ra)): b += line([p(sg * 24, 22), p(*e)], 17 * s) + line([p(sg * 24, 22), p(*e)], 10 * s, f'stroke="{SKIN}"') + circ(*p(*e), 9 * s, SKIN)
    b += rect(x - 30 * s, y + 8 * s, 60 * s, 108 * s, c, 16) + circ(x, y - 24 * s, 34 * s, SKIN) + f'<path d="M{x-35*s},{y-24*s} A35,35 0 0 1 {x+35*s},{y-24*s} Q{x},{y-50*s} {x-35*s},{y-24*s}Z" fill="{INK}" transform="translate(0 0)"/>'.replace('A35,35', f'A{35*s},{35*s}')
    return b + dot(x - 12 * s, y - 20 * s, 3.6 * s) + dot(x + 12 * s, y - 20 * s, 3.6 * s) + path(f'M{x-10*s},{y-8*s} Q{x},{y+2*s} {x+10*s},{y-8*s}', w=3)
def tree(x, y, s=1): return rect(x - 11 * s, y - 80 * s, 22 * s, 80 * s, '#9a6a3c', 3) + circ(x - 34 * s, y - 92 * s, 36 * s, '#5fae4a') + circ(x + 34 * s, y - 92 * s, 36 * s, '#5fae4a') + circ(x, y - 124 * s, 46 * s, '#5fae4a')
def mount(pts, f='#9fb07a'): return path('M' + ' L'.join(f'{a},{b}' for a, b in pts) + ' Z', f)
def elephant(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24,16 L-24,-6 Q-20,-20 0,-20 L10,-20 Q26,-22 28,-4 L30,14 L24,14 L21,0 Q16,8 10,2 L10,16 L2,16 L2,6 L-12,6 L-12,16 Z" fill="#7f8796" stroke="{INK}" stroke-width="2"/></g>'
def bucket(x, y, s=1, f=WAT): return path(f'M{x-26*s},{y} L{x+26*s},{y} L{x+19*s},{y+46*s} L{x-19*s},{y+46*s} Z', f) + path(f'M{x-24*s},{y} Q{x},{y-34*s} {x+24*s},{y}', w=3)
def snow(x, y, r=26, col='#3f86c6', w=5): return ''.join(line([(x, y), (x + r * math.cos(k * math.pi / 3), y + r * math.sin(k * math.pi / 3))], w, f'stroke="{col}"') + ''.join(line([(x + r * .6 * math.cos(k * math.pi / 3), y + r * .6 * math.sin(k * math.pi / 3)), (x + r * .6 * math.cos(k * math.pi / 3) + r * .3 * math.cos(k * math.pi / 3 + q), y + r * .6 * math.sin(k * math.pi / 3) + r * .3 * math.sin(k * math.pi / 3 + q))], w * .7, f'stroke="{col}"') for q in (-1, 1)) for k in range(6))
# India, from longitude and latitude, as on the Survey of India's map
LL = [(68.2,23.7),(68.8,24.3),(70.0,24.2),(71.0,24.5),(70.7,25.7),(70.1,26.5),(69.5,26.8),(69.7,27.2),(70.4,28.0),(71.9,28.0),(72.9,29.0),(73.4,29.9),(74.5,31.0),(74.6,31.9),(75.3,32.3),(74.6,32.8),(74.0,33.2),(73.6,33.9),(73.4,34.6),(73.7,35.1),(72.6,35.9),(72.6,36.5),(74.0,36.9),(75.0,37.05),(76.0,36.7),(77.5,35.6),(79.0,35.9),(80.3,35.4),(80.2,34.6),(79.5,34.0),(79.0,33.2),(79.3,32.6),(78.5,32.3),(78.7,31.5),(79.9,31.0),(81.0,30.2),(80.2,29.4),(80.1,28.8),(81.2,28.3),(82.8,27.5),(84.1,27.4),(85.0,26.8),(86.0,26.6),(87.0,26.5),(88.1,26.6),(88.1,27.8),(88.7,28.0),(88.9,27.2),(89.9,26.75),(91.0,26.8),(92.0,26.9),(91.7,27.8),(92.7,28.1),(93.6,28.7),(94.6,29.3),(95.4,29.1),(96.2,29.4),(96.6,28.6),(97.3,28.2),(97.0,27.5),(96.0,27.1),(95.2,26.6),(94.8,25.6),(94.6,24.8),(94.2,23.9),(93.4,24.0),(93.3,23.0),(93.1,22.2),(92.6,22.0),(92.4,23.0),(92.0,23.6),(91.6,23.0),(91.2,23.7),(91.6,24.1),(92.3,24.5),(92.4,25.0),(91.5,25.15),(90.4,25.15),(89.85,25.3),(89.8,26.0),(89.0,26.3),(88.5,26.3),(88.2,25.9),(88.9,25.2),(88.1,24.8),(88.7,24.2),(88.9,23.2),(89.1,22.1),(88.9,21.6),(88.1,21.7),(87.2,21.5),(86.9,20.9),(86.3,19.95),(85.1,19.4),(84.1,18.3),(83.2,17.6),(82.3,16.7),(81.3,16.35),(80.3,15.7),(80.1,14.8),(80.2,13.5),(80.3,13.0),(79.85,12.0),(79.85,10.3),(79.1,10.0),(78.9,9.3),(78.2,8.9),(77.55,8.08),(76.9,8.5),(76.3,9.8),(75.8,11.3),(74.9,12.8),(74.4,14.3),(73.8,15.6),(73.3,17.0),(72.85,18.9),(72.75,20.2),(72.7,21.2),(72.5,22.2),(72.1,21.2),(71.0,20.75),(70.1,21.1),(69.0,22.25),(70.1,22.6),(70.3,22.95),(69.2,22.85),(68.4,23.4)]
class Map:
    def __init__(s, x, y, k): s.x, s.y, s.k = x, y, k
    def p(s, lon, lat): return s.x + (lon - 68) * s.k * .927, s.y + (37.1 - lat) * s.k
    def draw(s, f='#f0dfa8'): return path('M' + ' L'.join('%.1f,%.1f' % s.p(*q) for q in LL) + ' Z', f, w=3)
    def ghats(s, n=9):
        return ''.join(poly([(x - 9, y + 8), (x, y - 11), (x + 9, y + 8)], '#8a9a5a') for x, y in (s.p(a, b) for a, b in ((74.0,20.2),(73.9,19.2),(74.0,18.1),(74.2,17.0),(74.6,15.6),(75.1,14.2),(75.7,12.7),(76.6,11.3),(77.3,9.9))[:n]))
def seabg(): return f'<rect width="800" height="600" fill="#bfe0f3"/>'

# ---- the opening ----
def coast(extra=''):
    b = sky() + sun(90, 110, 36) + sea(-5, 430, 420) + path('M405,620 L405,432 Q470,420 520,330 Q570,230 640,240 Q720,250 810,360 L810,620 Z', LAND)
    return b + path('M640,262 Q606,330 560,360 Q500,400 408,442', w=16, col=INK) + path('M640,262 Q606,330 560,360 Q500,400 408,442', w=10, col=SEA)
b = coast() + cloud(630, 158, .95, '#aeb6c4') + rain(560, 208, 140, 75, 6, 2)
b += big(170, 520, 'the sea: salty', 30, '#ffffff') + big(625, 430, 'the river: fresh', 27) + tag(408, 275, 'the rain: fresh', 25) + bend('M200,420 Q240,190 480,120', 480, 120, -18, 8, RED) + circ(235, 250, 36, '#fff') + big(235, 266, '?', 46, RED)
save('hook', '', b + big(400, 42, 'How does the water get up there?', 33))
def handprint(x, y, s=1, f='#6f93ad', op=1): return f'<g opacity="{op}" transform="translate({x} {y}) scale({s})">' + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({r} {a} {b})"/>' for a, b, rx, ry, r in ((0, 20, 44, 46, 0), (-34, -52, 12, 36, -12), (-11, -66, 12, 40, -3), (14, -64, 12, 39, 5), (37, -46, 11, 32, 15), (-60, 0, 11, 32, -52))) + '</g>'
def tile(x, y, w, f='#ecd9b4'): return rect(x, y, w, w, f, 6)
b = tile(70, 150, 290) + tile(440, 150, 290) + handprint(215, 320, 1.5) + handprint(585, 345, .7, op=.55) + big(215, 485, 'just now', 28) + big(585, 485, 'a minute later', 28) + sun(400, 230, 14)
save('intro.0', 'A wet handprint on a sunny tile', b, 'Nobody wiped it. Where is the water?')
b = coast() + cloud(630, 158, .95, '#aeb6c4') + rain(560, 208, 140, 75, 6, 2) + ''.join(up(x, 415, 110) for x in (130, 200, 270)) + bend('M300,290 Q380,140 490,120', 490, 120, -12, 7, RED)
save('summary', '', b)

# ---- 0 the round trip ----
b = coast() + cloud(630, 158, .95, '#aeb6c4') + rain(560, 208, 140, 75, 6, 2) + ''.join(up(x, 415, 100) for x in (90, 150, 210)) + bend('M275,300 Q340,160 490,122', 490, 122, -12, 7, RED)
b += num(40, 285, 1) + big(72, 295, 'water goes up', 26, INK, 'start') + num(285, 72, 2) + big(317, 82, 'a cloud forms', 26, INK, 'start') + num(440, 240, 3) + big(470, 250, 'rain', 26, INK, 'start') + num(520, 470, 4) + big(552, 480, 'the river runs back', 26, INK, 'start') + big(170, 530, 'the sea', 30, '#ffffff')
save('expl.0.0', '', b)
b = sky() + sea(-5, 400, 330) + path('M320,620 L320,402 L810,380 L810,620 Z', LAND)
b += cloud(160, 140, .8, '#aeb6c4') + rain(105, 185, 110, 150, 5, 3) + cloud(560, 140, .8, '#aeb6c4') + rain(505, 185, 110, 130, 5, 3) + el(470, 430, 90, 20, WAT) + bend('M400,410 Q360,290 470,200', 470, 200, -52, 6, RED) + tree(700, 440, 1.05) + bend('M730,300 Q745,210 665,160', 665, 160, 212, 6, RED)
b += big(160, 520, 'rain falls straight', 26, '#fff') + big(160, 552, 'back into the sea', 26, '#fff') + big(470, 490, 'from a puddle,', 26) + big(470, 522, 'up again', 26) + big(690, 490, 'through a', 26) + big(690, 522, 'tree, up again', 26)
save('expl.0.1', 'Some water takes a shorter way', b)

# ---- 1 molecules ----
close = lambda x, y, c=4, r=3, d=46: [(x + d * (i + .5 * (j % 2)), y + d * .85 * j) for j in range(r) for i in range(c)]
b = circ(140, 340, 92, WAT) + big(140, 500, 'one drop', 28) + circ(140, 350, 12, '#fff') + line([(150, 342), (330, 190)], 3) + line([(150, 358), (330, 440)], 3) + circ(420, 315, 150, '#eef6fb') + mols([p for p in close(330, 225, 5, 5, 44) if (p[0] - 420) ** 2 + (p[1] - 315) ** 2 < 118 ** 2], .95)
b += big(420, 500, 'a tiny bit of it, zoomed in', 26) + mol(660, 290, 0, 3.4) + big(660, 300, 'oxygen', 23, '#fff') + big(712, 210, 'hydrogen', 24) + big(712, 400, 'hydrogen', 24) + big(680, 460, 'one molecule', 28)
save('expl.1.0', 'What a drop of water is made of', b)
r = random.Random(4)
far = [(470, 165), (560, 210), (650, 160), (720, 235), (500, 290), (610, 300), (700, 340), (470, 400), (575, 400), (660, 430), (712, 430), (545, 460)]
b = panel(60, 120, 310, 380, '#eef6fb') + panel(430, 120, 310, 380, '#eef6fb') + f'<rect x="63" y="330" width="304" height="167" rx="8" fill="{WAT}"/>' + mols(close(115, 372, 4, 3, 62)) + mols(far)
b += ''.join(arrow(x, y, x + dx, y + dy, 4) for x, y, dx, dy in ((582, 222, 30, 22), (490, 400, 32, -20), (632, 290, 34, -18)))
b += big(215, 160, 'liquid', 30) + big(585, 540, 'a gas: far apart', 28) + big(215, 540, 'close together', 28)
save('expl.1.1', '12 molecules, as liquid and as gas', b)

# ---- 2 evaporation ----
def pool(x, y, w, h, title=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="{WAT}"/>'
def fa(x, y, ang, L, w=5, col=INK):
    a = math.radians(ang); return arrow(x + 29 * math.cos(a), y + 29 * math.sin(a), x + (29 + L) * math.cos(a), y + (29 + L) * math.sin(a), w, col)
b = pool(40, 330, 720, 190)
P = [(95, 375), (190, 390), (300, 372), (420, 385), (520, 372), (620, 392), (710, 375), (130, 465), (240, 470), (350, 460), (470, 475), (590, 465), (690, 470)]
b += mols(P, 1.15) + ''.join(fa(x, y, a, L) for (x, y), a, L in zip(P, (20, 160, -150, 10, -40, 190, 150, 0, -60, 170, 30, 200, -120), (12, 16, 14, 12, 16, 14, 12, 16, 12, 14, 12, 16, 12)))
b += mol(300, 190, 60, 1.15) + fa(300, 190, -70, 60, 7, RED) + mol(560, 220, 200, 1.15) + fa(560, 220, -50, 60, 7, RED) + big(160, 200, 'these two', 26) + big(160, 232, 'got away', 26) + big(400, 300, 'the top of the puddle', 25)
save('expl.2.0', 'Short arrow: slow. Long arrow: fast.', b, 'Only a fast one at the top can get out')
b = ''
A = [(70, 190), (130, 250), (200, 180), (90, 320), (180, 300), (208, 250), (60, 130), (150, 130), (205, 345), (120, 200), (40, 250)]
for k, (n, lab, w) in enumerate(((12, 'morning', 105), (6, 'noon', 70), (1, 'afternoon', 24))):
    x = 15 + k * 262
    rows = {12: 3, 6: 2, 1: 1}[n]; h = rows * 40 + 16
    b += panel(x, 90, 246, 410, '#eef6fb') + f'<rect class="o" x="{x+123-w}" y="{492-h}" width="{2*w}" height="{h}" fill="{WAT}"/>'
    pts = close(x + 123 - w + (26 if n > 1 else 24), 492 - h + 28, n // rows, rows, 44)
    b += mols(pts, .85) + mols([(x + a, y) for a, y in A[:12 - n]], .85) + big(x + 123, 535, lab, 28)
save('expl.2.1', 'The same 12 molecules, all day', b, 'The puddle gets smaller, but no water is lost')

# ---- 3 what makes it faster ----
def two(key, title, l, r, lab, foot, f=('#eef6fb', '#eef6fb')):
    save(key, title, panel(30, 85, 355, 400, f[0]) + panel(415, 85, 355, 400, f[1]) + l + r + big(207, 528, lab[0], 28) + big(592, 528, lab[1], 28), foot)
def surf(x, L, out, col=INK):
    q = [(x + 55, 410), (x + 130, 425), (x + 205, 408), (x + 285, 425), (x + 90, 462), (x + 170, 463), (x + 250, 462)]
    return f'<rect x="{x+2}" y="375" width="351" height="108" rx="8" fill="{WAT}"/>' + line([(x, 375), (x + 355, 375)], 4) + mols(q, .9) + ''.join(fa(a, c, ang, L, 4, col) for (a, c), ang in zip(q, (-30, 170, -20, 200, 10, 180, -10))) + mols(out, .9) + ''.join(fa(a, c, -75, L + 12, 5, RED) for a, c in out)
two('expl.3.0', 'Warm water', surf(30, 8, [(200, 300)]), surf(415, 26, [(470, 300), (560, 250), (650, 310), (720, 240)], RED), ('cool water', 'warm water'), 'Warm molecules move faster, so more get out')
w1 = f'<rect x="32" y="375" width="351" height="108" rx="8" fill="{WAT}"/>' + line([(30, 375), (385, 375)], 4) + mols([(75, 300), (207, 335), (345, 320), (150, 240), (285, 235)], .9) + bend('M145,265 Q115,310 122,362', 122, 362, 82, 5, RED) + bend('M280,260 Q250,310 260,362', 260, 362, 80, 5, RED) + big(207, 190, 'some fall back in', 25, RED)
w2 = f'<rect x="417" y="375" width="351" height="108" rx="8" fill="{WAT}"/>' + line([(415, 375), (770, 375)], 4) + ''.join(wl(sine(440, y, 130, 7, 60), VAP, 5) for y in (215, 265, 315)) + mols([(620, 220), (680, 260), (730, 205), (640, 310), (715, 320)], .9) + arrow(600, 165, 740, 165, 7, VAP) + big(520, 172, 'wind', 27)
two('expl.3.1', 'Wind', w1, w2, ('still air', 'windy'), 'The wind takes them away before they fall back')
g1 = el(207, 330, 155, 42, STEEL) + el(207, 326, 130, 32, WAT) + ''.join(up(x, 318, 90, RED, 5) for x in (110, 160, 207, 254, 304))
g2 = f'<path class="o" d="M555,180 L630,180 L622,390 L563,390 Z" fill="#eef6fb"/><path d="M561,300 L624,300 L620,387 L565,387 Z" fill="{WAT}"/>' + el(592, 300, 31, 8, WAT) + up(592, 292, 90, RED, 5)
two('expl.3.2', 'The same 2 spoons of water in each', g1, g2, ('a wide plate', 'a narrow glass'), 'The more water at the top, the more gets out')
r = random.Random(9)
d1 = f'<rect x="32" y="375" width="351" height="108" rx="8" fill="{WAT}"/>' + line([(30, 375), (385, 375)], 4) + mols([(110, 180), (290, 250)], .9) + ''.join(up(x, 365, 80, RED, 5) for x in (130, 207, 284))
d2 = f'<rect x="417" y="375" width="351" height="108" rx="8" fill="{WAT}"/>' + line([(415, 375), (770, 375)], 4) + mols([(460 + 66 * i + 20 * (j % 2), 130 + 58 * j) for j in range(4) for i in range(5)], .9) + up(440, 365, 90, RED, 5) + arrow(592, 325, 592, 365, 5, RED) + arrow(690, 325, 690, 365, 5, RED)
two('expl.3.3', 'How much water the air already has', d1, d2, ('a dry day', 'a sticky day'), 'In sticky air, a lot of them come back down')

# ---- 4 steam ----
def kettle(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M90,-60 L170,-130 L190,-112 L110,-10 Z', STEEL) + path('M-95,70 Q-115,-70 -50,-90 L50,-90 Q115,-70 95,70 Z', STEEL) + path('M-60,-90 Q0,-180 60,-90', w=14) + rect(-22, -108, 44, 20, '#3b3f52', 6) + '</g>'
b = table(480) + kettle(230, 405, 1.05) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#9db8ca" stroke-width="3"/>' for x, y, r in ((545, 185, 40), (590, 145, 52), (650, 165, 46), (620, 105, 44), (560, 125, 36)))
b += mist(600, 90, 40, 110, 110, 5) + el(482, 230, 42, 24, '#ffffff').replace('class="o"', f'fill-opacity=".4" stroke="{RED}" stroke-width="4" stroke-dasharray="8 7"') + line([(482, 258), (505, 330)], 4) + big(560, 358, 'a clear gap:', 26) + big(560, 390, 'real steam, invisible', 26) + line([(690, 195), (700, 230)], 4) + big(685, 258, 'tiny drops', 26)
save('expl.4.0', 'Look close to the spout', b)

# ---- 5 condensation ----
b = ''
for k, (pts, L, lab) in enumerate((([(60, 160), (150, 130), (120, 250), (200, 220)], 34, 'warm: fast'), ([(90, 190), (160, 170), (100, 260), (180, 260)], 12, 'cooler: slow'), ([(100, 330), (146, 330), (122, 290), (168, 290)], 0, 'they stick: a drop'))):
    x = 20 + k * 260
    b += panel(x, 100, 240, 330, '#eef6fb') + line([(x, 380), (x + 240, 380)], 4) + f'<rect x="{x+2}" y="382" width="236" height="46" fill="{STEEL}"/>'
    if k == 2: b += path(f'M{x+50},380 Q{x+50},250 {x+135},250 Q{x+215},250 {x+215},380 Z', WAT)
    b += mols([(x + a, y + (20 if k == 2 else 0)) for a, y in pts]) + (''.join(fa(x + a, y, an, L) for (a, y), an in zip(pts, (20, 60, 200, 100))) if L else '') + big(x + 120, 475, lab, 26)
save('expl.5.0', 'What the cold does to them', b, 'The grey strip is something cold, like steel')
b = table(480) + tumbler(400, 250, 190, 260) + ice(355, 245, 50) + ice(415, 235, 50) + ice(450, 255, 40) + ''.join(drop(x, y, .62) for x, y in ((330, 320), (350, 400), (368, 455), (435, 330), (455, 410), (410, 440), (470, 300), (388, 350), (418, 385)))
b += mols([(110, 190), (190, 290), (90, 370), (210, 430), (690, 200), (620, 300), (710, 380), (600, 430)], 1.1) + arrow(222, 300, 305, 320, 6, RED) + arrow(240, 430, 318, 420, 6, RED) + arrow(590, 306, 498, 325, 6, RED) + arrow(570, 428, 486, 420, 6, RED) + big(400, 130, 'ice inside', 27) + big(140, 130, 'water in the air', 27) + big(660, 130, 'you can’t see it', 27)
save('expl.5.1', 'The drops come from the air', b)

# ---- 6 cold high up ----
def blob(x, y, r, n, seed):
    R = random.Random(seed); pts = []
    while len(pts) < n:
        a, q = R.random() * 6.283, math.sqrt(R.random()) * (r - 14); p = (x + q * math.cos(a), y + q * math.sin(a))
        if all((p[0] - u) ** 2 + (p[1] - v) ** 2 > (r * .24) ** 2 for u, v in pts): pts.append(p)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + ''.join(dot(*p, 7, '#4b5a86') for p in pts)
b = sky() + f'<rect y="520" width="800" height="80" fill="{LAND}"/>' + blob(330, 455, 48, 12, 2) + blob(330, 305, 66, 12, 5) + blob(330, 145, 84, 12, 8) + arrow(330, 403, 330, 376, 7, RED) + arrow(330, 236, 330, 233, 7, RED)
b += ''.join(line([(460, y), (500, y)], 4) + big(515, y + 9, s, 26, INK, 'start') for y, s in ((145, '2 km up: 10 degrees'), (305, '1 km up: 20 degrees'), (465, 'ground: 30 degrees'))) + big(130, 455, 'squeezed', 26) + big(130, 145, 'spread out', 26) + big(130, 305, 'less squeezed', 26)
save('expl.6.0', 'The same 12 bits of air, going up', b, '')
def pump(x, h, n):
    top = 470 - h - 22  # the rod never changes its length, so the handle goes down with it
    b = rect(x - 55, 290, 110, 180, '#eef6fb', 6) + rect(x - 51, top, 102, 22, '#3b3f52', 4) + rect(x - 8, top - 120, 16, 120, '#8d93a3', 3) + rect(x - 60, top - 140, 120, 22, '#3b3f52', 8)
    return b + ''.join(dot(x - 38 + 25.5 * (k % 4), 470 - h * ((k // 4) + .5) / 3, 6, '#4b5a86') for k in range(n))
save('expl.6.1', 'Inside a cycle pump', pump(210, 145, 12) + pump(590, 56, 12) + arrow(590, 120, 590, 235, 9, RED) + big(660, 175, 'push', 28) + big(210, 515, 'spread out', 27) + big(590, 515, 'squeezed, and warmer', 27), 'If squeezing warms air, spreading out cools it')

# ---- 7 specks ----
b = ''
for k, (x, r, lab) in enumerate(((130, 14, 'a speck'), (370, 46, 'water sticks to it'), (645, 100, 'a cloud drop'))):
    b += (circ(x, 290, r + 16, WAT) if k else '') + circ(x, 290, 14, SPECK) + big(x, 455, lab, 27)
b += mols([(70, 210), (190, 230), (80, 370), (300, 200), (440, 210), (300, 380), (440, 390)]) + arrow(190, 290, 260, 290, 7, RED) + arrow(450, 290, 505, 290, 7, RED)
save('expl.7.0', 'How one cloud drop begins', b, 'Brown: a grain of dust, salt or smoke')
b = table(440) + jar(210, 170, 210, 270, 0) + jar(590, 170, 210, 270, 0) + ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#ffffff"/>' for x, y, q in ((160, 260, 36), (205, 235, 44), (255, 265, 38), (210, 300, 44))) + mist(210, 210, 46, 150, 130, 7)
b += big(210, 130, 'ordinary air', 28) + big(590, 130, 'dust taken out', 28) + big(210, 490, 'a cloud', 30) + big(590, 490, 'no cloud', 30, RED)
save('expl.7.1', 'What John Aitken saw in 1880', b, 'Both jars had just as much water in the air')

# ---- 8 why a cloud stays up ----
b = ''.join(f'<circle cx="{106+12*k}" cy="210" r="5.5" fill="{WAT}" stroke="{INK}" stroke-width="1.5"/>' for k in range(50)) + line([(100, 250), (700, 250)], 5) + line([(100, 235), (100, 265)], 5) + line([(700, 235), (700, 265)], 5) + big(400, 295, '1 millimetre, made much bigger', 28) + big(400, 165, '50 cloud drops in a row', 30)
b += rect(100, 400, 600, 90, '#f2d23c', 4) + ''.join(line([(100 + 20 * k, 400), (100 + 20 * k, 400 + (44 if k % 10 == 0 else 24))], 3) for k in range(31)) + ''.join(big(100 + 200 * k + (14 if k == 0 else -14 if k == 3 else 0), 478, str(k), 28) for k in range(4)) + big(400, 385, 'your ruler: 1 millimetre is one small gap', 25)
save('expl.8.0', 'How small a cloud drop is', b)
b = cloud(195, 300, 1.5, '#ffffff') + big(195, 300, '500,000 kg', 31) + big(195, 335, 'of water', 28) + big(425, 315, '=', 56) + ''.join(elephant(478 + 32 * i, 128 + 39 * j, .52) for j in range(10) for i in range(10)) + big(620, 530, '100 elephants', 28) + big(210, 530, 'one puffy cloud', 28)
save('expl.8.2', 'A cloud is heavy', b)
b = sky() + cloud(400, 235, 1.9) + ''.join(arrow(x, 520, x, 370, 9, RED) for x in (270, 360, 450, 540)) + mist(400, 170, 34, 230, 90, 9) + ''.join(arrow(x, 245, x, 268, 4) for x in (330, 400, 470)) + f'<rect y="535" width="800" height="70" fill="{LAND}"/>' + big(130, 420, 'warm air', 27) + big(130, 452, 'going up', 27) + big(690, 410, 'drops sink', 26) + big(690, 442, 'very slowly', 26)
save('expl.8.1', 'Why the drops don’t come down', b)

# ---- 9 a million drops ----
def cube(x, y, a, n, f):
    d = a * .45; b = ''
    N = a * n; D = d * n
    b += poly([(x, y), (x + D, y - D), (x + D + N, y - D), (x + N, y)], '#cfe9f7') + poly([(x + N, y), (x + N + D, y - D), (x + N + D, y - D + N), (x + N, y + N)], '#7fb8de') + rect(x, y, N, N, f, 0)
    for i in range(1, n): b += line([(x + a * i, y), (x + a * i, y + N)], 3) + line([(x, y + a * i), (x + N, y + a * i)], 3) + line([(x + a * i, y), (x + a * i + D, y - D)], 3) + line([(x + d * i, y - d * i), (x + d * i + N, y - d * i)], 3) + line([(x + N + d * i, y - d * i), (x + N + d * i, y - d * i + N)], 3) + line([(x + N, y + a * i), (x + N + D, y + a * i - D)], 3)
    return b
save('expl.9.0', 'Twice as wide needs 8', cube(110, 330, 90, 1, WAT) + cube(400, 290, 90, 2, WAT) + big(175, 480, '1 block', 28) + big(530, 530, '2 wide, 2 tall, 2 deep: 8 blocks', 27), '2 × 2 × 2 = 8')
b = circ(520, 310, 215, WAT) + f'<circle cx="130" cy="310" r="2.2" fill="{INK}"/>' + arrow(130, 220, 130, 292, 5, RED) + big(130, 200, 'a cloud drop', 27) + big(130, 360, 'this small dot', 25) + big(520, 300, 'a raindrop', 32) + big(520, 340, '100 times wider', 27)
save('expl.9.1', 'How much bigger it has to grow', b, '100 × 100 × 100 = 10 lakh, which is a million')
b = ''
for k in range(3):
    x = 30 + 258 * k; r = (26, 36, 52)[k]; y = (190, 280, 350)[k]
    b += panel(x, 95, 232, 385, '#eef6fb') + circ(x + 116, y, r, WAT) + arrow(x + 116, y + r + 10, x + 116, y + r + 52, 6, RED)
    small = [(60, 150), (165, 165), (75, 260), (150, 300), (112, 330), (60, 400), (170, 395), (110, 430)]
    b += ''.join(circ(x + a, c, 9, WAT) for a, c in small if (k < 2 or c < 420) and (c > y + 75 or abs(a - 116) > r + 12) and not (k and c < y - 20 and abs(a - 116) < 60)) + big(x + 116, 520, ('a bigger one falls', 'bumps, and joins', 'grows, and falls faster')[k], 23)
save('expl.9.2', 'Way one: drops join', b, 'This happens in warm clouds')
b = ''
for k in range(3):
    x = 30 + 258 * k
    b += panel(x, 95, 232, 385, '#eef6fb' if k < 2 else SKY)
    if k < 2: b += snow(x + 116, 280, (34, 80)[k], '#3f86c6', 6) + ''.join(circ(x + a, c, 9, WAT) for a, c in ([(40, 150), (190, 160), (50, 400), (180, 420), (110, 140), (40, 280), (195, 290), (115, 420)][:8 if k == 0 else 3]))
    else: b += snow(x + 116, 170, 46, '#3f86c6', 6) + arrow(x + 116, 232, x + 116, 275, 6, RED) + circ(x + 116, 328, 30, WAT) + arrow(x + 116, 380, x + 116, 430, 6, RED) + big(x + 116, 465, 'warmer air', 23)
    b += big(x + 116, 520, ('a small ice crystal', 'takes their water', 'falls, and melts')[k], 24)
save('expl.9.3', 'Way two: ice grows', b, 'This happens in the cold top of a tall cloud')

# ---- 10 where the rain goes ----
b = ''.join(bucket(75 + 72 * (k % 10), 210 + 130 * (k // 10), 1.05, WAT if k < 13 else SEA) for k in range(20))
b += big(400, 125, 'Out of 20 buckets of rain on land', 28) + circ(120, 475, 15, WAT) + big(150, 485, '13 go back up into the air', 28, INK, 'start') + circ(120, 525, 15, SEA) + big(150, 535, '7 reach the sea, by river and underground', 28, INK, 'start')
save('expl.10.0', 'Where the rain goes', b)
b = sky() + path('M-5,620 L-5,300 Q200,210 330,330 Q440,420 560,440 L560,620 Z', SOIL) + path('M-5,300 Q200,210 330,330 Q440,420 560,440', w=16, col=LAND) + sea(555, 450, 250) + rain(60, 90, 420, 100, 12, 2)
b += path('M240,252 Q330,330 440,408 Q500,436 560,446', w=14, col=SEA) + path('M-5,470 Q200,440 380,480 Q480,500 560,500 L560,620 L-5,620 Z', '#8fb7cf') + ''.join(arrow(x, y, x, y + 75, 5, '#2f6fb5') for x, y in ((70, 320), (150, 300), (250, 330))) + arrow(345, 548, 500, 552, 6, '#2f6fb5') + tree(110, 282, .8) + up(178, 210, 90, RED) + up(380, 340, 90, RED) + num(215, 145, 1) + num(470, 380, 2) + num(195, 420, 3)
b += rect(500, 190, 285, 130, '#ffffff', 10) + big(515, 222, '1  back into the air', 24, INK, 'start') + big(515, 260, '2  down the river', 24, INK, 'start') + big(515, 298, '3  into the ground', 24, INK, 'start') + big(175, 560, 'water between the grains', 24) + big(680, 545, 'the sea', 28, '#fff')
save('expl.10.1', 'Three ways the rain can go', b)

# ---- 11, 12 salt ----
salt = lambda x, y, s=15: rect(x - s / 2, y - s / 2, s, s, '#ffffff', 2)
b = sky() + sun(700, 110, 34) + f'<rect class="o" x="-10" y="300" width="820" height="320" fill="{SEA}"/>' + mols([(90, 350), (210, 380), (330, 345), (450, 385), (570, 350), (690, 380), (130, 460), (260, 490), (400, 455), (540, 490), (660, 455)], 1.1) + ''.join(salt(x, y, 22) for x, y in ((150, 400), (290, 420), (400, 350), (510, 430), (630, 410), (740, 340), (70, 430), (340, 500), (600, 510)))
b += mols([(150, 200), (290, 160), (430, 205), (560, 165)], 1.1) + ''.join(arrow(x, y, x, y - 45, 6, RED) for x, y in ((150, 175), (290, 135), (430, 180), (560, 140))) + big(400, 272, 'only water goes up', 27) + salt(255, 557, 22) + big(280, 567, 'salt stays in the sea', 27, '#fff', 'start')
save('expl.11.0', 'The Sun on the sea', b)
b = sky() + sun(620, 120, 30) + f'<path class="o" d="M-10,620 L-10,270 L90,270 L190,350 L190,470 L640,470 L640,350 L810,350 L810,620 Z" fill="#a9a29a"/>' + f'<path class="o" d="M172,350 L640,350 L640,470 L190,470 L190,350 Z" fill="{SEA}"/>' + f'<path class="o" d="M190,455 L640,455 L640,500 L190,500 Z" fill="#7d6a55"/>' + path('M-5,262 L92,262 L186,338', w=16, col=SEA)
b += ''.join(salt(x, y, 20) for x, y in ((20, 250), (80, 250), (140, 292), (160, 420), (232, 400))[:3]) + ''.join(salt(x, y, 20) for x, y in ((240, 385), (300, 420), (360, 380), (420, 425), (480, 385), (540, 420), (600, 385))) + ''.join(salt(x, 478, 20) for x in (330, 400)) + rect(660, 338, 130, 24, '#ffffff', 4)
b += ''.join(up(x, 325, 90, '#2f6fb5', 6) for x in (330, 410, 490)) + arrow(30, 215, 120, 215, 8, RED) + big(95, 190, 'salt in', 27, RED) + arrow(365, 415, 365, 462, 8, RED) + big(415, 540, 'salt out: into the mud', 26, '#fff') + bend('M600,330 Q650,280 700,325', 700, 325, 45, 8, RED) + big(690, 265, 'salt out:', 26, RED) + big(725, 400, 'a dried-up', 23, '#fff') + big(725, 430, 'bit of sea', 23, '#fff') + big(300, 205, 'only water goes up', 26, '#2f6fb5')
save('expl.12.0', 'Salt comes in, and salt goes out', b, '')

# ---- 13 plants ----
b = sky() + f'<rect class="o" x="-10" y="400" width="820" height="220" fill="{SOIL}"/>' + ''.join(path(d, w=9, col='#8a5a30') for d in ('M400,400 Q360,460 270,500', 'M400,400 Q400,480 380,545', 'M400,400 Q450,460 540,500')) + circ(300, 190, 78, '#5fae4a') + circ(500, 190, 78, '#5fae4a') + circ(400, 130, 88, '#5fae4a') + circ(400, 210, 70, '#5fae4a') + rect(376, 250, 48, 155, '#9a6a3c', 4)
b += arrow(400, 385, 400, 275, 9, '#8fd3ff') + arrow(290, 495, 360, 452, 6, '#8fd3ff') + arrow(520, 495, 440, 452, 6, '#8fd3ff') + up(250, 120, 80, RED) + up(560, 120, 80, RED) + up(640, 200, 80, RED) + up(170, 200, 80, RED) + num(560, 545, 1) + big(592, 555, 'roots drink', 26, INK, 'start') + num(470, 330, 2) + big(502, 340, 'up the trunk', 26, INK, 'start') + num(640, 260, 3) + big(672, 270, 'leaves', 26, INK, 'start')
save('expl.13.0', '', b + big(130, 330, 'red: water leaving', 25, RED) + big(140, 362, 'as a gas', 25, RED))
b = path('M60,300 Q180,130 380,290 Q190,460 60,300 Z', '#8ecb6a') + path('M60,300 L380,290', w=5) + ''.join(path(f'M{x},297 l-30,{-52 if s else 52}', w=3) for x in (150, 220, 290) for s in (0, 1)) + circ(250, 330, 14, '#ffffff') + line([(262, 322), (420, 170)], 3) + line([(262, 340), (420, 440)], 3) + circ(560, 300, 175, '#cfe8b8')
b += ''.join(el(x - 15, y, 13, 32, '#5fae4a', 8) + el(x + 15, y, 13, 32, '#5fae4a', -8) + el(x, y, 6, 22, INK) for x, y in ((480, 260), (600, 260), (530, 390), (640, 365))) + mols([(600, 165), (700, 290)], .8) + arrow(600, 222, 600, 192, 4, RED) + arrow(660, 335, 684, 312, 4, RED) + big(200, 470, 'the underside of a leaf', 26) + big(560, 520, 'the black holes, zoomed in', 26)
save('expl.13.1', 'Where the water gets out', b, 'They are far too small to see with your eyes')
b = sky() + sea(-5, 430, 180) + f'<rect class="o" x="172" y="430" width="640" height="190" fill="{LAND}"/>' + ''.join(cloud(x, 140, .62, '#aeb6c4') + rain(x - 40, 180, 80, 110, 4, 2) for x in (270, 480, 690)) + ''.join(tree(x, 450, .8) for x in (225, 290, 435, 500, 645, 710)) + bend('M90,410 Q100,200 195,150', 195, 150, -28, 6, RED) + bend('M340,340 Q375,240 405,160', 405, 160, -65, 6, RED) + bend('M550,340 Q585,240 615,160', 615, 160, -65, 6, RED) + big(80, 530, 'the sea', 27, '#fff') + big(490, 530, 'further and further from the sea', 27)
save('expl.13.2', 'The same water rains again and again', b)

# ---- 14, 15 energy ----
q = [(x, y) for x, y in ((70, 330), (135, 345), (200, 325), (270, 345), (335, 330), (100, 395), (170, 400), (240, 395), (310, 400))]
def skinp(x, fast, title):
    b = panel(x, 110, 365, 380, '#eef6fb') + f'<rect x="{x+2}" y="300" width="361" height="130" fill="{WAT}"/>' + f'<rect x="{x+2}" y="430" width="361" height="58" fill="{SKIN}"/>' + line([(x, 300), (x + 365, 300)], 4) + line([(x, 430), (x + 365, 430)], 4) + big(x + 182, 470, 'your skin', 26)
    for k, (a, c) in enumerate(q):
        f = k in (0, 2, 4)
        if f and not fast: continue
        b += mol(x + a, c, k * 77, .9) + fa(x + a, c, (-60 if f else (k * 67) % 360), 26 if f else 6, 4, RED if f else INK)
    if not fast: b += ''.join(mol(x + a, c, a, .9) + fa(x + a, c, -60, 26, 4, RED) for a, c in ((80, 210), (190, 190), (300, 215)))
    return b + big(x + 182, 530, title, 27)
save('expl.14.0', 'The fast ones leave', skinp(25, True, 'wet skin') + skinp(410, False, 'only slow ones are left'), 'Slow molecules mean cooler water, so it feels cold')
b = coast() + cloud(630, 158, .95, '#aeb6c4') + rain(560, 208, 140, 75, 6, 2) + ''.join(arrow(x, 410, x, 300, 9, RED) for x in (110, 190, 270)) + arrow(460, 190, 460, 290, 9, '#2f6fb5') + arrow(600, 360, 510, 412, 9, '#2f6fb5')
b += tag(200, 245, 'the Sun lifts it', 27, RED) + tag(606, 475, 'the Earth pulls it down', 25, '#2f6fb5')
save('expl.15.0', 'Who does the work', b)
b = sky() + sun(110, 130, 40) + sea(-5, 440, 810) + cloud(600, 170, 1.2, '#ffffff') + ''.join(line([(x1, 195), (x2, 410)], 8, f'stroke="{AMB}"') for x1, x2 in ((95, 90), (122, 160), (150, 230))) + bend('M330,415 Q340,230 480,185', 480, 185, -16, 9, RED) + ''.join(wl([(x + 7 * math.sin(t * .9), y + d * 5 * t) for t in range(9)], AMB, 8) for x, y, d in ((530, 255, 1), (600, 260, 1), (670, 255, 1)))
b += num(60, 500, 1) + big(95, 510, 'the Sun warms the sea', 26, '#fff', 'start') + num(330, 300, 2) + big(370, 335, 'the vapour', 25, INK, 'start') + big(370, 365, 'takes it up', 25, INK, 'start') + num(560, 340, 3) + big(595, 350, 'heat comes out', 25, INK, 'start')
save('expl.16.0', 'Follow the energy', b, '')
b = panel(25, 100, 360, 370, SKY) + panel(415, 100, 360, 370, SKY) + mols([(90, 180), (200, 150), (310, 200), (130, 300), (260, 290), (200, 400)], 1.1) + path('M500,290 a95,95 0 1 1 190,0 a95,95 0 1 1 -190,0 Z', WAT) + mols([(555, 250), (610, 245), (645, 290), (580, 300), (540, 330), (620, 345)], 1.1)
b += ''.join(wl([(595 + 110 * math.cos(a) + 3 * t * math.cos(a) * 3.3 - 7 * math.sin(t * .9) * math.sin(a), 290 + 110 * math.sin(a) + 3 * t * math.sin(a) * 3.3 + 7 * math.sin(t * .9) * math.cos(a)) for t in range(0, 7)], AMB, 7) for a in [k * math.pi / 4 for k in range(8)]) + big(205, 515, 'a gas', 28) + big(595, 515, 'they join: heat comes out', 27)
save('expl.17.0', 'When they become a drop', b, 'Yellow: the heat warms the air around')
b = sky() + f'<rect y="500" width="800" height="110" fill="{LAND}"/>' + cloud(130, 400, .75) + cloud(370, 390, .85) + cloud(375, 310, .8) + cloud(360, 245, .6) + ''.join(cloud(640, y, s, f) for y, s, f in ((400, 1.15, '#8d95a8'), (320, 1.05, '#a3abbb'), (240, 1.0, '#c3c9d4'), (165, 1.05, '#e6eaf0'), (115, 1.3, '#ffffff'))) + ''.join(arrow(x, 490, x, 450, 7, RED) for x in (130, 370)) + big(130, 545, '1 o’clock', 27) + big(370, 545, '2 o’clock', 27) + big(640, 545, '4 o’clock', 27) + poly([(640, 430), (610, 475), (632, 475), (618, 505), (662, 462), (640, 462), (662, 430)], '#ffd84a')
save('expl.17.1', '', b + big(260, 60, 'One cloud, one afternoon', 33))

# ---- 16, 17, 18 monsoon ----
M = Map(150, 75, 16.6)
b = seabg() + M.draw() + M.ghats()
for a, z in (((66, 8), (72.5, 13)), ((66, 13.5), (71.8, 17.5)), ((70.3, 7.2), (75.8, 9.2))): b += arrow(*M.p(*a), *M.p(*z), 10, '#2f6fb5')
c = M.p(90.5, 15); d = M.p(91.2, 24.2); b += bend(f'M{M.p(83,9.5)[0]},{M.p(83,9.5)[1]} Q{c[0]},{c[1]} {d[0]:.0f},{d[1]:.0f}', d[0], d[1], -82, 10, '#2f6fb5')
b += ''.join(poly([(x - 8, y + 8), (x, y - 10), (x + 8, y + 8)], '#8a9a5a') for x, y in (M.p(90.6, 25.6), M.p(91.8, 25.6))) + big(95, 250, 'Arabian', 25) + big(95, 280, 'Sea', 25) + big(590, 430, 'Bay of Bengal', 25) + big(590, 150, 'Meghalaya hills', 25) + line([(590, 160), M.p(91.4, 26.2)], 3) + big(105, 372, 'Western Ghats', 24) + line([(192, 366), M.p(73.5, 19)], 3) + big(690, 560, 'blue: wet wind', 25, '#2f6fb5')
save('expl.18.0', 'The wet winds of June to September', b)
def ridge(x0=300): return path(f'M{x0-150},500 Q{x0-90},480 {x0-40},330 Q{x0},210 {x0+40},250 L{x0+120},370 L810,400 L810,620 L{x0-150},620 Z', '#9fb07a')
b = sky() + sea(-5, 500, 190) + ridge(330) + cloud(260, 150, 1.05, '#8d95a8') + cloud(350, 130, .8, '#aeb6c4') + rain(180, 205, 130, 130, 6, 2) + bend('M20,420 Q150,410 215,300', 215, 300, -58, 9, '#2f6fb5') + arrow(430, 200, 640, 300, 9, AMB) + circ(180, 498, 9, RED) + circ(560, 388, 9, RED) + sun(735, 120, 30)
b += big(85, 375, 'wet wind', 26) + big(670, 230, 'hardly any', 25) + big(670, 262, 'water left', 25) + tag(215, 540, 'Mumbai: 2,200 mm', 24) + tag(590, 445, 'Pune: 700 mm', 24) + big(368, 335, 'the', 24) + big(368, 365, 'mountains', 24)
save('expl.19.0', 'Rain on one side, dry on the other', b, '')
b = sky() + sea(-5, 450, 400) + f'<rect class="o" x="395" y="440" width="420" height="180" fill="{WOOD}"/>' + sun(700, 110, 34) + ''.join(arrow(x, 420, x, 250, 9, RED) for x in (540, 640)) + arrow(180, 400, 480, 400, 10, '#2f6fb5') + big(590, 225, 'hot air goes up', 26, RED) + big(300, 370, 'wet sea air moves in', 26, '#2f6fb5') + big(190, 540, 'cooler sea', 28, '#fff') + big(600, 540, 'hot land', 28)
save('expl.20.0', 'Idea one: a giant sea breeze', b)
b = ''
for k, (x, off, lab) in enumerate(((205, 30, 'January'), (595, -66, 'July'))):
    b += circ(x, 300, 165, '#bfe0f3') + line([(x - 165, 300), (x + 165, 300)], 4, 'stroke="#6b7280"') + f'<g transform="translate({x+6} 268) scale(.24) translate(-376 -420)">' + M.draw() + '</g>' + ''.join(cloud(x + d, 300 + off, .28, '#8d95a8') for d in (-112, -56, 0, 56, 112)) + big(x, 510, lab, 30)
save('expl.20.1', 'Idea two: the rain belt moves north', b + arrow(385, 340, 385, 240, 8, RED), 'Line: the middle of the Earth. Yellow: India.')
b = sky() + sea(-5, 490, 160) + path('M150,500 L470,500 L560,190 L620,250 L810,260 L810,620 L150,620 Z', '#c9b17a') + poly([(560, 190), (541, 255), (566, 240), (583, 262), (602, 232)], '#fff') + ''.join(arrow(x, 240, x, 130, 8, RED) for x in (680, 750)) + bend('M60,440 Q300,440 430,360', 430, 360, -36, 10, '#2f6fb5') + cloud(400, 210, .9, '#8d95a8') + rain(340, 260, 120, 80, 5, 1) + big(705, 320, 'Tibet: high', 25) + big(705, 350, 'and hot', 25) + big(300, 550, 'India', 30) + big(570, 440, 'Himalaya', 27) + big(130, 410, 'wet wind', 26, '#2f6fb5')
save('expl.20.2', 'Idea three: a heater and a wall', b)

# ---- 19 Titan ----
b = panel(25, 90, 365, 440, SKY) + panel(410, 90, 365, 440, '#f2b978')
for x, lc, gc, ln, gn, t in ((25, SEA, LAND, 'sea of water', 'rock', 'Earth: 15 degrees'), (410, '#5b3a24', '#dfe9f2', 'sea of methane', 'ice, hard as rock', 'Titan: 180 below 0')):
    b += f'<path d="M{x+3},400 L{x+180},400 L{x+180},527 L{x+3},527 Z" fill="{lc}"/><path d="M{x+180},380 L{x+362},380 L{x+362},527 L{x+180},527 Z" fill="{gc}"/>' + cloud(x + 250, 190, .75, '#ffffff' if x < 100 else '#f7dfba') + ''.join(circ(x + 205 + 42 * i, 285 + 26 * (i % 2), 10 if x < 100 else 17, WAT if x < 100 else '#5b3a24') for i in range(3)) + up(x + 70, 385, 100, RED) + big(x + 92, 470, ln.split(' of ')[0] + ' of', 25, '#fff') + big(x + 92, 500, ln.split(' of ')[1], 25, '#fff') + big(x + 271, 455, gn.split(', ')[0], 25) + (big(x + 271, 487, gn.split(', ')[1], 25) if ',' in gn else '') + big(x + 182, 125, t, 27)
save('expl.21.1', 'The same kind of cycle', b, 'Methane: the main gas in piped cooking gas')

# ---- 20, 21 kinds of falling water ----
b = ''
for k, (n, top, bot) in enumerate((('drizzle', 'cool', 'cool'), ('rain', 'freezing', 'warm'), ('snow', 'freezing', 'freezing'))):
    x = 20 + 258 * k
    b += panel(x, 90, 244, 400, SKY) + (f'<rect x="{x+2}" y="280" width="240" height="208" fill="#fde3c0"/>' if bot == 'warm' else '') + cloud(x + 122, 160, .8, '#c3c9d4')
    b += (''.join(dot(x + 50 + 24 * (i % 7) + 10 * (i // 7 % 2), 240 + 50 * (i // 7), 4, '#3f86c6') for i in range(28)) if k == 0 else ''.join(snow(x + a, 245, 17, '#3f86c6', 4) for a in (60, 122, 184)) + ''.join(circ(x + a, y, 13, WAT) for a, y in ((60, 340), (122, 365), (184, 340), (90, 425), (155, 425))) if k == 1 else ''.join(snow(x + a, y, 17, '#3f86c6', 4) for a, y in ((60, 245), (122, 290), (184, 245), (70, 345), (180, 350), (122, 410), (60, 440), (190, 440))))
    b += big(x + 122, 530, n, 30)
b += big(400, 300, 'melts here', 25, RED)
save('expl.22.0', 'What falls depends on the cold', b, 'Orange: warm air. Blue: cold or cool air.')
b = panel(25, 90, 360, 420, SKY) + panel(415, 90, 360, 420, '#eef6fb') + cloud(203, 200, 1.25, '#8d95a8') + cloud(203, 325, 1.15, '#a3abbb') + ''.join(arrow(x, 480, x, 400, 9, RED) for x in (110, 205, 300)) + ''.join(circ(x, y, q, '#fff') for x, y, q in ((150, 210, 9), (230, 250, 13), (180, 320, 18), (255, 180, 8))) + big(205, 545, 'strong wind going up', 26) + ''.join(circ(595, 290, q, f) for q, f in ((140, '#dcebf5'), (112, '#ffffff'), (82, '#dcebf5'), (54, '#ffffff'), (26, '#dcebf5'))) + big(595, 545, 'a hailstone, cut open', 26)
save('expl.22.1', 'Hail grows inside the cloud', b)
b = circ(110, 290, 42, WAT) + path('M240,290 Q245,210 330,210 Q415,210 420,290 Q418,325 330,325 Q242,325 240,290 Z', WAT) + path('M500,330 Q510,190 600,190 Q690,190 700,330 Q680,320 655,300 Q600,240 545,300 Q520,322 500,330 Z', WAT) + ''.join(circ(x, y, 14, WAT) for x, y in ((520, 400), (600, 420), (680, 400))) + big(110, 480, 'small: round', 25) + big(330, 480, 'bigger: a bun', 25) + big(605, 480, 'too big: it breaks', 25) + ''.join(arrow(x, 440, x, 350, 5, RED) for x in (110, 330))
save('expl.23.0', 'What falling raindrops look like', b, 'Red: the air, pushing from below')

# ---- 22 how long ----
b = ''
for k, (n, t, f) in enumerate((('a puddle', 'hours or days', WAT), ('the air', 'about 9 days', '#ffffff'), ('a river', 'weeks or months', SEA), ('the sea', 'about 3,000 years', '#2f6fb5'), ('deep Antarctic ice', 'lakhs of years', '#e3f4fd'))):
    y = 100 + 92 * k
    b += panel(50, y, 700, 76, '#ffffff') + circ(100, y + 38, 24, f) + big(145, y + 48, n, 28, INK, 'start') + big(725, y + 48, t, 28, RED, 'end')
save('expl.24.0', 'How long water usually stays', b)
# ---- 23 people ----
b = sky() + path('M-5,620 L-5,330 L230,330 L230,430 L810,430 L810,620 Z', SOIL) + f'<path d="M-5,330 L196,330 L196,470 L-5,500 Z" fill="{SEA}"/>' + path('M196,310 L222,310 L250,470 L196,470 Z', '#a9adb8') + line([(250, 440), (560, 440)], 12, f'stroke="{SEA}"') + rect(330, 330, 20, 250, '#a9adb8', 3) + rect(315, 300, 50, 36, '#3b3f52', 5) + line([(365, 318), (400, 318), (400, 345)], 7, f'stroke="{SEA}"') + f'<rect x="0" y="550" width="800" height="60" fill="#8fb7cf"/>' + arrow(340, 560, 340, 470, 6, '#fff') + ''.join(line([(430 + 20 * k, 430), (430 + 20 * k, 400)], 5, 'stroke="#4f9a3a"') for k in range(6)) + ''.join(rect(x, 430 - h, 50, h, '#b9bcc6', 2) + ''.join(rect(x + 9 + 19 * i, 440 - h + 26 * j, 12, 14, '#fff3c9', 1) for i in range(2) for j in range(int(h // 30))) for x, h in ((590, 170), (646, 230), (702, 140))) + rect(570, 424, 210, 18, '#6b7280', 2) + cloud(675, 130, .8, '#aeb6c4') + rain(610, 180, 140, 50, 6, 1)
b += tag(105, 290, 'dam', 26) + tag(400, 270, 'pump', 26) + tag(480, 370, 'farm', 26) + tag(675, 490, 'cement', 26) + big(200, 590, 'water in the ground', 24)
save('expl.25.0', 'People in the water cycle', b)
def hold(x, n, f): return panel(x, 100, 340, 380, f) + ''.join(dot(x + 35 + 30 * (k % 10), 130 + 31 * (k // 10), 8, '#2f6fb5' if k < 100 else RED) for k in range(n))
save('expl.25.1', 'How much water vapour air can hold', hold(40, 100, '#eef6fb') + hold(420, 107, '#fde3c0') + big(210, 525, 'cooler air: 100', 28) + big(590, 525, '1 degree warmer: 107', 28), 'The 7 red ones are the extra')
# ---- 24 bacteria ----
bac = lambda x, y, s=1: el(x, y, 34 * s, 16 * s, '#b06fb0') + dot(x - 10 * s, y, 3 * s, '#fff') + dot(x + 10 * s, y, 3 * s, '#fff')
b = sky() + f'<rect y="500" width="800" height="110" fill="{LAND}"/>' + path('M90,470 Q170,360 300,450 Q190,540 90,470 Z', '#5fae4a') + bac(170, 450, .8) + bac(215, 472, .8) + cloud(400, 185, 1.3) + snow(400, 185, 48, '#3f86c6', 6) + bac(400, 185, .8) + path('M500,470 Q600,380 720,450 Q620,540 500,470 Z', '#5fae4a') + bac(610, 450, .8) + snow(640, 250, 26) + bac(640, 250, .45) + bend('M190,400 Q170,230 260,180', 260, 180, -30, 7, RED) + bend('M560,170 Q650,180 640,210', 640, 212, 100, 7, RED) + arrow(640, 290, 630, 380, 7, RED) + big(110, 250, 'wind carries', 25) + big(110, 280, 'them up', 25) + big(400, 300, 'ice grows on them', 25) + big(720, 330, 'they fall', 25)
save('expl.26.0', 'Purple: bacteria, made much bigger', b)
# ---- 25 how people found out ----
b = sky() + f'<path class="o" d="M-10,620 L-10,400 L330,400 Q450,380 520,200 Q560,120 610,210 Q690,380 810,420 L810,620 Z" fill="{SOIL}"/>' + f'<path class="o" d="M-10,400 L300,400 Q280,520 -10,530 Z" fill="{SEA}"/>' + path('M230,480 Q430,560 520,470 Q570,400 560,260', w=22) + path('M230,480 Q430,560 520,470 Q570,400 560,260', w=15, col=SEA) + path('M560,250 Q610,330 680,390 Q740,420 805,430', w=12, col=SEA) + big(120, 460, 'the sea', 28, '#fff') + big(330, 575, 'a secret passage?', 27, '#fff') + tag(680, 250, 'a spring', 26)
save('expl.27.0', 'What people used to think', b)
b = ''.join(bucket(110 + 116 * k, 190, 1.6) for k in range(6)) + bucket(400, 405, 1.6, SEA) + big(400, 140, 'the rain on that land: 6 buckets', 28) + big(400, 365, 'the river: only 1 bucket', 28)
save('expl.27.1', 'What Pierre Perrault measured', b, 'So the rain is more than enough')

# ---- words ----
r = random.Random(12)
b = blob(400, 270, 165, 30, 12).replace('stroke-dasharray="10 8"', '').replace('#ffffff', '#f6c1c1') + poly([(385, 434), (415, 434), (424, 460), (376, 460)], '#f6c1c1') + big(400, 510, 'air, spread out in the whole balloon', 28)
save('term.2', 'A gas fills all its space', b)
b = '<rect width="800" height="600" fill="#dfe6ea"/>' + path('M300,620 L380,330 L420,330 L500,620 Z', '#9aa1ac') + ''.join(f'<g opacity="{o}">' + tree(x, y, s) + '</g>' for x, y, s, o in ((140, 520, 1.5, 1), (655, 520, 1.5, 1), (270, 420, .9, .5), (525, 420, .9, .5), (335, 365, .55, .22), (465, 365, .55, .22))) + big(400, 560, 'near: clear', 27) + big(400, 225, 'far: hidden by the fog', 27)
save('term.10', 'Fog: a cloud on the ground', b)

# ---- the steps ----
b = tile(60, 150, 300, '#f6e3bd') + tile(440, 150, 300, '#c6bba6') + handprint(590, 325, 1.5, '#5d7d94') + sun(210, 105, 15) + big(210, 315, '?', 90, RED) + big(210, 495, 'sun: gone', 28) + big(590, 495, 'shade: still wet', 28)
save('setup.a1.1', 'Where did the water go?', b)
b = table(430) + panel(150, 110, 500, 370, '#fffdf5') + ''.join(cloud(x, 220, s, '#dcebf5') + big(x, 330, t, 26) + big(x, 370, f, 26, RED) for x, s, t, f in ((240, .7, 'start', '4 fingers'), (400, .5, '5 minutes', '3 fingers'), (555, .2, '10 minutes', '1 finger'))) + big(400, 440, 'an example', 24)
save('setup.a3.2', 'Compare your three numbers', b)
MM = Map(160, 75, 16.6)
def route(lab=True):
    b = seabg() + MM.draw() + MM.ghats(); pts = [MM.p(*q) for q in ((68.5, 6.5), (76.2, 9.9), (74.2, 14.2), (72.8, 19), (77.2, 28.6))]
    return b + line(pts, 7, f'stroke="{RED}"') + ''.join(circ(*p, 7, '#fff') for p in pts[1:])
n = lambda x, y, s, f: rect(x, y, len(s) * 14.5 + 20, 38, f, 3) + big(x + len(s) * 7.25 + 10, y + 27, s, 24)
k, mu, pu = MM.p(76.2, 9.9), MM.p(72.85, 19), MM.p(73.85, 18.5)
b = route() + circ(*pu, 7, AMB) + n(40, mu[1] - 30, 'Mumbai', '#8fc4f0') + line([(148, mu[1] - 10), (mu[0] - 8, mu[1])], 3) + n(pu[0] + 40, pu[1] - 8, 'Pune', '#ffe07a') + line([(pu[0] + 8, pu[1]), (pu[0] + 40, pu[1] + 10)], 3) + n(k[0] + 50, k[1] - 5, 'about 1 June', '#ffffff') + big(MM.p(79.3, 0)[0], MM.p(0, 25.8)[1], 'Delhi', 25) + big(95, 470, 'red: string', 25, RED)
save('setup.a5.1', 'Trace the monsoon', b, '')
me = MM.p(91.6, 25.4)
b = seabg() + MM.draw() + bend(f'M520,470 Q560,380 {me[0]:.0f},{me[1]+24:.0f}', me[0], me[1] + 24, -75, 9, '#2f6fb5') + circ(*me, 9, RED) + n(520, 130, 'Mawsynram', '#8fc4f0') + line([(590, 168), (me[0], me[1] - 9)], 3) + big(590, 510, 'wet wind from the', 25) + big(590, 540, 'Bay of Bengal', 25) + big(330, 250, 'India', 34)
save('setup.a5.2', 'One of the wettest places on Earth', b)
def pegs(L, y=170, times=None, x0=20, w=122):
    b = line([(0, y), (800, y)], 5)
    for i, s in enumerate(L):
        x = x0 + i * (w + 6); b += rect(x, y + 6, w, 130, '#fffdf5', 4) + rect(x + w / 2 - 8, y - 18, 16, 38, AMB, 3)
        for j, t in enumerate(s.split('|')): b += big(x + w / 2, y + 60 + 30 * j, t, 23)
        if times: b += ''.join(big(x + w / 2, y + 170 + 28 * j, t, 23, RED) for j, t in enumerate(times[i].split('|')))
    return b
ORD = ['PUDDLE', 'PLANT', 'AIR', 'RIVER', 'SEA', 'DEEP|ICE']
save('setup.a6.0', 'Peg up your guess', pegs(['RIVER', 'AIR', 'DEEP|ICE', 'PUDDLE', 'SEA', 'PLANT']) + big(60, 400, 'shortest stay', 26, INK, 'start') + big(740, 400, 'longest stay', 26, INK, 'end') + arrow(290, 391, 510, 391, 7, RED), 'This is one child’s first guess, before looking')
TM = ['hours|or days', 'hours|to days', 'about|9 days', 'weeks to|months', 'about|3,000|years', 'lakhs|of years']
save('setup.a6.1', 'Write the times and move the cards', pegs(ORD, 150, TM) + big(400, 470, 'This is the right order', 29))
save('setup.a6.2', 'Walk from short to long', pegs(ORD, 130) + kid(90, 390, '#2f9e8f', 1) + arrow(170, 470, 720, 470, 8, RED))
save('flow.a6', 'Where does a drop stay the longest?', line([(0, 150), (800, 150)], 5) + ''.join(rect(x + 52, 132, 16, 38, AMB, 3) for x in (60, 330, 600)) + table(480) + ''.join(f'<g transform="rotate({a} {x + 70} {y + 50})">' + rect(x, y, 140, 100, '#fffdf5', 4) + ''.join(big(x + 70, y + 60 - 14 * (len(t.split('|')) - 1) + 30 * j, u, 26) for j, u in enumerate(t.split('|'))) + '</g>' for x, y, a, t in ((70, 250, -9, 'SEA'), (320, 235, 6, 'PUDDLE'), (580, 255, -5, 'AIR'), (150, 390, 7, 'DEEP|ICE'), (400, 385, -6, 'PLANT'), (620, 395, 8, 'RIVER'))))
# games
bead = {'SEA': '#2f6fb5', 'CLOUD': '#ffffff', 'RIVER': '#2f9e4f', 'GROUND': '#8a5a30', 'PLANT': '#a8dc7a', 'ANIMAL': RED, 'ICE': '#8a63b8', 'DEW': '#ffd84a'}
def bracelet(x, y, r, L): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(circ(x + r * math.cos(i * 2 * math.pi / len(L) - 1.57), y + r * math.sin(i * 2 * math.pi / len(L) - 1.57), r * .24, bead[c]) for i, c in enumerate(L))
T1 = ['SEA', 'SEA', 'CLOUD', 'SEA', 'CLOUD', 'RIVER', 'SEA', 'CLOUD', 'RIVER', 'PLANT']; T2 = ['SEA', 'CLOUD', 'ICE', 'ICE', 'ICE', 'RIVER', 'GROUND', 'PLANT', 'CLOUD', 'SEA']
b = ''.join(rect(30 + 190 * (i % 4), 330 + 90 * (i // 4), 170, 74, '#fffdf5', 8) + circ(58 + 190 * (i % 4), 367 + 90 * (i // 4), 14, c) + big(82 + 190 * (i % 4), 376 + 90 * (i // 4), nme, 23, INK, 'start') for i, (nme, c) in enumerate(bead.items())) + bracelet(290, 195, 90, T1) + rect(470, 145, 100, 100, '#fff', 16) + ''.join(dot(520 + a, 195 + c, 9) for a, c in ((0, 0), (-28, -28), (28, 28), (-28, 28), (28, -28)))
save('flow.g1', 'Roll, move, and thread a bead', b)
b = line([(60, 330), (740, 330)], 4) + ''.join(circ(110 + 62 * i, 330, 26, bead[c]) for i, c in enumerate(['SEA', 'CLOUD', 'RIVER'])) + circ(420, 250, 26, bead['SEA']) + arrow(390, 268, 330, 306, 6, RED) + rect(520, 150, 220, 90, '#fffdf5', 8) + big(630, 205, 'SEA', 32) + big(400, 430, 'sea, cloud, river, and now the sea again', 27)
save('setup.g1.2', 'Thread a bead at every place', b, 'Say it: “I flowed down the river to the sea”')
b = table(470) + bracelet(210, 270, 125, T1) + bracelet(590, 270, 125, T2) + big(210, 450, 'mostly sea', 28) + big(590, 450, 'stuck in the ice', 28)
save('setup.g1.3', 'Whose drop went where?', b)
b = kid(280, 250, '#2f9e8f', 1.35, ra=(95, -10), la=(-45, 70)) + bracelet(412, 232, 26, T1) + path('M470,110 L740,110 Q756,110 756,126 L756,230 Q756,246 740,246 L520,246 L470,275 L488,246 Q470,246 470,230 Z', '#ffffff') + big(615, 165, 'I began in', 28) + big(615, 202, 'the sea …', 28)
save('setup.g1.4', 'Tell your drop’s story', b)
# experiments
def bowl(x, y, w=420, still=True, cup=STEEL):
    h = w * .42; b = path(f'M{x-w/2},{y} Q{x-w*.42},{y+h} {x-w*.2},{y+h} L{x+w*.2},{y+h} Q{x+w*.42},{y+h} {x+w/2},{y} Z', '#eef1f6') + f'<path d="M{x-w*.43},{y+h*.5} Q{x-w*.37},{y+h-4} {x-w*.2},{y+h-4} L{x+w*.2},{y+h-4} Q{x+w*.37},{y+h-4} {x+w*.43},{y+h*.5} Z" fill="{WAT}"/>'
    if cup: b += path(f'M{x-w*.1},{y+h*.3} L{x+w*.1},{y+h*.3} L{x+w*.08},{y+h-5} L{x-w*.08},{y+h-5} Z', cup)
    return b + (path(f'M{x-w/2},{y} L{x},{y+h*.17} L{x+w/2},{y}', w=5, col='#6f9dbd') + el(x, y + h * .1, w * .045, w * .035, '#8d8378') if still else '')
b = table(520) + sun(90, 120, 32) + bowl(400, 250, 500) + up(260, 345, 60, RED, 5) + up(540, 345, 60, RED, 5) + ''.join(drop(x, y, .5) for x, y in ((300, 282), (350, 292), (450, 292), (500, 282))) + drop(400, 325, .6)
b += big(190, 490, 'the sea', 27) + line([(215, 465), (262, 400)], 3) + big(630, 180, 'the cold sky', 27) + line([(620, 192), (570, 245)], 3) + big(210, 200, 'drops: a cloud', 27) + line([(255, 212), (318, 274)], 3) + big(600, 490, 'drips: rain', 27) + line([(570, 465), (412, 338)], 3) + big(168, 100, 'the Sun', 27, INK, 'start')
save('setup.e1.4', 'Your bowl is a small water cycle', b)
def three(key, a, c, d):
    b = ''
    for i, (h, L) in enumerate((('What I think', a), ('What I saw', c), ('Why', d))):
        y = 100 + 160 * i; b += panel(190, y, 580, 140, '#ffffff') + big(215, y + 36, h, 25, RED, 'start') + ''.join(big(215, y + 75 + 33 * j, t, 24, INK, 'start') for j, t in enumerate(L))
    save(key, 'Say three things, like this', b + kid(95, 300, '#e8743b', 1.05, ra=(62, 10)))
three('setup.e1.5', ('Sunshine can make fresh', 'water from salty water.'), ('Drops came on the film, and', 'the water in the cup wasn’t salty.'), ('Only water goes up into the air.', 'The salt stayed in the bowl.'))
cloth = lambda x, y, w, h: rect(x, y, w, h, '#3c3768', 4) + ''.join(line([(x + w * k / 5, y + 6), (x + w * k / 5, y + h - 6)], 5, 'stroke="#4b4680"') for k in range(1, 5))
JAR = '#6f6b9c'
def puff(x, y, s=1): return ''.join(f'<circle cx="{x+a*s}" cy="{y+c*s}" r="{q*s}" fill="#ffffff"/>' for a, c, q in ((-40, 12, 30), (0, 0, 36), (40, 14, 30), (-4, 36, 34)))
def kettle(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-70,0 L-58,-105 L58,-105 L70,0 Z', STEEL) + path('M62,-45 L120,-112 L136,-100 L66,-14 Z', STEEL) + path('M-46,-108 Q0,-175 46,-108', w=10, col='#3b3f52') + rect(-62, -112, 124, 12, '#8d93a3', 5) + '</g>'
b = panel(15, 90, 375, 440, '#fffdf5') + panel(410, 90, 375, 440, '#fffdf5') + ''.join(rect(x, 440, 371, 88, WOOD, 3) + cloth(x + 25, 110, 320, 330) for x in (17, 412)) + jar(150, 260, 160, 200, 70, JAR) + jar(598, 240, 180, 220, 70, JAR) + icy(598, 236, 118)
b += path('M167,203 Q156,290 154,388', w=12, col=WAT) + '<g transform="translate(300 200) rotate(-40) scale(-1 1)">' + kettle(0, 0, .8) + '</g>' + big(200, 515, '1  a grown-up pours', 25) + big(598, 515, '2  plate and ice on top', 25)
save('setup.e2.0', 'Dark cloth, hot water, plate, ice', b)
b = table(470) + cloth(215, 90, 370, 380) + jar(400, 200, 220, 270, 70, JAR) + icy(400, 196, 140) + mist(400, 225, 16, 170, 60, 21) + line([(690, 300), (515, 285)], 30, 'stroke="#fff1b8"') + rect(690, 275, 90, 50, '#3b3f52', 8) + big(735, 250, 'torch', 26) + big(105, 255, 'a thin mist,', 26) + big(105, 287, 'just under', 26) + big(105, 319, 'the plate', 26) + line([(178, 280), (318, 255)], 3, 'stroke="#ffffff"') + line([(178, 280), (214, 273)], 3)
save('setup.e2.1', 'No smoke: look for a thin mist', b)
b = ''.join(panel(x, 90, 365, 420, '#fffdf5') + rect(x + 2, 440, 361, 68, WOOD, 3) + cloth(x + 25, 105, 315, 335) + jar(x + 182, 220, 170, 220, 60, JAR) for x in (25, 410)) + path('M190,255 q-16,-22 0,-40 t0,-40', w=6, col='#ffffff') + line([(300, 120), (212, 268)], 8, 'stroke="#c9905a"') + circ(212, 268, 6, RED) + big(207, 545, 'smoke for 3 seconds', 27)
b += icy(592, 216, 112) + puff(592, 262, .9) + mist(592, 245, 30, 120, 80, 4) + big(592, 545, 'then the icy plate', 27)
save('setup.e2.2', 'Now with a little smoke', b)
b = table(430) + ''.join(cloth(x - 165, 95, 330, 335) + jar(x, 180, 190, 250, 60, JAR) + icy(x, 176, 124) for x in (210, 590)) + mist(210, 200, 12, 140, 50, 2) + puff(592, 232, 1.05) + mist(592, 205, 44, 140, 100, 3) + big(210, 475, 'first try, no smoke', 27) + big(590, 475, 'second try, with smoke', 27)
save('setup.e2.4', 'Which one made more cloud?', b, 'Say what you think, what you saw, and why')
b = path('M150,150 Q110,300 210,380 Q300,420 420,330 L440,300 Q330,250 290,150 Z', '#eef6fb') + path('M200,355 Q300,415 430,322 L440,302 Q330,330 200,355 Z', WAT) + drop(462, 350, .9) + el(520, 420, 70, 22, STEEL) + el(520, 416, 54, 14, WAT) + line([(590, 420), (760, 380)], 14) + line([(590, 420), (760, 380)], 8, f'stroke="{STEEL}"') + big(260, 480, 'the bag from the leaves', 27) + big(600, 480, 'a teaspoon', 27)
save('setup.e3.2', 'Tip the water into a spoon', b, 'How many spoons did you get?')
b = f'<rect class="o" x="-10" y="470" width="820" height="150" fill="{SOIL}"/>' + line([(200, 470), (200, 260), (420, 210)], 14, 'stroke="#6f9a3e"') + ''.join(path(f'M200,470 Q{x},500 {x2},545', w=7, col='#8a5a30') for x, x2 in ((180, 130), (200, 200), (225, 275))) + f'<path class="o" d="M400,212 Q470,80 640,110 Q770,150 750,270 Q700,370 540,330 Q440,300 400,212 Z" fill="#eef6fb"/>' + line([(420, 210), (650, 200)], 9, 'stroke="#6f9a3e"') + ''.join(el(x, y, 44, 18, '#5fae4a', r) for x, y, r in ((500, 165, -50), (580, 160, -50), (510, 245, 50), (600, 245, 50), (690, 190, -10))) + ''.join(drop(x, y, .55) for x, y in ((560, 312), (610, 325), (660, 315), (700, 285), (470, 130), (720, 150)))
b += arrow(170, 440, 170, 300, 7, '#2f6fb5') + num(70, 540, 1) + num(120, 370, 2) + num(660, 80, 3) + rect(300, 395, 460, 62, '#fff', 8) + big(530, 436, '1 roots,  2 stem,  3 leaves', 27)
save('setup.e3.3', 'How the water got into the bag', b)
b = table(480) + tumbler(330, 200, 200, 285) + ice(290, 195, 46) + ice(345, 185, 46) + ''.join(drop(x, y, .6) for x, y in ((262, 280), (280, 360), (300, 430), (350, 290), (385, 440), (340, 380))) + hand(440, 300, 180, '#8a63b8') + line([(430, 300), (396, 300)], 16, f'stroke="{SKIN}"') + drop(392, 300, .6) + big(620, 200, 'touch one drop', 27) + big(620, 234, 'from the outside,', 27) + big(620, 420, 'then taste it', 27)
save('setup.e4.2', 'Is it salty?', b)
b = line([(110, 110), (110, 470), (770, 470)], 5) + ''.join(rect(x, 470 - v * 1.85, 100, v * 1.85, f, 3) + big(x + 50, 458 - v * 1.85, t, 26) + big(x + 50, 505, lab, 25) for x, v, t, lab, f in ((150, 40, '40', 'sun', '#ffd84a'), (300, 60, '60', 'fan', '#8fc4f0'), (450, 120, '120', 'shade', '#8cc063'), (600, 180, 'over 180', 'glass', '#b9c3d3'))) + ''.join(big(95, 479 - v * 1.85, str(v), 23, INK, 'end') for v in (0, 60, 120, 180)) + big(400, 88, 'minutes to dry', 25)
save('setup.e5.2', 'Draw one bar for each place', b, 'These are made-up numbers. Yours will be different.')
three('setup.e5.3', ('Sun, wind and a wide plate', 'make water dry up faster.'), ('The sunny plate was dry first.', 'The narrow glass was last.'), ('Warm molecules are faster, and wind', 'carries them off before they fall back.'))
# project and challenges
def garden(x, y, s=1, lid=True, wet=True):
    w, h = 220 * s, 300 * s; b = rect(x - w / 2, y, w, h, '#eef6fb', 20) + f'<rect x="{x-w/2+4}" y="{y+h*.62}" width="{w-8}" height="{h*.2}" fill="#7a5230"/><rect x="{x-w/2+4}" y="{y+h*.82}" width="{w-8}" height="{h*.05}" fill="#33333d"/><rect x="{x-w/2+4}" y="{y+h*.87}" width="{w-8}" height="{h*.11}" fill="#a9adb8"/>'
    for a in (-.22, .2): b += ''.join(el(x + w * a + d * s, y + h * (.52 - .07 * j), 24 * s, 8 * s, '#5fae4a', r) for j in range(4) for d, r in ((-16, 25), (16, -25))) + line([(x + w * a, y + h * .62), (x + w * a, y + h * .28)], 4, 'stroke="#3f8a35"')
    if lid: b += rect(x - w / 2 - 6, y - 22 * s, w + 12, 26 * s, '#8d93a3', 6)
    return b + (''.join(drop(x + a * w, y + c * h, .42 * s) for a, c in ((-.42, .2), (-.4, .4), (.42, .25), (.41, .45), (-.1, .07), (.12, .07), (.3, .08), (-.3, .09))) if wet else '')
L4 = lambda x, y, s, tx, ty, a='start': line([(x, y), (tx, ty)], 3) + big(tx + (8 if a == 'start' else -8), ty + 8, s, 25, INK, a)
b = table(520) + garden(330, 205, 1.05, False, False) + L4(440, 440, 'soil, 4 fingers', 510, 420) + L4(440, 468, 'charcoal', 510, 456) + L4(440, 500, 'pebbles, 2 fingers', 510, 492) + L4(395, 320, 'plants', 510, 300)
save('setup.p1.0', 'Fill the jar in this order', b, '')
b = '<rect width="800" height="600" fill="#efe3cf"/>' + rect(40, 90, 260, 330, '#bfe3f7', 6) + line([(170, 90), (170, 420)], 6) + sun(110, 160, 26) + table(500) + garden(530, 210, .95, True, False) + L4(620, 200, 'lid on', 670, 150) + big(170, 460, 'a bright window', 26)
save('setup.p1.1', 'Close the lid, and stop watering', b, 'Near the window, but not in the hot sun')
b = table(520) + garden(260, 200, 1.05) + L4(350, 285, 'drops on the glass', 430, 240) + L4(290, 225, 'drops under the lid', 430, 180) + big(600, 340, 'Look on day 2,', 28) + big(600, 378, 'day 4 and day 7.', 28) + big(600, 416, 'Take a photo.', 28)
save('setup.p1.2', 'Where is the water today?', b)
b = table(520) + garden(300, 200, 1.05) + ''.join(up(x, 380, 90, RED, 6) for x in (260, 340)) + bend('M435,260 Q480,330 436,385', 436, 385, 130, 7, '#2f6fb5') + big(625, 230, 'red: it evaporates', 26, RED) + big(625, 320, 'blue: it condenses', 26, '#2f6fb5') + big(625, 352, 'and runs down', 26, '#2f6fb5') + big(110, 200, 'day 14', 30)
save('setup.p1.3', 'Two weeks, and the same water', b)
def sb(x, y, w=150, lvl=1, top=''):
    return path(f'M{x-w/2},{y} Q{x-w*.4},{y+w*.45} {x-w*.18},{y+w*.45} L{x+w*.18},{y+w*.45} Q{x+w*.4},{y+w*.45} {x+w/2},{y} Z', STEEL) + el(x, y, w / 2, w * .09, '#eef1f6') + (el(x, y + 2, w * .43 * lvl, w * .07 * lvl, WAT))
b = table(400) + ''.join(sb(x, 330, 165) for x in (120, 306, 493, 680)) + ''.join(big(x, 300, '10 spoons', 24) for x in (120, 306, 493, 680)) + big(120, 455, 'stays open', 26, RED) + big(493, 455, 'these get your ideas', 26) + drop(120, 210, .7) + drop(306, 210, .7) + drop(493, 210, .7) + drop(680, 210, .7)
save('setup.c1.0', 'The same water in every bowl', b, 'The open bowl is the one to beat')
b = table(480) + panel(50, 95, 700, 370, '#fffdf5') + sb(170, 290, 170) + el(170, 272, 92, 12, '#8d93a3') + rect(155, 250, 30, 14, '#8d93a3', 5) + sb(400, 300, 160) + rect(300, 200, 200, 16, '#e8743b', 4) + line([(310, 216), (310, 372)], 5) + line([(490, 216), (490, 372)], 5) + path('M600,370 L600,240 Q600,215 618,205 L618,170 L652,170 L652,205 Q670,215 670,240 L670,370 Z', '#eef6fb') + f'<rect x="603" y="285" width="64" height="82" fill="{WAT}"/>' + big(170, 430, 'a lid', 27) + big(400, 430, 'a shade', 27) + big(635, 430, 'narrow', 27)
save('setup.c1.1', 'Draw three ideas first', b, 'Yours can be different from these')
b = table(400) + sun(400, 125, 24) + sb(120, 330, 165) + sb(306, 330, 165) + el(306, 327, 86, 15, '#dff1fb') + sb(493, 330, 165) + rect(400, 240, 186, 14, '#e8743b', 4) + line([(408, 254), (408, 400)], 5) + line([(578, 254), (578, 400)], 5) + sb(680, 330, 165) + el(680, 331, 66, 9, '#f4d35e') + big(120, 455, 'open', 27, RED) + big(306, 455, 'cling film', 27) + big(493, 455, 'a shade', 27) + big(680, 455, 'oil on top', 27)
save('setup.c1.2', 'All day in the same sun', b)
b = '<rect width="800" height="600" fill="#fbe0bd"/>' + table(430) + sb(190, 320, 230, .7) + el(500, 290, 42, 15, STEEL) + el(500, 288, 32, 9, WAT) + line([(458, 290), (330, 270)], 10, f'stroke="{STEEL}"') + bend('M300,250 Q400,170 470,250', 470, 250, 52, 6, RED) + tumbler(620, 270, 120, 160) + big(190, 480, 'what is left', 27) + big(620, 480, 'count: 1, 2, 3 …', 27)
save('setup.c1.3', 'In the evening, count the spoons', b)
def fan(x, y): return rect(x - 8, y + 70, 16, 80, '#6b7280', 3) + rect(x - 45, y + 145, 90, 16, '#6b7280', 5) + circ(x, y, 74, '#eef1f6') + ''.join(el(x + 34 * math.cos(a), y + 34 * math.sin(a), 32, 15, '#5aa9a0', math.degrees(a)) for a in (.3, 2.4, 4.5)) + circ(x, y, 12, INK)
def spray(x, y): return path(f'M{x-34},{y+110} L{x-34},{y+30} Q{x-34},{y+8} {x-12},{y} L{x+12},{y} Q{x+34},{y+8} {x+34},{y+30} L{x+34},{y+110} Z', '#9fd0f0') + rect(x - 14, y - 22, 28, 22, '#e8743b', 3) + rect(x - 22, y - 48, 76, 26, '#e8743b', 6) + line([(x + 26, y - 20), (x + 34, y + 6)], 7)
net = lambda x, y, w, h, d: ''.join(line([(x + i, y), (x + i, y + h)], 2) for i in range(0, w + 1, d)) + ''.join(line([(x, y + i), (x + w, y + i)], 2) for i in range(0, h + 1, d)) + rect(x - 12, y - 12, 12, h + 60, '#a9794a', 2) + rect(x + w, y - 12, 12, h + 60, '#a9794a', 2) + rect(x - 12, y - 14, w + 24, 12, '#a9794a', 2)
b = table(450) + fan(130, 290) + spray(330, 190) + mist(520, 180, 70, 250, 150, 6) + arrow(430, 370, 640, 370, 8, VAP) + big(130, 190, 'fan on low', 27) + big(330, 345, 'spray here', 27) + big(600, 420, 'this is your fog', 27)
save('setup.c2.0', 'Make some fog', b)
b = table(480) + panel(40, 95, 720, 370, '#fffdf5') + net(80, 170, 150, 140, 15) + net(325, 170, 150, 140, 50) + path('M570,160 L720,160 L710,320 Q645,345 580,320 Z', '#f3d9e6') + big(155, 420, 'a fine net', 26) + big(400, 420, 'big holes', 26) + big(645, 420, 'a cloth', 26)
save('setup.c2.1', 'Plan three catchers', b, 'Which one do you think will catch the most?')
b = table(480) + fan(90, 290) + mist(300, 190, 60, 210, 150, 8) + arrow(190, 390, 400, 390, 8, VAP) + net(480, 150, 220, 220, 18) + ''.join(drop(x, y, .5) for x, y in ((510, 260), (560, 300), (610, 250), (660, 320), (590, 370), (530, 400), (640, 410))) + path('M450,440 L735,440 L715,478 L470,478 Z', '#8d93a3') + big(590, 520, 'a tray to catch the drops', 27) + big(300, 150, '30 sprays', 27)
save('setup.c2.2', 'Test each one in the same fog', b)
b = '<rect width="800" height="600" fill="#e6ecef"/>' + path('M-5,620 L-5,470 Q150,380 410,500 L410,620 Z', '#b9a477') + net(90, 190, 220, 170, 17) + ''.join(drop(x, y, .5) for x, y in ((120, 380), (180, 375), (250, 385))) + mist(200, 110, 24, 300, 70, 3) + line([(408, 90), (408, 510)], 4) + path('M410,620 L410,520 Q600,400 810,450 L810,620 Z', '#e6bd84') + f'<g transform="rotate(28 600 360)">' + el(600, 360, 90, 48, '#2f3344') + circ(695, 372, 24, '#2f3344') + ''.join(line([(x, 400), (x + d, 455)], 7) for x, d in ((545, -18), (600, 0), (655, 18))) + '</g>' + ''.join(drop(x, y, .45) for x, y in ((530, 285), (575, 285), (620, 300), (660, 335))) + arrow(620, 265, 690, 325, 6, RED) + big(200, 560, 'a net on a hill', 27) + big(605, 560, 'a desert beetle', 27)
save('setup.c2.3', 'Others who catch fog', b)
# the openings of the activities: what's there at the start, and nothing that gives the answer away
b = f'<rect width="800" height="600" fill="#f1dfbd"/>' + tile(230, 130, 340) + handprint(400, 325, 1.7) + sun(690, 120, 36)
save('flow.a1', 'A wet handprint in the sun', b, 'What will happen to it?')
def dewplace(dew):
    b = sky(330) + f'<rect class="o" x="-10" y="330" width="820" height="280" fill="{LAND}"/>'
    b += path('M40,330 L40,262 L90,256 L130,200 L270,200 L310,256 L350,264 L350,330 Z', '#d9644c') + path('M105,256 L138,213 L195,213 L195,256 Z', '#bcdcec') + path('M207,213 L263,213 L292,256 L207,256 Z', '#bcdcec') + circ(105, 332, 28, '#3b3f52') + circ(285, 332, 28, '#3b3f52') + circ(105, 332, 11, STEEL) + circ(285, 332, 11, STEEL)
    b += line([(560, 470), (560, 190)], 9, 'stroke="#8a5a30"') + line([(770, 470), (770, 190)], 9, 'stroke="#8a5a30"')
    c, pts = (665, 290), [(560, 210), (665, 195), (770, 210), (770, 290), (770, 380), (665, 390), (560, 380), (560, 290)]
    at = lambda p, q: (c[0] + (p[0] - c[0]) * q, c[1] + (p[1] - c[1]) * q)
    b += ''.join(line([c, p], 2, 'stroke="#6d7686"') for p in pts) + ''.join(line([at(p, q) for p in pts + pts[:1]], 2, 'stroke="#6d7686"') for q in (.3, .55, .8))
    b += ''.join(path(f'M{x},{y} q-10,-34 -16,-44 M{x},{y} q0,-40 2,-54 M{x},{y} q10,-34 20,-42', w=6, col='#3f8a3a') for x in (60, 130, 200, 520, 610, 700, 760) for y in (500 + x % 37,))
    b += line([(360, 560), (360, 440)], 9, 'stroke="#3f8a3a"') + path('M360,480 Q270,470 250,400 Q340,390 360,480 Z', '#5fae4a') + path('M360,450 Q380,370 470,380 Q460,450 360,450 Z', '#5fae4a') + line([(360, 480), (275, 415)], 3) + line([(360, 450), (445, 395)], 3)
    if dew: b += ''.join(circ(x, y, 7, '#eaf6ff') for x, y in ((130, 243), (150, 226), (172, 245), (225, 225), (245, 244), (270, 250), (290, 420), (315, 440), (335, 462), (400, 425), (430, 400), (385, 440))) + ''.join(circ(*at(p, q), 6, '#eaf6ff') for p in pts for q in (.3, .55, .8)) + ''.join(circ(x + a, 500 + x % 37 - h, 6, '#eaf6ff') for x in (60, 130, 200, 520, 610, 700, 760) for a, h in ((-15, 44), (3, 54), (20, 42)))
    return b + big(195, 185, 'car windows', 26) + big(665, 175, 'a web', 26) + big(440, 500, 'leaves', 26) + big(130, 555, 'grass', 26)
save('setup.a2.0', 'Just after sunrise: wet', f'{dewplace(1)}' + f'<circle cx="470" cy="330" r="38" fill="#ffc24a" stroke="{INK}" stroke-width="3" clip-path="inset(0 0 50% 0)"/>')
save('setup.a2.1', 'Two hours later: the same places', dewplace(0) + sun(470, 120, 30))
def kettleplate(): # a cold plate held in a towel, about 20 cm above the spout
    b = f'<rect width="800" height="600" fill="#f6ead2"/>' + rect(330, 430, 480, 190, '#c98f5a', 3) + rect(380, 418, 170, 14, '#3b3f52', 4) + kettle(465, 416, 1.15)
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#ffffff" stroke="#c3ccd6" stroke-width="2"/>' for x, y, q in ((634, 262, 9), (640, 240, 13), (628, 218, 15), (646, 198, 16)))
    b += f'<g transform="rotate(-24 640 150)">' + el(640, 150, 120, 17, STEEL) + '</g>' + line([(800, 66), (742, 104)], 46) + line([(800, 66), (742, 104)], 38, 'stroke="#3fae9f"') + big(560, 110, 'a cold plate', 26, INK, 'end') + line([(566, 104), (600, 160)], 3)
    return b + line([(720, 160), (720, 285)], 3) + line([(708, 160), (732, 160)], 3) + line([(708, 285), (732, 285)], 3) + big(735, 232, '20', 24, INK, 'start') + big(735, 260, 'cm', 24, INK, 'start')
save('flow.a5', 'What will happen on the cold plate?', kettleplate() + big(160, 290, 'The kettle is', 26) + big(160, 324, 'the warm sea,', 26) + big(160, 358, 'the plate is', 26) + big(160, 392, 'a mountain.', 26))
save('setup.a5.0', 'A grown-up holds the plate', kettleplate() + kid(90, 360, '#2f9e8f', 1.15) + f'<line x1="200" y1="150" x2="200" y2="560" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>' + arrow(215, 470, 320, 470, 5, RED) + arrow(320, 470, 215, 470, 5, RED) + big(125, 215, 'you stay', 26, RED) + big(125, 247, 'back here', 26, RED) + big(565, 540, 'steam burns', 27, '#fff'))
b = sky() + f'<rect class="o" x="-10" y="520" width="820" height="100" fill="#d9c39a"/>' + sun(60, 115, 28) + line([(50, 520), (50, 190)], 12) + line([(750, 520), (750, 190)], 12) + path('M50,205 Q400,235 750,205', w=4)
b += path('M130,222 L165,214 Q190,236 215,216 L250,222 L285,285 L250,305 L240,285 L240,400 L140,400 L140,285 L130,305 L95,285 Z', '#f0785a') + rect(330, 222, 130, 200, '#8fc4f0', 3) + line([(332, 380), (458, 380)], 6, 'stroke="#ffffff"') + line([(332, 400), (458, 400)], 6, 'stroke="#ffffff"') + path('M540,222 L650,218 L662,430 L612,430 L597,290 L582,430 L530,430 Z', '#6a7fb5')
b += ''.join(rect(x, 206, 10, 30, AMB, 2) for x in (158, 218, 340, 440, 552, 632)) + ''.join(up(x, 200, 80, RED) for x in (190, 395, 595)) + ''.join(drop(x, y, .5) for x, y in ((170, 425), (370, 448), (550, 455), (640, 455)))
save('term.4', 'Wet clothes: the water goes into the air', b)
b = f'<rect width="800" height="600" fill="#f1dfbd"/>' + sun(690, 120, 36) + bowl(400, 260, 420, False, None) + big(400, 505, 'salty water', 28)
save('flow.c1', 'How can you keep the water in?', f'<rect width="800" height="600" fill="#f1dfbd"/>' + sun(690, 120, 36) + bowl(400, 250, 420, False, None), 'The sun is on it all day')
b = table(520) + sun(90, 120, 32) + bowl(400, 250, 500, True, '#f6f8fb') + line([(150, 470), (225, 400)], 3) + big(140, 500, 'salty water', 26) + line([(590, 470), (420, 400)], 3) + big(640, 500, 'an empty cup', 26) + big(610, 170, 'cling film and a pebble', 26) + line([(560, 185), (425, 268)], 3)
save('flow.e1', 'Sun, salty water and a cup', b, 'Can you get fresh water out of this?')
b = table(520) + sun(90, 120, 32) + bowl(400, 250, 500, True, '#f6f8fb') + arrow(400, 150, 400, 245, 8, RED) + big(400, 130, 'the pebble, right over the cup', 26) + big(640, 500, 'the cup is empty', 26) + line([(590, 470), (420, 400)], 3) + big(140, 500, 'salty water', 26) + line([(150, 470), (225, 400)], 3)
save('setup.e1.1', 'Cup, film, pebble, sun', b)
b = table(520) + sun(90, 120, 32) + bowl(400, 250, 500, True, '#f6f8fb') + mist(290, 272, 20, 180, 22, 4) + mist(510, 272, 20, 180, 22, 9) + ''.join(drop(x, y, .4) for x, y in ((270, 274), (330, 284), (370, 292), (430, 292), (470, 284), (530, 274))) + big(640, 190, 'mist and small drops', 26) + line([(600, 202), (520, 268)], 3) + big(640, 500, 'still empty', 26) + line([(590, 470), (420, 400)], 3)
save('setup.e1.2', 'After 30 minutes', b)
def jug(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-50,-120 L50,-120 L44,0 L-44,0 Z', '#eef6fb') + path('M-47,-75 L47,-75 L43,-3 L-43,-3 Z', WAT) + path('M50,-95 Q92,-85 46,-35', w=10, col='#8d93a3') + '</g>'
b = panel(15, 90, 375, 440, '#fffdf5') + panel(410, 90, 375, 440, '#fffdf5') + ''.join(rect(x, 420, 371, 108, WOOD, 3) for x in (17, 412)) + jug(200, 425, 1.5) + line([(188, 400), (245, 185)], 9) + line([(188, 400), (245, 185)], 4, f'stroke="{STEEL}"') + hand(250, 175, 160)
b += path('M445,300 Q470,440 540,440 L655,440 Q725,440 750,300 Z', STEEL) + el(597, 300, 153, 26, '#aab2c2') + el(597, 306, 122, 17, WAT) + f'<g transform="rotate(-62 680 200)">' + jug(680, 260, .95) + '</g>' + path('M612,205 Q597,240 596,302', w=14, col=WAT) + big(202, 470, '2 cups of warm water,', 24) + big(202, 500, '2 teaspoons of salt', 24) + big(597, 500, 'pour it into the big bowl', 25)
save('setup.e1.0', 'Stir till you can’t see the salt', b)
b = table(430) + bowl(210, 290, 330, False, None) + big(210, 470, 'the salty water', 26) + path('M400,350 L500,350 L490,428 L410,428 Z', '#f6f8fb') + path('M408,412 L492,412 L490,426 L410,426 Z', WAT) + big(450, 470, 'a little water', 26) + el(330, 520, 90, 20, '#e3edf5') + el(330, 512, 20, 14, '#8d8378') + big(450, 565, 'the film and the pebble', 24) + kid(660, 210, '#f09a3c', 1.5, la=(-34, 50), ra=(45, 90)) + line([(609, 285), (640, 228)], 25) + line([(609, 285), (640, 228)], 15, f'stroke="{SKIN}"') + circ(642, 226, 13, SKIN) + drop(650, 206, .5)
save('setup.e1.3', 'After 3 or 4 hours, taste one drop', b)
def tum(x, y, cold, wet=False, s=1):
    b = tumbler(x, y, 150 * s, 220 * s) + el(x, y, 75 * s, 16 * s, '#f2c530') + (''.join(ice(x + a * s, y - c * s, 42 * s) for a, c in ((-38, 10), (34, 10), (0, 26))) if cold else '')
    return b + (''.join(drop(x + a * s, y + c * s, .55 * s) for a, c in ((-44, 50), (-10, 80), (30, 45), (-34, 120), (14, 135), (40, 100), (-18, 175), (26, 185))) if wet else '')
b = table(440) + tum(240, 230, True) + tum(560, 230, False) + big(240, 500, 'with ice', 28) + big(560, 500, 'without ice', 28)
save('flow.e4', 'The same yellow, salty water', b, 'What will happen on the outside?')
b = f'<rect y="300" width="800" height="300" fill="{WOOD}"/>' + line([(0, 300), (800, 300)], 4) + tum(240, 150, True, True, .85) + tum(560, 150, False, False, .85) + path('M90,390 L710,390 L750,560 L50,560 Z', '#ffffff') + path('M195,440 Q240,420 285,445 Q300,475 245,482 Q185,478 195,440 Z', '#dfe7ec') + big(240, 535, 'a wet spot, not yellow', 26) + big(560, 480, 'dry', 30) + line([(400, 400), (400, 550)], 3, 'stroke="#b9c3d3"')
save('setup.e4.1', 'After 5 minutes: wipe on paper', b)
def race():
    b = ''
    for i, t in enumerate(('sun', 'shade', 'shade, with a fan', 'shade, in a glass')):
        x = 12 + 196 * i; b += panel(x, 110, 188, 320, '#ffe9a3' if i == 0 else '#b9bfd9') + big(x + 94, 470, t, 22)
        b += sun(x + 94, 180, 30) if i == 0 else ''.join(el(x + 30 + 32 * k, 130, 11, 28, '#4f9a4a', (k - 2) * 12) for k in range(5))
        if i == 3: b += path(f'M{x+66},210 L{x+122},210 L{x+116},400 L{x+72},400 Z', '#eef6fb') + path(f'M{x+71},385 L{x+117},385 L{x+116},398 L{x+72},398 Z', WAT)
        else: b += plate(x + 94, 378, 80, STEEL, 44)
        if i == 2: b += f'<g transform="translate({x - 2} 190) scale(.42)">' + fan(100, 70) + '</g>' + ''.join(arrow(x + 82, y, x + 130, y + 40, 4, '#ffffff') for y in (250, 275, 300))
    return b
save('flow.e5', 'Which one will be dry first?', race(), 'Two teaspoons of water in each')
save('setup.e5.0', 'Two teaspoons of water in each', race(), 'All four start at the same time')
b = circ(190, 290, 130, '#ffffff') + ''.join(line([(190 + 112 * math.cos(k * math.pi / 6), 290 + 112 * math.sin(k * math.pi / 6)), (190 + 124 * math.cos(k * math.pi / 6), 290 + 124 * math.sin(k * math.pi / 6))], 5) for k in range(12)) + path('M190,290 L190,172 A118,118 0 0 1 308,290 Z', '#ffe08a', w=2) + line([(190, 290), (190, 185)], 9) + line([(190, 290), (246, 322)], 11) + big(190, 470, '15 minutes', 28)
b += panel(380, 110, 390, 390, '#fffdf5') + line([(560, 110), (560, 500)], 4) + big(470, 155, 'place', 26) + big(665, 155, 'dry after', 26) + ''.join(line([(380, 178 + 80 * k), (770, 178 + 80 * k)], 4) + big(470, 228 + 80 * k, t, 27) for k, t in enumerate(('sun', 'shade', 'fan', 'glass'))) + line([(765, 320), (680, 232)], 14) + line([(765, 320), (680, 232)], 8, f'stroke="{AMB}"')
save('setup.e5.1', 'Look at all four every 15 minutes', b, 'Write down the time when each one is dry')
def bag(x, y, leafy):
    b = line([(x, y + 215), (x, y + 60), (x + 60, y + 30)], 12, f'stroke="{"#6f9a3e" if leafy else "#8a5a30"}"') + path(f'M{x+50},{y+32} Q{x+110},{y-70} {x+220},{y-50} Q{x+310},{y-20} {x+300},{y+60} Q{x+260},{y+130} {x+150},{y+110} Q{x+80},{y+90} {x+50},{y+32} Z', '#eef6fb') + line([(x + 60, y + 30), (x + 230, y + 22)], 8, f'stroke="{"#6f9a3e" if leafy else "#8a5a30"}"')
    if leafy: b += ''.join(el(x + a, y + c, 34, 14, '#5fae4a', q) for a, c, q in ((110, 0, -50), (165, -4, -50), (120, 58, 50), (180, 54, 50), (245, 18, -8))) + f'<path d="M{x+50},{y+32} Q{x+110},{y-70} {x+220},{y-50} Q{x+310},{y-20} {x+300},{y+60} Q{x+260},{y+130} {x+150},{y+110} Q{x+80},{y+90} {x+50},{y+32} Z" fill="#ffffff" opacity=".5"/>' + mist(x + 180, y - 30, 46, 190, 120, 6)
    return b + rect(x + 40, y + 20, 14, 26, '#8a63b8', 4)
b = f'<rect class="o" x="-10" y="440" width="820" height="170" fill="{SOIL}"/>' + bag(70, 230, 1) + bag(460, 230, 0) + big(220, 500, 'with leaves', 28, '#fff') + big(610, 500, 'only air', 28, '#fff')
save('setup.e3.1', 'After one hour', b, '')
print(len(os.listdir(O)))

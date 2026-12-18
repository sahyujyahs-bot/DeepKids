"""Code-drawn diagrams for Science L5 units: physics of sport, speed, spinning, swings and pendulums, infinity,
counting ways, earth shared home, landforms.
python3 app/build/drawings_py/l45_h316.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM):
    head = re.findall(r'<text class="t" [^>]*>[^<]*</text>', body)
    for h in head: body = body.replace(h, '', 1)
    out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body + ''.join(head))
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5, dash=False): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (' stroke-dasharray="9 8"' if dash else '') + '/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 10 + w * 2; H = 6 + w * 1.5
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {bx - H * math.sin(a):.0f},{by + H * math.cos(a):.0f} {bx + H * math.sin(a):.0f},{by - H * math.cos(a):.0f}" fill="{col}"/>')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def ball(x, y, r=18, f=RED): return circ(x, y, r, f) + path(f'M{x-r*.7},{y-r*.5} Q{x},{y+r*.1} {x+r*.7},{y-r*.5}', 'none', 2.5)
def parab(x0, y0, x1, h, n=30):
    """arc from (x0,y0) to (x1,y0) peaking h above; returns points"""
    return [(x0 + (x1 - x0) * i / n, y0 - 4 * h * (i / n) * (1 - i / n)) for i in range(n + 1)]
def traj(x0, y0, ang, v, n=40, tmax=None):
    """projectile points, canvas coords (y down), until back to y0"""
    a = math.radians(ang); gg = 1.0; T_ = 2 * v * math.sin(a) / gg
    return [(x0 + v * math.cos(a) * T_ * i / n, y0 - (v * math.sin(a) * (T_ * i / n) - .5 * gg * (T_ * i / n) ** 2)) for i in range(n + 1)]
def angle_mark(x, y, a0, a1, r=45):
    x0, y0 = x + r * math.cos(math.radians(a0)), y - r * math.sin(math.radians(a0)); x1, y1 = x + r * math.cos(math.radians(a1)), y - r * math.sin(math.radians(a1))
    return f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 0 {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="3"/>'
def kite(x, y, s=1, r=0):
    b = poly([(0, -70), (45, -10), (0, 80), (-45, -10)], RED) + poly([(0, -70), (45, -10), (0, -10)], YEL) + poly([(0, -10), (-45, -10), (0, 80)], YEL)
    b += thin(0, -70, 0, 80, INK, 3) + thin(-45, -10, 45, -10, INK, 3)
    b += path('M0,80 Q-25,110 -10,140 Q10,165 -5,190', 'none', 4) + poly([(-8, 115), (-28, 102), (-28, 128)], BLUE) + poly([(4, 150), (24, 138), (24, 164)], GREEN)
    return sc(b, x, y, s, r)
def stumps(x, y, s=1):
    b = ''.join(rect(x + k * 14 - 14, y - 70 * s, 8, 70 * s, '#e9d9a8', 2) for k in range(3))
    return b + rect(x - 14, y - 76 * s, 22, 6, '#e9d9a8', 2) + rect(x + 6, y - 76 * s, 22, 6, '#e9d9a8', 2)

# ================= physics of sport =================
U = 'sci.motion.physics-of-sport.L5'
b = ground(470, '#9ccc65') + sun(690, 100, 34)
for ang, v in ((72, 21), (20, 28)):
    b += wl(traj(100, 470, ang, v, 40), GREY, 4, True)
b += wl(traj(100, 470, 45, 24, 40), RED, 7) + ball(100, 452, 18)
b += T(330, 240, 'high', 's') + T(520, 405, 'low', 's') + T(400, 310, 'middle path', 's', 'middle')
b += kite(670, 235, .55, 12)
put(U, 'roots.0', title('Many paths, one in the middle') + b)

b = ground(450, '#9ccc65')
for ang, col in ((25, BLUE), (45, RED), (65, GREEN)):
    sx = {25: 1.0, 45: 1.0, 65: 1.0}[ang]
    pts = traj(60, 450, ang, 24, 40); pts = [(x, y) for x, y in pts]
    b += wl(pts, col, 6)
    ex = pts[-1][0]; b += dot(ex, 450, 7, col)
b += T(281, 190, '65 degrees', 's') + T(348, 282, '45 degrees: farthest', 's')
b += T(400, 395, '25 degrees', 's') + ball(60, 432, 16)
b += T(400, 530, 'no air: 45 degrees goes farthest', 's')
put(U, 'term.6', title('The best angle, with no air') + b)

b = ''
pts = parab(80, 440, 720, 280)
b += wl(pts, GREEN, 5, True)
for i in (3, 9, 15, 21, 27):
    x, y = pts[i]; a = i * 55 - 80
    b += sc(rect(-8, -48, 16, 96, '#a9794a', 4) + circ(0, 56, 24, STEEL) + '', x, y, 1, a)
    b += dot(x, y, 7, RED)
# ladle: handle + bowl; draw explicitly
b = wl(pts, GREEN, 5, True)
for i in (3, 9, 15, 21, 27):
    x, y = pts[i]; a = i * 48 - 70
    lad = rect(-6, -70, 12, 78, '#a9794a', 4) + circ(0, 28, 26, STEEL) + el(0, 28, 15, 15, '#e7eaf0')
    b += sc(lad, x, y, .9, a) + dot(x, y, 7, RED)
b += T(400, 500, 'red dot: the balance point', 's') + T(400, 540, 'it keeps a smooth curve', 's')
put(U, 'term.9', title('A tossed ladle') + b)

b = ground(470, '#9ccc65') + rect(60, 440, 140, 30, '#c98a4a', 4) + T(130, 500, 'board', 's')
pts = traj(200, 440, 40, 22, 40)
b += wl(pts, RED, 6) + angle_mark(200, 440, 0, 40, 60) + T(290, 425, 'angle', 's') + circ(*pts[0], 12, YEL)
b += T(700, 440, 'sand pit', 's') + rect(560, 456, 220, 40, '#e8cf8a', 4)
put(U, 'term.10', title('A jumper leaves the board') + b)

b = ground(460, '#9ccc65')
pts = traj(120, 440, 32, 24, 40)
b += wl(pts, GREEN, 5, True)
x, y = pts[14]; dx = pts[15][0] - pts[13][0]; dy = pts[15][1] - pts[13][1]
jav = lambda: thin(-70, 0, 70, 0, '#8b5a2b', 6) + poly([(70, -6), (100, 0), (70, 6)], STEEL)
b += sc(jav(), 160, 410, .8, -32) + angle_mark(120, 440, 0, 32, 70) + T(230, 445, 'low angle', 's', 'start')
b += sc(jav(), pts[26][0], pts[26][1], .8, 25) + sc(jav(), 640, 455, .8, 70)
put(U, 'term.11', title('The spear leaves at a low angle') + b)

def pitch_top(): 
    return rect(330, 70, 140, 460, '#d9c27e', 4) + thin(330, 130, 470, 130, INK, 3) + thin(330, 470, 470, 470, INK, 3) + ''.join(rect(386 + k * 12, 128, 6, 6, '#e9d9a8', 1) for k in range(3)) + ''.join(rect(386 + k * 12, 466, 6, 6, '#e9d9a8', 1) for k in range(3))
b = pitch_top()
b += wl([(420, 150)] + [(420 + 70 * math.sin((i / 20) ** 1.5 * 1.1), 150 + 300 * i / 20) for i in range(21)], RED, 6)
b += rect(432, 480, 14, 40, '#8b5a2b', 3) + T(180, 160, 'bowler', 's') + T(180, 515, 'batter', 's') + ball(420, 150, 14)
b += T(640, 300, 'swings away', 's') + T(180, 190, '(top view)', 's')
put(U, 'term.13', title('An outswinger') + b)

b = pitch_top()
pts = [(420, 150)] + [(420 - 55 * math.sin((i / 20) ** 1.5 * 1.1), 150 + 300 * i / 20) for i in range(21)]
pts2 = [(420, 150)] + [(420 + 55 * math.sin((i / 20) ** 1.5 * 1.1), 150 + 300 * i / 20) for i in range(21)]
b += wl(pts2, GREY, 4, True) + wl(pts, RED, 6) + ball(420, 150, 14)
b += T(640, 300, 'usual swing', 's') + T(180, 300, 'old ball, very fast:', 's') + T(180, 330, 'the other way', 's')
put(U, 'term.14', title('Reverse swing') + b)

b = pitch_top()
P = [(400 + 55 * math.sin((i / 20) * 1.6), 150 + 340 * i / 20) for i in range(21)]
b += wl(P[:12], RED, 6, True) + wl(P[11:], RED, 6) + ball(400, 150, 14) + dot(*P[11], 8, INK) + T(P[11][0] + 20, P[11][1] + 8, 'lands', 's', 'start')
b += thin(400, 150, 400, 490, GREY, 2) + T(180, 250, 'drifts through', 's') + T(180, 280, 'the air', 's') + T(180, 330, '(top view)', 's')
put(U, 'term.15', title('Drift before it lands') + b)

b = rect(300, 70, 200, 460, '#9ccc65', 4) + rect(330, 70, 140, 460, '#d9c27e', 4) + rect(350, 300, 100, 130, '#b99568', 14) + T(400, 195, 'rough patch', 's')
b += wl([(400, 130), (400, 250), (400, 305), (350, 420), (312, 520)], RED, 6) + ball(400, 130, 14) + dashed([(400, 305), (400, 520)], GREY, 3)
b += T(640, 300, 'turns sharply', 's') + T(640, 330, 'on a dry pitch', 's')
put(U, 'term.16', title('Spin bites on rough ground') + b)

b = ball(400, 300, 110, '#c6403a') + path('M300,230 Q400,290 500,230', 'none', 4, '#fff6e0') + path('M300,370 Q400,310 500,370', 'none', 4, '#fff6e0')
b = circ(400, 300, 110, '#c6403a') + path('M295,235 Q400,300 505,235', 'none', 4, '#fff6e0') + path('M295,365 Q400,300 505,365', 'none', 4, '#fff6e0')
b += f'<path d="M300,150 A160,160 0 1 1 250,420" fill="none" stroke="{BLUE}" stroke-width="5" marker-end="url(#a)"/>'
b += T(400, 520, '25 to 30 turns each second', 's') + T(620, 300, 'spin', 's')
put(U, 'term.17', title('A fast spinning ball') + b)

b = rect(0, 400, 800, 200, '#d9c27e', 0) + thin(0, 400, 800, 400, INK, 4) + stumps(700, 400, 1.1)
pts = [(80, 120)] + [(80 + 330 * i / 20, 120 + 280 * i / 20) for i in range(1, 21)]
b += wl([(80, 120), (410, 400)], RED, 5, True) + wl([(410, 400), (520, 330), (610, 270)], RED, 5) + ball(80, 120, 16) + dot(410, 400, 8, INK)
b += T(410, 450, 'bounce', 's') + T(250, 205, 'flies', 's') + T(600, 235, 'then on to batter', 's')
put(U, 'term.18', title('The bounce on the pitch') + b)

def chappal(f='#4aa3df'):
    return path('M-100,10 Q-110,-20 -60,-22 L90,-18 Q130,-10 105,18 Z', '#6b4a3a') + path('M-95,12 L100,16 L100,28 L-95,26Z', '#2b2b2b') + path('M-20,-22 L10,-60 L50,-20', f)
b = rect(0, 380, 400, 220, '#d9c27e', 0) + rect(400, 380, 400, 220, '#bfe3f5', 0) + thin(400, 100, 400, 540, INK, 3)
b += sc(chappal(), 200, 355, 1) + T(200, 460, 'dry floor: grips', 's') + arrow(250, 300, 330, 300) .replace('x2="330"', 'x2="330"')
b += sc(chappal(), 600, 355, 1, 8) + T(600, 460, 'wet floor: slides', 's') + arrow(540, 320, 440, 320)
for x in (480, 540, 620, 700): b += path(f'M{x},400 q-8,18 0,24 q8,-6 0,-24', BLUE, 2)
put(U, 'term.21', title('A chappal on two floors') + b)

b = sun(110, 100, 26) + kite(260, 150, .9, 15) + path('M300,330 Q380,400 520,470', 'none', 4)
b = kite(560, 140, .95, 20) + thin(580, 320, 380, 520, INK, 4) + arrow(570, 290, 515, 360, RED, 8)
b += T(470, 275, 'pull', 's', 'end') + T(380, 570, 'string', 's')
put(U, 'term.22', title('The string pulls the kite') + b)

b = kite(560, 140, .95, 20) + thin(580, 320, 440, 440, INK, 4)
b += rect(380, 430, 60, 120, '#e7eaf0', 8) + thin(410, 450, 410, 520, INK, 2) + rect(398, 485, 24, 14, RED, 2) + T(300, 495, '2 N', 't', 'end') + T(410, 585, 'spring scale', 's')
put(U, 'term.23', title('About 2 newtons of pull') + b)

b = rect(0, 400, 800, 200, '#8f8f98', 0) + rect(240, 300, 200, 100, '#2b2b2b', 12) + T(340, 280, 'rubber block', 's')
b += arrow(440, 350, 560, 350) + T(570, 340, 'pull', 's', 'start') + T(400, 460, 'dry floor', 's') + T(400, 520, 'grip number about 0.9', 's')
put(U, 'term.24', title('Rubber grips a dry floor') + b)

b = rect(0, 365, 800, 235, '#b5543a', 0) + ''.join(thin(0, 440 + k * 50, 800, 440 + k * 50, '#fff6e0', 3) for k in range(3))
shoe = path('M-150,-60 Q-150,-110 -90,-110 L-40,-100 Q20,-40 140,-30 Q170,-25 160,5 L-150,5 Z', '#4aa3df') + path('M-150,5 L160,5 L150,20 L-145,20 Z', '#2b2b2b')
b += sc(shoe, 380, 300, 1.1)
for x in (270, 330, 420, 480, 520): b += poly([(x - 8, 328), (x + 8, 328), (x, 392)], STEEL)
b += T(400, 530, 'spikes dig into the track', 's') + arrow(560, 330, 640, 330)
put(U, 'term.25', title('Spikes bite at the start') + b)

b = ground(450, '#9ccc65') + wl(traj(80, 450, 25, 24, 40), GREY, 4, True) + wl(traj(80, 450, 45, 24, 40), GREY, 4, True) + wl(traj(80, 450, 70, 24, 40), GREY, 4, True) + ball(80, 432, 16)
b += T(500, 405, 'low', 's') + T(430, 250, 'middle', 's') + T(260, 215, 'high', 's') + T(400, 530, 'same ball, same effort, change only the angle', 's')
put(U, 'term.33', title('Only the angle changes') + b)

# ================= speed =================
U = 'sci.motion.speed.L5'
def bus(x, y, s=1, col=ORG):
    b = rect(-110, -70, 220, 100, col, 14) + ''.join(rect(-95 + k * 52, -55, 42, 36, SKY, 4) for k in range(4)) + rect(78, -55, 26, 60, SKY, 4)
    b += circ(-60, 34, 20, '#2b2b2b') + circ(60, 34, 20, '#2b2b2b') + circ(-60, 34, 8, STEEL) + circ(60, 34, 8, STEEL)
    return sc(b, x, y, s)
def cycle(x, y, s=1):
    b = circ(-60, 0, 38, 'none').replace('fill="none"', 'fill="none"') + circ(60, 0, 38, 'none')
    b += line([(-60, 0), (-10, -50), (50, -50), (60, 0)], 5) + line([(-10, -50), (0, 0), (-60, 0)], 5) + line([(0, 0), (50, -50)], 5) + line([(-14, -64), (-2, -64)], 7) + line([(48, -50), (44, -70), (62, -72)], 5)
    return sc(b, x, y, s)
def plane(x, y, s=1, rot=0, col='#e7eaf0'):
    b = el(0, 0, 130, 30, col) + poly([(-130, 0), (-170, -50), (-140, -50), (-90, -10)], RED) + poly([(-20, 10), (30, 90), (60, 90), (40, 10)], STEEL) + poly([(-20, -10), (30, -90), (60, -90), (40, -10)], STEEL)
    b += ''.join(rect(40 + k * 22, -8, 14, 12, SKY, 3) for k in range(3))
    return sc(b, x, y, s, rot)
def bird(x, y, s=1, rot=0, col='#6b8e9f', wings='up'):
    b = el(0, 0, 55, 18, col) + poly([(52, -6), (80, 0), (52, 8)], YEL) + circ(40, -4, 14, col) + dot(46, -8, 3)
    if wings == 'up': b += poly([(-10, -5), (30, -80), (-35, -10)], col) + poly([(-30, -5), (-85, -60), (-45, 5)], col)
    elif wings == 'fold': b += poly([(-10, -3), (-90, 6), (-8, 10)], col)
    else: b += poly([(-10, -5), (-70, -22), (-25, -5)], col)
    return sc(b, x, y, s, rot)

b = rect(280, 60, 240, 480, '#e6d9b8', 6) + thin(400, 60, 400, 540, GREY, 2)
b += rect(0, 0, 0, 0, 'none') if False else ''
b += rect(180, 90, 440, 440, 'none', 4).replace('fill="none"', 'fill="none"')
b = rect(60, 230, 680, 140, '#e6d9b8', 6) + thin(60, 300, 740, 300, GREY, 2)
b += rect(60, 400, 680, 26, '#ffd84a', 4) + ''.join(thin(60 + k * 68, 400, 60 + k * 68, 426 if k % 5 else 438, INK, 3) for k in range(11)) + T(400, 470, 'tape measure along the floor', 's')
b += circ(120, 300, 28, BLUE) + T(120, 308, 'A', 's') + circ(680, 300, 28, GREEN) + T(680, 308, 'B', 's')
b += arrow(165, 300, 260, 300, INK, 5) + arrow(635, 300, 540, 300, INK, 5)
b += rect(390, 232, 22, 136, RED, 2) + T(400, 210, 'tape: where they meet', 's')
b += T(400, 140, 'corridor seen from above', 's') + T(400, 540, 'work out the meeting place, then check', 's')
put(U, 'summary', title('Predict where they meet') + b)

b = plane(230, 280, .95) + thin(380, 380, 740, 380, GREY, 3)
b += wl([(380, 380 + 0), (740, 380)], GREY, 1)
b += arrow(360, 280, 580, 280, INK, 6) + T(470, 255, 'jet', 's') + arrow(360, 460, 470, 460, BLUE, 6)
b += ''.join(path(f'M{500 + k * 70},{430 + (0)} q22,30 0,60', 'none', 3, BLUE) for k in range(0))
b += T(470, 500, 'sound: half the jet speed', 's') + T(470, 340, 'jet is faster', 's')
b = plane(200, 260, .95) + arrow(340, 240, 740, 240, INK, 6) + T(540, 215, 'jet: fast', 's')
b += ''.join(path(f'M{360 + k * 30},{420} q14,25 0,50', 'none', 4, BLUE) for k in range(7)) + arrow(340, 445, 560, 445, BLUE, 5).replace('stroke="' + BLUE, 'stroke="' + BLUE)
b = plane(200, 260, .95) + arrow(340, 250, 740, 250, INK, 6) + T(540, 220, 'jet', 's')
b += dashed([(340, 440), (570, 440)], BLUE, 4) + arrow(570, 440, 580, 440, BLUE, 4) + ''.join(path(f'M{360 + k * 40},415 q16,25 0,50', 'none', 4, BLUE) for k in range(5)) + T(540, 505, 'sound goes half as far in the same time', 's')
put(U, 'term.6', title('A jet outruns its sound') + b)

b = ground(430, '#9ccc65') + bus(270, 380, 1.2) + rect(600, 250, 14, 200, GREY, 3) + sc(path('M-20,-50 l40,0 l30,30 l0,40 l-30,30 l-40,0 l-30,-30 l0,-40z', RED) + T(0, 8, 'STOP', 's'), 607, 215, 1.0)
b += rect(120, 100, 360, 70, '#fff', 10) + T(300, 148, '60 km ÷ 1.5 h = 40 km/h', 's')
put(U, 'term.7', title('Distance divided by time') + b)

b = rect(80, 120, 640, 380, '#f3e3b8', 10) + path('M80,200 Q300,150 420,260 T720,300', 'none', 3, '#7ab6d6') + path('M80,400 Q250,350 400,430 T720,420', 'none', 3, '#7ab6d6')
b += wl([(140, 440), (250, 380), (330, 340), (450, 300), (560, 210), (660, 170)], RED, 5, True) + ''.join(dot(x, y, 8, RED) for x, y in ((140, 440), (250, 380), (330, 340), (450, 300), (560, 210)))
b += rect(660, 160, 18, 18, RED, 2) + T(140, 478, 'day 1', 's') + T(560, 190, 'day 5', 's') + T(300, 300, "the day's travel", 's')
b += sc(thin(0, 0, 0, 90, '#f2a516', 12) + poly([(-6, 90), (6, 90), (0, 110)], INK), 690, 480, .8, 40) + T(640, 530, 'pencil', 's')
put(U, 'term.11', title('Marking each day on the chart') + b)

b = rect(60, 100, 680, 380, '#1f2440', 10)
rows = (('06:10', 'Delhi', 'Platform 2'), ('06:45', 'Jaipur', 'Platform 4'), ('07:20', 'Agra', 'Platform 1'), ('08:05', 'Lucknow', 'Platform 3'))
b += T(130, 150, 'TIME', 's', 'start').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"') + T(300, 150, 'TO', 's', 'start').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"') + T(520, 150, 'PLATFORM', 's', 'start').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"')
for k, (a, c, d) in enumerate(rows):
    y = 210 + k * 65
    b += thin(90, y - 38, 710, y - 38, '#444a6a', 2) + ''.join(T(x, y, t, 's', 'start').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') for x, t in ((130, a), (300, c), (520, d)))
b += rect(60, 480, 680, 18, STEEL, 4) + thin(130, 498, 130, 560, INK, 8) + thin(670, 498, 670, 560, INK, 8)
put(U, 'term.12', title('The station timetable') + b)

def top_dot(x, y, f, lab): return circ(x, y, 30, f) + T(x, y + 8, lab, 's')
b = rect(60, 200, 680, 200, '#e6d9b8', 6) + top_dot(130, 300, BLUE, 'A') + top_dot(670, 300, GREEN, 'B') + arrow(175, 300, 260, 300, INK, 5) + arrow(625, 300, 540, 300, INK, 5)
b += thin(300, 300, 500, 300, GREY, 2) + thin(300, 280, 300, 320, INK, 3) + thin(500, 280, 500, 320, INK, 3) + T(400, 270, 'gap', 's') + T(400, 460, 'they close the gap together', 's') + T(400, 500, 'gap shrinks by both speeds added', 's')
put(U, 'term.13', title('A shrinking gap') + b)

b = rect(60, 200, 680, 200, '#e6d9b8', 6) + top_dot(130, 300, BLUE, 'A') + top_dot(670, 300, GREEN, 'B')
b += thin(160, 345, 640, 345, INK, 3) + thin(160, 332, 160, 358, INK, 3) + thin(640, 332, 640, 358, INK, 3) + T(400, 330, 'gap between them', 's')
put(U, 'term.14', title('The distance between two walkers') + b)

b = rect(0, 330, 800, 120, '#6b6b73', 0) + thin(0, 390, 800, 390, '#fff6e0', 4) + ground(450, '#9ccc65') + bus(520, 330, .95) + cycle(180, 395, 1)
b += arrow(60, 250, 200, 250, GREEN, 6) + T(130, 225, 'slow', 's') + arrow(400, 200, 640, 200, ORG, 6) + T(540, 175, 'faster', 's')
b += T(400, 540, 'the bus gains on the cyclist', 's')
put(U, 'term.15', title('A bus passes a cyclist') + b)

b = plane(400, 300, .9) + ''.join(arrow(30 + k * 5, 250 + k * 40, 250 + k * 5, 250 + k * 40, BLUE, 5) for k in range(3))
b += T(150, 220, 'wind from behind', 's') + T(600, 230, 'faster over the ground', 's')
put(U, 'term.19', title('A tailwind') + b)

def craft(col):
    return rect(-60, -30, 120, 60, col, 10) + rect(-85, -14, 25, 28, STEEL, 3) + poly([(-35, -30), (-20, -62), (0, -30)], STEEL) + poly([(-35, 30), (-20, 62), (0, 30)], STEEL) + rect(-40, -12, 24, 24, SKY, 12)
b = stars(70) + sc(craft('#e7eaf0'), 298, 300, 1.2).replace('scale(1.2)', 'scale(-1.2 1.2)') + sc(craft('#f2c94c'), 502, 300, 1.2)
b += T(400, 460, 'two spacecraft meet gently', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 500, 'speeds almost matched', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'term.22', title('Docking in space').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = rect(0, 0, 800, 600, SKY, 0) + thin(150, 30, 150, 30, INK, 1) + path('M380,70 L420,520', 'none', 3, '#fff6e0', 'stroke-dasharray="10 10"') + bird(400, 300, 1.3, 90, '#6b4a3a', 'fold')
b += arrow(640, 180, 640, 330, RED, 6) + T(640, 160, 'dives fast', 's') 
put(U, 'term.23', title('A falcon in a dive') + b)

b = rect(0, 0, 800, 600, SKY, 0) + bird(380, 300, 1.4, 0, '#4a6a8f', 'up') + arrow(130, 440, 330, 440, INK, 6) + T(230, 480, 'straight and fast', 's') + path('M60,150 q60,-20 120,0', '#fff', 0).replace('class="o"', 'class="o"')
put(U, 'term.24', title('A swift in level flight') + b)

b = rect(220, 160, 360, 280, '#2d6a4f', 14) + ''.join(thin(80, 190 + k * 40, 220, 190 + k * 40, '#c9ced8', 8) + thin(580, 190 + k * 40, 720, 190 + k * 40, '#c9ced8', 8) for k in range(6)) + ''.join(thin(260 + k * 60, 100, 260 + k * 60, 160, '#c9ced8', 8) + thin(260 + k * 60, 440, 260 + k * 60, 500, '#c9ced8', 8) for k in range(6))
b += rect(300, 230, 200, 140, '#1f2440', 10) + ''.join(thin(300, 255 + k * 28, 500, 255 + k * 28, '#ffd84a', 3) for k in range(4)) + ''.join(thin(335 + k * 40, 230, 335 + k * 40, 370, '#ffd84a', 3) for k in range(4))
b += T(400, 560, 'signals race through tiny wires', 's')
put(U, 'term.28', title('A small chip') + b)

b = rect(120, 180, 400, 360, '#b88a52', 6) + rect(200, 180, 150, 360, '#9c7440', 3) + rect(335, 300, 46, 60, STEEL, 6) + dot(350, 330, 6) + rect(150, 420, 60, 20, '#8f8f98', 4)
b += rect(375, 300, 30, 22, '#555', 3) + T(540, 330, 'latch', 's', 'start') + arrow(535, 325, 408, 312, INK, 4) + T(540, 450, 'holds the door', 's', 'start')
put(U, 'term.32', title('A door latch').replace('A door latch', 'A latch holds the door')) 
out.pop(f'{U}__term.32', None)
put(U, 'term.32', title('A latch holds the door') + b)

b = ground(500, '#bfa66d') + rect(240, 330, 12, 110, '#7a5a3a', 3) + ''.join(circ(246 + math.cos(k) * 26, 320 + math.sin(k) * 14, 0.1, '#7a5a3a') for k in range(0))
b = ground(500, '#bfa66d') + rect(240, 250, 14, 250, '#7a5a3a', 3)
for k in range(5):
    b += path(f'M247,{300 + k * 30} q70,{-30 + k * 10} 130,{-20 + k * 14}', 'none', 3) + circ(247 + 130, 280 + k * 30 + k * 14 - 0, 12, '#d6e08a')
import random
rg = random.Random(3)
for k in range(70): b += dot(rg.randint(250, 640), rg.randint(100, 480), rg.choice((3, 4, 5)), '#f6e08a')
b += T(560, 560, 'a puff of pollen, thrown very fast', 's')
put(U, 'term.33', title('A mulberry flower flings pollen') + b, '#e8f3d8')

b = ground(500, '#9c7440') + el(400, 470, 150, 60, '#6b4a3a') + path('M395,420 L395,300', 'none', 6) + el(395, 285, 22, 30, '#e7eaf0') + el(395, 262, 26, 16, INK)
for k in range(7): b += dot(430 + k * 45, 240 - k * 28 + (k % 2) * 20, 5, INK)
b += arrow(430, 262, 640, 190, GREEN, 4) + T(610, 150, 'spores shot out fast', 's') + T(400, 560, 'a tiny fungus on dung', 's')
put(U, 'term.34', title('A fungus that shoots') + b, '#e8f3d8')

def engine(w, h, col):
    return rect(-w / 2, -h / 2, w, h, col, 10) + ''.join(rect(-w / 2 + 12 + k * (w - 24) / 3, -h / 2 - 18, 18, 18, STEEL, 3) for k in range(3 if w > 150 else 2)) + circ(-w / 2 - 14, 0, 14, GREY) + thin(w / 2, 0, w / 2 + 30, 0, INK, 10) + circ(0, 0, min(w, h) * .18, STEEL)
b = sc(engine(110, 80, BLUE), 220, 330, 1) + sc(engine(240, 150, RED), 560, 320, 1) + T(220, 450, 'small engine', 's') + T(560, 450, 'big engine', 's') + T(400, 540, 'different sizes, different speeds', 's')
put(U, 'term.38', title('Two engines') + b)

b = rect(0, 330, 800, 270, '#4aa3df', 0) + thin(0, 330, 800, 330, INK, 4) + bird(400, 150, 1.2, 70, '#2a8fc7', 'fold') + path('M380,330 l0,0', 'none', 1) + dashed([(470, 190), (470, 330)], GREY, 3) + dot(470, 330, 10, '#fff6e0')
for k in range(3): b += path(f'M{330 + k * 140 - 70},{330 + 30 + k % 2 * 10} q40,-20 80,0', 'none', 3, '#fff6e0')
b += T(180, 400, 'dives into the water', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'term.39', title('A kingfisher dives'), ) if False else put(U, 'term.39', title('A kingfisher dives') + b, SKY)

b = path('M120,330 Q260,200 400,330 T620,330', 'none', 10, '#8b5a2b') + path('M620,330 l90,-40', 'none', 6) + ''.join(path(f'M{660 + k * 40},{270 - k * 15} a{30 + k * 8},{30 + k * 8} 0 0 1 0,{60 + k * 16}', 'none', 4, BLUE) for k in range(3))
b = path('M100,420 Q300,300 460,330 T620,300', 'none', 12, '#8b5a2b') + circ(100, 420, 18, '#6b4a3a')
b += poly([(640, 280), (730, 310), (640, 340)], '#fff6e0') + path('M650,300 Q720,310 650,320', 'none', 3, BLUE) + T(560, 450, 'the crack: a tiny cone of sound', 's')
b = b.replace('#fff6e0', '#fff6e0')
put(U, 'term.43', title('A whip cracks') + b)

b = el(280, 330, 150, 90, '#2b6cb0') if False else ''
b = rect(80, 260, 180, 70, '#555', 10) + rect(250, 275, 120, 38, '#555', 6) + circ(150, 295, 18, '#c9ced8') + dot(150, 295, 6, RED) + path('M100,330 l-10,70 l60,0 l10,-70', '#444')
b += ball(620, 300, 28, '#c6403a') + ''.join(path(f'M{385 + k * 40},{295 - k * 0} q15,-{14 + k * 4} 30,0', 'none', 4, BLUE) for k in range(0))
b += wl([(380, 295), (590, 295)], BLUE, 5, True) + arrow(540, 295, 585, 295, BLUE, 4) + T(480, 260, 'radar waves', 's') + T(640, 360, 'speed shown', 's') + T(220, 400, 'radar gun', 's')
b += rect(120, 242, 60, 16, '#1f2440', 4) + T(150, 255, '', 's')
put(U, 'term.45', title('A radar gun and a ball') + b)

b = rect(240, 100, 320, 420, '#a9794a', 12) + rect(260, 120, 280, 380, '#8b5a2b', 6) + circ(400, 220, 80, '#fff6e0') + thin(400, 220, 400, 165, INK, 5) + thin(400, 220, 440, 240, INK, 5) + dot(400, 220, 6)
b += rect(300, 330, 200, 150, '#2b2b2b', 4) + thin(400, 335, 400, 390, '#ffd84a', 5) + circ(400, 420, 30, '#ffd84a') + T(400, 570, 'a clock in a laboratory cabinet', 's')
put(U, 'term.48', title('A very steady clock') + b)

b = rect(0, 400, 800, 200, '#d9c27e', 0) + rect(80, 330, 160, 70, '#fff', 8) + T(160, 375, 'SUGAR', 's') + rect(120, 280, 80, 50, '#fff', 3)
b = ground(470, '#d9c27e') + rect(70, 360, 100, 110, '#fff', 8) + T(120, 424, 'sugar', 's') + rect(290, 350, 330, 110, '#4aa3df', 10) + rect(560, 380, 130, 80, '#f28c28', 10) + rect(575, 392, 50, 36, SKY, 4) + circ(350, 475, 28, '#2b2b2b') + circ(480, 475, 28, '#2b2b2b') + circ(620, 475, 28, '#2b2b2b')
b += T(120, 515, 'a packet', 's') + T(450, 530, 'a lorry', 's') + T(400, 250, 'one tiny, one huge', 's') + T(400, 295, 'both are made of moving matter', 's')
b = b.replace(T(400, 295, 'both are made of moving matter', 's'), '')
put(U, 'term.50', title('A packet and a lorry') + b)

b = rect(280, 120, 90, 380, '#bfe39a', 6) + rect(300, 120, 50, 380, '#7cc4ee', 0) + ''.join(arrow(x, y, x2, y2, BLUE, 4) for x, y, x2, y2 in ((325, 440, 325, 360), (325, 330, 325, 250), (325, 220, 325, 150)))
b += ''.join(arrow(325, y, x, y, BLUE, 4) for y, x in ((300, 290), (300, 360))) + T(470, 300, 'water pushes on', 's', 'start') + T(470, 332, 'the walls', 's', 'start')
b += T(325, 570, 'stalk', 's')
b = rect(250, 100, 150, 400, '#bfe39a', 6) + rect(280, 100, 90, 400, '#7cc4ee', 0) + ''.join(arrow(325, y, 325, y - 60, BLUE, 5) for y in (460, 330, 200)) + arrow(310, 300, 262, 300, BLUE, 5) + arrow(340, 300, 390, 300, BLUE, 5) + arrow(310, 420, 262, 420, BLUE, 5) + arrow(340, 420, 390, 420, BLUE, 5) + arrow(310, 180, 262, 180, BLUE, 5) + arrow(340, 180, 390, 180, BLUE, 5)
b += T(430, 300, 'water pushes', 's', 'start').replace('430', '430') + T(430, 330, 'on the walls', 's', 'start') + T(325, 560, 'a plant stalk', 's')
put(U, 'term.51', title('Water pressing out in a stalk') + b)

b = ''.join(rect(80 + k * 70, 420 - k * 50, 70, 50 + k * 50, '#c9b17a', 2) for k in range(6)) + path('M80,520 L520,520 L520,420 L80,520', 'none', 0) 
b = ''.join(rect(60 + k * 56, 440 - k * 42, 56, 42 * (k + 1) + 0, '#c9b17a', 2) for k in range(5)) + ground(500, '#9ccc65')
b += poly([(450, 500), (740, 500), (740, 270)], '#e8cf8a') + T(240, 560, 'steps: many tiny jumps', 's') + T(620, 560, 'smooth ramp', 's') + T(400, 150, 'it looks smooth from far away', 's')
put(U, 'term.52', title('Steps and a ramp') + b)
for k in ('term.24', 'term.50', 'term.52'): out.pop(f'sci.motion.speed.L5__{k}', None)

# ================= spinning =================
U = 'sci.motion.spinning.L5'
def spanner(L=330, col=STEEL):
    return rect(0, -16, L, 32, col, 12) + circ(L, 0, 34, col) + circ(L, 0, 16, CREAM) + path('M-40,-26 Q-52,0 -40,26 L0,10 L0,-10Z', col)
def hexbolt(x, y, r=28): return poly([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)], '#8f8f98')

b = rect(300, 100, 40, 400, '#8b5a2b', 4) + rect(340, 120, 330, 360, '#c98a4a', 6) + circ(360, 300, 10, STEEL)
b += thin(560, 180, 560, 300, '#fff6e0', 0)
b = '<rect class="o" x="120" y="150" width="260" height="300" fill="#c98a4a" rx="6" transform="skewY(0)"/>'
b = rect(100, 100, 40, 400, '#8b5a2b', 4) + rect(140, 120, 520, 360, '#c98a4a', 6) + circ(165, 300, 12, STEEL) + T(120, 80, 'hinge', 's') + thin(120, 90, 120, 110, INK, 2)
b += arrow(640, 380, 640, 470, RED, 8) .replace('640', '640') + arrow(230, 380, 230, 430, BLUE, 5) + T(640, 345, 'push far out', 's').replace('640', '560') + T(230, 360, 'push near', 's')
put(U, 'term.4', title('The same push, a different turn') + b)
out.pop(f'{U}__term.4')
b = rect(60, 180, 620, 30, '#8b5a2b', 4) + rect(60, 170, 44, 50, '#5a3a1a', 4) + T(82, 150, 'hinge', 's') + rect(40, 100, 24, 260, '#8b5a2b', 4)
b = rect(70, 120, 30, 360, '#8b5a2b', 4) + rect(100, 290, 600, 24, '#c98a4a', 4) + circ(100, 302, 11, STEEL) + T(85, 100, 'hinge', 's') + T(400, 420, 'door seen from above', 's')
b += arrow(200, 380, 200, 330, BLUE, 5) + arrow(640, 440, 640, 330, RED, 9) + T(200, 480, 'short arm', 's') + T(640, 510, 'long arm', 's')
b += thin(100, 540, 200, 540, BLUE, 3) + thin(100, 540, 640, 540, RED, 3)
b = b.replace(thin(100, 540, 200, 540, BLUE, 3) + thin(100, 540, 640, 540, RED, 3), '')
b = rect(70, 120, 30, 360, '#8b5a2b', 4) + rect(100, 290, 600, 24, '#c98a4a', 4) + circ(100, 302, 11, STEEL) + T(85, 100, 'hinge', 's') + T(400, 220, 'door seen from above', 's')
b += arrow(200, 400, 200, 330, BLUE, 5) + arrow(640, 470, 640, 330, RED, 9) + T(330, 440, 'short arm: weak turn', 's') + T(560, 510, 'long arm: strong turn', 's')
put(U, 'term.4', title('Push far from the hinge') + b)

b = hexbolt(150, 300, 36) + sc(spanner(380), 150, 300, 1) + arrow(470, 140, 470, 250, RED, 8) + T(470, 120, 'force', 's') + thin(150, 360, 150, 400, INK, 3) + thin(530, 360, 530, 400, INK, 3) + thin(150, 385, 530, 385, INK, 3) + T(340, 430, 'distance from the bolt', 's')
put(U, 'term.5', title('Force times distance')+b)
b = hexbolt(150, 300, 36) + sc(spanner(380), 150, 300, 1) + arrow(470, 160, 470, 262, RED, 8) + thin(150, 370, 150, 410, INK, 3) + thin(530, 370, 530, 410, INK, 3) + thin(150, 395, 530, 395, INK, 3) + T(340, 450, 'distance from the bolt', 's') + T(470, 135, 'force', 's')
out.pop(f'{U}__term.5'); put(U, 'term.5', title('Force times distance') + b)

b = hexbolt(130, 340, 30) + sc(spanner(300), 130, 340, 1) + circ(470, 340, 60, '#fff') + thin(470, 340, 515, 300, RED, 6) + ''.join(thin(*pol(470, 340, 52, a), *pol(470, 340, 60, a), INK, 3) for a in range(-120, 121, 30)) + T(470, 430, 'dial', 's')
b = sc(rect(0, -14, 300, 28, STEEL, 10) + rect(300, -26, 160, 52, '#4a4a55', 10) + rect(320, -50, 90, 40, '#fff', 8) + circ(365, -30, 0.1, INK) + hexbolt(-20, 0, 26).replace('', ''), 140, 340, 1)
b = hexbolt(140, 340, 30) + rect(170, 326, 300, 28, STEEL, 10) + rect(460, 290, 190, 100, '#4a4a55', 14) + circ(555, 340, 38, '#fff') + thin(555, 340, 580, 315, RED, 5) + ''.join(thin(*pol(555, 340, 30, a), *pol(555, 340, 38, a), INK, 2) for a in range(-120, 121, 30))
b += T(555, 430, 'dial shows the turn', 's') + T(300, 400, 'torque wrench', 's')
put(U, 'term.6', title('A torque wrench') + b)

b = hexbolt(150, 300, 36) + sc(spanner(330), 150, 300, 1) + thin(150, 365, 150, 400, INK, 3) + thin(480, 365, 480, 400, INK, 3) + thin(150, 385, 480, 385, INK, 3) + T(315, 440, '0.3 m', 't')
put(U, 'term.8', title('A spanner 0.3 m long') + b)

b = ground(480, '#bfa66d') + thin(400, 480, 400, 220, '#8b5a2b', 14) + path('M200,250 L600,300', 'none', 12, '#8b5a2b') + thin(200, 250, 200, 360, INK, 4)
b = ground(480, '#bfa66d') + rect(385, 260, 30, 220, '#8b5a2b', 4) + sc(rect(-250, -9, 480, 18, '#a9794a', 4), 400, 260, 1, -8)
b += thin(180, 275, 180, 350, INK, 4) + path('M135,350 L225,350 L215,420 L145,420 Z', '#b5543a') + T(180, 450, 'bucket', 's') + circ(640, 238, 32, '#8f8f98') + thin(620, 228, 620, 228, INK, 1) + thin(640, 255, 640, 255, INK, 1)
b += thin(615, 256, 615, 256, INK, 1) + T(640, 300, 'stone', 's') + dot(400, 262, 9, INK) + T(400, 520, 'a shaduf balances a bucket with a stone', 's')
put(U, 'term.14', title('A shaduf: pole, bucket, stone') + b)

b = rect(380, 120, 40, 360, STEEL, 6) + el(400, 300, 22, 190, '#2b2b2b').replace('rx="22" ry="190"', 'rx="22" ry="190"') 
b = rect(100, 285, 600, 30, STEEL, 6) + ''.join(el(x, 300, 22, 150, '#2b2b2b') + el(x, 300, 8, 60, STEEL) for x in (400,)) + T(400, 520, 'wide wheel on a thin rod', 's')
put(U, 'term.15', title('A wide wheel on a thin rod') + b)

b = circ(380, 300, 40, STEEL) + thin(380, 300, 380, 300, INK, 1)
b = circ(300, 300, 90, '#e7eaf0') + circ(300, 300, 70, '#e7eaf0') + circ(300, 300, 14, GREY) + rect(285, 300, 30, 190, GREY, 6) + circ(300, 300, 0.1, INK)
b = rect(240, 296, 34, 190, '#8f8f98', 6) + circ(257, 296, 20, STEEL) + rect(235, 480, 44, 22, '#2b2b2b', 4) + sc(rect(-8, -8, 150, 24, '#8f8f98', 8), 257, 296, 1, 0)
b = circ(300, 300, 130, 'none') + circ(300, 300, 30, STEEL) + sc(rect(-14, 0, 28, 170, '#8f8f98', 8) + rect(-30, 160, 60, 22, '#2b2b2b', 4), 300, 300, 1, 25)
b += arrow(340, 250, 440, 200, RED, 6).replace('340', '340')
b = circ(300, 300, 130, 'none').replace('fill="none"', 'fill="none" style="stroke-dasharray:8 8;stroke:#8f8f98"') + circ(300, 300, 28, STEEL) + sc(rect(-14, 0, 28, 170, '#8f8f98', 8) + rect(-34, 162, 68, 22, '#2b2b2b', 4), 300, 300, 1, 40)
b += arrow(560, 300, 560, 400, RED, 8) + T(580, 260, 'push on the pedal', 's', 'middle') + T(300, 560, 'the crank arm turns the axle', 's')
put(U, 'term.17', title('A pedal arm') + b)

b = rect(200, 120, 400, 60, '#8b5a2b', 6) + thin(300, 180, 300, 300, INK, 4) + thin(500, 180, 500, 300, INK, 4)
b = rect(150, 140, 500, 24, '#8b5a2b', 6) + thin(260, 164, 260, 250, INK, 4) + thin(540, 164, 540, 250, INK, 4) + path('M225,250 q35,80 70,0z', '#b5543a').replace('q35,80 70,0z', 'q35,0 70,0 l-8,90 l-54,0z')
b = rect(150, 140, 500, 24, '#8b5a2b', 6) + thin(260, 164, 260, 260, INK, 4) + thin(540, 164, 540, 260, INK, 4) + rect(210, 260, 100, 110, '#b5543a', 10) + rect(490, 260, 100, 60, '#e8a43a', 10)
b = b.replace('#e8a43a', '#e8a43a')
b = rect(150, 140, 500, 24, '#8b5a2b', 6) + thin(260, 164, 260, 260, INK, 4) + thin(540, 164, 540, 260, INK, 4) + rect(205, 260, 110, 130, '#b5543a', 10) + rect(500, 260, 80, 70, '#e8a43a', 10) + T(260, 430, 'heavy bag', 's') + T(540, 370, 'light bag', 's') + circ(400, 152, 8, INK) + thin(400, 164, 400, 220, INK, 5) + poly([(380, 220), (420, 220), (400, 250)], GREY)
put(U, 'term.23', title('Heavy bag, light bag') + b)

b = el(400, 300, 220, 90, '#8b5a2b') + el(400, 300, 220, 90, 'none') + el(400, 280, 220, 90, '#c98a4a') + el(400, 280, 160, 55, '#a9794a') + thin(400, 190, 400, 130, GREY, 0)
b = rect(380, 420, 40, 120, GREY, 6) + el(400, 420, 220, 60, '#8b5a2b') + el(400, 396, 220, 60, '#c98a4a') + el(400, 396, 90, 24, '#a9794a') + circ(400, 396, 8, INK)
b += f'<path d="M240,400 A160,30 0 0 0 560,400" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>' + T(400, 300, 'heavy rim keeps it turning', 's') + T(400, 580, "potter's wheel", 's')
put(U, 'term.24', title('A heavy wheel keeps going') + b)

b = path('M400,130 L560,190 L620,330 L560,470 L400,530 L240,470 L180,330 L240,190 Z', 'none', 0)
b = el(400, 360, 70, 150, '#e8593b', 0) 
b = poly([(400, 480), (300, 260), (500, 260)], RED) + el(400, 260, 100, 28, YEL) + thin(400, 232, 400, 150, '#8b5a2b', 12) + thin(400, 480, 400, 500, INK, 6)
b += ''.join(path(f'M{x},{y} q{dx},{dy} {ex},{ey}', 'none', 4, BLUE) for x, y, dx, dy, ex, ey in ((290, 270, -50, 20, 0, 50), (510, 270, 50, 20, 0, 50), (330, 380, -50, 10, -10, 30), (470, 380, 50, 10, 10, 30)))
b += ground(500, '#d9c27e') + T(400, 565, 'spins on one point', 's')
put(U, 'term.27', title('A spinning top') + b)

b = rect(160, 130, 480, 340, 'none', 0) + path('M180,450 L180,150 L620,150 L620,450', 'none', 8)
b = path('M170,470 L170,140 L630,140 L630,470', 'none', 8) + path('M170,470 L170,140 L630,140 L630,470', 'none', 3, '#c9ced8') + thin(170, 300, 630, 300, '#8f8f98', 5)
b += circ(400, 300, 100, STEEL) + circ(400, 300, 70, '#e7eaf0') + circ(400, 300, 12, INK) + ''.join(thin(400, 300, *pol(400, 300, 70, a), INK, 4) for a in range(0, 360, 60))
b += ''.join(circ(*pol(400, 300, 100, a), 11, RED) for a in range(0, 360, 60)) + f'<path d="M520,230 A135,135 0 0 1 520,370" fill="none" stroke="{BLUE}" stroke-width="5" marker-end="url(#a)" style="stroke-width:5"/>'
b += T(400, 560, 'a wheel spinning in a frame', 's')
put(U, 'term.28', title('A spinning wheel in a frame') + b)

b = ground(450, '#9ccc65') + circ(280, 380, 70, 'none') + circ(520, 380, 70, 'none') + line([(280, 380), (360, 290), (480, 290), (520, 380)], 6) + line([(360, 290), (390, 380), (280, 380)], 6) + line([(390, 380), (480, 290)], 6) + line([(340, 270), (370, 270)], 8) + line([(485, 290), (475, 255), (515, 250)], 6)
b += arrow(600, 520, 740, 520, GREEN, 6) + T(400, 575, 'it stays upright while it rolls', 's')
put(U, 'term.29', title('A bicycle rolling on its own') + b)

b = stars(60) + sun(400, 300, 46)
for r_ in (110, 160, 205, 250):
    b += f'<circle cx="400" cy="300" r="{r_}" fill="none" stroke="#fff6e0" stroke-width="2" stroke-dasharray="6 8"/>'
for r_, c, a in ((110, '#c9ced8', 40), (160, '#e8c06a', 130), (205, '#4aa3df', 220), (250, '#e8593b', 300)):
    x, y = pol(400, 300, r_, a); b += circ(x, y, 14, c)
b = b.replace('r="130" fill="none"', 'r="130" fill="none"')
b += T(400, 580, 'all go round the Sun the same way', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'term.31', title('Planets round the Sun').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = circ(400, 160, 30, 'none') + thin(400, 100, 400, 100, INK, 1)
b = thin(400, 90, 400, 90, INK, 1) + circ(400, 300, 20, '#8f8f98') + f'<ellipse cx="400" cy="300" rx="200" ry="200" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 8"/>' + thin(400, 300, 400, 140, INK, 3)
b = f'<circle cx="400" cy="320" r="170" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 8"/>' + circ(400, 320, 12, INK) + thin(400, 320, 570, 320, INK, 4) + circ(570, 320, 30, RED) + T(485, 305, 'string', 's')
b += f'<path d="M570,260 A60,60 0 0 1 600,290" fill="none"/>' + arrow(570, 280, 570, 200, BLUE, 6) + T(640, 215, 'it moves on', 's', 'start') + T(640, 245, 'around', 's', 'start') + T(400, 560, 'the string keeps pulling it in', 's')
put(U, 'term.35', title('A weight on a string') + b)

b = rect(200, 70, 400, 14, '#8b5a2b', 4) + thin(400, 84, 400, 330, INK, 3) + circ(400, 350, 40, '#c9a227') + ground(470, '#e8cf8a')
b += ''.join(rect(220 + k * 40, 430, 12, 40, RED, 3) for k in range(11) if k != 5)
b += rect(396, 430, 12, 40, RED, 3) if False else ''
b += T(400, 540, 'the pendulum keeps its line; the floor turns', 's') + T(150, 400, 'pins', 's')
put(U, 'term.36', title('A heavy pendulum above pins') + b)

b = rect(0, 0, 800, 600, SKY, 0) + el(400, 560, 600, 110, '#e8cf8a') 
b = f'<rect class="o" x="0" y="440" width="800" height="160" fill="#4aa3df"/>' + path('M0,440 Q120,420 240,440 Q320,450 400,470 L400,600 L0,600Z', '#e8cf8a')
b = rect(0, 300, 800, 300, SKY, 0) + path('M0,300 L330,300 L330,440 L330,600 L0,600Z', '#e8cf8a') + rect(330, 300, 470, 300, '#4aa3df', 0) + thin(330, 300, 330, 600, INK, 3)
b = rect(0, 0, 800, 600, '#d4eefa', 0) + path('M0,560 L0,300 L360,500 L800,500 L800,560 Z', '#e8cf8a') + rect(360, 360, 440, 140, '#4aa3df', 0) + path('M360,500 L800,500', 'none', 4)
b = rect(0, 0, 800, 600, '#d4eefa', 0) + path('M0,580 L0,380 L330,520 L330,580Z', '#e8cf8a') + rect(330, 450, 470, 130, '#4aa3df', 0)
b = rect(0, 0, 800, 600, '#d4eefa', 0)
b += path('M0,600 L0,330 L520,560 L520,600Z', '#e8cf8a') + path('M0,200 L800,200', 'none', 0)
b = rect(0, 0, 800, 600, '#d4eefa', 0) + path('M0,600 L0,260 L420,560 L420,600Z', '#e8cf8a')
b += path('M170,330 L800,330 L800,600 L420,600 L420,560Z', '#4aa3df') if False else ''
b += path('M0,600 L0,260 L420,560 L420,600Z', '#e8cf8a') + rect(300, 330, 500, 270, '#4aa3df', 0) if False else ''
b = rect(0, 0, 800, 600, '#d4eefa', 0) + rect(420, 330, 380, 270, '#4aa3df', 0) + path('M0,600 L0,260 L420,560 L420,600Z', '#e8cf8a') + thin(120, 330, 800, 330, INK, 3).replace('stroke="#1f2440"', 'stroke="#1f2440" stroke-dasharray="10 8"') + thin(120, 430, 800, 430, INK, 3).replace('stroke="#1f2440"', 'stroke="#1f2440" stroke-dasharray="10 8"')
b = rect(0, 0, 800, 600, '#d4eefa', 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + rect(0, 380, 800, 8, '#4aa3df', 0) + path('M0,600 L0,230 L330,600Z', '#e8cf8a') + thin(100, 380, 800, 380, INK, 3).replace('stroke-linecap', 'stroke-dasharray="10 8" stroke-linecap') + thin(220, 480, 800, 480, INK, 3).replace('stroke-linecap', 'stroke-dasharray="10 8" stroke-linecap')
b = rect(0, 0, 800, 600, '#d4eefa', 0) + rect(0, 330, 800, 270, '#4aa3df', 0) + path('M0,600 L0,150 L400,600Z', '#e8cf8a') + thin(0, 330, 800, 330, INK, 4) + thin(280, 440, 800, 440, INK, 3)
b = rect(0, 0, 800, 600, '#d4eefa', 0) + rect(0, 330, 800, 270, '#4aa3df', 0) + path('M0,600 L0,150 L400,600Z', '#e8cf8a') + thin(380, 330, 800, 330, INK, 4) + T(600, 310, 'high tide', 's') + thin(560, 440, 800, 440, INK, 4).replace('stroke="#1f2440"', 'stroke="#1f2440" stroke-dasharray="10 8"') + T(680, 425, 'low tide', 's')
b = b.replace('<rect class="o" x="0" y="330" width="800" height="270" rx="0" fill="#4aa3df" />', '<rect x="0" y="330" width="800" height="270" fill="#4aa3df"/>')
b = rect(0, 0, 800, 600, '#d4eefa', 0)
b += f'<rect x="0" y="330" width="800" height="270" fill="#4aa3df"/>' + f'<polygon points="0,600 0,150 400,600" fill="#e8cf8a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += thin(250, 330, 800, 330, INK, 4) + T(600, 315, 'high tide', 's') + f'<rect x="560" y="440" width="240" height="160" fill="#bfa66d" opacity="0"/>' + thin(330, 440, 800, 440, INK, 3).replace('stroke-linecap', 'stroke-dasharray="10 8" stroke-linecap') + T(620, 465, 'low tide, hours later', 's')
b = b.replace(rect(0, 0, 800, 600, '#d4eefa', 0), '')
put(U, 'term.39', title('The sea at two times') + b, '#d4eefa')

b = stars(50) + circ(400, 300, 90, '#4aa3df') + path('M360,250 q30,-30 60,0 q20,30 -10,50 q-40,10 -50,-50z', GREEN) + el(400, 300, 150, 112, 'none').replace('class="o"', 'class="o" style="stroke:#7cc4ee;stroke-dasharray:8 7"')
b = stars(50) + el(400, 300, 168, 108, '#7cc4ee').replace('class="o"', 'class="o" style="stroke:#7cc4ee"') + circ(400, 300, 92, '#4aa3df') + path('M360,250 q30,-30 60,0 q20,30 -10,50 q-40,10 -50,-50z', GREEN) + circ(700, 300, 34, '#c9ced8')
b += T(400, 460, 'water bulges toward the Moon', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 495, '(and away from it); not to scale', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(700, 365, 'Moon', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 300, 'Earth', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"')
put(U, 'term.40', title('Earth, Moon and a bulge of water').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = stars(60) + circ(400, 300, 36, '#e7eaf0')
for a in (0, 180):
    x, y = pol(400, 300, 36, a); b += poly([(400, 300), pol(400, 300, 260, a - 12), pol(400, 300, 260, a + 12)], '#ffe58a').replace('class="o"', 'class="o" style="stroke:#ffe58a;opacity:.85"')
b = stars(60) + ''.join(f'<polygon points="400,300 {pol(400, 300, 300, a - 10)[0]:.0f},{pol(400, 300, 300, a - 10)[1]:.0f} {pol(400, 300, 300, a + 10)[0]:.0f},{pol(400, 300, 300, a + 10)[1]:.0f}" fill="#ffe58a" opacity=".8"/>' for a in (70, 250)) + circ(400, 300, 30, '#e7eaf0')
b += T(400, 540, 'a spinning star sweeps its beam round the sky', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'term.42', title('A star like a lighthouse').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = rect(385, 330, 30, 190, GREY, 6) + rect(330, 500, 140, 30, '#2b2b2b', 8) + circ(400, 300, 20, '#2b2b2b')
for a in (0, 120, 240):
    b += sc(el(0, -95, 38, 90, '#4aa3df'), 400, 300, 1, a)
b += circ(400, 300, 22, STEEL) + f'<path d="M570,260 A180,180 0 0 1 520,420" fill="none" stroke="{RED}" stroke-width="5" marker-end="url(#a)"/>' + T(400, 575, 'the power is off; the fan still turns', 's') + T(640, 330, 'keeps turning', 's')
put(U, 'term.49', title('A fan that keeps turning') + b)

# ================= swings and pendulums =================
U = 'sci.motion.swings-and-pendulums.L5'
def bob(x, y, r=26, f='#c9a227'): return circ(x, y, r, f)
b = rect(250, 70, 300, 14, '#8b5a2b', 4)
for a, op in ((-28, .35), (28, .35), (0, 1)):
    x, y = 400 + 300 * math.sin(math.radians(a)), 84 + 300 * math.cos(math.radians(a))
    b += (thin(400, 84, x, y, INK, 3) + circ(x, y, 24, '#c9a227' if a else '#e8cf8a')) if a else thin(400, 84, 400, 384, GREY, 2)
b += f'<path d="M{400 - 340 * math.sin(math.radians(28)):.0f},{84 + 340 * math.cos(math.radians(28)):.0f} A340,340 0 0 0 {400 + 340 * math.sin(math.radians(28)):.0f},{84 + 340 * math.cos(math.radians(28)):.0f}" fill="none" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)" style="stroke-width:4"/>'
b += circ(120, 470, 50, '#fff') + thin(120, 470, 120, 430, INK, 4) + thin(120, 470, 150, 470, INK, 4) + T(120, 555, '1 second', 's') + T(520, 520, 'swing out, swing back:', 's') + T(520, 550, 'two swings in a second', 's')
b = b.replace('marker-end="url(#a)" style="stroke-width:4"', 'marker-end="url(#a)" style="stroke-width:3"')
put(U, 'term.6', title('Two swings in one second') + b)

b = rect(100, 100, 600, 400, '#fff', 6) + ''.join(thin(100 + k * 100, 100, 100 + k * 100, 500, '#d9d4c0', 2) for k in range(1, 6)) + ''.join(thin(100, 100 + k * 80, 700, 100 + k * 80, '#d9d4c0', 2) for k in range(1, 5))
pts = [(150 + k * 90, 460 - (k * 52 - k * k * 2.2) * 1.0) for k in range(7)]
pts = [(150 + k * 90, 450 - 70 * k) for k in range(5)]
pts = [(140 + k * 85, 450 - 25 * k - 2 * k * k) for k in range(7)]
b += wl(pts, RED, 4, True) + ''.join(dot(x, y, 9, RED) for x, y in pts) + T(400, 545, 'dots on a grid, joined by a line', 's')
put(U, 'term.10', title('A line of dots') + b)

b = thin(80, 400, 720, 400, INK, 4) + rect(100, 300, 600, 60, '#f2d98a', 4) + ''.join(thin(100 + k * 30, 300, 100 + k * 30, 330 if k % 5 else 345, INK, 2) for k in range(21)) + ''.join(T(100 + k * 150, 385, str(k * 5), 's') for k in range(5)) 
b = rect(80, 260, 640, 64, '#f2d98a', 4) + ''.join(thin(80 + k * 32, 260, 80 + k * 32, 285 if k % 5 else 298, INK, 2) for k in range(21)) + ''.join(T(80 + k * 160, 345, str(k * 5), 's') for k in range(5))
b += ''.join(dot(x, 440, 9, RED) for x in (110, 210, 330, 460, 590)) + thin(80, 440, 720, 440, GREY, 2) + T(400, 500, 'measure the gaps between dots', 's')
put(U, 'term.11', title('A ruler along the dots') + b)

b = rect(100, 280, 600, 40, '#f2c94c', 20) + poly([(700, 280), (760, 300), (700, 320)], '#f2d9b0') + poly([(735, 292), (760, 300), (735, 308)], INK) + rect(60, 280, 40, 40, PINK, 8) + dot(400, 300, 11, RED) + thin(400, 240, 400, 275, INK, 3) + T(400, 220, 'balance point', 's') + thin(100, 360, 700, 360, GREY, 2)
b += T(400, 420, 'a pencil balances at its middle', 's')
put(U, 'term.13', title('The pencil balances') + b)

b = rect(130, 60, 200, 12, '#8b5a2b', 3) + thin(230, 72, 230, 470, INK, 3) + circ(230, 495, 28, '#c9a227') + T(230, 565, 'pendulum 1 m long', 's') + thin(300, 72, 300, 72, INK, 1) + thin(110, 72, 110, 495, INK, 2) + thin(100, 72, 120, 72, INK, 2) + thin(100, 495, 120, 495, INK, 2) + T(72, 290, '1 m', 's')
b += circ(580, 300, 120, '#fff') + circ(580, 300, 100, '#fff') + ''.join(thin(*pol(580, 300, 85, a * 30), *pol(580, 300, 100, a * 30), INK, 3) for a in range(12)) + thin(580, 300, 580, 230, INK, 6) + thin(580, 300, 630, 320, INK, 6) + dot(580, 300, 7) + T(580, 470, 'one swing: about 1 second', 's')
put(U, 'term.18', title('A one-metre pendulum') + b)

b = circ(400, 400, 150, STEEL) + circ(400, 400, 125, CREAM) + ''.join(poly([pol(400, 400, 125, a), pol(400, 400, 100, a + 6), pol(400, 400, 100, a - 6)], STEEL) for a in range(0, 360, 24)) + circ(400, 400, 18, GREY)
b += path('M310,170 Q400,230 490,170 L470,150 Q400,200 330,150Z', '#c9a227') + thin(400, 215, 400, 60, '#8b5a2b', 8) + poly([(330, 152), (305, 125), (340, 135)], '#c9a227') + poly([(470, 152), (495, 125), (460, 135)], '#c9a227')
b += T(400, 580, 'a rocking anchor lets the wheel go one tooth at a time', 's')
b = circ(400, 420, 140, STEEL) + circ(400, 420, 115, CREAM) + ''.join(poly([pol(400, 420, 115, a), pol(400, 420, 90, a + 7), pol(400, 420, 90, a - 7)], STEEL) for a in range(0, 360, 30)) + circ(400, 420, 18, GREY)
b += path('M310,250 Q310,215 340,200 L460,200 Q490,215 490,250 L470,262 Q440,225 400,225 Q360,225 330,262Z', '#c9a227') + thin(400, 225, 400, 90, '#8b5a2b', 8)
b += T(400, 590, 'the anchor rocks and frees one tooth at a time', 's')
put(U, 'term.21', title('A clock escapement') + b)

b = rect(180, 60, 440, 16, '#8b5a2b', 4) + thin(400, 76, 400, 400, INK, 3) + circ(400, 430, 34, '#c9a227') + ground(520, '#e8cf8a') + T(560, 300, 'very long cord', 's') + T(400, 575, 'a heavy weight hanging high', 's')
put(U, 'term.23', title('A weight on a long cord') + b)

b = wl([(80 + i, 440 + 0 * i) for i in (0, 640)], GREY, 2) + circ(240, 350, 100, 'none') + circ(240, 350, 6, INK)
pts = [(80 + t * 5, 440 - (1 - math.cos(t * math.pi / 20)) * 60) for t in range(0, 4)]
import math as _m
def cyc(x0, r, cy):
    return [(x0 + r * (t - _m.sin(t)), cy - r * (1 - _m.cos(t))) for t in [i * _m.pi / 20 for i in range(0, 81)]]
P = cyc(100, 50, 400)
b = thin(60, 400, 760, 400, GREY, 3) + wl(P, RED, 6) + circ(100 + 50 * math.pi * 1, 350, 50, 'none').replace('fill="none"', 'fill="none" style="stroke-dasharray:6 6;stroke:#8f8f98"') + dot(100 + 50 * math.pi, 400 - 100, 9, RED) + thin(100 + 50 * math.pi, 350, 100 + 50 * math.pi, 350, INK, 1) + T(400, 480, 'a spot on a rolling wheel draws arches', 's')
put(U, 'term.25', title('The path of a spot on a wheel') + b)

b = rect(120, 140, 560, 40, STEEL, 6) + rect(120, 340, 560, 40, STEEL, 6) + rect(120, 340, 600, 40, '#e8593b', 6).replace('width="600"', 'width="600"')
b = rect(100, 150, 500, 40, STEEL, 6) + rect(100, 340, 530, 40, '#e8593b', 6) + thin(100, 100, 100, 420, INK, 3) + thin(600, 150, 600, 150, INK, 1) + T(350, 270, 'cool rod', 's').replace('270', '135') + T(350, 430, 'hot rod: longer', 's').replace('350', '350') + thin(600, 195, 600, 330, GREY, 2) + thin(630, 340, 630, 380, INK, 3)
b += circ(700, 170, 0.1, INK) + ''.join(path(f'M{150 + k * 90},320 q10,-14 0,-28 q-10,-14 0,-28', 'none', 3, RED) for k in range(5))
put(U, 'term.26', title('Heat makes a rod longer') + b)

b = rect(180, 60, 440, 14, '#8b5a2b', 4) + ''.join(thin(260 + k * 70, 74, 260 + k * 70, 400, '#c9a227' if k % 2 else STEEL, 10) for k in range(6)) + rect(240, 400, 340, 34, '#c9a227', 6) + circ(410, 480, 44, '#c9a227') + T(400, 565, 'rods that stretch in opposite ways keep the length', 's')
put(U, 'term.27', title('A pendulum with several rods') + b)

b = rect(180, 60, 440, 14, '#8b5a2b', 4) + thin(400, 74, 400, 400, '#8f8f98', 14) + circ(400, 450, 50, '#c9a227') + T(530, 260, 'invar', 't', 'start') + T(530, 300, 'a rod that barely', 's', 'start') + T(530, 330, 'changes length', 's', 'start') + T(530, 360, 'with heat', 's', 'start')
put(U, 'term.28', title('A rod of invar') + b)

b = rect(0, 380, 800, 220, '#4aa3df', 0) + thin(0, 380, 800, 380, INK, 4) + path('M260,440 Q260,380 400,380 Q540,380 540,440 Q540,500 400,510 Q260,500 260,440Z', '#c0763a') + thin(280, 400, 520, 400, '#fff6e0', 4) + path('M330,430 q0,-40 0,0', 'none', 1)
b = rect(60, 260, 680, 300, '#4aa3df', 14) + thin(60, 270, 740, 270, INK, 3) + path('M320,290 L480,290 Q480,390 400,395 Q320,390 320,290Z', '#c0763a') + thin(320, 290, 480, 290, INK, 4) + thin(400, 266, 400, 380, '#8f4d2a', 3).replace('400,266', '400,266') + T(400, 480, 'water slowly fills the bowl', 's') + T(400, 515, 'until it sinks', 's') + arrow(540, 345, 435, 388, '#fff6e0', 5) + T(600, 335, 'tiny hole at the bottom', 's').replace('stroke:#fff6e0', 'stroke:#1f2440')
b = b.replace(thin(400, 266, 400, 380, '#8f4d2a', 3), '')
put(U, 'term.29', title('A copper bowl timer') + b)

b = rect(340, 240, 120, 120, '#e7eaf0', 14) + circ(400, 300, 0.1, INK) + wl([(350, 300), (370, 300), (380, 270), (395, 330), (410, 275), (425, 320), (440, 300), (452, 300)], '#e8593b', 5)
b = rect(300, 200, 200, 200, '#9cd0e8', 10) + wl([(320, 300), (360, 300), (375, 250), (395, 350), (415, 260), (435, 330), (450, 300), (480, 300)], INK, 5) + T(400, 450, 'a tiny crystal', 's') + T(400, 485, 'shivering very fast', 's')
b += thin(240, 250, 300, 250, INK, 4) + thin(500, 250, 560, 250, INK, 4)
put(U, 'term.30', title('A crystal inside a watch') + b)

b = out[f'sci.motion.speed.L5__term.48'].split('</style>')[1]
out[f'{U}__term.31'] = out['sci.motion.speed.L5__term.48'].replace('A very steady clock', 'A very steady clock')
b = rect(60, 160, 680, 140, '#f3e3b8', 6) + wl([(60 + i, 230 + 40 * math.sin(i / 28) * (1 if i < 400 else 0.5)) for i in range(0, 681, 6)], RED, 5)
b = rect(70, 130, 660, 220, '#fff', 6) + wl([(70 + i, 240 + 70 * math.sin(i / 24)) for i in range(0, 661, 5)], RED, 5) + ''.join(thin(70 + k * 60, 350, 70 + k * 60, 340, INK, 2) for k in range(12)) + T(400, 420, 'the swing is written as a wave on paper', 's')
put(U, 'term.32', title('A wave on a paper strip') + b)

b = f'<rect x="0" y="0" width="800" height="600" fill="#fff6e0"/>' + rect(300, 60, 200, 14, '#8b5a2b', 4) + thin(400, 74, 400, 160, INK, 3) + rect(380, 160, 40, 70, '#c9a227', 6) + rect(380, 230, 40, 40, '#c9a227', 6) + path('M400,270 L400,290', 'none', 4)
t = [i / 60 for i in range(0, 301)]
pts = [(400 + 220 * math.sin(2 * 1 * u * 2 * math.pi / 1.0 / 5 * 5 + 0) * 1, 400 + 120 * math.sin(2 * u * 2 * math.pi / 1.0 / 1 + math.pi / 2)) for u in [i / 150 for i in range(0, 301)]]
pts = [(400 + 220 * math.sin(2 * math.pi * 1 * u), 400 + 120 * math.sin(2 * math.pi * 2 * u)) for u in [i / 300 for i in range(0, 301)]]
b = rect(120, 240, 560, 320, '#e8cf8a', 10) + wl(pts, '#fff', 8) + wl(pts, INK, 2) + T(400, 590, 'a figure of eight drawn in salt', 's') + thin(400, 70, 400, 150, INK, 3) + circ(400, 190, 24, '#c9a227') + rect(300, 60, 200, 14, '#8b5a2b', 4)
b = b.replace(thin(400, 70, 400, 150, INK, 3), thin(400, 74, 400, 166, INK, 3))
put(U, 'term.35', title('A pendulum draws in salt') + b)

b = path('M400,490 C250,400 160,300 220,210 C280,130 380,170 400,240 C420,170 520,130 580,210 C640,300 550,400 400,490Z', RED) + ''.join(dot(x, y, 7, '#ffe58a') for x, y in ((470, 230), (500, 250), (480, 280), (520, 290), (455, 265), (505, 215), (440, 300))) + path('M400,300 q60,-40 110,-20', 'none', 0)
b += el(488, 255, 62, 56, 'none').replace('class="o"', 'class="o" style="stroke:#ffe58a;stroke-dasharray:8 6"') + thin(540, 215, 640, 150, INK, 3) + T(645, 140, 'tiny cells', 's', 'start') + T(645, 170, 'start each beat', 's', 'start')
put(U, 'term.37', title('The heart has its own pacemaker') + b)

b = ground(480, '#d9c27e') + ''.join(path(f'M{150 + k * 110},{410 + (k % 2) * 8} q-35,0 -38,30 q0,28 30,32 q46,6 62,-18 q12,-26 -26,-40 q-14,-6 -28,-4z', '#b99568') for k in range(0))
b = ground(300, '#d9c27e') + ''.join(sc(path('M0,0 q-20,0 -22,40 q0,36 24,40 q26,2 26,-36 q0,-44 -28,-44z', '#a9794a') + ''.join(dot(x, -12, 5, '#a9794a') for x in (-12, -2, 8, 18)), 250 + k * 280, 340 + 25 * (1 - k * 2), 1.2, 0) for k in range(2))
b = rect(0, 150, 800, 450, '#d9c27e', 0) + ''.join(sc(el(0, 0, 38, 70, '#a9794a') + ''.join(circ(x, -78, 11, '#a9794a') for x in (-24, -8, 8, 24)), 260 + k * 280, 330 + k * 100, .9, 0) for k in range(2))
b = ''.join(sc(el(0, 0, 38, 70, '#a9794a') + ''.join(circ(x, -76, 10, '#a9794a') for x in (-22, -7, 8, 23)), 240 + k * 280, 310 + k * 130, .9, 0) for k in range(2))
b += thin(240, 440, 240, 440, INK, 1) + thin(240, 440, 520, 440, INK, 1) + thin(240, 500, 520, 500, INK, 3) + thin(240, 488, 240, 512, INK, 3) + thin(520, 488, 520, 512, INK, 3) + T(380, 540, 'one step', 's')
b = b.replace(thin(240, 440, 240, 440, INK, 1) + thin(240, 440, 520, 440, INK, 1), '')
put(U, 'term.38', title('Footprints and a step length') + b, '#d9c27e')

b = ground(520, '#bfa66d') + rect(300, 90, 200, 430, '#c9ced8', 10) + rect(300, 90, 200, 16, '#8f8f98', 4) + ''.join(rect(320 + (k % 2) * 80, 140 + k * 55, 60, 30, SKY, 4) for k in range(7)) + thin(400, 106, 400, 160, INK, 3) + circ(400, 200, 40, '#c9a227')
b += T(580, 250, 'a heavy ball swings', 's', 'start') + T(580, 280, 'to steady the tower', 's', 'start') + T(400, 575, 'a ball hanging inside the top of a tall tower', 's')
put(U, 'term.41', title('A tower with a swinging ball') + b)

b = stars(60) + ''.join(circ(x, 300, 22, '#000').replace('class="o"', 'class="o" style="stroke:#fff6e0"') for x in (140, 660))
for k in range(1, 5):
    for sg, x0 in ((1, 140), (-1, 660)): pass
b += ''.join(f'<ellipse cx="400" cy="300" rx="{r_}" ry="{r_ * .35}" fill="none" stroke="#7cc4ee" stroke-width="3" opacity="{1.2 - r_ / 300}"/>' for r_ in (80, 130, 180, 230, 280))
b += circ(300, 300, 0.1, INK) + T(140, 365, 'black hole', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(660, 365, 'black hole', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 540, 'ripples in space itself spread outward', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
b = stars(60) + ''.join(f'<ellipse cx="400" cy="300" rx="{r_ * 1.0}" ry="{r_ * .5}" fill="none" stroke="#7cc4ee" stroke-width="3"/>' for r_ in (110, 170, 230, 290, 350)) + circ(360, 300, 24, '#000').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + circ(440, 300, 24, '#000').replace('class="o"', 'class="o" style="stroke:#fff6e0"')
b += T(400, 560, 'two black holes circling make ripples in space', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'term.42', title('Ripples from two black holes').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = rect(80, 100, 640, 400, '#fff', 8)
for k, (dy, col) in enumerate(((0, BLUE), (6, RED))):
    pts = [(120 + i, 300 + (i / 600) ** 2 * (-1 if k else 1) * 160 * (1 if i > 250 else (i / 250) ** 2) + (0 if k else 0)) for i in range(0, 561, 8)]
    b += wl(pts, col, 6)
b += ''.join(dot(120, 300, 10, INK)) + T(120, 345, 'start', 's') + T(620, 210, 'path A', 's', 'end') + T(620, 410, 'path B', 's', 'end') + T(400, 545, 'almost the same start, very different ends', 's')
put(U, 'term.44', title('Two paths that split apart') + b)

b = rect(150, 130, 500, 300, '#fff', 10) + T(400, 200, 'T = 2π √(L ÷ g)', 't') + T(400, 270, 'T: time of one swing', 's') + T(400, 310, 'L: length of the string', 's') + T(400, 350, 'g: how strongly gravity pulls', 's') + thin(210, 225, 590, 225, INK, 3)
b += T(400, 500, 'a rule that tells the pendulum\'s time', 's')
b = b.replace('T = 2π √(L ÷ g)', 'T = 2π × √(L ÷ g)')
put(U, 'term.47', title('A pendulum and its rule') + b)

b = rect(0, 0, 800, 600, '#d4eefa', 0) + sun(400, 260, 80) + circ(400, 260, 80, '#2b2b2b') + circ(400, 260, 85, 'none').replace('class="o"', 'class="o" style="stroke:#ffd84a;stroke-width:6"')
b = stars(30) + circ(400, 260, 100, '#ffd84a') + circ(425, 262, 92, '#1f2440').replace('class="o"', 'class="o" style="stroke:none"')
b += rect(190, 440, 420, 90, '#fff', 12) + T(400, 480, 'Never look at the Sun,', 's') + T(400, 512, 'even in an eclipse. Use safe glasses.', 's')
put(U, 'term.49', title('The Moon crosses the Sun').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

b = rect(0, 380, 800, 220, '#a8a29a', 0) + path('M200,300 q-30,-20 0,-70 q40,-30 90,-10 q40,20 50,60 q-10,50 -60,70 q-70,10 -80,-50z', 'none', 0)
b = rect(0, 0, 800, 600, '#b8b2a4', 0) + path('M270,200 q60,-30 100,20 q20,50 -10,110 q-10,50 -50,50 q-60,-10 -50,-70 q-30,-60 10,-110z', '#8e887c') + path('M440,260 q50,-20 90,20 q10,60 -10,100 q-30,40 -60,10 q-30,-50 -20,-130z', '#8e887c') + T(400, 520, 'a footprint pressed into stone long ago', 's')
b = rect(0, 0, 800, 600, '#b8b2a4', 0) + path('M320,150 q80,-30 120,30 q20,70 -10,150 q-10,70 -80,60 q-70,-20 -50,-110 q-10,-80 20,-130z', '#8e887c') + ''.join(el(x, 140 + abs(x - 350) * .25, 22, 28, '#8e887c') for x in (290, 340, 385, 430, 470) if False) + ''.join(circ(x, y, 22, '#8e887c') for x, y in ((310, 140), (355, 112), (400, 105), (445, 120), (480, 150))) + T(400, 530, 'a footprint pressed into stone long ago', 's')
put(U, 'term.50', title('A fossil footprint') + b, '#b8b2a4')

b = rect(280, 220, 70, 160, '#4a4a55', 6) + thin(280, 300, 350, 300, INK, 4) + rect(280, 230, 24, 10, GREY, 2) + T(315, 410, 'battery', 's')
b = rect(120, 120, 560, 340, 'none', 0) + path('M200,150 L600,150 L600,430 L200,430 Z', 'none', 6)
b = path('M200,160 L600,160 L600,440 L200,440 Z', 'none', 6) + rect(160, 250, 80, 120, '#4a4a55', 6).replace('x="160"', 'x="160"') + rect(560, 250, 80, 140, '#e8593b', 10) + circ(600, 300, 22, '#fff') + dot(600, 300, 6) + T(200, 400, '', 's')
b = rect(120, 250, 100, 130, '#e8c06a', 6) + rect(122, 250, 96, 24, '#c9a227', 3) + T(62, 320, 'battery', 's') + path('M170,250 L170,160 L640,160 L640,250', 'none', 6) + path('M170,380 L170,480 L640,480 L640,380', 'none', 6) + rect(560, 250, 160, 130, '#e8593b', 14) + circ(640, 315, 40, '#fff') + dot(640, 315, 9) + T(700, 225, 'small radio', 's') + T(400, 120, 'wire', 's')
put(U, 'term.51', title('A battery and a small radio') + b)

b = rect(60, 340, 680, 200, '#fff', 8) + poly([(180, 180), (240, 180), (210, 330)], '#f2c94c') + poly([(210, 330), (203, 345), (217, 345)], INK) + rect(480, 190, 120, 130, '#f2c94c', 4)
b += arrow(210, 120, 210, 170, RED, 6) + arrow(540, 120, 540, 185, RED, 6) + T(210, 100, 'same push', 's') + T(540, 100, 'same push', 's') + T(210, 400, 'tiny area: presses hard', 's') + T(540, 400, 'wide area: presses gently', 's')
put(U, 'term.52', title('A point and a flat end') + b)

b = rect(150, 100, 500, 400, '#fff', 12) + ''.join(dot(400 + 6 * k * math.cos(k * 2.4), 300 + 6 * k * math.sin(k * 2.4), 3, INK) for k in range(1, 13)) + circ(400, 300, 92, 'none').replace('fill="none"', 'fill="#d9c27e" fill-opacity=".6"')
b = rect(120, 90, 560, 440, '#e8f1f5', 14) + circ(400, 280, 120, '#b99568') + ''.join(dot(400 + 92 * math.cos(a), 280 + 92 * math.sin(a), 6, INK) if False else dot(400 + r_ * math.cos(a), 280 + r_ * math.sin(a), 5, '#2b2b2b') for r_, a in ((30, 0.5), (60, 1.7), (85, 3.1), (45, 4.1), (95, 5.2), (20, 2.4), (70, 5.9), (100, 0.4), (55, 3.7)))
b += T(400, 470, 'a speck of dust', 's') + T(400, 502, 'is made of tiny dots (atoms)', 's')

# ================= infinity =================
U = 'sci.nothing-and-forever.infinity.L5'
b = ''.join(rect(90 + k * 120, 380 + 0, 90, 70, '#e8c06a', 8) + T(135 + k * 120, 425, str(k + 1), 's') for k in range(3)) + ''.join(rect(110 + k * 120, 190, 50, 24, '#4aa3df', 6) for k in range(3))
b = ''.join(rect(90 + k * 220, 400, 120, 80, '#e8c06a', 8) + T(150 + k * 220, 450, 'box ' + str(k + 1), 's') + rect(100 + k * 220, 170, 100, 28, '#4aa3df', 10) + T(150 + k * 220, 160, 'lid ' + str(k + 1), 's') + thin(150 + k * 220, 205, 150 + k * 220, 390, INK, 3) for k in range(3))
b += T(400, 540, 'each box gets one lid: none left over', 's')
put(U, 'term.3', title('Boxes matched to lids') + b)

b = ''.join(rect(60 + k * 150, 280, 120, 70, '#e8c06a', 8) + T(120 + k * 150, 325, 'item ' + str(k + 1), 's') + rect(80 + k * 150, 380, 80, 44, '#fff', 6) + T(120 + k * 150, 410, '# ' + str(k + 1), 's') + thin(120 + k * 150, 350, 120 + k * 150, 380, INK, 3) for k in range(5))
b += T(400, 200, 'a queue that never has to end', 's') + T(400, 500, 'each item holds a numbered ticket', 's')
put(U, 'term.4', title('A queue with tickets') + b)

b = rect(180, 90, 440, 410, '#fff', 8) + ''.join(T(230, 150 + k * 52, f'{n}', 's', 'start') for k, n in enumerate(('0.1415926', '0.7182818', '0.4142135', '0.5772156', '0.6931471', '0.3010299'))) + ''.join(thin(220, 160 + k * 52, 590, 160 + k * 52, '#d9d4c0', 2) for k in range(6))
b += T(660, 300, 'new', 's', 'start') + T(660, 330, 'number', 's', 'start') + circ(640, 330, 0.1, INK)
b = rect(160, 90, 440, 410, '#fff', 8) + ''.join(T(200, 150 + k * 52, n, 's', 'start') for k, n in enumerate(('0.1415926', '0.7182818', '0.4142135', '0.5772156', '0.6931471', '0.3010299'))) + ''.join(thin(190, 160 + k * 52, 570, 160 + k * 52, '#d9d4c0', 2) for k in range(6))
b += T(680, 150, 'a new number', 's') + T(680, 180, 'in the margin', 's') + T(670, 260, '0.2639...', 's', 'middle').replace('0.2639...', '0.2639...') + arrow(620, 270, 570, 330, RED, 5) 
b = rect(160, 90, 400, 410, '#fff', 8) + ''.join(T(200, 150 + k * 52, n, 's', 'start') for k, n in enumerate(('0.1415926', '0.7182818', '0.4142135', '0.5772156', '0.6931471', '0.3010299'))) + ''.join(thin(190, 160 + k * 52, 540, 160 + k * 52, '#d9d4c0', 2) for k in range(6))
b += T(660, 200, 'new number', 's') + T(660, 230, 'in the margin', 's') + rect(590, 260, 130, 50, '#fde7a8', 6) + T(655, 294, '0.2839...', 's') + arrow(655, 310, 655, 340, RED, 4).replace('', '') + T(660, 380, 'it differs from', 's') + T(660, 410, 'every listed one', 's')
put(U, 'term.5', title('A new number is always missing') + b)

b = rect(160, 80, 480, 420, '#fff', 8) + ''.join(thin(200, 140 + k * 46, 600, 140 + k * 46, '#d9d4c0', 2) for k in range(5)) + T(400, 160, 'step 1 ... step 2 ... step 3', 's').replace('', '') + T(400, 205, 'so the claim leads to a clash', 's') + T(400, 250, 'so it cannot be true', 's')
b = rect(160, 80, 480, 420, '#fff', 8) + T(400, 150, 'first line of working', 's') + T(400, 205, 'second line of working', 's') + T(400, 260, 'third line of working', 's') + rect(250, 300, 300, 56, 'none', 4).replace('rx="8"', 'rx="4"') + T(400, 338, 'last line: done', 's') + T(400, 440, 'the box marks the end of the proof', 's')
put(U, 'term.8', title('A box round the last line') + b)

b = rect(100, 170, 600, 240, '#d6b46a', 70) + ''.join(thin(130, 210 + k * 36, 670, 210 + k * 36, '#b88a3a', 2) for k in range(5)) + T(400, 285, '1', 't') + thin(370, 305, 430, 305, INK, 6) + T(400, 350, '0', 't')
b += circ(150, 290, 14, '#8b5a2b') + circ(650, 290, 14, '#8b5a2b') + thin(150, 290, 650, 290, '#8b5a2b', 2) if False else circ(130, 290, 12, '#8b5a2b') + circ(670, 290, 12, '#8b5a2b')
b += T(400, 480, 'one divided by zero: no answer', 's')
b = b.replace(T(400, 480, 'one divided by zero: no answer', 's'), T(400, 480, 'one divided by zero: no answer', 's'))
put(U, 'term.9', title('A palm-leaf with 1 over 0') + b)

b = rect(40, 60, 720, 480, '#4a4a55', 0).replace('fill="#4a4a55"', 'fill="#e8d9b8"')
b = ''
for k in range(7):
    x = 90 + k * 95 - k * k * 2; w = 90 - k * 11; h = 330 - k * 38; y = 440 - h * .5 - 80 + k * 14
    cy = 330 + (k) * 0
    b += rect(400 - 300 * (1 - k * .13) + 0, 0, 0, 0, 'none') if False else ''
for k in range(6):
    s_ = 1 - k * .15
    xs = 400 - 340 * s_; xe = 400 + 340 * s_
    b += rect(400 - 300 * s_ * 0 + (-340 + k * 0) * 0, 0, 0, 0, 'none') if False else ''
b = ''
for k in range(5, -1, -1):
    s_ = 1 - k * .17
    b += rect(400 - 120 * s_, 300 - 160 * s_, 240 * s_, 320 * s_, ['#c98a4a', '#b5793a', '#a56a2e', '#8f5a24', '#7a4a1c', '#663c14'][k], 6) + T(400, 300 + 50 * s_ - 120 * s_ + 80, str(100 + k) if k == 0 else '', 's')
b = ''.join(rect(400 - 150 * (1 - k * .15), 330 - 190 * (1 - k * .15), 300 * (1 - k * .15), 380 * (1 - k * .15), ['#d6a35a', '#c8924a', '#b9813f', '#a87035', '#98602c', '#885024'][k], 6) + (T(400, 330 - 190 * (1 - k * .15) + 36 * (1 - k * .15) + 8, 'room ' + str(k + 1) if k < 3 else '', 's') if False else '') for k in range(6))
b = ''
for k in range(6):
    s_ = 1 - k * .14
    x0 = 400 - 120 * s_; y0 = 320 - 200 * s_; w = 240 * s_; h = 400 * s_
    b += rect(x0, y0, w, h, ['#d6a35a', '#c8924a', '#b9813f', '#a87035', '#98602c', '#885024'][k], 6) + circ(x0 + w * .78, y0 + h * .55, 8 * s_, YEL)
    if k < 3: b += T(400, y0 + 40, str(k + 1), 't')
b += T(400, 570, 'doors, and more doors, on and on', 's')
b = b.replace('', '')


b = rect(180, 70, 440, 440, '#fff', 8) + T(400, 140, 'Rules of the game', 't') + ''.join(T(230, 210 + k * 70, f'{k + 1}.  ' + t, 's', 'start') + circ(205, 203 + k * 70, 3, INK) for k, t in enumerate(('Say what each word means.', 'Use only what is agreed.', 'Check every step.', 'Follow it to the end.'))) 
b = b.replace('Rules of the game', 'A few rules')
put(U, 'term.16', title('Rules written at the top') + b)

b = stars(90) + thin(40, 330, 760, 330, '#ffe58a', 10) + thin(40, 330, 760, 330, '#fff6e0', 4) + circ(40, 330, 0.1, INK) + T(400, 520, 'a beam of light keeps going across the sky', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
b = stars(90) + poly([(60, 326), (60, 334), (740, 340), (740, 320)], '#ffe58a') + circ(60, 330, 20, '#ffd84a') + T(400, 520, 'a beam of light keeps going across the sky', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'term.19', title('A beam across the stars').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + b, '#1f2440')

# ================= counting ways =================
U = 'sci.order-chaos.counting-ways.L5'
def friend(x, y, f, lab): return circ(x, y, 34, f) + T(x, y + 8, lab, 's')
b = T(100, 160, 'line one', 's', 'start') + friend(300, 150, RED, 'A') + friend(400, 150, BLUE, 'B') + friend(500, 150, GREEN, 'C') + T(100, 340, 'line two', 's', 'start') + friend(300, 330, BLUE, 'B') + friend(400, 330, GREEN, 'C') + friend(500, 330, RED, 'A')
b += T(400, 460, 'same three friends, a different order', 's') + T(400, 510, '3 × 2 × 1 = 6 ways in all', 's')
put(U, 'term.0', title('Two ways to line up') + b)

# ================= earth shared home =================
U = 'sci.planet-earth.earth-shared-home.L5'
b = rect(0, 0, 800, 600, '#d4eefa', 0) + f'<rect x="0" y="360" width="800" height="240" fill="#eef8fc" stroke="{INK}" stroke-width="4"/>' + path('M0,600 L0,350 Q160,330 300,350 Q360,360 400,380 L400,600Z', '#8b7355')
def station(x, y, col, flag):
    return rect(x, y, 120, 70, col, 8) + rect(x + 20, y + 16, 28, 22, SKY, 3) + rect(x + 70, y + 16, 28, 22, SKY, 3) + thin(x + 100, y, x + 100, y - 80, INK, 4) + poly([(x + 100, y - 80), (x + 100, y - 40), (x + 150, y - 60)], flag)
b += station(70, 290, '#e8593b', '#4aa3df').replace('', '') + station(250, 300, '#4aa3df', '#f6c744')
b += T(400, 520, 'two research stations a short walk apart', 's') + T(520, 450, 'ice sheet', 's') + T(130, 450, 'rock', 's')
put(U, 'story.2', title('Neighbours at the ice edge') + b, '#d4eefa')

# ================= landforms =================
U = 'sci.planet-earth.landforms.L5'
SK = '#d4eefa'
def mount(x, y, w, h, f='#8f8f98', snow=True):
    b = poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], f)
    if snow: b += poly([(x - w * .13, y - h * .75), (x, y - h), (x + w * .13, y - h * .75), (x + w * .05, y - h * .68), (x, y - h * .78), (x - w * .06, y - h * .68)], '#fff')
    return b
def tree(x, y, s=1, f='#4a8f3a'): return sc(rect(-5, 0, 10, 36, '#8b5a2b', 2) + circ(0, -10, 26, f) + circ(-16, 6, 20, f) + circ(16, 6, 20, f), x, y, s)
def water(x, y, w, h): return rect(x, y, w, h, '#4aa3df', 0)

# term.1 basalt -> black soil
b = ground(470, '#9ccc65')
b = rect(0, 0, 800, 600, SK, 0) + rect(40, 330, 220, 170, '#3a3a44', 10) + ''.join(thin(60 + k * 40, 340, 80 + k * 40, 480, '#8f8f98', 2) for k in range(5)) + T(150, 530, 'basalt rock', 's')
b += rect(300, 370, 200, 130, '#4a4a55', 6) + ''.join(circ(330 + k * 40, 400 + (k % 2) * 40, 18, '#3a3a44') for k in range(5)) + T(400, 530, 'cracks, crumbs', 's')
b += rect(540, 400, 220, 100, '#2b2420', 8) + ''.join(dot(560 + k * 24, 420 + (k % 3) * 22, 4, '#5a4a3a') for k in range(8)) + T(650, 530, 'black soil', 's')
b += arrow(265, 420, 295, 420, INK, 4) + arrow(505, 440, 535, 440, INK, 4) + T(400, 120, 'thousands of years of wind, rain and heat', 's') + T(400, 180, 'rock  >  crumbs  >  soil', 's')
put(U, 'term.1', title('Basalt becomes black soil') + b, SK)

# term.2 laterite house
b = ground(470, '#c0602e') + rect(200, 280, 400, 190, '#b5543a', 4) + ''.join(thin(200, 280 + k * 24, 600, 280 + k * 24, '#8f3e28', 2) for k in range(8)) + poly([(170, 280), (400, 170), (630, 280)], '#5a3a2a') + rect(360, 360, 80, 110, '#8b5a2b', 4) + rect(240, 330, 70, 60, SKY, 3) + rect(490, 330, 70, 60, SKY, 3) + tree(110, 400, 1.1) + tree(700, 400, 1.1)
b += T(400, 540, 'red laterite stone blocks', 's') + T(400, 90, 'Kerala and the Konkan coast', 's')
put(U, 'term.2', title('A laterite house') + b, SK)

# term.3 flood carries mud
b = rect(0, 0, 800, 600, SK, 0) + mount(160, 300, 320, 220) + path('M0,300 L0,600 L800,600 L800,420 Q500,420 330,300Z', '#9ccc65') + path('M170,200 Q250,330 340,360 Q500,420 800,440 L800,520 Q500,500 300,430 Q200,380 150,260Z', '#a9794a') + ''.join(arrow(300 + k * 120, 440 + (k % 2) * 18, 380 + k * 120, 455 + (k % 2) * 18, '#fff6e0', 4) for k in range(4))
b += T(150, 120, 'hills', 's') + T(600, 560, 'plains', 's') + T(520, 380, 'flood water full of mud', 's')
put(U, 'term.3', title('A flood carries mud down') + b, SK)

# term.4 river drops heavy pieces first
b = rect(0, 0, 800, 600, SK, 0) + path('M0,230 L360,330 L800,350 L800,500 L0,600Z', '#c9b17a') + path('M0,200 L360,300 L800,320 L800,350 L360,330 L0,230Z', '#4aa3df')
for x, y, r_ in ((300, 345, 14), (330, 352, 12), (360, 360, 13), (420, 360, 8), (450, 362, 7), (500, 364, 5), (540, 365, 5), (620, 366, 3), (700, 366, 3), (270, 338, 15)):
    b += circ(x, y + 12, r_, '#8f8f98') if r_ > 6 else dot(x, y + 12, r_ if r_ > 3 else 3, '#a9794a')
b += T(190, 440, 'steep hills', 's') + T(330, 480, 'big stones first', 's') + T(620, 480, 'fine silt carried far', 's') + arrow(120, 215, 240, 255, '#fff6e0', 5)
put(U, 'term.4', title('A river reaches flat land') + b, SK)

# term.5/6 latitude longitude grid
def grid(lat, lon):
    b = rect(100, 90, 600, 400, '#f3e3b8', 8)
    for k in range(1, 6): b += thin(100, 90 + k * 400 / 6, 700, 90 + k * 400 / 6, '#b99568', 2)
    for k in range(1, 6): b += thin(100 + k * 100, 90, 100 + k * 100, 490, '#b99568', 2)
    return b
b = grid(0, 0) + thin(100, 190, 700, 190, RED, 5) + thin(100, 420, 700, 420, BLUE, 5) + T(710, 195, '37°N', 's', 'start') + T(710, 425, '8°N', 's', 'start') + T(400, 150, 'Kashmir', 's') + T(400, 465, 'Kanyakumari', 's') + T(400, 540, 'lines of latitude run east to west', 's')
b = b.replace('x="710"', 'x="710"')
put(U, 'term.5', title('Latitude: how far north') + b)
b = grid(0, 0) + thin(250, 90, 250, 490, RED, 5) + thin(600, 90, 600, 490, BLUE, 5) + T(250, 80, '68°E', 's') + T(600, 80, '97°E', 's') + T(250, 520, 'Gujarat', 's') + T(600, 520, 'Arunachal', 's') + T(400, 570, 'lines of longitude run north to south', 's')
put(U, 'term.6', title('Longitude: how far east') + b)

# term.13 three ranges
b = rect(0, 0, 800, 600, SK, 0) + ground(480, '#9ccc65') + mount(160, 480, 300, 330, '#8f8f98') + mount(430, 480, 340, 210, '#8f7a5a', False) + mount(660, 480, 260, 110, '#9c8a4a', False)
b += T(160, 130, 'Himadri', 's') + T(160, 160, '(highest, snow)', 's') + T(430, 255, 'Himachal', 's') + T(660, 365, 'Shiwalik', 's') + T(400, 540, 'three ranges, one after another', 's') + T(400, 575, 'north (left) to south (right)', 's')
put(U, 'term.13', title("The Himalaya's three ranges") + b, SK)

# term.14 pass
b = rect(0, 0, 800, 600, SK, 0) + mount(160, 480, 380, 330, '#8f8f98') + mount(640, 480, 380, 330, '#8f8f98') + ground(480, '#9ccc65') + path('M380,480 Q400,330 420,480Z', SK) + thin(400, 480, 400, 400, '#8f6a3a', 6)
b = rect(0, 0, 800, 600, SK, 0) + poly([(0, 480), (0, 160), (150, 120), (330, 330), (400, 380), (470, 330), (650, 120), (800, 170), (800, 480)], '#8f8f98') + poly([(0, 160), (150, 120), (200, 190), (100, 200)], '#fff') + poly([(650, 120), (800, 170), (740, 200), (620, 190)], '#fff') + path('M310,480 Q400,380 490,480Z', '#9ccc65') + ground(480, '#9ccc65')
b += T(400, 330, 'the pass', 's').replace('330', '300') + arrow(400, 320, 400, 370, INK, 4) + T(150, 540, 'Kashmir valley', 's') + T(650, 540, 'Ladakh', 's') + T(400, 100, 'Zoji La', 't')
put(U, 'term.14', title('A gap between mountains') + b, SK)

# term.17 Godavari
def river(h, lab, col='#4aa3df'):
    return rect(0, 100, 380, 400, '#f3e3b8', 10) + rect(0, 380 - h, 380, 120, '#c9b17a', 0) + path(f'M20,{300 - h * .0} L20,500 L360,500 L360,300', 'none', 0)
b = rect(20, 110, 360, 370, '#d9c27e', 10) + rect(20, 360, 360, 120, '#4aa3df', 0) + T(200, 150, 'monsoon', 't') + T(200, 205, 'river swells wide', 's') + rect(20, 110, 360, 370, 'none', 6).replace('fill="none"', 'fill="none"')
b = rect(20, 110, 360, 370, '#d9c27e', 10) + rect(24, 240, 352, 236, '#4aa3df', 0) + T(200, 160, 'monsoon', 't') + T(200, 200, 'river swells wide', 's') + rect(420, 110, 360, 370, '#d9c27e', 10) + rect(424, 410, 352, 66, '#4aa3df', 0) + T(600, 160, 'summer', 't') + T(600, 200, 'river shrinks', 's') + T(600, 370, 'dry banks', 's')
b += ''.join(thin(40 + k * 40, 250, 70 + k * 40, 250, '#fff6e0', 3) for k in range(8)) + T(400, 540, 'the Godavari in two seasons', 's')
put(U, 'term.17', title('A river that swells and shrinks') + b)

# term.18/19 alluvium sheet and plain built by rivers
b = rect(0, 0, 800, 600, SK, 0) + mount(400, 260, 600, 150, '#8f8f98') + path('M0,260 L800,260 L800,420 L0,420Z', '#d9c27e') + ''.join(thin(0, 290 + k * 30, 800, 290 + k * 30, '#bfa66d', 2) for k in range(4)) + path('M0,420 L800,420 L800,480 L0,480Z', '#8b6a3a')
b += T(400, 345, 'layer upon layer of river mud (alluvium)', 's') + T(400, 540, 'a huge, flat sheet', 's')
b = rect(0, 0, 800, 600, SK, 0) + poly([(0, 220), (130, 120), (280, 220)], '#8f8f98') + poly([(160, 220), (320, 90), (480, 220)], '#8f8f98') + path('M0,220 L800,220 L800,470 L0,470Z', '#c9b17a') + ''.join(thin(0, 260 + k * 38, 800, 260 + k * 38, '#a98c52', 2) for k in range(5)) + path('M0,470 L800,470 L800,520 L0,520Z', '#8b6a3a')
b += T(400, 330, 'layers of mud (alluvium)', 's') + T(400, 570, 'a huge, flat sheet laid down by rivers', 's')
put(U, 'term.18', title('The northern plains') + b, SK)
out[f'{U}__term.19'] = out[f'{U}__term.18'].replace('The northern plains', 'Built by rivers')

# term.21 Deccan plateau cross-section
b = rect(0, 0, 800, 600, SK, 0) + path('M0,420 L110,300 L170,290 L650,290 L720,300 L800,420 L800,520 L0,520Z', '#b88a52') + rect(0, 520, 800, 4, INK, 0) + T(400, 270, 'flat top of the plateau', 's') + T(110, 340, 'Western', 's') + T(110, 365, 'Ghats', 's') + T(700, 340, 'Eastern', 's') + T(700, 365, 'Ghats', 's')
b = rect(0, 0, 800, 600, SK, 0) + path('M0,470 L120,320 L180,300 L620,300 L720,330 L800,470 L800,520 L0,520Z', '#b88a52') + T(400, 280, 'flat top: the Deccan plateau', 's') + T(400, 420, 'raised land, higher than the plains around', 's')
put(U, 'term.21', title('A raised plateau') + b, SK)

# term.22 lava flow
b = rect(0, 0, 800, 600, SK, 0) + path('M0,540 L800,540 L800,420 L0,420Z', '#8b6a3a') + path('M0,420 Q150,380 260,400 Q380,370 500,395 Q650,380 800,410 L800,440 Q650,450 500,440 Q380,450 260,440 Q150,450 0,450Z', '#e8593b') + path('M380,540 L380,440 M420,540 L420,440', 'none', 0) + path('M340,440 L370,350 L430,350 L460,440Z', '#5a3a2a')
for x, y in ((400, 330), (385, 290), (420, 260)): b += circ(x, y, 22, '#e8593b').replace('class="o"', 'class="o" style="opacity:.6"')
b += T(400, 500, 'lava poured out and spread wide', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(400, 150, 'about 66 million years ago', 's')
put(U, 'term.22', title('Lava over western India') + b, SK)

# term.23 caves cut into basalt
b = rect(0, 0, 800, 600, SK, 0) + path('M0,540 L0,200 Q200,120 400,200 Q600,280 800,300 L800,540Z', '#4a4a55') + ''.join(thin(60 + k * 90, 230 + (k % 2) * 40, 100 + k * 90, 480, '#6a6a77', 2) for k in range(8))
for x in (220, 340, 460, 580): b += path(f'M{x - 40},420 L{x - 40},350 Q{x},300 {x + 40},350 L{x + 40},420Z', '#1f2440')
b += T(400, 560, 'caves cut into dark basalt rock', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(400, 120, 'Ellora and Ajanta', 's') + thin(0, 540, 800, 540, INK, 0)
put(U, 'term.23', title('Caves in basalt') + b, SK)

# term.24 black soil holds water; 25 cotton
b = rect(100, 130, 600, 420, '#2b2420', 10) + ''.join(el(150 + (k * 83) % 500, 200 + (k * 61) % 300, 22, 14, '#4a3a30') for k in range(14)) + ''.join(drop(160 + k * 110, 180 + (k % 2) * 90, .9) for k in range(6)) + T(400, 520, 'clay holds water for months', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'term.24', title('Black soil, full of clay') + b)
def cotton(x, y, s=1):
    b = thin(0, 0, 0, 120, '#4a8f3a', 8)
    for dx, dy in ((-30, 30), (30, 10), (-26, 70), (30, 60)): b += path(f'M0,{dy + 20} q{dx},{-10} {dx * 1.4},{dy - 30}', 'none', 3, '#4a8f3a')
    for dx, dy in ((-44, 10), (42, -20), (-38, 52), (44, 40)): b += circ(dx, dy, 15, '#fff') + circ(dx - 8, dy - 6, 10, '#fff') + circ(dx + 8, dy - 6, 10, '#fff')
    return sc(b, x, y, s)
b = ground(430, '#2b2420') + ''.join(cotton(150 + k * 175, 300, 1.1) for k in range(4)) + T(400, 540, 'cotton grows well in black soil', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'term.25', title('Cotton in black soil') + b, SK)

# term.27 Western Ghats close to the sea
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 400, 220, 200, '#4aa3df', 0) + path('M220,400 L300,200 L380,160 L480,170 L800,220 L800,600 L220,600Z', '#6b9a4a') + path('M220,400 L300,200 L330,180 L300,400Z', '#4a7a3a') + T(100, 480, 'Arabian Sea', 's') + T(300, 150, 'Western Ghats', 's') + T(620, 330, 'land slopes gently east', 's')
b += T(230, 440, 'narrow coast', 's').replace('230', '270').replace('440', '450') if False else ''
put(U, 'term.27', title('Hills close to the sea') + b, SK)

# term.31 Luni
b = rect(20, 110, 360, 370, '#d9c27e', 10) + rect(24, 350, 352, 130, '#4aa3df', 0) + T(200, 160, 'after rain', 't') + T(200, 200, 'the river flows', 's') + rect(420, 110, 360, 370, '#d9c27e', 10) + path('M424,390 Q600,350 776,390 L776,476 L424,476Z', '#bfa66d') + T(600, 160, 'rest of the year', 't') + T(600, 200, 'a dry bed', 's')
b += T(400, 540, 'the Luni in Rajasthan', 's')
put(U, 'term.31', title('A river that is often dry') + b)

# term.32 coasts
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 380, 800, 220, '#d9c27e', 0) + water(0, 440, 120, 160).replace('class="o"', 'class="o" style="stroke:none"') 
b = rect(0, 0, 800, 600, SK, 0) + path('M0,560 L0,320 L40,320 L120,300 L130,560Z', '#4aa3df') 
b = rect(0, 0, 800, 600, SK, 0)
b += path('M30,560 L30,300 L80,300 L120,200 L200,200 L230,300 L560,300 L650,310 L650,560Z', 'none', 0) 
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + path('M0,380 L800,380', 'none', 0)
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 400, 170, 200, '#4aa3df', 0) + rect(630, 400, 170, 200, '#4aa3df', 0) + path('M170,600 L170,380 L210,340 L330,310 L520,310 L600,360 L630,400 L630,600Z', '#9ccc65') + path('M170,380 L170,300 L230,230 L260,330Z', '#6b9a4a') + path('M590,330 L640,270 L600,380Z', '#6b9a4a')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 440, 800, 160, '#4aa3df', 0) + path('M0,440 L210,440 L260,330 L330,300 L420,300 L520,300 L620,340 L680,440 L800,440 L800,470 L0,470Z', '#c9b17a')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 380, 800, 220, '#4aa3df', 0)
b += path('M0,380 L0,420 L120,420 L120,380Z', 'none', 0)
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + path('M40,380 L40,300 L230,260 L230,380Z', '#9ccc65') + path('M230,380 L230,260 L330,150 L380,150 L400,380Z', '#6b9a4a') + path('M400,380 L400,150 L560,150 L660,330 L760,380Z', '#6b9a4a')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 400, 800, 200, '#4aa3df', 0) + path('M0,400 L0,330 L80,300 L190,300 L190,400Z', '#9ccc65') + T(110, 280, 'west coast', 's') + T(110, 440, 'narrow plain', 's') + path('M190,400 L190,150 L260,90 L300,150 L300,400Z', '#6b9a4a') + path('M300,400 L300,340 L530,340 L530,400Z', '#9ccc65')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 480, 800, 120, '#4aa3df', 0) + path('M0,480 L0,380 L110,370 L110,480Z', '#9ccc65') + path('M110,480 L110,300 L150,260 L190,300 L190,480Z', '#6b9a4a') + path('M190,480 L190,380 L290,370 L480,380 L620,400 L760,380 L760,480Z', '#c9c07a') + path('M760,480 L760,380 L800,380 L800,480Z', '#c9c07a')
b += T(55, 430, 'west', 's') + T(55, 455, 'coast', 's') + T(55, 540, 'Arabian Sea', 's').replace('55', '70') + T(400, 440, 'a broad east coast plain', 's') + T(400, 330, 'narrow strip', 's').replace('400', '50').replace('330', '350') + T(700, 540, 'Bay of Bengal', 's')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 480, 800, 120, '#4aa3df', 0) + path('M0,480 L0,370 L100,360 L100,480Z', '#9ccc65') + path('M100,480 L100,300 L170,230 L240,300 L240,480Z', '#6b9a4a') + path('M240,480 L240,390 L520,380 L760,370 L760,480Z', '#9ccc65')
b += T(50, 400, 'narrow', 's') + T(50, 425, 'coast', 's') + T(170, 200, 'Ghats', 's') + T(500, 430, 'a broad coastal plain', 's') + T(60, 540, 'Arabian Sea', 's', 'start') + T(740, 540, 'Bay of Bengal', 's', 'end')
b = b.replace(T(50, 400, 'narrow', 's') + T(50, 425, 'coast', 's'), T(50, 420, 'narrow', 's'))
put(U, 'term.32', title('West and east coasts') + b, SK)

# term.33 backwaters behind sand bank
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + path('M0,380 L800,380 L800,400 L0,400Z', '#4aa3df') + path('M300,420 Q400,400 500,420 L520,460 Q400,480 280,460Z', '#e8cf8a')
b = rect(0, 0, 800, 600, SK, 0) + path('M0,600 L0,320 L800,320 L800,600Z', '#9ccc65') + path('M40,420 Q200,380 400,420 Q600,450 760,410 L760,470 Q600,500 400,470 Q200,430 40,470Z', '#4aa3df') + path('M0,330 L800,330 L800,420 L0,420Z', 'none', 0) + path('M0,500 L800,500 L800,600 L0,600Z', '#4aa3df') + path('M0,490 Q400,460 800,490 L800,505 Q400,475 0,505Z', '#e8cf8a')
b = rect(0, 0, 800, 600, SK, 0) + rect(0, 330, 800, 270, '#9ccc65', 0) + path('M30,400 Q200,370 400,400 Q600,430 770,390 L770,450 Q600,490 400,450 Q200,420 30,450Z', '#4aa3df') + path('M0,500 Q400,470 800,500 L800,530 Q400,500 0,530Z', '#e8cf8a') + rect(0, 530, 800, 70, '#4aa3df', 0) + ''.join(tree(60 + k * 170, 310, .7) for k in range(5))
b += T(400, 430, 'calm backwaters', 's') + T(400, 500, 'sand bank', 's') + T(400, 575, 'open sea', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'term.33', title('Kerala backwaters') + b, SK)

# term.37 Thar vs Cherrapunji
b = rect(20, 110, 360, 370, '#f2d98a', 10) + sun(200, 200, 34) + path('M20,440 Q110,400 200,440 T380,440 L380,480 L20,480Z', '#e8c06a') + T(200, 300, 'Thar: dry', 't') + T(200, 340, 'very little rain', 's') + rect(420, 110, 360, 370, '#9fc3d8', 10) + ''.join(drop(450 + k * 52, 170 + (k % 3) * 50, .7) for k in range(7)) + T(600, 320, 'Cherrapunji: wet', 't') + T(600, 360, 'very heavy rain', 's')
put(U, 'term.37', title('A dry land and a wet land') + b)

# term.38 scrub vs forest
def scrub(x, y): return thin(x, y, x, y - 40, '#8b5a2b', 4) + thin(x, y - 20, x - 20, y - 40, '#8b5a2b', 3) + thin(x, y - 26, x + 20, y - 44, '#8b5a2b', 3) + ''.join(dot(x + dx, y - dy, 3, '#4a8f3a') for dx, dy in ((-20, 40), (20, 44), (0, 40), (-8, 30), (10, 34)))
b = rect(20, 110, 360, 370, '#f2d98a', 10) + ''.join(scrub(70 + k * 70, 420) for k in range(5)) + path('M20,420 L380,420 L380,480 L20,480Z', '#e8c06a') + T(200, 170, 'Thar: thorny scrub', 's') + rect(420, 110, 360, 370, '#bfe3a0', 10) + ''.join(tree(470 + k * 80, 250 + (k % 2) * 30, 1.5, '#2f7a3a') for k in range(4)) + path('M420,420 L780,420 L780,480 L420,480Z', '#6b9a4a') + T(600, 170, 'Western Ghats: tall forest', 's')
b += ''.join(tree(470 + k * 80, 340 + (k % 2) * 30, 1.0, '#3f8f3a') for k in range(4)) 
put(U, 'term.38', title('Scrub and forest') + b)

# term.39/40 resources
b = rect(0, 0, 800, 600, SK, 0) + path('M0,230 L120,200 L680,200 L800,240 L800,540 L0,540Z', '#b88a52') + rect(120, 200, 560, 0, 'none', 0) + ''.join(circ(150 + k * 110, 420 + (k % 3) * 20, 22, '#2b2b2b') for k in range(1, 6)) + ''.join(circ(190 + k * 110, 340 + (k % 2) * 30, 18, '#a0522d') for k in range(5)) + T(300, 395, 'coal', 's') + T(520, 330, 'iron ore', 's') + T(400, 150, 'plateau rock holds minerals', 's')
put(U, 'term.39', title('Coal and iron ore under a plateau') + b, SK)
b = rect(0, 0, 800, 600, SK, 0) + path('M0,230 L120,200 L680,200 L800,240 L800,540 L0,540Z', '#b88a52') + ''.join(poly([(x, y), (x + 40, y - 16), (x + 80, y), (x + 60, y + 36), (x + 20, y + 36)], '#e7eaf0') for x, y in ((200, 380), (420, 330), (580, 420))) + ''.join(thin(x + 10, y + 6, x + 70, y + 6, '#c9ced8', 2) for x, y in ((200, 380), (420, 330), (580, 420))) + T(400, 150, 'mica: shiny, thin sheets', 's')
put(U, 'term.40', title('Mica in the plateau rock') + b, SK)

out.pop('sci.planet-earth.landforms.L5__term.22')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn diagrams for Science L4 units: forces (resistance, balance, fields, toys, springs...), gene editing,
medicine, albinism, DNA and RNA, genomes.
python3 app/build/drawings_py/l45_h516.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def big(x1, y1, x2, y2, col=RED):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
def head(x, y, d, col=RED):  # arrow head at (x,y) pointing d = 1 right, -1 left
    return f'<polygon class="o" points="{x},{y} {x-26*d},{y-20} {x-26*d},{y+20}" fill="{col}"/>'
def barrow(x1, y1, x2, col=RED):
    d = 1 if x2 > x1 else -1
    return big(x1, y1, x2 - 18 * d, y1, col) + head(x2, y1, d, col)
def rarrow(x1, y1, x2, y2, col=RED, w=9):
    a = math.atan2(y2 - y1, x2 - x1); L = 26; ex, ey = x2 - L * .8 * math.cos(a), y2 - L * .8 * math.sin(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon class="o" fill="{col}" points="{x2},{y2} {x2-L*math.cos(a)+L*.7*math.sin(a):.0f},{y2-L*math.sin(a)-L*.7*math.cos(a):.0f} {x2-L*math.cos(a)-L*.7*math.sin(a):.0f},{y2-L*math.sin(a)+L*.7*math.cos(a):.0f}"/>')
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def bike(wheelc='#fff6e0'):
    b = circ(-95, 0, 55, wheelc) + circ(95, 0, 55, wheelc) + dot(-95, 0, 6) + dot(95, 0, 6)
    b += line([(-95, 0), (-35, -70), (45, -70), (95, 0)], 6) + line([(-35, -70), (-5, 0), (-95, 0)], 6) + line([(45, -70), (-5, 0)], 6)
    b += line([(-45, -85), (-20, -85)], 8) + line([(-35, -70), (-40, -85)], 5)
    b += line([(45, -70), (35, -105), (55, -110)], 6) + circ(-5, 0, 11, '#ffd84a')
    b += line([(-5, 0), (-18, 20)], 5) + line([(-5, 0), (8, -20)], 5)
    return b
def air(x, y, n=3, L=90, col='#6fb7d9'):
    return ''.join(wl(sine(x, y + i * 26, L, 6, 45), col, 4) for i in range(n))
def blob(cx, cy, rx, ry, f, rot=0): return el(cx, cy, rx, ry, f, rot)
def flower(cx, cy, col, r=26):
    b = ''.join(el(cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a), r * .7, r * .7, col) for a in [k * math.pi / 3 for k in range(6)])
    return b + circ(cx, cy, r * .55, '#ffd84a')
def leafs(cx, cy, rx, ry, rot=0, f=GREEN): return el(cx, cy, rx, ry, f, rot) + f'<line x1="{cx-rx*.8}" y1="{cy}" x2="{cx+rx*.8}" y2="{cy}" transform="rotate({rot} {cx} {cy})" stroke="{INK}" stroke-width="2.5"/>'
def dna(x, y, L, amp=26, cols=(RED, BLUE), w=7, step=5):
    a = sine(x, y, L, amp, 70); b = sine(x, y, L, amp, 70, math.pi)
    s = ''
    for i in range(0, len(a), 3): s += thin(a[i][0], a[i][1], b[i][0], b[i][1], '#8a8fa8', 3)
    return wl(a, cols[0], w) + wl(b, cols[1], w)
def label(x, y, s, c='s'): return T(x, y, s, c)

# ================= FORCES =================
AR = 'sci.forces.air-water-resistance.L4'; BF = 'sci.forces.balanced-forces.L4'; DS = 'sci.forces.direction-and-size.L4'
EF = 'sci.forces.everyday-forces.L4'; FI = 'sci.forces.fields.L4'; FL = 'sci.forces.flight.L4'; HT = 'sci.forces.how-toys-work.L4'
NF = 'sci.forces.normal-force.L4'; SM = 'sci.forces.simple-machines.L4'; SS = 'sci.forces.stretching-springs.L4'

def tiffin(x, y, s=1):
    b = rect(-45, -20, 90, 34, '#d5dae3') + rect(-45, -52, 90, 34, '#c4cad6') + rect(-45, -84, 90, 34, '#d5dae3') + rect(-38, -94, 76, 12, '#aab1c0', 5)
    b += line([(-52, -70), (-52, 10)], 4) + line([(52, -70), (52, 10)], 4) + path('M-46,-98 Q0,-130 46,-98', 'none')
    b += line([(-30, 0), (30, 0)], 2) 
    return sc(b, x, y, s)
def banana(x, y, s=1):
    return sc(path('M-50,-20 Q-30,40 40,30 Q60,26 62,14 Q10,22 -34,-40 Z', '#ffd84a') + dot(-44, -32, 5, BROWN), x, y, s)
def mug(x, y, s=1):
    b = rect(-30, -50, 60, 70, '#c9ced8', 10) + path('M30,-35 Q60,-35 60,-10 Q60,10 30,6', 'none') + el(0, -50, 30, 8, '#b08a5a')
    return sc(b, x, y, s)
def curv(d, col=INK, w=5): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'

put(AR, 'term.5', tiffin(100, 450) + banana(215, 450, 1) + sc(bike(), 480, 430, 1.1)
    + curv('M160,340 Q280,230 455,405', INK, 3) + curv('M505,400 Q640,260 640,330', INK, 3) + air(650, 340, 3, 100)
    + T(400, 90, 'energy', 't'))
put(AR, 'term.6', sc(bike(), 320, 400, 1.15) + barrow(200, 200, 520, GREEN) + barrow(770, 340, 600, RED) + air(560, 380, 3, 80)
    + T(680, 300, 'air resistance', 's') + T(360, 170, 'motion', 's'))
# blackboard
put(AR, 'term.26', rect(80, 60, 640, 330, '#a9794a', 14) + rect(100, 80, 600, 290, '#2f5d4a', 8) + '<text x="400" y="200" text-anchor="middle" style="font:700 36px sans-serif;fill:#fff6e0">speed = distance ÷ time</text>'
    + thin(150, 270, 330, 270, '#fff6e0', 4) + rect(70, 392, 660, 22, '#8a5a2f', 6) + rect(120, 380, 40, 12, '#fff6e0', 3) + rect(180, 382, 28, 10, '#f4a6b8', 3)
    + ''.join(dot(300 + k * 22, 405 + (k % 2) * 3, 3, '#fff') for k in range(4))
    + rect(300, 470, 200, 50, RED, 20) + rect(340, 440, 110, 36, '#ffb4a5', 12) + circ(340, 530, 22, '#555') + circ(460, 530, 22, '#555') + dot(340, 530, 8, STEEL) + dot(460, 530, 8, STEEL)
    + barrow(530, 495, 700, BLUE))
def coracle(x, y, s=1):
    b = path('M-130,-20 Q-120,70 0,75 Q120,70 130,-20 Z', '#3a3a48') + el(0, -20, 130, 28, '#4a4a58')
    b += el(0, -20, 112, 20, '#2c2c38')
    for k in (-70, -35, 0, 35, 70): b += f'<path d="M{k},-38 Q{k*1.1},20 {k*.9},68" fill="none" stroke="#8b6a3a" stroke-width="4"/>'
    b += line([(-60, -35), (75, 10)], 7, 'stroke="#8b6a3a"') + el(85, 14, 28, 12, '#8b6a3a', 25)
    return sc(b, x, y, s)
put(AR, 'term.33', rect(-10, 330, 820, 290, '#7ec8e3', 0) + ''.join(wl(sine(20 + 140 * k, 470 + 40 * (k % 2), 130, 6, 40), '#fff', 4) for k in range(6))
    + el(110, 330, 100, 70, '#9a8f84') + el(680, 335, 110, 80, '#8a7f74') + el(330, 560, 130, 40, '#9a8f84') + coracle(400, 390, 1.1) + T(400, 80, 'coracle', 't'))
def tub(x, y):
    return path(f'M{x-70},{y-60} L{x-55},{y+70} L{x+55},{y+70} L{x+70},{y-60} Z', '#d5dae3') + el(x, y - 60, 70, 14, '#6fc3e6') + path(f'M{x-70},{y-60} Q{x},{y-110} {x+70},{y-60}', 'none')
put(AR, 'flow.a2', rect(0, 0, 800, 600, '#e8d3a8', 0) + tub(190, 280) + sc(rect(0, 0, 220, 140, '#f6f0e0', 4) + line([(10, 20), (210, 20)], 2) , 480, 130, 1) + T(590, 295, 'card', 's')
    + rect(430, 360, 280, 150, '#8fc1e8', 16) + ''.join(thin(430, 385 + 25 * k, 710, 385 + 25 * k, '#fff', 4) for k in range(5)) + T(570, 560, 'towel', 's') + T(190, 400, 'water', 's') + T(190, 430, 'bowl', 's'))

put(BF, 'term.11', sc(bike(), 400, 400, 1.2) + barrow(130, 250, 300, GREEN) + barrow(700, 250, 520, RED) + T(215, 215, '30 N', 't') + T(610, 215, '30 N', 't')
    + air(610, 300, 3, 70) + T(400, 80, 'top speed', 't') + T(215, 310, 'pedalling', 's') + T(620, 410, 'air', 's'))
put(BF, 'term.32', sc(bike(), 260, 400, 1.0) + wl(sine(30, 360, 60, 6, 30), '#6fb7d9', 4) + wl(sine(30, 400, 60, 6, 30), '#6fb7d9', 4) + curv('M60,320 Q90,270 150,290', INK, 3)
    + mug(620, 420, 1.5) + ''.join(wl([(590 + 30 * k, 330), (580 + 30 * k, 300), (600 + 30 * k, 270), (590 + 30 * k, 240)], '#9aa3b5', 5) for k in range(3)) + curv('M560,220 Q600,170 670,200', INK, 3)
    + T(400, 80, 'energy', 't') + T(620, 520, 'hot tea', 's') + T(260, 520, 'cycling', 's'))
def doorbell(x, y):
    return rect(x - 70, y - 90, 140, 200, '#e8d3a8', 6) + circ(x, y, 32, '#ffd84a') + circ(x, y, 14, ORG) + T(x, y + 150, 'doorbell', 's')
def schoolbag(x, y, s=1):
    b = rect(-70, -90, 140, 170, BLUE, 26) + rect(-50, -30, 100, 60, '#2f7fb8', 10) + path('M-30,-90 Q0,-130 30,-90', 'none') + line([(-70, 0), (-80, 40)], 6) + dot(0, 0, 5, YEL) + line([(-30, 70), (30, 70)], 4)
    return sc(b, x, y, s)
put(DS, 'term.2', rect(0, 480, 800, 120, '#d9c7a0', 0) + doorbell(170, 250) + barrow(250, 250, 330, GREEN) + T(310, 295, '1 newton', 's')
    + schoolbag(560, 395, 1) + barrow(340, 190, 770, RED) + T(560, 150, '30 newtons', 's'))
def plate(x, y, s=1):
    b = el(0, 10, 90, 22, '#d5dae3') + el(0, 0, 90, 22, '#e6eaf0')
    for dx in (-40, 0, 40): b += el(dx, -10, 28, 22, '#fffdf5')
    b += path('M-20,12 Q0,30 30,12 Q10,8 -20,12', '#c0612b') 
    return sc(b, x, y, s)
put(DS, 'term.24', plate(110, 450, 1.1) + T(110, 530, 'idli and sambar', 's') + sc(bike(), 520, 400, 1.2) + curv('M170,380 Q290,270 485,385', INK, 3)
    + barrow(420, 520, 680, GREEN) + T(550, 575, 'rolling wheel', 's') + T(400, 80, 'energy from food', 't'))

# everyday forces
def fan(x, y):
    b = ''
    for k in range(12):
        if k % 4 in (2, 3): b += f'<g transform="rotate({k*30})">' + el(0, -95, 28, 70, '#e6d9b8', 0, 'opacity=".35" stroke-dasharray="8 6"') + '</g>'
    for k in range(3):
        b += f'<g transform="rotate({k*120})">' + el(0, -95, 30, 72, '#8fc1e8') + '</g>'
    return sc(b + circ(0, 0, 28, '#c9ced8') + dot(0, 0, 8), x, y)
put(EF, 'term.14', fan(400, 300) + curv('M590,300 A190,190 0 0 1 520,440', INK, 4) + T(400, 560, 'steady speed', 't') + T(400, 50, 'ceiling fan from below', 's'))
def arm():
    b = ''
    b += path('M60,300 Q60,230 150,215 Q260,190 350,230 Q400,210 450,230 L560,250 Q610,260 610,300 Q610,340 560,345 L430,330 Q380,345 330,330 Q220,350 130,350 Q60,350 60,300 Z', '#f2c9a0')
    b += el(250, 235, 95, 38, RED, -3)  # biceps bulge
    b += line([(120, 300), (350, 300), (330, 300)], 1) if False else ''
    b += path('M170,300 L330,305 L560,285 L560,310 L330,325 L170,320 Z', '#fffdf5', None, None)
    b += circ(180, 310, 16, '#fffdf5') + circ(560, 298, 14, '#fffdf5')
    return b
def tube(pts, w, col):
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+8}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
put(EF, 'term.37', tube([(110, 330), (390, 400), (620, 190)], 96, '#f2c9a0') + tube([(110, 330), (390, 400), (620, 190)], 16, '#fffdf5') + circ(390, 400, 18, '#fffdf5')
    + el(255, 335, 120, 42, RED, 14) + rarrow(270, 305, 460, 250, ORG) + T(250, 220, 'muscle', 't') + T(560, 440, 'bone', 't') + thin(545, 410, 505, 330, INK, 3))

put(EF, 'term.46', rect(30, 150, 330, 70, '#6aa0d8', 8) + rect(50, 110, 290, 40, '#c0392b', 6) + rect(20, 220, 350, 100, '#c99a62', 6) + thin(60, 128, 320, 128, '#f6e0b0', 4)
    + T(195, 360, 'book on table', 's') + thin(360, 215, 470, 200, INK, 3).replace('stroke-linecap', 'stroke-dasharray="6 5" stroke-linecap')
    + f'<circle cx="600" cy="270" r="175" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>'
    + ''.join(circ(530 + 46 * k, 200, 19, BLUE) for k in range(4)) + ''.join(circ(530 + 46 * k, 340, 19, ORG) for k in range(4))
    + rarrow(584, 238, 584, 302, RED, 6) + rarrow(676, 302, 676, 238, GREEN, 6)
    + T(600, 160, 'book', 's') + T(600, 400, 'table', 's') + T(400, 520, 'atoms push on atoms', 't'))
# ---- fields
put(FI, 'term.22', el(220, 300, 190, 130, '#bfe3a8', -8) + el(220, 300, 172, 112, '#e4f4d8', -8)
    + ''.join(f'<polygon class="o" points="{x-14},{y-10} {x},{y-18} {x+14},{y-8} {x+12},{y+12} {x-4},{y+16} {x-14},{y+6}" fill="#2a2a35" transform="rotate({-8} {x} {y})"/>' for x, y in [(130 + 36 * k, 330 - 12 * k) for k in range(6)])
    + f'<circle cx="610" cy="250" r="140" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + thin(330, 250, 480, 190, INK, 3)
    + ''.join(f'<polygon class="o" points="{x-26},{y-20} {x},{y-34} {x+26},{y-16} {x+22},{y+22} {x-8},{y+30} {x-26},{y+10}" fill="#2a2a35"/>' for x, y in [(520 + 70 * k, 285 - 28 * k) for k in range(3)])
    + T(610, 440, 'magnetite', 't') + T(220, 480, 'one bacterium cell', 's') + T(610, 60, 'zoom in', 's'))
# room and wall
put(FI, 'term.27', rect(300, 120, 200, 400, '#c9694a', 4) + ''.join(thin(300, 120 + 50 * k, 500, 120 + 50 * k, '#f2d6b8', 3) for k in range(1, 8)) + ''.join(thin(340 + 80 * (k % 2) + 0, 120 + 50 * k, 340 + 80 * (k % 2), 170 + 50 * k, '#f2d6b8', 3) for k in range(0, 8)) 
    + rect(40, 480, 720, 40, '#8a6a4a', 0) + path('M60,450 Q60,340 110,340 Q160,340 160,450 Z', '#ffd84a') + circ(110, 335, 10, '#c9ced8') + el(110, 458, 28, 12, '#c9ced8') + T(110, 540, 'bell', 's')
    + wl(sine(140, 330, 0, 0, 1)) + ''.join(thin(110 + 70 * math.cos(a), 380 + 70 * math.sin(a), 110 + 95 * math.cos(a), 380 + 95 * math.sin(a), INK, 4) for a in [3.9, 4.2, 4.5, 4.8, 5.1])
    + circ(690, 410, 40, '#4aa3df') + rect(660, 440, 60, 40, '#8a6a4a', 4) + wl([(690, 370), (690, 340)], INK, 6) + thin(690, 335, 705, 320, YEL, 6) + thin(705, 320, 690, 335, ORG, 3)
    + ''.join(wl([(500 - 30 * (k + 1) * 0 + 90 + 0, 0)] if False else [(655 - 40 * k, 330 + 18 * k * 0)]) for k in []) 
    + ''.join(f'<path d="M{660-34*k},{410-22-k*8} Q{660-34*k-10},{410} {660-34*k},{410+22+k*8}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>' for k in range(1, 4)) 
    + ''.join(f'<path d="M{270-40*k},{410-22-k*8} Q{270-40*k-10},{410} {270-40*k},{410+22+k*8}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 7"/>' for k in range(0, 3)) + T(400, 70, 'radio waves', 't') + T(690, 520 + 40, 'spark coil', 's') + T(400, 560, 'pass through the wall', 's'))
put(FI, 'term.39', ground(380, '#d9c7a0') + rect(100, 300, 330, 60, '#a8663a', 20) + rect(100, 340, 330, 40, '#6b4a3a', 6) + ''.join(el(150 + 50 * k, 322, 14, 6, '#7a4a28') for k in range(6))
    + f'<circle cx="590" cy="250" r="150" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + thin(430, 360, 470, 330, INK, 3)
    + wl([(470 + 8 * k, 235 + (-14 if k % 2 else 14)) for k in range(0, 28)][:28], '#a8663a', 8).replace('', '')
    + wl([(470 + 9 * k, 262 + (14 if k % 2 else -14)) for k in range(0, 28)], '#6b4a3a', 8)
    + rarrow(660, 330, 540, 330, GREEN, 6).replace('', '') + T(590, 480, 'friction', 't').replace('', '') + T(590, 185, 'rough meets rough', 's') + T(260, 430, 'chappal on floor', 's')
    + rarrow(250, 280, 340, 280, RED, 6).replace('', ''))

# ---- how toys work
def top(x, y, s=1, rot=0, cols=(RED, YEL, GREEN)):
    b = path('M-8,70 L8,70 L0,92 Z', '#8a5a2b') + path('M-6,-70 L6,-70 L6,-40 L-6,-40 Z', '#8a5a2b')
    b += path('M-60,-30 Q-65,20 -8,70 L8,70 Q65,20 60,-30 Z', cols[0])
    b += path('M-62,-10 L62,-10 L58,12 L-58,12 Z', cols[1]) + path('M-50,-32 L50,-32 L56,-14 L-56,-14 Z', cols[2])
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def topin(rot, tx, ty, s=.95): return f'<g transform="translate({tx} {ty}) rotate({rot}) scale({s}) translate(0 -92)">' + top(0, 0, 1)[top(0, 0, 1).index('>') + 1:-4] + '</g>'
put(HT, 'term.15', ground(500, '#d9c7a0') + topin(0, 150, 500) + topin(25, 400, 500) + f'<g transform="translate(660 437) rotate(-90) scale(.95)">' + top(0, 0, 1)[top(0, 0, 1).index('>') + 1:-4] + '</g>'
    + T(150, 580, 'steady', 's') + T(400, 580, 'wobbling', 's') + T(660, 580, 'on its side', 's')
    + f'<ellipse cx="400" cy="500" rx="34" ry="9" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + curv('M230,300 Q270,240 320,290', INK, 3) + curv('M480,300 Q530,240 580,290', INK, 3) + T(400, 60, 'wobble', 't') + T(400, 150, 'tip draws a small circle', 's'))
def wood_top(x, y, s=1, banded=False):
    b = path('M-8,70 L8,70 L0,92 Z', '#8a5a2b') + rect(-6, -70, 12, 36, '#c99a62', 3) + path('M-60,-30 Q-65,20 -8,70 L8,70 Q65,20 60,-30 Z', '#d8a868')
    if banded: b += path('M-62,-10 L62,-10 L58,12 L-58,12 Z', YEL) + path('M-50,-32 L50,-32 L56,-14 L-56,-14 Z', GREEN) + path('M-40,30 Q-30,50 -12,60 L12,60 Q30,50 40,30 Z', RED)
    return sc(b, x, y, s)
# ================= GENE EDITING =================
GE = 'sci.frontiers.gene-editing.L4'
def seed(x, y, rot=0, f='#c99a62'): return el(x, y, 17, 10, f, rot)
def bacillus(x, y, rot=0, s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-26, -10, 52, 20, '#7fc8b0', 10) + dot(-8, -2, 3) + dot(8, 2, 3) + '</g>'
def cotton(x, y, s=1):
    b = line([(0, 0), (0, -170)], 9, 'stroke="#5a8a3a"') + leafs(-45, -110, 40, 20, -25) + leafs(45, -85, 40, 20, 25) + leafs(-40, -40, 36, 18, -20)
    for bx, by in ((-12, -190), (14, -176)): b += ''.join(circ(bx + dx, by + dy, 14, '#fffdf5') for dx, dy in ((-9, 0), (9, 0), (0, -9), (0, 9)))
    return sc(b, x, y, s)
def pinkworm(x, y, rot=0, s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + ''.join(circ(-40 + 20 * k, 0, 13, '#f2a0b4') for k in range(5)) + circ(60, 0, 14, '#d86a86') + dot(66, -4, 3) + '</g>'
put(GE, 'term.19', ground(480, '#a98b5a') + cotton(260, 480, 1.4) + leafs(480, 330, 70, 32, 20) + path('M440,330 Q460,310 480,330', '#fff6e0').replace('', '') + pinkworm(480, 292, -8, 1.1)
    + bacillus(600, 540, 0, 1.2) + curv('M600,510 Q660,420 560,370', INK, 3) + T(400, 60, 'Bt', 't') + T(610, 590, 'soil bacterium', 's') + T(520, 250, 'caterpillar stops', 's') + T(260, 120, 'cotton plant', 's').replace('', ''))
def leafbig(x, y, s=1): return sc(path('M-120,0 Q-60,-100 120,0 Q-60,100 -120,0 Z', GREEN) + line([(-120, 0), (110, 0)], 4) + ''.join(line([(-20 + 40 * k, 0), (10 + 40 * k, -36 + 0)], 3) + line([(-20 + 40 * k, 0), (10 + 40 * k, 36)], 3) for k in range(3)), x, y, s)
def proteinsym(x, y): return circ(x, y, 18, '#fff6e0') + circ(x - 6, y - 4, 7, PINK) + circ(x + 8, y + 6, 7, BLUE)
put(GE, 'term.21', leafbig(200, 380, 1.1) + proteinsym(150, 370) + ''.join(circ(215 + 26 * math.cos(a), 300 + 26 * math.sin(a), 11, '#f2a0b4') for a in [k * 0.9 + 0.3 for k in range(6)]) + dot(240, 326, 3) + T(200, 520, 'harmed', 't')
    + leafbig(600, 380, 1.1) + proteinsym(550, 370) + pinkworm(640, 310, -10, 1.0) + path('M570,350 Q600,320 640,345 L650,380 Q600,400 570,360Z', '#2f7a30').replace('', '') + T(600, 520, 'resistant', 't') + thin(400, 100, 400, 560, '#c9b17a', 3)
    + T(200, 170, 'caterpillar curled, still', 's') + T(600, 170, 'caterpillar chewing', 's'))
# refuge field from above
def plants(x0, y0, w, h, col, n_x, n_y):
    return ''.join(circ(x0 + w * (i + .5) / n_x, y0 + h * (j + .5) / n_y, 13, col) for i in range(n_x) for j in range(n_y))
put(GE, 'term.22', rect(60, 100, 680, 400, '#c8e6a0', 6) + rect(150, 180, 500, 240, '#a98b5a', 4).replace('#a98b5a', '#5a9a3a') + plants(150, 180, 500, 240, '#2f7a30', 10, 5)
    + plants(70, 108, 660, 64, '#9fd35a', 16, 2) + plants(70, 428, 660, 64, '#9fd35a', 16, 2) + plants(70, 180, 76, 240, '#9fd35a', 2, 5) + plants(654, 180, 76, 240, '#9fd35a', 2, 5)
    + T(400, 60, 'field from above', 's') + T(400, 305, 'Bt', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440;stroke-width:6px"') + T(400, 550, 'refuge: plants without the protein', 's') + thin(120, 140, 120, 140, INK, 1))
# added gene
put(GE, 'term.23', leafbig(180, 330, 1.2) + f'<circle cx="540" cy="300" r="205" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + thin(260, 270, 380, 200, INK, 3)
    + wl(sine(400, 300, 280, 36, 140), BLUE, 12) + wl(sine(400, 300, 280, 36, 140, math.pi), BLUE, 12)
    + ''.join(thin(x, 300 + 36 * math.sin(2 * math.pi * (x - 400) / 140), x, 300 - 36 * math.sin(2 * math.pi * (x - 400) / 140), '#8a8fa8', 3) for x in range(410, 680, 14))
    + wl(sine(500, 300, 100, 36, 140, 2 * math.pi * 100 / 140 * 0 + 2 * math.pi * 100 / 140 * 0 + 0.0).__class__([(500 + i, 300 + 36 * math.sin(2 * math.pi * (100 + i) / 140)) for i in range(0, 101, 5)]), ORG, 12) 
    + wl([(500 + i, 300 - 36 * math.sin(2 * math.pi * (100 + i) / 140)) for i in range(0, 101, 5)], ORG, 12)
    + bacillus(540, 130, 90, 1.0) + curv('M540,165 L540,255', INK, 3) + T(500, 140, 'bacterium', 's', 'end') + T(540, 420, 'added gene', 't') + T(180, 470, 'plant leaf', 's'))
# radiation on seeds
put(GE, 'term.8', rect(280, 70, 240, 120, '#9aa3b5', 14) + rect(350, 190, 100, 20, '#6f7890', 4) + circ(400, 130, 26, YEL) + T(400, 138, 'rays', 's').replace('', '').replace('class="s"', 'class="s" style="font-size:16px"')
    + ''.join(wl(sine(400 + dx * 0.0, 215, 0, 0, 1), INK) for dx in [0] if False)
    + ''.join(f'<path d="M{400+dx},215 q10,18 0,36 q-10,18 0,36 q10,18 0,30" fill="none" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>' for dx in (-80, -40, 0, 40, 80))
    + rect(180, 420, 440, 40, '#d5dae3', 6) + ''.join(seed(220 + 34 * k, 408 + (k % 2) * 4, (k * 23) % 40 - 20) for k in range(12)) + f'<circle cx="{220+34*4}" cy="404" r="3" fill="none"/>'
    + ''.join(thin(220 + 34 * 4 + dx, 392 + dy, 220 + 34 * 4 + dx * 1.8, 392 + dy * 1.8, RED, 4) for dx, dy in ((-14, -14), (14, -14), (0, -20))) + T(400, 560, 'radiation', 't') + T(400, 492, 'one seed shows a spark: a change', 's').replace('', ''))
# gene drive rows
def moz(x, y, marked, s=1):
    b = path('M-30,6 Q-10,-8 12,0 Q26,6 34,-6 Q30,14 10,12 Q-12,16 -30,6 Z', '#9a8f84') + circ(-32, 5, 8, '#6b5a50') + line([(-38, -2), (-48, -14)], 3) + line([(38, -10), (42, -22)], 3)
    if marked: b += path('M-6,-4 Q4,-2 10,0 Q8,12 -4,12 Z', ORG)
    return sc(b, x, y, s)
put(GE, 'term.37', T(400, 60, 'mosquito young (larvae)', 's') + T(400, 110, 'usual: half', 't') + ''.join(moz(150 + 170 * k, 160 + 55 * j, (k + j) % 2 == 0, 1.7) for k in range(4) for j in range(2))
    + thin(30, 300, 770, 300, '#c9b17a', 3) + T(400, 350, 'gene drive: nearly all', 't') + ''.join(moz(150 + 170 * k, 400 + 55 * j, not (k == 2 and j == 1), 1.7) for k in range(4) for j in range(2))
    + circ(40, 560, 14, ORG) + T(64, 568, 'marked with the change', 's', 'start'))
# certificate patent
def cert(x, y, s=1):
    b = rect(-120, -85, 240, 170, '#fffdf5', 6) + rect(-108, -73, 216, 146, 'none', 3) + ''.join(thin(-80, -40 + 22 * k, 80, -40 + 22 * k, '#b9aea4', 4) for k in range(4)) + circ(70, 55, 24, '#e0b03a') + path('M60,75 L50,105 L70,92 L90,105 L82,75 Z', RED)
    return sc(b, x, y, s)
def calendar(x, y): return rect(x - 70, y - 70, 140, 140, '#fffdf5', 8) + rect(x - 70, y - 70, 140, 34, RED, 8) + ''.join(dot(x - 45 + 30 * k, y - 15 + 28 * j, 5, '#b9aea4') for k in range(4) for j in range(3))
put(GE, 'term.39', cert(230, 270, 1.2) + rect(540, 355, 80, 30, '#8a6a4a', 4) + seed(580, 340, 0, '#c99a62') + circ(580, 342, 0.1, RED) + calendar(660, 180) + T(660, 200, '20', 't').replace('class="t"', 'class="t" style="font-size:38px"') + T(660, 232, 'years', 's')
    + T(580, 425, 'a seed', 's') + T(230, 450, 'patent certificate', 's') + T(400, 560, 'a patent lasts about 20 years', 't').replace('class="t"', 'class="s"'))
def packet(x, y, label, col=GREEN, s=1):
    b = path('M-50,-70 L50,-70 L50,70 L-50,70 Z', col) + path('M-50,-70 L-40,-85 L40,-85 L50,-70 Z', '#fffdf5') + el(0, 5, 24, 30, '#fffdf5') + el(0, 5, 8, 12, '#c99a62')
    return sc(b, x, y, s) + T(x, y + 105 * s, label, 's')
def coin(x, y, s=1, cross=False):
    b = circ(x, y, 30 * s, '#e0b03a') + T(x, y + 8, '₹', 't')
    return b + (thin(x - 38, y - 38, x + 38, y + 38, RED, 9) + thin(x - 38, y + 38, x + 38, y - 38, RED, 9) if cross else '')
put(GE, 'term.40', packet(110, 190, 'seed packet', GREEN) + curv('M180,190 L270,190', INK, 3) + coin(330, 190) + curv('M375,190 L450,190', INK, 3) + cert(590, 190, .55) + T(590, 290, 'patent owner', 's')
    + thin(40, 330, 760, 330, '#c9b17a', 3) + packet(110, 460, 'seed packet', BLUE) + curv('M180,460 L270,460', INK, 3) + coin(330, 460, 1, True) + T(560, 450, 'public institute:', 's') + T(560, 480, 'no royalty', 's'))
# jellyfish gene worm
def jelly(x, y, s=1):
    b = path('M-90,0 Q-90,-90 0,-90 Q90,-90 90,0 Q60,-20 40,0 Q20,-20 0,0 Q-20,-20 -40,0 Q-60,-20 -90,0 Z', '#8ff0a0') + ''.join(wl([(-60 + 30 * k, 5), (-66 + 30 * k, 40), (-56 + 30 * k, 75), (-62 + 30 * k, 100)], '#6bd884', 6) for k in range(5))
    return sc(b, x, y, s)
put(GE, 'expl.7', jelly(200, 190, 1.3) + T(200, 360, 'jellyfish', 't') + curv('M330,190 L440,190', INK, 3) + wl(sine(470, 190, 260, 30, 130), BLUE, 10) + wl(sine(470, 190, 260, 30, 130, math.pi), BLUE, 10)
    + ''.join(thin(x, 190 + 30 * math.sin(2 * math.pi * (x - 470) / 130), x, 190 - 30 * math.sin(2 * math.pi * (x - 470) / 130), '#8a8fa8', 3) for x in range(480, 730, 13))
    + wl(sine(470, 190, 90, 30, 130), '#4aa34a', 10) + T(600, 270, 'gene (a short piece of DNA)', 's').replace('x="600"', 'x="600"') + curv('M600,300 L600,400', INK, 3).replace('', '')
    + ''.join(el(300 + 25 * k, 470 + 8 * math.sin(k), 22, 11, '#e8f4f8') if False else '' for k in range(0))
    + path('M330,500 Q420,470 500,500 Q580,530 650,500', 'none', 22, '#e8f4f8').replace('class="o"', 'class="o"') + ''.join(circ(430 + 40 * k, 492 + (16 if k % 2 else -4), 11, '#8ff0a0') for k in range(3)) + T(490, 575, 'see-through worm', 't').replace('class="t"', 'class="s"') + T(490, 420, 'worm cells now glow', 's').replace('', ''))

# ---- flat-lay kit
def f_paper(x, y, w=200, h=140, rot=0, f='#fffdf5', lines=True):
    b = rect(-w / 2, -h / 2, w, h, f, 4) + (''.join(thin(-w / 2 + 14, -h / 2 + 24 + 22 * k, w / 2 - 14, -h / 2 + 24 + 22 * k, '#b9aea4', 3) for k in range(int((h - 30) / 22))) if lines else '')
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_pencil(x, y, rot=0, col=YEL, L=220):
    b = rect(-L / 2, -9, L, 18, col, 3) + path(f'M{L/2},-9 L{L/2+30},0 L{L/2},9 Z', '#f2d6a8') + path(f'M{L/2+20},-3 L{L/2+30},0 L{L/2+20},3 Z', INK) + rect(-L / 2, -9, 24, 18, PINK, 3)
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_ruler(x, y, rot=0, L=260):
    b = rect(-L / 2, -17, L, 34, '#f5e08a', 3) + ''.join(thin(-L / 2 + 10 + 10 * k, -17, -L / 2 + 10 + 10 * k, -17 + (14 if k % 5 == 0 else 8), INK, 2) for k in range(int((L - 20) / 10) + 1))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_scissors(x, y, rot=0):
    b = line([(-10, 0), (70, -22)], 6) + line([(-10, 0), (70, 22)], 6) + circ(-30, -22, 20, 'none').replace('fill="none"', 'fill="none" stroke-width="7"') + circ(-30, 22, 20, 'none').replace('fill="none"', 'fill="none" stroke-width="7"') + circ(-10, 0, 5, '#c9ced8')
    b = line([(-14, -8), (74, 20)], 7, 'stroke="#aab1c0"') + line([(-14, 8), (74, -20)], 7, 'stroke="#aab1c0"') + f'<circle cx="-34" cy="-22" r="20" fill="none" stroke="{RED}" stroke-width="9"/><circle cx="-34" cy="22" r="20" fill="none" stroke="{RED}" stroke-width="9"/>' + circ(-10, 0, 6, '#c9ced8')
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_glove(x, y, left=True, col=BLUE, s=1):
    b = rect(-45, -20, 90, 90, col, 14) + ''.join(rect(-45 + 23 * k, -(78 + (10 if k in (1, 2) else 0)) + 20, 20, 70 + (10 if k in (1, 2) else 0), col, 9) for k in range(4)) + path('M45,10 L85,-20 Q100,-30 98,-12 Q96,5 60,50 Z', col) + rect(-45, 62, 90, 16, '#fffdf5', 4)
    return sc(b, x, y, s) if left else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def f_die(x, y, rot=0):
    b = rect(-30, -30, 60, 60, '#fffdf5', 10) + ''.join(dot(dx, dy, 6) for dx, dy in ((-16, -16), (16, -16), (-16, 16), (16, 16), (0, 0)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_phone(x, y, rot=0, txt='0:00'):
    b = rect(-30, -55, 60, 110, '#2a2a35', 12) + rect(-24, -45, 48, 86, '#cfe6f2', 4) + T(0, 0, txt, 's').replace('class="s"', 'class="s" style="font-size:15px"') + circ(0, 48, 4, '#555')
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_clip(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-30,10 L-30,-20 Q-30,-32 -18,-32 L18,-32 Q30,-32 30,-20 L30,20 Q30,30 20,30 L-14,30 Q-22,30 -22,20 L-22,-14" fill="none" stroke="#8f98a8" stroke-width="6" stroke-linecap="round"/></g>'
def f_label(x, y, s): return T(x, y, s, 's')
def f_band(x, y, rot=0, col='#e86a5a'): return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="52" ry="22" fill="none" stroke="{INK}" stroke-width="11"/><ellipse rx="52" ry="22" fill="none" stroke="{col}" stroke-width="6"/></g>'
def f_bottle(x, y, rot=0, full=True):
    b = path('M-26,-10 L-26,100 Q-26,112 -14,112 L14,112 Q26,112 26,100 L26,-10 Q26,-30 12,-40 L12,-62 L-12,-62 L-12,-40 Q-26,-30 -26,-10 Z', '#dff1fb') + (rect(-23, 20, 46, 88, '#6fc3e6', 6) if full else '') + rect(-14, -76, 28, 16, BLUE, 4)
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def f_string(x, y): return wl([(x - 80, y), (x - 40, y - 24), (x, y), (x + 40, y + 24), (x + 80, y)], '#c9a860', 6) + circ(x - 80, y, 4, '#c9a860')
def f_tape(x, y): return circ(x, y, 34, '#e8d3a8') + circ(x, y, 18, '#fff6e0') + circ(x, y, 5, '#e8d3a8')
def f_book(x, y, rot=0, col='#c0392b'): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-80, -55, 160, 110, col, 6) + rect(-70, -45, 140, 90, '#fffdf5', 3).replace('#fffdf5', '#f2e8cc') + rect(-80, -55, 18, 110, '#8f2a20', 4) + '</g>'
def flat(uid, key, items):
    body = '<rect width="800" height="600" fill="#e8d3a8"/>' + ''.join(i for i in items)
    put(uid, key, body)
FR = 'sci.forces.friction.L4'; FS = 'sci.forces.four-forces.L4'; MF = 'sci.forces.measuring-forces.L4'
DN = 'sci.genetics.dna-and-rna.L4'; RG = 'sci.genetics.reading-genomes.L4'; MD = 'sci.frontiers.medicine-of-tomorrow.L4'; AL = 'sci.genetics.albinism.L4'
def grid(x, y, w, h, n, rot=0):
    c = w / n
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, '#fffdf5', 4) + ''.join(thin(-w / 2 + c * k, -h / 2, -w / 2 + c * k, h / 2, '#9ac4e0', 2) for k in range(1, n)) + ''.join(thin(-w / 2, -h / 2 + c * k, w / 2, -h / 2 + c * k, '#9ac4e0', 2) for k in range(1, int(h / c))) + '</g>'
def cpencils(x, y, rot=0, cols=(RED, BLUE, GREEN, YEL)): return ''.join(f_pencil(x, y + 24 * i, rot, c, 180) for i, c in enumerate(cols))
def cushion(x, y): return rect(x - 90, y - 60, 180, 120, '#c78fd8', 40) + dot(x, y, 6, '#8a5a9a')
flat(FR, 'flow.c1', [f_bottle(130, 190, 0), f_label(130, 340, 'bottle of water'), f_string(380, 140), f_label(380, 190, 'string'), f_pencil(380, 250, 8), f_pencil(380, 285, -4, RED), f_label(380, 335, 'pencils'),
    f_tape(630, 130), f_label(630, 195, 'tape'), f_book(630, 300, 4), f_label(630, 385, 'heavy book'), cushion(160, 480), f_label(160, 570, 'cushion'), f_paper(450, 470, 200, 120, -3), f_pencil(450, 520, 0, ORG, 150), f_label(450, 570, 'paper, pencil')])
flat(FS, 'flow.a2', [f_paper(200, 200, 260, 190, -3), f_label(200, 330, 'plain paper'), f_pencil(520, 130, -10), f_scissors(600, 270, 20), f_label(520, 190, 'pencil'), f_label(610, 340, 'scissors'),
    f_glove(260, 440, True, BLUE, 1.1), f_label(260, 585, 'left glove'), f_glove(520, 440, False, ORG, 1.1), f_label(520, 585, 'right glove')])
flat(HT, 'flow.a2', [f_paper(180, 170, 220, 160, -4), f_paper(300, 220, 220, 160, 5, '#f7e9c6'), f_label(240, 330, 'two sheets of paper'), f_ruler(540, 130, 6), f_label(540, 175, 'ruler'), f_scissors(600, 270, 20), f_label(610, 335, 'scissors'),
    f_phone(180, 470, -8, '0:12'), f_label(180, 570, 'phone stopwatch'), f_clip(420, 470, 30), f_label(420, 530, 'paperclip')])
flat(GE, 'flow.e1', [grid(190, 160, 280, 190, 14, -3), grid(330, 270, 280, 190, 14, 4), f_label(260, 395, 'two sheets of squared paper'), f_die(600, 150, 14), f_label(600, 210, 'die'), f_ruler(620, 330, -4, 250), f_label(620, 375, 'ruler'), f_pencil(560, 440, 6), f_label(560, 490, 'pencil'),
    rect(110, 500, 160, 24, '#fffdf5', 2), f_label(190, 560, 'paper strip, 1 cm wide')])
flat(DN, 'flow.e1', [f_paper(190, 190, 300, 230, -2, '#fffdf5', False), f_label(190, 330, 'big sheet of paper'), cpencils(580, 120, 6, (RED, BLUE, GREEN, YEL)), f_label(580, 230, 'coloured pencils'), f_ruler(210, 440, 3, 300), f_label(210, 490, 'ruler'),
    f_scissors(560, 330, 20), f_label(560, 385, 'scissors'), f_tape(380, 480), f_label(380, 545, 'tape'), f_phone(650, 480, 8, '1:00'), f_label(650, 565, 'timer')])
def boxes36(x, y):
    return f'<g transform="translate({x} {y})">' + rect(-135, -135, 270, 270, '#fffdf5', 4) + ''.join(rect(-120 + 40 * i, -120 + 40 * j, 36, 36, 'none', 2) for i in range(6) for j in range(6)) + T(-102, -92, '1', 's') + '</g>'
def eraser(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-35, -16, 70, 32, '#f4a6b8', 5) + rect(-35, -16, 24, 32, BLUE, 5) + '</g>'
flat(RG, 'flow.e1', [boxes36(220, 270), f_label(220, 450, 'paper with 36 boxes'), f_die(560, 140, 12), f_label(560, 200, 'six-sided die'), f_pencil(570, 300, -8, YEL), f_label(570, 345, 'pencil'), f_pencil(570, 400, 5, RED, 200), f_label(570, 445, 'second colour'), eraser(450, 520, -6), f_label(450, 570, 'eraser')])
def magnet(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-50,40 L-50,-20 A50,50 0 0 1 50,-20 L50,40 L26,40 L26,-20 A26,26 0 0 0 -26,-20 L-26,40 Z" fill="{RED}" class="o"/><rect class="o" x="-50" y="22" width="24" height="18" fill="#dfe5ef"/><rect class="o" x="26" y="22" width="24" height="18" fill="#dfe5ef"/></g>'
def spoon(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + el(0, -50, 30, 42, '#c9ced8') + rect(-7, -10, 14, 110, '#b3bac8', 6) + '</g>'
def card_box(x, y): return path(f'M{x-90},{y-30} L{x+60},{y-30} L{x+90},{y-60} L{x-60},{y-60} Z', '#c8a06a') + rect(x - 90, y - 30, 150, 80, '#b58a52', 3) + path(f'M{x+60},{y-30} L{x+90},{y-60} L{x+90},{y+20} L{x+60},{y+50} Z', '#9a7440')
flat(FI, 'flow.c1', [magnet(150, 160), f_label(150, 250, 'magnet'), f_clip(350, 160, 20), f_label(350, 230, 'steel clip'), f_string(600, 150), f_label(600, 200, 'thread'), card_box(200, 400), f_label(200, 490, 'small box'), spoon(450, 400, 70), f_label(470, 500, 'steel spoon'), f_scissors(660, 400, 160), f_label(660, 500, 'scissors')])
def rubberband_big(x, y): return f_band(x, y, -6)
def sugarpacket(x, y): return f'<g transform="translate({x} {y})">' + rect(-60, -80, 120, 160, '#fffdf5', 6) + rect(-60, -80, 120, 30, RED, 6) + T(0, 10, 'sugar', 's') + T(0, 40, '500 g', 's') + '</g>'
def carrierbag(x, y): return f'<g transform="translate({x} {y})">' + path('M-60,-40 L60,-40 L75,90 L-75,90 Z', '#e8593b') + path('M-30,-40 Q-30,-90 0,-90 Q30,-90 30,-40', 'none') + '</g>'
flat(MF, 'flow.a2', [f_band(160, 170, -8), f_label(160, 230, 'rubber band'), sugarpacket(430, 190), f_label(430, 300, 'packet of sugar'), carrierbag(640, 230), f_label(640, 340, 'carrier bag'), f_ruler(300, 470, 3, 400), f_label(300, 520, '30 cm ruler')])
def notebook(x, y, rot=0, col=BLUE): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-100, -70, 200, 140, col, 6) + rect(-90, -60, 180, 120, '#fffdf5', 3) + ''.join(thin(-75, -35 + 22 * k, 75, -35 + 22 * k, '#9ac4e0', 3) for k in range(4)) + rect(-100, -70, 18, 140, '#2f7fb8', 4) + '</g>'
flat(MD, 'flow.p1', [notebook(200, 190, -4), f_label(200, 300, 'notebook'), f_pencil(200, 350, 3, YEL), f_label(200, 395, 'pencil'), cpencils(560, 130, 5), f_label(560, 240, 'coloured pencils'), f_phone(560, 420, -6, '12:30'), f_label(560, 510, 'phone')])
def plasticine(x, y): return ''.join(el(x + dx, y + dy, 34, 24, c, 10 * dx / 30) for dx, dy, c in ((-30, 10, RED), (20, -10, BLUE), (40, 30, YEL), (-5, 40, GREEN)))
def sock(x, y): return path(f'M{x-30},{y-90} L{x+30},{y-90} L{x+30},{y+10} Q{x+90},{y+30} {x+80},{y+70} Q{x+60},{y+100} {x-30},{y+70} Z', '#e8a0b8')
flat(MD, 'flow.ch1', [plasticine(150, 160), f_label(150, 260, 'plasticine'), rect(300, 100, 200, 140, '#c8a06a', 4), f_label(400, 270, 'cardboard'), f_tape(620, 150), f_label(620, 215, 'clear tape'), rect(560, 250, 160, 22, '#8fc1e8', 3), f_label(640, 310, 'cloth strips'),
    sock(180, 470), f_label(210, 575, 'thick sock'), f_pencil(450, 470, -8), f_label(450, 520, 'pencil')])

# ================= MEDICINE / GENETICS =================
def body_outline(x, y, s=1, f='#fff6e0'):
    b = circ(0, -150, 42, f) + path('M-62,-100 Q-100,-100 -105,-40 L-110,70 L-85,70 L-72,-20 L-62,-40 L-62,100 L-70,230 L-30,230 L-5,100 L5,100 L30,230 L70,230 L62,100 L62,-40 L72,-20 L85,70 L110,70 L105,-40 Q100,-100 62,-100 Z', f)
    return sc(b, x, y, s)
def heart(x, y, s=1): return sc(path('M0,40 C-70,-10 -50,-60 -20,-50 C-8,-46 0,-35 0,-30 C0,-35 8,-46 20,-50 C50,-60 70,-10 0,40 Z', RED), x, y, s)
def kidney(x, y, rot=0, s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M0,-34 C34,-34 34,30 0,34 C-14,34 -10,18 -4,10 C-12,0 -12,-10 -4,-18 C-10,-26 -10,-34 0,-34 Z', '#a0522d') + '</g>'
def liver(x, y, s=1): return sc(path('M-60,-20 Q-10,-45 60,-10 Q70,20 30,35 Q-30,45 -60,10 Z', '#6b3a22'), x, y, s)
put(MD, 'term.26', body_outline(400, 300, 1.15) + heart(405, 245, .8) + liver(350, 305, .8) + kidney(430, 345, 20, .8) + kidney(372, 345, -20, .8).replace('scale(.8)', 'scale(-.8 .8)')
    + T(160, 200, 'heart', 's') + thin(210, 205, 390, 240, INK, 2) + T(160, 330, 'liver', 's') + thin(205, 325, 320, 305, INK, 2) + T(640, 400, 'kidneys', 's') + thin(595, 395, 440, 350, INK, 2) + thin(595, 395, 365, 350, INK, 2).replace('', ''))
put(MD, 'term.52', path('M300,420 Q220,400 210,300 Q200,170 300,130 Q400,100 470,170 Q520,230 500,300 L520,350 L480,360 L480,420 Q440,450 400,430 Z', '#fff6e0') + circ(375, 260, 55, '#ffd84a') + ''.join(thin(375 + 62 * math.cos(a), 260 + 62 * math.sin(a), 375 + 82 * math.cos(a), 260 + 82 * math.sin(a), '#f2a516', 6) for a in [k * math.pi / 6 for k in range(12)]))
def ribbon_cut(x, y): return ''
# ---- DNA
def medbottle(x, y, s=1): return sc(rect(-26, -30, 52, 80, '#4aa3df', 10) + rect(-16, -50, 32, 22, '#2f7fb8', 5) + rect(-20, -6, 40, 30, '#fffdf5', 3) + thin(-12, 4, 12, 4, INK, 3) + thin(-12, 14, 12, 14, INK, 3), x, y, s)
put(DN, 'expl.22', rect(110, 240, 16, 290, BLUE, 6) + rect(274, 240, 16, 290, RED, 6) + ''.join(thin(126, 265 + 30 * k, 274, 265 + 30 * k, '#8a8fa8', 6) for k in range(9))
    + f'<g transform="translate(200 275) rotate(0)">' + line([(-40, -85), (36, -25)], 8, 'stroke="#aab1c0"') + line([(40, -85), (-36, -25)], 8, 'stroke="#aab1c0"') + f'<circle cx="-50" cy="-110" r="20" fill="none" stroke="{RED}" stroke-width="9"/><circle cx="50" cy="-110" r="20" fill="none" stroke="{RED}" stroke-width="9"/>' + circ(0, -55, 6, '#c9ced8') + '</g>'
    + T(200, 560, 'cut one rung', 's') + T(200, 110, 'molecular scissors', 's')
    + thin(440, 340, 760, 340, INK, 8) + path('M600,340 L560,450 L640,450 Z', '#8f98a8') + rect(500, 456, 200, 14, '#8a6a4a', 4)
    + rect(430, 330, 120, 12, '#b58444', 4) + rect(650, 330, 120, 12, '#b58444', 4) + medbottle(490, 285) + T(710, 312, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"')
     + T(600, 560, 'what could go wrong?', 's'))
# ---- genomes
RGH = RG
put(RG, 'term.23', rect(0, 400, 800, 200, '#d9c7a0', 0) + el(150, 470, 110, 50, '#b98a5a') + ''.join(el(150 + dx, 465 + dy, 14, 22, '#8a5a2b') for dx, dy in ((-50, -2), (-20, -8), (10, -6), (40, 0), (70, 6))) + T(150, 560, 'footprint', 's')
    + rect(300, 330, 190, 140, '#fffdf5', 5) + rect(312, 342, 166, 100, '#8fc1e8', 3) + path('M312,442 L360,390 L395,420 L430,375 L478,442 Z', '#7ab648') + circ(440, 365, 12, YEL) + T(395, 560, 'photograph', 's')
    + rect(560, 270, 200, 200, '#fffdf5', 6) + ''.join(rect(584 + 24 * k, 300 + (k % 3) * 10, 14, 100 - (k % 3) * 20 + (k % 2) * 20, [BLUE, RED, GREEN, YEL, BLUE, RED, GREEN, YEL][k], 2) for k in range(7)) + T(660, 560, 'DNA match', 's') + T(400, 100, 'three kinds of evidence', 't'))
def thermo(x, y, s=1): return sc(rect(-9, -60, 18, 100, '#fffdf5', 9) + rect(-4, -20, 8, 56, RED, 3) + circ(0, 44, 18, RED), x, y, s)
def pillow(x, y, s=1): return sc(rect(-45, -26, 90, 52, '#bfe3f5', 22) + thin(-30, -8, 30, -8, '#fffdf5', 4), x, y, s)
def plate_food(x, y, s=1): return sc(el(0, 8, 46, 14, '#d5dae3') + circ(-14, -4, 14, '#d86a2a') + circ(12, -8, 12, '#7ab648') + circ(8, 6, 11, '#e0b03a'), x, y, s)
def mini_dna(x, y, s=1): return sc(wl(sine(-40, 0, 80, 12, 40), BLUE, 7) + wl(sine(-40, 0, 80, 12, 40, math.pi), ORG, 7), x, y, s)
put(RG, 'term.37', rect(110, 100, 90, 430, '#e8d3a8', 4) + ''.join(thin(110, 140 + 40 * k, 150 if k % 2 else 165, 140 + 40 * k, INK, 3) for k in range(10)) + thin(100, 230, 210, 230, RED, 9) + T(155, 570, 'height chart', 's')
    + mini_dna(600, 130, 1.3) + T(600, 180, 'DNA', 's') + plate_food(600, 260, 1.3) + T(600, 310, 'food', 's') + thermo(600, 385, 1.0) + T(600, 460, 'illness', 's') + pillow(600, 500, 1.1) + T(600, 570, 'sleep', 's')
    + ''.join(rarrow(540, y0, 245, 230, GREEN, 5) for y0 in (130, 260, 385, 520)) + T(400, 56, 'not DNA alone', 't'))
put(RG, 'term.39', body_outline(220, 270, 1.1, '#fffdf5') + ''.join(circ(180 + 22 * (k % 4) + (k // 4) * 8, 170 + 28 * (k // 4), 9, BLUE if (k * 7) % 5 else ORG) for k in range(14))
    + ''.join(circ(190 + 22 * (k % 3) + (k // 3) * 7, 260 + 26 * (k // 3), 9, BLUE if (k * 3) % 4 else ORG) for k in range(9))
    + f'<circle cx="610" cy="270" r="155" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + thin(300, 190, 470, 230, INK, 3)
    + ''.join(circ(560 + 50 * (k % 3) + (k // 3) % 2 * 20, 210 + 46 * (k // 3), 20, BLUE if k % 4 else ORG) for k in range(9)) + T(610, 450, 'two genomes', 't') + T(220, 540, 'one body', 's')
    + circ(470, 530, 10, BLUE) + T(490, 537, 'one genome', 's', 'start') + circ(470, 565, 10, ORG) + T(490, 572, 'another genome', 's', 'start'))

def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)

# ---- albinism

def bowl(x, y, col, s=1): return sc(path('M-70,0 Q-70,60 0,60 Q70,60 70,0 Z', '#d5dae3'), x, y, s)
put(AL, 'term.5', bowl(100, 300, 0, 1.2) + ''.join(leafs(58 + 24 * k, 274 - (k % 2) * 10, 22, 12, -30 + 20 * k) for k in range(4)) + bowl(280, 300, 0, 1.2) + ''.join(circ(245 + 20 * k, 285 - (k % 2) * 8, 13, ORG) for k in range(4))
    + T(100, 410, 'spinach', 's') + T(280, 410, 'dal', 's') + T(190, 150, 'foods that give folate', 's') + sun(580, 120, 45) + rarrow(580, 185, 580, 280, INK, 5) + drop(580, 340, 1.4, RED) + T(580, 430, 'sunlight can break folate', 's'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svg written')

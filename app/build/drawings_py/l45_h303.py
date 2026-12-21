"""Code-drawn diagrams for Science L5 units: reaction speed, keys and kingdoms, rhythms of nature, seasons,
time zones, biodiversity, cycles and decomposers.
python3 app/build/drawings_py/l45_h303.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PUR, DG, WHITE = '#9b7fd1', '#3b7a2c', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def moon(x, y, r=34): return circ(x, y, r, '#f3ecc8') + circ(x - 10, y - 8, 6, '#ddd3a0') + circ(x + 12, y + 10, 8, '#ddd3a0')
def katori(x, y, s=1, fill='#fff', liquid=None):
    b = f'<path class="o" d="M-60,-30 L60,-30 Q56,30 0,34 Q-56,30 -60,-30Z" fill="{STEEL}"/>'
    if liquid: b += f'<path d="M-54,-22 L54,-22 L52,-14 L-52,-14Z" fill="{liquid}" stroke="{INK}" stroke-width="2"/>'
    return g(b, x, y, s)
def mol(x, y, r, f, lab=''): return circ(x, y, r, f) + (T(x, y + 7, lab, 's') if lab else '')
def leafshape(x, y, s=1, rot=0, f='#6cbf4a'):
    return g(f'<path class="o" d="M-90,0 Q-40,-70 90,-5 Q-40,70 -90,0Z" fill="{f}"/><path d="M-90,0 L80,-3" stroke="{INK}" stroke-width="3" fill="none"/>', x, y, s, rot)
def glass(x, y, w, h, liq=None, lf=SKY):
    b = f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-12},{y+h} L{x+12},{y+h}Z" fill="#eef8fc"/>'
    if liq: b += f'<path d="M{x+4},{y+h*(1-liq)} L{x+w-4},{y+h*(1-liq)} L{x+w-12},{y+h-3} L{x+12},{y+h-3}Z" fill="{lf}" stroke="{INK}" stroke-width="2"/>'
    return b
def cell(x, y, rx, ry, f='#e8f5d0', nuc=True):
    return el(x, y, rx, ry, f) + (circ(x, y, min(rx, ry) * .35, '#9b7fd1') if nuc else '')
def clock(x, y, r, h=0, m=0, f='#fff'):
    b = circ(x, y, r, f)
    for k in range(12): a = k * 30; p, q = pol(x, y, r - 4, a), pol(x, y, r - 12, a); b += thin(p[0], p[1], q[0], q[1], INK, 2)
    hx, hy = pol(x, y, r * .5, h * 30 + m / 2); mx, my = pol(x, y, r * .78, m * 6)
    return b + thin(x, y, hx, hy, INK, 5) + thin(x, y, mx, my, INK, 3) + dot(x, y, 4)
def sheet(x, y, w=240, h=300, rot=0, lines=True):
    b = f'<rect class="o" x="0" y="0" width="{w}" height="{h}" fill="#fff"/>'
    if lines: b += ''.join(thin(18, 40 + k * 30, w - 18, 40 + k * 30, '#bcd3e6', 2) for k in range((h - 60) // 30))
    return g(b, x, y, 1, rot)
def pencil(x, y, rot=0, s=1):
    return g(f'<rect class="o" x="0" y="-12" width="170" height="24" fill="{YEL}"/><polygon class="o" points="170,-12 215,0 170,12" fill="#f0d3a8"/><polygon points="204,-3 215,0 204,3" fill="{INK}"/><rect class="o" x="-26" y="-12" width="26" height="24" fill="{PINK}"/>', x, y, s, rot)

U1 = 'sci.chemistry.reaction-speed.L5'
# ---------- reaction speed ----------
b = title('Same milk, four places')
for i, (lab, sub) in enumerate((('fridge', 'cold'), ('counter', 'room'), ('in cloth', 'warm'), ('counter', 'no starter'))):
    x = 110 + i * 195
    b += (rect(x - 80, 330, 160, 14, '#aab', 3) + rect(x - 85, 250, 170, 80, '#e8f4f8', 6, 'opacity=".6"')) if i == 0 else ''
    b += (rect(x - 80, 345, 160, 14, '#c9a46a', 3)) if i != 0 else ''
    y = 316 if i == 0 else 340
    if i == 2: b += path(f'M{x-70},{y-38} Q{x},{y-60} {x+70},{y-38} L{x+66},{y+30} Q{x},{y+42} {x-66},{y+30}Z', '#d94f6a')
    else: b += katori(x, y, 1, liquid='#fffaf0')
    b += T(x, 400, lab, 's') + T(x, 428, sub, 's')
b += T(400, 520, 'which turns to curd first?', 't')
put(U1, 'summary', b)

put(U1, 'term.0', title('Reaction: new stuff from old') + katori(160, 260, 1.3, liquid='#fffaf0') + T(160, 350, 'milk', 's') + arrow(250, 260, 370, 260) + T(310, 235, 'bacteria', 's') + katori(470, 260, 1.3, liquid='#f6ecd0') + T(470, 350, 'curd', 's')
    + thin(60, 410, 740, 410, GREY, 2) + mol(130, 480, 26, SKY, 'H') + mol(190, 480, 26, SKY, 'H') + T(255, 488, '+', 't') + mol(320, 480, 36, '#f4a6b8', 'O') + arrow(390, 480, 470, 480) + mol(540, 480, 36, '#f4a6b8', 'O') + mol(595, 460, 20, SKY) + mol(595, 504, 20, SKY) + T(660, 488, 'water', 's'))
b = title('A particle is far too small to see') + glass(80, 150, 200, 220, .8, '#e6c07a') + T(180, 410, 'tea with sugar', 's')
b += circ(540, 270, 150, '#fff')
for dx, dy in ((-60, -40), (20, -70), (70, 10), (-20, 30), (-80, 60), (30, 80), (-10, -10)): b += circ(540 + dx, 270 + dy, 14, '#fff3c0')
b += thin(280, 250, 400, 190, INK, 3) + T(540, 460, 'sugar particles, zoomed in', 's') + T(540, 490, 'far too small to see', 's')
put(U1, 'term.1', b)
put(U1, 'term.2', title('A water molecule') + circ(400, 290, 80, '#f4a6b8') + T(400, 300, 'O', 't') + circ(290, 400, 46, SKY) + T(290, 408, 'H', 't') + circ(510, 400, 46, SKY) + T(510, 408, 'H', 't') + thin(335, 380, 345, 355, INK, 6) + thin(465, 380, 455, 355, INK, 6)
    + T(400, 520, '1 oxygen atom + 2 hydrogen atoms', 's'))
b = title('A lump or a powder?') + glass(90, 150, 220, 250, .7, '#f4e3b2') + glass(490, 150, 220, 250, .7, '#f4e3b2')
b += rect(160, 300, 80, 60, '#b5651d', 10) + ''.join(circ(540 + (k * 37) % 120, 330 + (k * 23) % 50, 6, '#b5651d') for k in range(25))
b += T(200, 440, 'lump: few hit', 's') + T(600, 440, 'powder: many hit', 's') + ''.join(arrow(330 - 30 * (k % 2), 245 + k * 25, 400, 245 + k * 25) for k in range(0)) + T(400, 540, 'powder dissolves faster', 't')
put(U1, 'term.4', b)
b = title('A hard push is not enough') + rect(470, 190, 200, 230, '#8f8f98', 14) + circ(570, 270, 24, INK) + path('M558,270 L582,270 L588,350 L552,350Z', INK)
b += circ(190, 300, 34, YEL) + rect(190, 292, 220, 16, YEL, 3) + rect(350, 308, 16, 30, YEL, 2) + rect(380, 308, 16, 24, YEL, 2) + arrow(150, 230, 300, 230) + T(225, 205, 'push', 's')
b += T(570, 460, 'lock stays shut', 's') + T(250, 380, 'key sideways', 's') + f'<path d="M420,330 l40,40 m0,-40 l-40,40" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
put(U1, 'term.5', b)
b = title('A bond holds atoms together') + T(400, 100, 'part of a sugar molecule', 's')
pts = [(220, 300, 'C', '#555'), (340, 220, 'C', '#555'), (460, 300, 'C', '#555'), (580, 220, 'O', '#f4a6b8'), (340, 400, 'O', '#f4a6b8')]
for (x1, y1, _, _), (x2, y2, _, _) in zip(pts, pts[1:]): b += thin(x1, y1, x2, y2, INK, 12)
b += thin(220, 300, 340, 400, INK, 12)
for x, y, l, c in pts: b += circ(x, y, 38, c) + T(x, y + 8, l, 't').replace('class="t"', 'class="t" fill="#fff"') if l == 'C' else circ(x, y, 38, c) + T(x, y + 8, l, 't')
b += arrow(640, 470, 520, 380) + T(660, 500, 'bond', 't')
put(U1, 'term.6', b.replace('class="t" fill="#fff"', 'class="t"'))
put(U1, 'term.7', title('Breaking a bond takes energy') + mol(220, 300, 50, '#9bd36b') + mol(580, 300, 50, '#9bd36b') + thin(270, 300, 530, 300, INK, 10) + path('M400,160 L360,250 L395,250 L375,330 L450,230 L412,230Z', YEL) + T(400, 130, 'energy goes in', 's') + T(400, 440, 'starch bond', 's') + T(400, 520, 'pull apart: needs a push of energy', 's'))
b = title('A first push of heat') + ground(450) + path('M180,430 L320,430 L300,330 L250,350 L215,300 L190,340Z', '#f2efe6') + ''.join(thin(200 + k * 25, 380 + 10 * (k % 2), 220 + k * 25, 380 + 10 * (k % 2), '#9aa', 3) for k in range(3))
b += T(250, 490, 'newspaper', 's') + rect(470, 400, 150, 14, '#c9a46a', 4) + circ(630, 407, 10, RED) + path('M640,395 Q668,365 650,330 Q690,360 690,395Z', ORG) + arrow(650, 330, 330, 340) + T(500, 330, 'a lit match', 's') + T(500, 530, 'then it burns by itself', 's')
put(U1, 'term.8', b)
def particles_box(x, y, n, speed):
    b = rect(x, y, 260, 200, '#f6f1e3', 10)
    for k in range(n):
        px, py = x + 40 + (k * 61) % 190, y + 40 + (k * 37) % 120
        b += circ(px, py, 11, '#f4a6b8') + thin(px, py, px + speed, py - speed * .6, RED, 3)
    return b
put(U1, 'term.9', title('Warmer: faster particles') + particles_box(70, 150, 7, 12) + T(200, 400, 'milk at 5 °C', 't') + T(200, 435, 'slow', 's') + particles_box(470, 150, 7, 42) + T(600, 400, 'milk at 40 °C', 't') + T(600, 435, 'fast', 's') + T(400, 530, 'red tails show how fast', 's'))
b = title('The top of the hill') + thin(80, 500, 720, 500, INK, 4) + thin(80, 500, 80, 120, INK, 4) + T(70, 100, 'energy', 's', 'start') + path('M80,400 L220,400 Q320,400 400,180 Q480,400 580,420 L720,420', 'none', 6, RED)
b += circ(400, 160, 20, YEL) + T(400, 120, 'transition state', 's') + T(150, 380, 'start', 's') + T(650, 400, 'end', 's') + T(400, 540, 'neither start nor end', 's') + dashed([(400, 190), (400, 500)], GREY, 3)
put(U1, 'term.10', b)
b = title('Starch: idli, roti, rice') + ground(430, '#e8d9b0') + circ(160, 400, 90, WHITE).replace('<circle', '<ellipse').replace('r="90"', 'rx="110" ry="30"') + ''.join(path(f'M{x-42},395 Q{x-42},340 {x},340 Q{x+42},340 {x+42},395Z', '#fffdf4') for x in (110, 205))
b += circ(430, 380, 78, '#e9b872') + circ(430, 380, 58, '#f0c98c') + circ(415, 370, 6, '#a9743a') + circ(450, 395, 5, '#a9743a') + circ(440, 355, 5, '#a9743a')
b += path('M560,430 Q580,350 640,350 Q700,350 720,430Z', '#fffdf4') + ''.join(el(585 + (k * 29) % 110, 415 - (k * 17) % 50, 11, 4, '#e6e2d4', (k * 40) % 90) for k in range(8))
b += T(160, 485, 'idli', 's') + T(430, 485, 'roti', 's') + T(640, 485, 'rice', 's')
put(U1, 'term.15', b)
def enzyme(x, y, s=1, col='#7ab648', open_=True, folded=True):
    p = 'M-80,-40 Q-100,-90 -40,-90 Q0,-120 40,-90 Q100,-90 90,-30 L40,-10 L40,40 L90,60 Q80,110 20,100 Q-30,120 -80,90 Q-110,50 -70,20 L-30,0 L-30,-30Z'
    return g(f'<path class="o" d="{p}" fill="{col}"/>', x, y, s)
def pocket_enzyme(x, y, col=GREEN):
    return g(f'<path class="o" d="M0,0 H200 V60 H140 V140 H200 V200 H0Z" fill="{col}"/>', x, y)
put(U1, 'term.18', title('The active site fits one shape') + pocket_enzyme(120, 180) + T(220, 440, 'enzyme', 's') + T(400, 215, 'active site', 's') + thin(340, 225, 300, 262, INK, 3)
    + rect(400, 240, 60, 80, ORG, 4) + arrow(395, 280, 330, 280) + T(430, 360, 'starch fits', 's')
    + poly([(580, 250), (660, 250), (620, 320)], PUR) + T(620, 440, 'other shape: no', 's') + f'<path d="M590,350 l60,50 m0,-50 l-60,50" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
put(U1, 'term.19', title("Lactose fits lactase") + pocket_enzyme(120, 180) + T(220, 440, 'lactase', 's') + rect(400, 240, 60, 80, '#fffdf4', 4) + T(430, 290, 'L', 't') + arrow(395, 280, 330, 280) + T(430, 360, 'lactose', 's') + T(430, 390, 'milk sugar', 's') + T(400, 215, 'active site', 's') + thin(340, 225, 300, 262, INK, 3) + T(600, 330, 'lactose is the', 's') + T(600, 360, 'substrate:', 's') + T(600, 390, 'what an enzyme', 's') + T(600, 420, 'works on', 's'))
b = title('Enzymes work best near 37 °C') + thin(100, 480, 720, 480, INK, 4) + thin(100, 480, 100, 120, INK, 4) + T(90, 130, 'speed', 's', 'end') + T(410, 555, 'temperature', 's') + path('M110,470 Q300,460 400,220 Q440,130 480,220 Q520,380 540,470', 'none', 6, RED)
b += thin(440, 480, 440, 215, GREY, 3) + T(440, 510, '37', 's') + T(600, 250, 'too cold: slow', 's').replace('600', '250').replace('250"', '400"') + T(600, 330, 'too hot: stops', 's')
put(U1, 'term.21', b)
put(U1, 'term.22', title('Too much heat denatures an enzyme') + path('M80,270 Q80,200 150,200 Q200,150 250,200 Q320,210 300,280 L260,300 L260,340 Q200,380 140,340 Q70,330 80,270Z', GREEN) + T(180, 430, 'folded: works', 's') + arrow(340, 270, 440, 270) + sun(390, 150, 28)
    + wl(sine(480, 290, 250, 34, 90, 0, 6), '#c4b24a', 12) + T(600, 430, 'unfolded: stops', 's') + T(400, 540, 'the shape is lost, for good', 's') + T(390, 115, 'heat', 's'))
b = title('Curd bacteria eat milk sugar') + katori(400, 330, 2.0, liquid='#fffaf0')
for x, y, r in ((340, 240, 20), (420, 250, -30), (470, 235, 10)): b += el(x, y, 28, 11, '#9bd36b', r)
for x, y in ((300, 320), (500, 330), (400, 360)): b += path(f'M{x-10},{y-10} h20 v20 h-20Z', '#f6e3b8')
b += T(130, 190, 'bacteria', 's') + arrow(190, 200, 300, 235) + T(660, 230, 'milk sugar', 's') + arrow(630, 245, 520, 330) + T(400, 520, 'they turn the milk sour', 's')
put(U1, 'term.23', b)
b = title('Salt, oil and sourness') + path('M300,200 L500,200 L500,470 Q500,490 480,490 L320,490 Q300,490 300,470Z', '#fdf3d8') + rect(320, 160, 160, 44, '#c33', 6) + rect(310, 215, 180, 60, '#f2c200', 4, 'opacity=".75"') + T(400, 255, 'oil on top', 's')
b += ''.join(path(f'M{x},{y} q18,-24 40,0 q-8,28 -40,0Z', '#9ac05a') for x, y in ((335, 330), (400, 380), (350, 430), (420, 320), (435, 440))) + ''.join(circ(x, y, 3, WHITE) for x, y in ((340, 360), (390, 330), (440, 400), (370, 460)))
b += T(130, 300, 'salt', 't') + T(130, 340, 'oil', 't') + T(130, 380, 'sour', 't') + T(670, 300, 'mango pickle', 's') + T(670, 330, 'lasts months', 's')
put(U1, 'term.25', b)
b = title('Light can change a molecule') + T(200, 130, 'turmeric stain', 's') + rect(80, 160, 240, 220, '#fff') + circ(200, 270, 62, '#e6b800') + arrow(340, 270, 440, 270) + sun(400, 150, 36) + rect(480, 160, 240, 220, '#fff') + circ(600, 270, 62, '#f7ecb0') + T(600, 130, '', 's')
b += T(200, 430, 'before', 's') + T(600, 430, 'after sunlight', 's') + T(400, 520, 'the stain fades: a photochemical reaction', 's')
put(U1, 'term.27', b)
b = title('A tulsi leaf in the sun') + sun(130, 130, 40) + leafshape(420, 330, 1.7, -10) + arrow(190, 160, 300, 270) + T(150, 230, 'light', 's') + arrow(160, 470, 290, 380) + T(110, 500, 'CO2 and water', 's').replace('110', '150') + arrow(520, 260, 640, 160) + T(660, 140, 'oxygen', 's') + arrow(540, 400, 650, 470) + T(690, 500, 'sugar', 's')
b += T(400, 570, 'CO2 + H2O  →  sugar + O2', 's')
put(U1, 'term.29', b)
b = title('A leaf reflects green light') + sun(120, 130, 38) + leafshape(480, 330, 1.7, 0) + ''.join(thin(190 + k * 8, 160 + k * 30, 380, 280 + k * 12, c, 6) for k, c in ((0, RED), (1, BLUE), (2, GREEN)))
b += arrow(430, 270, 560, 130) + T(640, 120, 'green bounces back', 's') + T(260, 360, 'red and blue', 's').replace('260', '210') + T(210, 390, 'are taken in', 's')
put(U1, 'term.30', b)
put(U1, 'term.35', title('A microwave oven warms water') + rect(120, 130, 560, 340, '#cfd3da', 20) + rect(150, 160, 330, 280, '#26304a', 10) + katori(315, 360, 1.4, liquid=SKY) + ''.join(wl(sine(250, 210 + k * 16, 130, 6, 40, k), '#ffd84a', 3) for k in range(2)) + rect(520, 170, 130, 100, '#e0e3e8', 8) + circ(585, 360, 38, '#e0e3e8') + T(585, 440, 'knob', 's') + T(400, 540, 'a katori of water: warm in a minute', 's'))
b = title('Friction slows the marble') + ground(380, '#c04a3a') + ''.join(thin(x, 392 + (k % 2) * 30, x + 14, 392 + (k % 2) * 30, '#8a2f26', 4) for k, x in enumerate(range(30, 780, 36))) + circ(200, 345, 30, BLUE) + arrow(250, 345, 440, 345) + T(350, 310, 'rolling', 's') + arrow(250, 440, 120, 440).replace('marker-end="url(#a)"', 'marker-end="url(#a)"') + T(400, 520, 'friction pulls against the motion', 's')
put(U1, 'term.36', b)
b = title('A plucked string vibrates')
for k, a in enumerate((0, 30, -30)): b += wl([(120 + i, 260 - a * 3 * math.sin(math.pi * i / 560)) for i in range(0, 561, 8)], INK if k == 0 else GREY, 5 if k == 0 else 3)
b += rect(90, 210, 30, 100, BROWN, 4) + rect(680, 210, 30, 100, BROWN, 4) + arrow(400, 150, 400, 235) + T(400, 130, 'pluck', 's') + T(400, 420, 'to and fro, to and fro', 's')
put(U1, 'term.37', b.replace('<polyline points="120,260', '<polyline points="120,260', 1))
b = title('Gravity pulls it down') + path('M80,470 L720,470 L720,230 Z', '#c9a46a') + circ(300, 360, 28, BLUE) + T(300, 310, 'marble', 's') + T(560, 400, 'ramp', 's') + arrow(300, 395, 300, 520) + T(380, 520, 'gravity', 's')
put(U1, 'term.38', b)
b = title('A bond is shared electrons') + mol(320, 300, 100, '#ffdca0') + mol(480, 300, 100, '#ffdca0') + dot(320, 300, 14, INK) + dot(480, 300, 14, INK) + ''.join(circ(400, 265 + k * 70, 17, YEL) + T(400, 272 + k * 70, '−', 's') for k in range(2))
b += T(250, 440, 'atom', 's') + T(550, 440, 'atom', 's') + T(400, 500, 'shared electrons in the middle', 's')
put(U1, 'term.44', b)
b = title('Tunnelling: through a hill') + path('M300,470 L400,200 L500,470Z', '#a9794a') + circ(160, 440, 30, BLUE) + arrow(210, 440, 280, 440) + path('M0,0', 'none') + circ(640, 440, 30, BLUE) .replace('class="o"', 'class="o" opacity=".45" stroke-dasharray="6 5"')
b += T(160, 500, 'light particle', 's') + T(640, 500, 'sometimes here', 's') + T(400, 150, 'thin hill, not enough push', 's') + T(400, 560, 'quantum mechanics says: it can appear on the far side', 's').replace('quantum mechanics says: it can appear on the far side', 'a rare chance, not a rule')
put(U1, 'term.45', b)
b = title('Curd, idli batter, dough') + katori(160, 320, 1.3, liquid='#f6ecd0') + T(160, 420, 'curd', 's') + path('M300,260 Q300,360 400,360 Q500,360 500,260Z', '#f2e8d0') + ''.join(circ(x, y, r, '#fff') for x, y, r in ((350, 290, 12), (410, 280, 15), (455, 300, 10), (390, 320, 9))) + T(400, 420, 'idli batter', 's') + path('M560,340 Q560,260 650,255 Q740,260 740,340 Q650,370 560,340Z', '#f1d9a8') + T(650, 420, 'bread dough', 's') + T(400, 520, 'tiny living beings make them rise or sour', 's')
put(U1, 'term.50', b)
b = title('Alive, and not alive') + el(200, 280, 120, 50, '#9bd36b') + dot(160, 270, 6, DG) + dot(230, 290, 6, DG) + T(200, 380, 'curd bacterium', 's') + T(200, 410, 'grows and divides', 's') + katori(600, 290, 1.7) + T(600, 380, 'steel katori', 's') + T(600, 410, 'does neither', 's')
put(U1, 'term.51', b)
b = title('A laser scanner reads a barcode') + rect(160, 260, 480, 220, '#fff') + ''.join(rect(190 + k * 22, 280, 6 + (k * 7) % 10, 150, INK, 0) for k in range(20)) + rect(330, 130, 140, 70, '#444', 10) + thin(400, 200, 400, 360, RED, 6) + thin(215, 360, 590, 360, RED, 5) + T(400, 520, 'one thin red beam of laser light', 's')
put(U1, 'term.41', b)
def photon_strip(x, y):
    return wl(sine(x, y, 220, 18, 60, 0, 6), '#ffb300', 6)
put(U1, 'term.26', title('One photon, one molecule') + photon_strip(70, 300) + T(180, 250, 'photon', 's') + arrow(300, 300, 380, 300) + mol(470, 300, 72, '#9bd36b') + mol(540, 255, 26, SKY) + T(470, 420, 'molecule that', 's') + T(470, 450, 'absorbs it', 's') + T(400, 540, 'all its energy goes to that one', 's'))
b = title('Film frames of a bond stretching')
for i in range(4):
    x = 90 + i * 180; d = 24 + i * 12
    b += rect(x - 40, 230, 160, 180, '#2a2f45', 4) + mol(x + 40 - d, 320, 28, '#f4a6b8') + mol(x + 40 + d + 4, 320, 28, '#9bd36b') + thin(x + 40 - d + 26, 320, x + 40 + d - 22, 320, '#fff', 4)
b += T(130, 150, 'start', 's') + arrow(130, 160, 130, 215) + T(670, 150, 'look', 's') + arrow(670, 160, 670, 215) + T(400, 480, 'the bond gets longer each frame', 's') + T(400, 520, '(femtoseconds apart)', 's')
put(U1, 'expl.14', b)

# ---------- keys and kingdoms ----------
UC = 'sci.classification.keys-and-kingdoms.L5'
def tnode(x, y, r=7, f=INK): return dot(x, y, r, f)
def tbranch(pts, col=INK, w=6): return wl(pts, col, w)
b = title('A ribosome reads a thread') + path('M180,200 Q180,120 290,120 Q400,120 400,200 L400,285 L180,285Z', '#c9a0dc') + path('M210,315 L370,315 Q370,385 290,385 Q210,385 210,315Z', '#e2c4ee') + wl([(60, 300), (200, 300), (290, 300), (400, 300), (560, 300)], RED, 8) + T(120, 270, 'thread', 's') + T(290, 170, 'big part', 's') + T(290, 430, 'small part', 's')
b += ''.join(circ(440 + k * 44, 180 + (k % 2) * 6, 19, [YEL, ORG, BLUE, GREEN, PINK][k]) for k in range(5)) + T(580, 130, 'chain of beads grows', 's') + T(400, 540, 'the cell builds a protein', 's')
put(UC, 'term.15', b)
b = title('A clade is a whole branch') + tbranch([(100, 300), (240, 300)]) + tbranch([(240, 180), (240, 420)]) + tbranch([(240, 180), (420, 180)]) + tbranch([(240, 420), (420, 420)])
b += tbranch([(420, 180), (420, 100)]) + tbranch([(420, 180), (420, 260)]) + tbranch([(420, 420), (420, 360)]) + tbranch([(420, 420), (420, 500)])
b += '<rect x="400" y="70" width="330" height="220" rx="20" fill="#7ab648" opacity=".35"/>'
for x, y in ((420, 100), (420, 260)): b += tbranch([(x, y), (640, y)], INK) + tnode(650, y, 9)
for x, y in ((420, 360), (420, 500)): b += tbranch([(x, y), (640, y)], INK) + tnode(650, y, 9)
b += tbranch([(540, 100), (540, 140)]) + tbranch([(540, 140), (680, 140)]) + tnode(690, 140, 9) + T(560, 320, 'one clade: the fork', 's') + T(560, 345, 'and every tip on it', 's').replace('560', '560')
put(UC, 'term.18', b)
b = title('Two bacteria swap a loop of DNA') + el(230, 300, 100, 50, '#9bd36b') + el(570, 300, 100, 50, '#9bd36b') + path('M325,290 H475 V312 H325Z', '#cfeab0')
b += f'<path d="M180,300 a30,22 0 1 0 60,0" fill="none" stroke="{RED}" stroke-width="6"/>' + f'<path d="M420,300 q30,-24 60,0 q30,24 60,0" fill="none" stroke="{RED}" stroke-width="6"/>' + T(400, 260, 'tube', 's') + T(230, 400, 'donor', 's') + T(570, 400, 'receiver', 's') + T(400, 500, 'a small loop of DNA passes through the tube', 's')
put(UC, 'term.19', b)
b = title('A salt pan and its tiny cells') + rect(40, 330, 400, 200, '#cfe9f2', 4) + ''.join(path(f'M{x},{y} l30,-40 l30,40Z', WHITE) for x, y in ((90, 400), (170, 430), (260, 395), (340, 430), (130, 490), (240, 500), (330, 490))) + T(240, 290, 'pink salt pan', 's')
b += circ(590, 230, 130, '#fff') + ''.join(path(f'M{590+dx-12},{230+dy-12} h24 v24 h-24Z', PINK) for dx, dy in ((-60, -40), (30, -60), (60, 20), (-30, 50))) + ''.join(el(590 + dx, 230 + dy, 24, 10, '#e8789c', r) for dx, dy, r in ((-60, 30, 20), (20, 0, -30), (-10, -70, 60))) + thin(420, 350, 520, 290, INK, 3) + T(590, 400, 'magnified: square and rod cells', 's')
put(UC, 'expl.6', b)
b = title('Tree with a web of side threads') + tbranch([(100, 300), (260, 300)]) + tbranch([(260, 150), (260, 450)]) + tbranch([(260, 150), (700, 150)]) + tbranch([(260, 450), (700, 450)]) + tbranch([(260, 300), (700, 300)], INK, 6)
for x in (360, 470, 580): b += thin(x, 150, x + 30, 300, '#7a8', 3) + thin(x + 30, 300, x, 450, '#7a8', 3)
b += tbranch([(420, 450), (420, 360)], RED, 8) + wl([(300, 440), (420, 300), (540, 170)], BLUE, 8) + T(730, 150, 'eukaryotes', 's', 'start').replace('730', '620').replace('150', '125') + T(560, 480, 'bacteria', 's') + T(530, 330, 'archaea', 's')
put(UC, 'expl.9', b)
b = title('Viruses join many branches') + tbranch([(120, 480), (120, 300)]) + tbranch([(120, 300), (120, 180), (250, 180)]) + tbranch([(120, 300), (250, 300)]) + tbranch([(120, 480), (250, 480)]) + tbranch([(250, 180), (330, 120)]) + tbranch([(250, 180), (330, 230)]) + tbranch([(250, 300), (330, 300)]) + ''.join(tnode(x, y, 7) for x, y in ((330, 120), (330, 230), (330, 300), (330, 430), (330, 520))) + tbranch([(250, 480), (330, 430), ]) + tbranch([(250, 480), (330, 520)])
vs = ((520, 120), (620, 230), (680, 330), (590, 450), (460, 540))
for (vx, vy), (tx, ty) in zip(vs, ((330, 120), (330, 230), (330, 300), (330, 430), (330, 520))): b += dashed([(vx - 20, vy), (tx + 8, ty)], GREY, 3)
for vx, vy in vs: b += circ(vx, vy, 22, '#e8789c') + ''.join(thin(vx + math.cos(a) * 22, vy + math.sin(a) * 22, vx + math.cos(a) * 32, vy + math.sin(a) * 32, INK, 3) for a in [k * math.pi / 4 for k in range(8)])
b += T(120, 530, 'tree of life', 's', 'start').replace('x="120"', 'x="60"') + T(620, 110, 'viruses', 's')
put(UC, 'expl.11', b)
b = f'<rect width="800" height="600" fill="#d9b88a"/>'
b += g(sheet(0, 0, 300, 380), 130, 100, 1, -4) + pencil(480, 330, -18, 1)
put(UC, 'flow.a5', b.replace('<rect width="800" height="600" fill="#d9b88a"/>', '') + T(280, 500, 'large sheet of paper', 's') + T(560, 440, 'pencil', 's'), '#d9b88a')

# ---------- seasons ----------
US = 'sci.day-night-seasons.seasons.L5'
def earth(x, y, r, tilt=0, axis=True, lab=None):
    b = f'<g transform="translate({x} {y}) rotate({tilt})">' + circ(0, 0, r, '#4aa3df') + path(f'M{-r*.5},{-r*.5} q{r*.3},-{r*.3} {r*.6},{r*.1} q-{r*.1},{r*.5} -{r*.4},{r*.5}Z', GREEN, 3) + path(f'M{r*.2},{r*.1} q{r*.4},0 {r*.4},{r*.4} q-{r*.3},{r*.2} -{r*.5},-{r*.1}Z', GREEN, 3)
    if axis: b += thin(0, -r * 1.35, 0, r * 1.35, INK, 4)
    return b + '</g>'
b = title('A top spins on its axis') + ground(470, '#d9b88a') + path('M400,150 L400,430', 'none', 8, BROWN) + path('M320,300 L480,300 L400,440Z', RED) + path('M312,300 H488', 'none', 8, ORG) + thin(400, 440, 400, 460, INK, 6) + path('M300,260 A110,36 0 1 1 500,260', 'none', 5, None, 'marker-end="url(#a)"') + T(400, 540, 'spinning round its own axis', 's')
put(US, 'term.0', b)
b = title('One trip round the Sun') + sun(400, 300, 50) + f'<ellipse cx="400" cy="300" rx="260" ry="210" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + earth(660, 300, 30, 0, False) + path('M650,500 A280,225 0 0 1 250,505', 'none', 5, None, 'marker-end="url(#a)"') + T(400, 585, 'one full trip = one year', 's')
put(US, 'term.1', b)
b = sun(400, 300, 50) + f'<ellipse cx="400" cy="300" rx="270" ry="260" fill="none" stroke="{INK}" stroke-width="5"/>' + earth(670, 300, 30, 0, False) + T(400, 590, 'thin, almost a circle', 's')
put(US, 'term.2', b)
b = circ(400, 310, 170, BLUE) + path('M300,230 q50,-40 110,-10 q-10,60 -70,50 q-40,-10 -40,-40Z', GREEN, 3) + path('M420,340 q60,-10 80,40 q-30,60 -80,30Z', GREEN, 3) + thin(400, 100, 400, 520, INK, 6) + T(400, 85, 'North Pole', 't') + T(400, 560, 'South Pole', 't')
put(US, 'term.3', b)
b = title('The axis is tilted 23.5 degrees') + earth(210, 320, 110, 0, True) + T(210, 120, 'straight up', 's') + earth(570, 320, 110, 23.5, True) + T(570, 120, 'tilted', 's') + thin(570, 120 + 20, 570, 160, INK, 0)
b += dashed([(570, 150), (570, 495)], GREY, 3) + f'<path d="M570,230 A90,90 0 0 1 603,247" fill="none" stroke="{RED}" stroke-width="6"/>' + T(640, 235, '23.5°', 't') + T(400, 570, 'real Earth: always leaning the same way', 's')
put(US, 'term.4', b.replace(thin(570, 140, 570, 160, INK, 0), ''))
put(US, 'term.5', title('Circle and oval') + circ(200, 310, 130, '#bfe3f5') + el(580, 310, 190, 110, '#f6d8a0') + T(200, 500, 'circle', 't') + T(580, 500, 'ellipse: a stretched circle', 't').replace('ellipse: a stretched circle', 'ellipse'))
def orbit_pic(near, lab):
    d = 150 if near else 310
    b = title(lab[0]) + sun(130, 300, 50) + earth(130 + 80 + d + 30, 300, 30, 0, False) + arrow(200 + 0, 400, 200 + d + 20, 400) + T(120 + d // 2 + 100, 440, lab[1], 's')
    return b + T(400, 540, 'the difference is much exaggerated', 's')
put(US, 'term.6', orbit_pic(True, ('Nearest the Sun: January', 'short')))
put(US, 'term.7', orbit_pic(False, ('Farthest from the Sun: July', 'longer')))
b = title('Leaning to the Sun, leaning away') + sun(400, 300, 46) + earth(130, 310, 70, 23.5, True) + earth(670, 310, 70, 23.5, True) + T(170, 460, 'north leans toward the Sun', 's') + T(650, 460, 'north leans away', 's') + T(400, 540, 'the tilt keeps its direction all year', 's')
put(US, 'term.9', b)
b = title('Day and night meet at the poles') + sun(110, 300, 50)
b += circ(480, 300, 170, '#26304a') + f'<path d="M480,130 A170,170 0 0 0 480,470Z" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>' + thin(480, 100, 480, 500, INK, 5) + T(400, 100, 'North Pole', 's').replace('x="400"', 'x="540"') + T(540, 535, 'South Pole', 's') + T(400, 300, 'day', 't') + T(560, 300, 'night', 't').replace('class="t"', 'class="t" fill="#fff"')
put(US, 'term.10', b.replace('<text class="t" fill="#fff"', '<text class="t" style="fill:#fff;stroke:#26304a"'))
b = title('No shadow at noon') + ground(430, '#d9d3c4') + sun(400, 110, 40) + thin(400, 190, 400, 300, YEL, 6) + path('M360,290 L440,290 L430,420 L370,420Z', STEEL) + path('M370,420 A30,10 0 0 0 430,420', STEEL) + T(400, 500, 'steel tumbler on a terrace', 's') + T(400, 540, 'sunlight straight from above', 's')
put(US, 'term.14', b)
b = title('The noon Sun at three heights') + thin(60, 470, 740, 470, INK, 5) + ''.join(sun(x, y, 22) for x, y in ((170, 190), (400, 120), (630, 330))) + T(170, 270, 'high', 's') + T(400, 195, 'highest', 's') + T(630, 405, 'low', 's') + arrow(250, 420, 250, 340) + arrow(540, 340, 540, 420) + T(250, 520, 'going up', 's') + T(540, 520, 'going down', 's')
put(US, 'term.15', b)
b = title('Six seasons, six little pictures') + circ(400, 330, 230, '#fff')
labs = ('vasant', 'grishma', 'varsha', 'sharad', 'hemanta', 'shishira')
labs = ('spring', 'hot', 'rain', 'clear', 'mist', 'dew')
for k in range(6):
    a = k * 60 - 60; x, y = pol(400, 330, 150, a + 30)
    xe, ye = pol(400, 330, 230, a); b += thin(400, 330, xe, ye, INK, 3)
    ic = ''
    if k == 0: ic = circ(x, y, 14, PINK) + thin(x, y + 14, x, y + 50, DG, 4)
    if k == 1: ic = sun(x, y, 18)
    if k == 2: ic = el(x, y - 6, 30, 16, STEEL) + ''.join(thin(x - 14 + j * 14, y + 14, x - 20 + j * 14, y + 34, BLUE, 4) for j in range(3))
    if k == 3: ic = moon(x, y, 22)
    if k == 4: ic = ''.join(wl(sine(x - 30, y - 12 + j * 14, 60, 4, 30), '#a9b4c0', 4) for j in range(3))
    if k == 5: ic = leafshape(x, y - 10, .3, 0) + ''.join(circ(x - 8 + j * 12, y + 14, 4, SKY) for j in range(3))
    b += ic
    x2, y2 = pol(400, 330, 255, a + 30); b += T(round(x2), round(y2) + 6, labs[k], 's')
put(US, 'term.16', b.replace('<circle class="o" cx="400" cy="330" r="230" fill="#fff"/>', '<circle class="o" cx="400" cy="330" r="230" fill="#fff"/>'))
b = title('The axis wobbles in a circle') + ground(480, '#d9b88a') + path('M400,150 L420,200', 'none') + g(path('M-80,0 L80,0 L0,150Z', RED) + path('M0,0 V-130', 'none', 8, BROWN), 400, 330, 1, 14) + f'<ellipse cx="450" cy="190" rx="70" ry="18" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>' + T(400, 540, 'the top end of the axis draws a slow circle', 's')
put(US, 'term.18', b)
b = title('February: the 29th is a leap day') + rect(190, 110, 420, 400, WHITE, 14) + rect(190, 110, 420, 70, RED, 14) + T(400, 160, 'February', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#e8593b"')
for k in range(29):
    r, c = k // 7, k % 7; x, y = 232 + c * 56, 220 + r * 58
    if k == 28: b += circ(x, y - 6, 24, YEL) + T(x, y + 2, '29', 's')
    else: b += T(x, y + 2, str(k + 1), 's')
put(US, 'term.19', b)

# ---------- time zones ----------
UT = 'sci.day-night-seasons.time-zones.L5'
b = title('At the North Pole every way is south') + circ(400, 330, 230, '#e6f4fa') + ''.join(arrow(*(pol(400, 330, 50, a) + pol(400, 330, 200, a))) for a in range(0, 360, 45)) + path('M400,330 V250', 'none', 6, BROWN) + path('M400,255 h50 l-10,16 l10,16 h-50Z', RED) + T(400, 570, 'every direction away from the flag is south', 's')
put(UT, 'term.2', b)
b = title('Flag on flat ice') + rect(-10, 380, 820, 240, '#eaf6fc', 0) + thin(0, 380, 800, 380, INK, 4) + ''.join(thin(60 + k * 90, 470 + (k % 2) * 40, 110 + k * 90, 470 + (k % 2) * 40, '#bcd', 4) for k in range(8)) + path('M400,390 V220', 'none', 6, BROWN) + path('M400,225 h70 l-14,22 l14,22 h-70Z', RED) + T(400, 560, 'ice for as far as you can see', 's')
put(UT, 'term.3', b)
b = title('A star above the pole') + earth(400, 390, 100, 0, True) + thin(400, 200, 400, 120, GREY, 3) + ''.join(thin(400 + math.cos(a) * 18, 120 + math.sin(a) * 18, 400 + math.cos(a) * 38, 120 + math.sin(a) * 38, YEL, 5) for a in [k * math.pi / 4 for k in range(8)]) + poly([(400, 96), (410, 116), (432, 118), (415, 132), (420, 154), (400, 142), (380, 154), (385, 132), (368, 118), (390, 116)], YEL) + T(400, 575, 'Pole Star: almost straight above the axis', 's')
put(UT, 'term.15', b)
b = title('The horizon') + rect(-10, 340, 820, 270, '#4aa3df', 0) + thin(0, 340, 800, 340, INK, 5) + ''.join(wl(sine(40 + (k % 3) * 250, 400 + k * 40, 160, 6, 50), '#8fcff2', 4) for k in range(5)) + path('M300,420 L520,420 L480,480 L340,480Z', RED) + thin(410, 420, 410, 300, INK, 5) + poly([(412, 305), (412, 395), (480, 395)], WHITE) + sun(650, 160, 30) + T(130, 330, 'where sky meets water', 's', 'start').replace('330', '320')
put(UT, 'term.17', b)
b = title('An observatory dome with a slit') + ground(480, '#c9b17a') + rect(250, 330, 300, 150, '#e6e8ee', 6) + path('M250,330 A150,150 0 0 1 550,330Z', '#cfd3da') + path('M385,195 L415,195 L430,330 L370,330Z', '#26304a') + ''.join(circ(x, y, 3, '#fff') for x, y in ((395, 230), (405, 270), (400, 300))) + T(400, 540, 'the slit opens to the stars', 's')
put(UT, 'term.24', b)
b = title('A degree has 60 minutes') + path('M150,500 L650,500 A500,500 0 0 0 600.0,285Z', '#f6d8a0').replace('A500,500 0 0 0 600.0,285', 'A500,500 0 0 0 624,349') + ''.join(thin(*[150 + 500 * math.cos(math.radians(a)), 500 - 500 * math.sin(math.radians(a))][:2], 150 + 470 * math.cos(math.radians(a)), 500 - 470 * math.sin(math.radians(a)), INK, 2) for a in [k * .4 for k in range(0)]) + T(400, 560, 'cut one degree into 60 tiny parts', 's')
b = title('A degree has 60 minutes') + path('M100,480 L700,480 L700,380Z', '#f6d8a0') + ''.join(thin(700 - 40 * 0 - 0, 480 - j * 100 / 6, 700 - 70, 480 - j * 100 / 6 + 0, INK, 2) for j in range(0)) + ''.join(thin(700, 480 - j * 100 / 10, 660, 480 - j * 100 / 10 + 0, INK, 2) for j in range(0))
b += T(400, 540, 'cut a degree into 60 tiny parts', 's') + '<g>' + path('M100,300 L700,300 L700,300Z', 'none') + '</g>'
b = title('A degree is cut into 60 minutes') + path('M120,420 L680,420 A560,560 0 0 0 671,368Z', '#f6d8a0') + ''.join(thin(120 + 560 * math.cos(math.radians(j * 1 / 60 * 3)), 420 - 560 * math.sin(math.radians(j * 3 / 60)), 120 + 520 * math.cos(math.radians(j * 3 / 60)), 420 - 520 * math.sin(math.radians(j * 3 / 60)), INK, 1.5) for j in range(61))
b += circ(120, 420, 6, INK) + T(400, 330, '1 degree', 't') + T(400, 365, '= 60 minutes of arc', 's') + T(400, 520, 'the same word “minute”, for angle', 's')
put(UT, 'term.27', b)
b = title('Shortest shadow at midday') + ground(450, '#d9d3c4') + sun(400, 110, 40) + thin(400, 160, 400, 270, YEL, 5) + rect(388, 260, 24, 190, BROWN, 2) + wl([(412, 449), (440, 449)], '#5a5a6a', 8) + T(400, 500, 'pole: shortest shadow of the day', 's')
put(UT, 'term.29', b)
b = title('A sundial in a town square') + ground(470, '#d9d3c4') + path('M290,470 L310,420 H490 L510,470Z', '#d8cdb5') + path('M310,420 H490 L480,380 H320Z', '#e9dfc8') + circ(400, 400, 70, '#e9dfc8').replace('<circle', '<ellipse').replace('r="70"', 'rx="70" ry="18"') + poly([(400, 400), (400, 330), (470, 400)], '#c9a46a') + sun(630, 120, 38) + wl([(470, 400), (540, 405)], GREY, 6) + T(400, 540, 'the shadow of the tilted edge tells the hour', 's')
put(UT, 'term.30', b)
b = title('A wire along railway poles') + thin(0, 450, 800, 450, INK, 8) + ''.join(thin(0, 450 + 10, 800, 450 + 10, '#999', 4) for _ in range(0)) + ''.join(rect(x - 8, 180, 16, 280, BROWN, 2) + rect(x - 40, 190, 80, 10, BROWN, 2) for x in (130, 400, 670)) + path('M130,195 Q265,240 400,195 Q535,240 670,195', 'none', 4) + T(400, 540, 'one wire carried the time along the line', 's')
put(UT, 'term.32', b)
b = title('A clock with a swinging weight') + rect(280, 70, 240, 330, BROWN, 18) + clock(400, 190, 84, 10, 10) + rect(360, 310, 80, 70, '#e8c98a', 6) + thin(400, 400, 400, 450, INK, 5) + circ(400, 500, 38, '#c8a24c') + T(400, 564, 'pendulum', 's').replace('564', '580')
put(UT, 'term.33', b)
b = title('The date line zigzags down the Pacific') + rect(0, 80, 800, 520, '#4aa3df', 0) + path('M420,80 L400,170 L450,250 L400,330 L430,420 L370,520 L400,600', 'none', 8, YEL) + T(250, 330, 'Monday', 't') + T(580, 330, 'Tuesday', 't') + T(400, 570, 'the date line', 's').replace('x="400"', 'x="560"')
put(UT, 'term.37', b)
b = title('A compass beside a magnet') + rect(240, 410, 320, 70, WHITE, 6) + rect(240, 410, 160, 70, RED, 6) + rect(400, 410, 160, 70, BLUE, 6) + T(320, 456, 'N', 't') + T(480, 456, 'S', 't') + ''.join(path(f'M{x},{y} Q400,{y-90} {800-x},{y}', 'none', 3, '#8a8') .replace('class="o"', 'class="o" opacity=".6"') for x, y in ((250, 400), (270, 400), (300, 395))) + circ(400, 220, 80, WHITE) + poly([(400, 150), (385, 220), (415, 220)], RED) + poly([(400, 290), (385, 220), (415, 220)], BLUE) + T(400, 540, 'the needle lines up with the field', 's')
put(UT, 'term.44', b)
b = title('A coral print in rock') + path('M120,470 Q110,300 220,180 Q400,110 590,190 Q710,300 680,470Z', '#a89f91') + ''.join(f'<ellipse cx="400" cy="320" rx="{rx}" ry="{rx*.8}" fill="none" stroke="#6f675a" stroke-width="4"/>' for rx in (30, 70, 110)) + ''.join(thin(400 + math.cos(math.radians(a)) * 20, 320 + math.sin(math.radians(a)) * 16, 400 + math.cos(math.radians(a)) * 110, 320 + math.sin(math.radians(a)) * 88, '#6f675a', 3) for a in range(0, 360, 30)) + T(400, 540, 'a fossil coral', 's')
put(UT, 'term.47', b)

# ---------- flat-lay objects ----------
TABLE = '#d9b88a'
def jar(x, y, s=1, fill='#eef8fc', inside=''):
    return g(f'<rect class="o" x="-60" y="-70" width="120" height="140" rx="16" fill="{fill}"/>' + inside + f'<rect class="o" x="-64" y="-92" width="128" height="26" rx="6" fill="#c9a46a"/>', x, y, s)
def bottle(x, y, s=1, rot=0):
    return g('<path class="o" d="M-34,-100 L34,-100 L34,-60 Q52,-40 52,-10 L52,100 Q52,114 38,114 L-38,114 Q-52,114 -52,100 L-52,-10 Q-52,-40 -34,-60Z" fill="#e4f4fa" opacity=".9"/><rect class="o" x="-22" y="-120" width="44" height="22" rx="4" fill="#4aa3df"/>', x, y, s, rot)
def leaf_dry(x, y, rot=0, f='#b5651d', s=1): return g(f'<path class="o" d="M-30,0 Q0,-24 34,0 Q0,24 -30,0Z" fill="{f}"/><path d="M-30,0 L34,0" stroke="{INK}" stroke-width="2"/>', x, y, s, rot)
def dry_heap(x, y, n=7): return ''.join(leaf_dry(x + (k * 23) % 90 - 40, y + (k * 17) % 40 - 20, (k * 47) % 180, ['#b5651d', '#d4943a', '#8a5a2b'][k % 3]) for k in range(n))
def peel(x, y, rot=0, f='#f2a516'): return g(f'<path class="o" d="M-30,0 Q-10,-30 10,-8 Q30,12 38,-14" fill="none" style="stroke-width:12;stroke:{INK}"/><path d="M-30,0 Q-10,-30 10,-8 Q30,12 38,-14" fill="none" stroke="{f}" stroke-width="6" stroke-linecap="round"/>', x, y, 1, rot)
def peel_heap(x, y): return ''.join(peel(x + (k * 31) % 100 - 50, y + (k * 19) % 50 - 25, (k * 55) % 180, ['#f2a516', '#7ab648', '#e8593b', '#c4a14a'][k % 4]) for k in range(8))
def tea_leaves(x, y): return ''.join(el(x + (k * 13) % 50 - 25, y + (k * 11) % 24 - 12, 8, 4, '#6b4a2b', (k * 40) % 180) for k in range(10))
def paper_cup(x, y, s=1): return g('<path class="o" d="M-34,-40 L34,-40 L26,40 L-26,40Z" fill="#fff"/><path d="M-32,-14 L32,-14" stroke="#e8593b" stroke-width="8"/>', x, y, s)
def soil_cup(x, y): return g('<path class="o" d="M-40,-10 L40,-10 L32,50 L-32,50Z" fill="#c25b3a"/><path class="o" d="M-44,-34 Q0,-62 44,-34 L40,-10 L-40,-10Z" fill="#6b4a2b"/>', x, y)
def cloth(x, y, rot=0): return g('<rect class="o" x="-50" y="-34" width="100" height="68" fill="#e8b5c4"/>' + ''.join(thin(-50 + k * 20, -34, -50 + k * 20, 34, '#d58ea2', 2) for k in range(1, 5)), x, y, 1, rot)
def band(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="none" stroke="#e8593b" stroke-width="7"/>'
def ruler(x, y, L=300, rot=0): return g(f'<rect class="o" x="0" y="-16" width="{L}" height="32" fill="#f4d56a"/>' + ''.join(thin(k * 15, -16, k * 15, -16 + (14 if k % 5 == 0 else 8), INK, 2) for k in range(L // 15 + 1)), x, y, 1, rot)
def plant_pot(x, y, s=1): return g('<path class="o" d="M-34,0 L34,0 L26,50 L-26,50Z" fill="#c25b3a"/>' + path('M0,0 V-60', 'none', 5, DG) + leafshape(-22, -60, .3, -30) + leafshape(22, -70, .3, 30) + leafshape(0, -95, .28, 90), x, y, s)
def cutting(x, y): return g(path('M0,60 V-50', 'none', 5, DG) + leafshape(-24, -30, .28, -30) + leafshape(24, -45, .28, 30) + leafshape(0, -75, .25, 90) + thin(0, 60, -10, 90, '#c9a46a', 3) + thin(0, 60, 10, 90, '#c9a46a', 3), x, y)
def pebbles(x, y): return ''.join(el(x + (k * 27) % 90, y + (k * 13) % 26, 12, 8, ['#aaa', '#bbb', '#999'][k % 3], (k * 30) % 90) for k in range(6))
def cal_page(x, y, s=1): return g(rect(0, 0, 200, 180, WHITE, 8) + rect(0, 0, 200, 40, RED, 8) + ''.join(circ(24 + (k % 6) * 30, 70 + (k // 6) * 30, 3, GREY) for k in range(18)) + ''.join(dot(24 + (k % 6) * 30, 70 + (k // 6) * 30, 5, '#9aa') for k in range(18)), x, y, s)
def newspaper(x, y, rot=0): return g('<rect class="o" x="-90" y="-60" width="180" height="120" fill="#f2efe6"/>' + ''.join(thin(-76, -34 + k * 16, 76, -34 + k * 16, '#8a8a8a', 3) for k in range(6)) + rect(-76, -52, 60, 12, '#555', 0), x, y, 1, rot)
def tumbler(x, y, s=1): return g('<path class="o" d="M-30,-50 L30,-50 L24,50 L-24,50Z" fill="#c9ced8"/>', x, y, s)
def lab(x, y, s): return T(x, y, s, 's')

UB = 'sci.ecology.biodiversity.L5'
put(UB, 'flow.a5', g(sheet(0, 0, 300, 380), 130, 90, 1, -4) + pencil(480, 330, -18, 1) + lab(280, 520, 'big sheet of paper') + lab(570, 420, 'pencil'), TABLE)
put(US, 'flow.a2', g(sheet(0, 0, 220, 300), 50, 100, 1, -3) + ''.join(thin(70, 150 + k * 28, 240, 150 + k * 28, '#7aa', 3) for k in range(3)) + lab(160, 60, 'cities and dates') + cal_page(330, 110) + lab(430, 330, 'calendar') + g(sheet(0, 0, 170, 110), 330, 400, 1, 5) + pencil(520, 440, -10, .9) + lab(420, 560, 'paper and pencil')
    + rect(590, 330, 190, 230, '#f2eadb', 6) + sun(690, 260, 24) + tumbler(690, 430, 1.1) + lab(690, 590, 'tumbler in sun'), TABLE)
UE = 'sci.ecology.cycles-and-decomposers.L5'
put(UE, 'flow.e1', bottle(130, 300, 1.3) + bottle(260, 320, 1.1) + lab(190, 500, 'clear bottles') + dry_heap(430, 190, 8) + lab(430, 250, 'dry leaves (brown)') + peel_heap(440, 340) + tea_leaves(520, 360) + lab(480, 430, 'peels, tea (green)') + soil_cup(640, 190) + lab(640, 270, 'soil') + cloth(700, 330, 6) + band(690, 410) + band(740, 410) + lab(700, 450, 'cloth, bands') + ruler(380, 520, 300, 0) + lab(530, 565, 'ruler'), TABLE)
put(UE, 'flow.a1', peel_heap(220, 240) + tea_leaves(200, 340) + lab(210, 400, "today's peels") + dry_heap(580, 220, 9) + lab(580, 290, 'dry fallen leaves') + newspaper(560, 410, -4) + lab(560, 500, 'old newspaper'), TABLE)
put(UE, 'flow.a4', circ(180, 280, 50, YEL) + lab(180, 380, 'small ball') + ''.join(g('<rect class="o" x="0" y="0" width="90" height="56" fill="#fff"/><path d="M12,22 H78 M12,38 H60" stroke="#9aa" stroke-width="3"/>', 340 + (k % 2) * 110, 160 + (k // 2) * 80, 1, (k * 7) % 12 - 6) for k in range(4)) + lab(420, 360, 'slips of paper') + paper_cup(190, 470, 1.3) + paper_cup(280, 470, 1.3) + tumbler(420, 470, 1) + tumbler(500, 470, 1) + lab(350, 565, 'cups or tumblers'), TABLE)
put(UE, 'flow.p1', jar(190, 280, 1.8, '#eef8fc') + lab(190, 450, 'glass jar and lid') + pebbles(380, 190) + lab(430, 240, 'pebbles') + soil_cup(580, 190) + lab(580, 270, 'soil') + cutting(480, 400) + lab(480, 500, 'money plant cutting') + dry_heap(660, 400, 6) + lab(660, 460, 'dry leaves'), TABLE)

# ---------- cycles and decomposers ----------
b = title('Burnt toast is carbon')
b += circ(400, 320, 190, WHITE).replace('<circle', '<ellipse').replace('r="190"', 'rx="230" ry="130"') + path('M270,330 Q270,240 340,240 Q400,215 460,240 Q530,240 530,330 L520,380 L280,380Z', '#e6bf7a') + path('M270,330 Q270,240 340,240 Q380,225 400,232 L350,300 L300,380 L280,380Z', '#2a2018') + path('M520,380 L280,380', 'none', 4) + T(400, 520, 'the black part is carbon', 's')
put(UE, 'term.1', b)
b = title('Air is full of nitrogen pairs')
b += rect(60, 280, 250, 200, '#e8f0f5', 4) + path('M80,330 H290 L270,470 H100Z', '#e8c040') + T(185, 515, 'toor dal', 's') + rect(380, 100, 360, 440, '#d8ecf8', 12)
for k in range(10):
    x, y = 410 + (k * 83) % 300, 140 + (k * 61) % 340; b += circ(x, y, 12, '#9bb7ff') + circ(x + 22, y, 12, '#9bb7ff') + thin(x + 10, y, x + 14, y, INK, 3)
b += T(560, 520, 'N2 pairs in the sky', 's').replace('520', '575')
put(UE, 'term.3', b)
b = title('Round and round')
b += f'<circle cx="400" cy="330" r="170" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 8"/>'
for (x, y, n) in ((400, 160, 'cloud'), (570, 330, 'leaf'), (400, 500, 'goat'), (230, 330, 'soil')):
    b += circ(x, y, 52, '#fff')
    if n == 'cloud': b += el(x, y + 4, 34, 16, STEEL) + circ(x - 10, y - 8, 14, STEEL) + circ(x + 10, y - 12, 16, STEEL)
    if n == 'leaf': b += leafshape(x, y, .35, -25)
    if n == 'goat': b += el(x, y + 4, 28, 14, '#e8dcc8') + circ(x + 26, y - 8, 10, '#e8dcc8') + thin(x - 16, y + 14, x - 16, y + 32, INK, 4) + thin(x + 14, y + 14, x + 14, y + 32, INK, 4) + thin(x + 24, y - 18, x + 20, y - 30, INK, 4)
    if n == 'soil': b += path(f'M{x-36},{y+20} Q{x},{y-30} {x+36},{y+20}Z', '#6b4a2b')
    b += {'cloud': T(x, y - 66, n, 's'), 'leaf': T(x + 66, y + 6, n, 's', 'start'), 'goat': T(x, y + 82, n, 's'), 'soil': T(x - 66, y + 6, n, 's', 'end')}[n]
for a0 in (45, 135, 225, 315):
    x1, y1 = pol(400, 330, 170, a0 - 22); x2, y2 = pol(400, 330, 170, a0 + 22); b += f'<path class="o n" d="M{x1:.0f},{y1:.0f} A170,170 0 0 1 {x2:.0f},{y2:.0f}" marker-end="url(#a)"/>'
put(UE, 'term.4', b)
b = title('Coal lies deep under green fields') + rect(0, 120, 800, 100, '#8fd06a', 0) + rect(0, 220, 800, 120, '#a9794a', 0) + path('M-10,340 H810 V420 H-10Z', '#6b4a2b') + path('M120,420 Q400,390 680,430 L690,490 Q400,520 110,490Z', '#2a2f35') + rect(0, 490, 800, 120, '#7a6a5a', 0) + T(400, 175, 'fields', 's') + T(400, 460, 'coal', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#2a2f35"') + T(400, 570, 'old plant remains, deep underground', 's').replace('old plant remains, deep underground', 'made from ancient plants')
put(UE, 'term.5', b)
b = title('Air to plant') + rect(80, 220, 220, 150, SKY, 14) + T(190, 308, 'Air', 't') + rect(500, 220, 220, 150, '#b8e08a', 14) + T(610, 308, 'Plant', 't') + arrow(310, 295, 490, 295) + T(400, 260, 'carbon', 's') + T(400, 440, 'one-way, in this picture', 's').replace('one-way, in this picture', 'carbon moves from air into plants')
put(UE, 'term.6', b)
b = title('A curry leaf plant breathes') + sun(130, 130, 36) + plant_pot(400, 380, 2.2) + arrow(220, 400, 330, 290) + T(190, 470, 'CO2 in', 's').replace('190', '170') + arrow(480, 220, 600, 150) + T(650, 130, 'O2 out', 's').replace('650', '660')
put(UE, 'term.7', b)
b = title('Protein-rich foods') + circ(220, 350, 130, WHITE).replace('<circle', '<ellipse').replace('r="130"', 'rx="150" ry="90"') + path('M110,320 H330 L310,380 Q220,420 130,380Z', '#e8c040') + T(220, 470, 'dal', 's') + path('M390,250 H470 L462,430 H398Z', '#f7f3e8') + T(430, 470, 'milk', 's') + el(560, 330, 44, 56, '#fff') + circ(560, 330, 22, '#f2b705') + T(560, 470, 'egg', 's') + ''.join(el(650 + (k * 17) % 80, 380 - (k * 31) % 60, 14, 10, '#d9a066', (k * 33) % 180) for k in range(8)) + T(690, 470, 'groundnuts', 's')
put(UE, 'term.10', b)
b = title('Round lumps on black gram roots') + ground(300, '#8a6540') + path('M400,60 V300', 'none', 7, DG) + leafshape(340, 120, .45, -30) + leafshape(460, 150, .45, 30) + path('M400,300 Q320,370 250,440 M400,300 Q420,400 410,500 M400,300 Q480,370 570,450', 'none', 5, '#e8d9b0')
for x, y in ((290, 390), (330, 360), (415, 420), (410, 470), (500, 370), (540, 420)): b += circ(x, y, 12, '#fff3d0')
b += arrow(120, 250, 120, 380) + T(120, 220, 'air (N2)', 's') + arrow(150, 400, 240, 420) + T(400, 560, 'nodules hold helpful bacteria', 's')
put(UE, 'term.11', b)
def pod(x, y, n, col, rot=0, s=1): return g(f'<path class="o" d="M-70,0 Q-70,-24 -40,-24 L40,-24 Q72,-24 72,0 Q72,24 40,24 L-40,24 Q-70,24 -70,0Z" fill="{col}"/>' + ''.join(circ(-45 + k * (90 / max(n - 1, 1)), 0, 10, '#f2e8b0') for k in range(n)), x, y, s, rot)
put(UE, 'term.12', title('Four kinds of pods') + pod(250, 170, 6, '#6cbf4a') + lab(250, 215, 'black gram') + pod(560, 170, 7, '#8fd06a') + lab(560, 215, 'green gram') + path('M170,330 Q170,300 210,300 Q270,300 270,340 Q270,380 210,380 Q170,380 170,330Z', '#d9a066') + lab(220, 430, 'groundnut') + g(path('M-100,0 Q0,-30 100,0 Q0,24 -100,0Z', '#a8d870') + ''.join(circ(-60 + k * 30, 0, 8, '#e8d9b0') for k in range(5)), 560, 340) + lab(560, 400, 'beans'))
b = title('Groundnut roots with nodules') + ground(260, '#8a6540') + path('M400,60 V260', 'none', 7, DG) + path('M400,260 Q330,340 260,410 M400,260 Q410,370 400,460 M400,260 Q480,330 560,400', 'none', 5, '#e8d9b0')
for x, y in ((290, 380), (330, 330), (404, 400), (520, 370)): b += circ(x, y, 13, '#fff3d0')
b += circ(560, 440, 50, '#fff3d0') + path('M560,440 m-50,0 a50,50 0 0 1 100,0Z', '#f4a6b8', 3) + T(700, 450, 'cut open: pink', 's') + T(400, 560, 'pink inside: the nodule is at work', 's')
put(UE, 'term.13', b.replace('M560,440 m-50,0 a50,50 0 0 1 100,0Z', 'M510,440 a50,50 0 0 1 100,0Z'))
b = title('Roots take up what is dissolved') + ground(150, '#8a6540') + path('M400,60 V150', 'none', 7, DG) + path('M400,150 Q400,300 400,430', 'none', 9, '#e8d9b0') + ''.join(thin(400, 200 + k * 50, 400 + s * 40, 215 + k * 50, '#e8d9b0', 3) for k in range(5) for s in (-1, 1))
for k in range(12): x, y = 150 + (k * 97) % 160 + (k % 2) * 330, 200 + (k * 53) % 250; b += dot(x, y, 7, BLUE) + f'<line class="o" x1="{x}" y1="{y}" x2="{x + (50 if x < 400 else -50)}" y2="{y + 8}" marker-end="url(#a)" style="stroke-width:2.5"/>'
b += T(180, 530, 'dissolved nitrate moves to the root', 's', 'start').replace('x="180"', 'x="150"')
put(UE, 'term.15', b)
b = title('A flooded paddy: bubbles from the mud') + rect(0, 140, 800, 150, '#bfe3f5', 0) + rect(0, 290, 800, 320, '#7a5a3a', 0) + ''.join(path(f'M{x},{y} V140', 'none', 4, '#6cbf4a') for x, y in ((120, 290), (200, 290), (300, 290), (420, 290), (520, 290), (640, 290))) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((160, 330, 7), (170, 270, 9), (340, 350, 6), (355, 300, 8), (365, 240, 10), (470, 340, 7), (480, 270, 9), (580, 330, 8), (600, 250, 11), (600, 190, 12))) + T(400, 100, 'air', 's').replace('100', '110') + T(400, 520, 'little air in the mud: gas bubbles rise', 's')
put(UE, 'term.16', b)
b = title('Two heaps') + rect(60, 160, 320, 300, '#f2efe6', 4) + dry_heap(220, 320, 12) + T(220, 500, 'dry leaves and paper', 's') + rect(420, 160, 320, 300, '#f2efe6', 4) + peel_heap(580, 290) + tea_leaves(580, 380) + T(580, 500, 'wet peels and tea leaves', 's')
put(UE, 'term.18', b)

# ---------- biodiversity ----------
def tree(x, y, s=1, f=DG): return g(rect(-12, -10, 24, 90, BROWN, 3) + circ(0, -40, 50, f) + circ(-34, -10, 36, f) + circ(34, -10, 36, f), x, y, s)
def elephant(x, y, s=1): return g(''.join(rect(a, 20, 22, 56, '#8f8f98', 5) for a in (-60, -28, 30, 60)) + el(0, 0, 88, 58, '#a3a3ad') + circ(92, -14, 38, '#a3a3ad') + path('M110,0 Q128,40 112,70', 'none', 18, '#a3a3ad') + el(80, -8, 20, 28, '#8f8f98') + dot(104, -24, 4) + path('M120,10 Q142,16 150,40', 'none', 6, '#f6f0dc'), x, y, s)
b = title('A national park gate') + ground(470, '#8fd06a') + tree(80, 380, 1.4) + tree(750, 390, 1.1) + rect(250, 300, 300, 100, '#8a6540', 6) + rect(250, 300, 300, 40, '#5a8a3a', 6).replace('fill="#5a8a3a"', 'fill="#3b7a2c"') + T(400, 365, 'National Park', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#6b4a2b"') + rect(280, 400, 16, 80, BROWN, 2) + rect(504, 400, 16, 80, BROWN, 2)
b += path('M590,470 V400 L640,360 L690,400 V470Z', '#c9a46a') + path('M586,404 L640,358 L694,404', 'none', 6, '#8a4a2a') + rect(626, 420, 28, 50, '#6b4a2b', 2) + T(640, 520, "guard's hut", 's').replace('640', '620') + T(400, 560, 'plants and animals protected here', 's')
b = b.replace(T(400, 365, 'National Park', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#6b4a2b"'), T(400, 355, 'National Park', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2a4a1a"'))
put(UB, 'term.12', b)
b = title('A thick forest: elephants and a river') + rect(0, 90, 800, 520, '#8fd06a', 0) + path('M-10,330 Q200,280 380,360 Q560,440 810,380 V470 Q560,520 380,450 Q200,380 -10,420Z', '#4aa3df') + ''.join(tree(x, y, s) for x, y, s in ((90, 200, 1), (260, 190, 1.1), (440, 195, .9), (610, 190, 1.1), (730, 210, 1), (170, 520, 1.1), (680, 520, 1.2))) + elephant(260, 330, .55) + elephant(500, 400, .6) + elephant(400, 330, .4) + T(400, 580, 'no houses, no fields', 's')
put(UB, 'term.13', b)
b = title('A sacred grove') + rect(0, 90, 800, 520, '#d8c27a', 0) + ''.join(thin(x, 380 + (k % 2) * 40, x + 30, 380 + (k % 2) * 40, '#a98f4a', 4) for k, x in enumerate(range(20, 780, 70))) + ''.join(thin(x, 530 + (k % 2) * 30, x + 30, 530 + (k % 2) * 30, '#a98f4a', 4) for k, x in enumerate(range(50, 780, 70)))
b += ''.join(tree(x, y, s, '#2f6f26') for x, y, s in ((420, 260, 1.2), (500, 250, 1.1), (580, 270, 1), (340, 270, 1.1), (460, 330, 1.1), (560, 340, 1), (390, 200, .9))) + rect(230, 400, 50, 50, '#b0a898', 4) + path('M225,400 H285 L255,375Z', '#8f8f98') + T(480, 500, 'a dense patch of old trees', 's') + T(120, 250, 'open fields', 's') + T(680, 150, 'open fields', 's') + T(255, 480, 'shrine', 's')
put(UB, 'term.18', b)

# ---------- rhythms of nature ----------
UR = 'sci.day-night-seasons.rhythms-of-nature.L5'
def bird(x, y, s=1, f='#6b4a2b'): return g(el(0, 0, 58, 36, f) + circ(56, -22, 24, f) + poly([(76, -24), (100, -18), (76, -12)], YEL) + dot(62, -28, 4) + path('M-50,0 L-110,24 L-100,-6Z', f) + thin(-8, 34, -8, 62, INK, 4) + thin(14, 34, 14, 62, INK, 4) + el(-4, -2, 30, 16, '#8a6540', 15), x, y, s)
def flower_w(x, y, s=1): return g(''.join(el(math.cos(a) * 30, math.sin(a) * 30, 26, 14, WHITE, math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + circ(0, 0, 14, YEL), x, y, s)
def eye(x, y, s=1): return g(f'<path class="o" d="M-90,0 Q0,-70 90,0 Q0,70 -90,0Z" fill="#fff"/>' + circ(0, 0, 36, '#6b8fc4') + circ(0, 0, 16, INK), x, y, s)
def notebook(x, y, w=240, h=300, rot=0): return g(f'<rect class="o" x="0" y="0" width="{w}" height="{h}" rx="8" fill="#fffdf4"/><rect x="0" y="0" width="30" height="{h}" fill="{BLUE}" opacity=".5"/>' + ''.join(thin(46, 40 + k * 30, w - 16, 40 + k * 30, '#bcd3e6', 2) for k in range((h - 50) // 30)), x, y, 1, rot)
put(UR, 'term.4', title('A myna in the morning sun') + sun(650, 130, 44) + ground(470, '#c9b17a') + path('M60,330 Q400,300 760,340', 'none', 14, BROWN) + bird(350, 280, 1.3, '#5a3a22') + T(400, 540, 'birds follow the light of day', 's'))
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{100+(k*97)%480}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def moth(x, y, s=1): return g(el(-30, -6, 34, 22, '#b9a88a', -20) + el(30, -6, 34, 22, '#b9a88a', 20) + el(0, 8, 8, 28, '#6b4a2b') + thin(0, -18, -16, -42, INK, 3) + thin(0, -18, 16, -42, INK, 3), x, y, s)
put(UR, 'term.7', title('A moth at a white flower, at night') + rect(0, 80, 800, 520, '#26304a', 0) + stars(30) + moon(660, 170, 36) + path('M400,330 V560', 'none', 7, '#4a9a3a') + leafshape(340, 470, .5, -20) + flower_w(400, 300, 2) + moth(520, 220, 1.4) + T(400, 590, 'white flowers show up in the dark', 's').replace('590', '585'), '#26304a')
b = title('A clock inside a bean leaf') + leafshape(400, 320, 2.3, -8) + clock(400, 315, 64, 6, 0) + T(400, 520, 'the leaf keeps its own time', 's')
put(UR, 'term.9', b)
b = title('Morning light sets the body clock') + sun(120, 130, 38) + eye(330, 300, 1.2) + clock(640, 300, 70, 7, 0) + arrow(190, 180, 270, 250) + arrow(450, 300, 560, 300) + T(330, 410, 'eye', 's') + T(640, 410, 'body clock', 's')
put(UR, 'term.10', b)
b = title('A nerve cell') + path('M400,300 m-60,0 a60,50 0 1 0 120,0 a60,50 0 1 0 -120,0', '#f4b6c6') + circ(400, 300, 22, PUR) + ''.join(path(f'M{400+math.cos(math.radians(a))*58},{300+math.sin(math.radians(a))*48} q{math.cos(math.radians(a))*50},{math.sin(math.radians(a))*40} {math.cos(math.radians(a))*90},{math.sin(math.radians(a))*60}', 'none', 5, '#e8789c') for a in (200, 240, 280, 320)) + path('M458,320 L740,330', 'none', 9, '#e8789c') + ''.join(el(520 + k * 55, 325, 22, 12, '#fff', 3) for k in range(4)) + T(400, 400, 'cell body', 's') + T(220, 230, 'branches', 's').replace('220', '300').replace('230', '190') + T(600, 380, 'long thread to others', 's')
put(UR, 'term.11', b)
b = title('Body clock cells sit deep in the brain') + g(el(0, 0, 150, 105, '#f4b6c6') + ''.join(f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="4" stroke-linecap="round"/>' for d in ('M-110,-30 Q-70,-80 -20,-40 Q20,-85 70,-40', 'M-130,10 Q-90,-20 -50,15 Q-10,-15 30,20 Q70,-5 110,25', 'M-100,55 Q-60,30 -20,60 Q20,35 50,65')), 400, 290, 1.4) + circ(410, 330, 12, RED) + arrow(560, 450, 430, 345) + T(600, 480, 'tiny spot: the clock', 's')
put(UR, 'term.12', b)
b = title('One cell, one centre') + el(400, 310, 220, 150, '#e8f5d0') + circ(400, 310, 68, PUR) + circ(420, 320, 16, '#6a4faa') + T(400, 520, 'nucleus: the centre', 's') + arrow(400, 500, 400, 385)
put(UR, 'term.13', b.replace(arrow(400, 500, 400, 385), ''))
b = title('A short stretch of DNA')
for k in range(13):
    x = 150 + k * 50; a = 55 * math.sin(k * .55)
    b += thin(x, 330 - a, x, 330 + a, [RED, BLUE, GREEN, YEL][k % 4], 8)
b += wl([(150 + k * 50 / 8, 330 - 55 * math.sin(k * .55 / 8)) for k in range(0, 8 * 12 + 1)], INK, 6) + wl([(150 + k * 50 / 8, 330 + 55 * math.sin(k * .55 / 8)) for k in range(0, 8 * 12 + 1)], INK, 6) + T(400, 500, 'a twisted ladder', 's')
put(UR, 'term.15', b)
b = title('A pond with tiny green cells') + rect(80, 220, 640, 250, '#8fcff2', 40) + ''.join(circ(150 + (k * 71) % 500, 260 + (k * 53) % 170, 6, '#3b9a3a') for k in range(30)) + T(400, 540, 'each tiny dot is a living cell', 's')
put(UR, 'term.18', b)
b = title('A plant leans to the window before sunrise') + rect(480, 130, 260, 330, '#26304a', 6) + rect(480, 130, 260, 330, 'none', 10) + moon(620, 200, 28) + stars(0) + ground(470, '#c9b17a') + path('M300,480 V330 Q300,290 340,260', 'none', 8, DG) + leafshape(350, 250, .4, 40) + leafshape(285, 360, .35, 200) + path('M240,470 L360,470 L345,530 L255,530Z', '#c25b3a') + T(400, 570, 'still dark, yet it already leans toward the light', 's').replace('still dark, yet it already leans toward the light', 'it leans before the light arrives') + T(610, 110, 'window (dark)', 's')
put(UR, 'term.19', b)
b = title('Two clocks that disagree') + clock(220, 420, 80, 3, 0) + T(220, 540, 'home', 's') + clock(580, 420, 80, 9, 30) + T(580, 540, 'far away', 's') + g(el(0, 0, 110, 22, '#e8eaf0') + poly([(-40, 0), (-10, -66), (14, -66), (30, 0)], '#e8eaf0') + poly([(-100, 8), (-130, -40), (-108, -40), (-70, 8)], '#c9ced8') + ''.join(circ(-40 + k * 26, -2, 5, SKY) for k in range(5)), 400, 190, 1)
put(UR, 'term.23', b)
b = title('The Moon and a coral') + moon(250, 290, 90) + path('M520,470 V380 M520,420 Q480,380 470,330 M520,420 Q560,380 570,320 M520,400 Q540,360 530,300', 'none', 14, '#e8789c') + ''.join(circ(x, y, 9, '#fbd3dd') for x, y in ((470, 330), (570, 320), (530, 300))) + ground(470, '#c9b17a') + T(250, 420, 'Moon', 's').replace('420', '430') + T(520, 530, 'coral', 's') + T(400, 570, 'both keep a monthly rhythm', 's')
put(UR, 'term.26', b)
b = title('Long night, short day') + rect(60, 100, 330, 400, '#26304a', 10) + stars(0) + moon(225, 200, 40) + ground(420, '#3a3a50') + path('M225,420 V340', 'none', 6, '#4a9a3a') + leafshape(200, 340, .25, -30) + leafshape(250, 330, .25, 30) + rect(410, 100, 330, 400, '#bfe3f5', 10) + sun(575, 180, 36) + path('M575,420 V340', 'none', 6, '#4a9a3a') + leafshape(550, 340, .25, -30) + leafshape(600, 330, .25, 30) + T(225, 540, 'night: 14 hours', 's') + T(575, 540, 'day: 10 hours', 's') 
put(UR, 'term.28', b.replace(ground(420, '#3a3a50'), rect(60, 420, 330, 80, '#3a3a50', 0)))
b = title('A calendar page with a harvest')
b += cal_page(210, 110, 2) + T(410, 160, 'November', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#e8593b"') + ''.join(g(path('M0,0 Q-14,-30 0,-60 Q14,-30 0,0Z', '#e8c040') + thin(0, 0, 0, 40, '#a98f4a', 4), 330 + k * 40, 380) for k in range(5)) + T(400, 520, 'ripe ears of paddy', 's')
put(UR, 'term.35', b)
b = title('Six seasons, six little pictures')
for k in range(6):
    x, y = 150 + (k % 3) * 250, 190 + (k // 3) * 220; b += rect(x - 100, y - 70, 200, 170, '#fff', 12)
    if k == 0: b += thin(x, y + 50, x, y - 10, DG, 5) + circ(x, y - 20, 16, PINK)
    if k == 1: b += sun(x, y, 22)
    if k == 2: b += el(x, y - 10, 40, 20, STEEL) + ''.join(thin(x - 20 + j * 20, y + 20, x - 28 + j * 20, y + 50, BLUE, 4) for j in range(3))
    if k == 3: b += moon(x, y, 28)
    if k == 4: b += ''.join(wl(sine(x - 40, y - 20 + j * 18, 80, 5, 40), '#a9b4c0', 4) for j in range(3))
    if k == 5: b += leafshape(x, y, .4, 20) + ''.join(circ(x - 12 + j * 14, y + 30, 5, SKY) for j in range(3))
    b += T(x, y + 88, ('spring', 'hot', 'rains', 'clear', 'mist', 'dew')[k], 's')
put(UR, 'term.36', b)
b = title('A notebook beside a flowering tree') + notebook(70, 120, 240, 330) + pencil(140, 520, -8, .8) + tree(560, 280, 1.6) + ''.join(circ(480 + (k * 47) % 170, 150 + (k * 31) % 130, 9, PINK) for k in range(12)) + T(560, 510, 'in flower today', 's')
put(UR, 'term.37', b)
b = title('A notebook and a pencil by a tree') + notebook(70, 120, 240, 330) + pencil(130, 500, -6, .9) + tree(560, 280, 1.6) + T(560, 510, 'the same tree', 's')
put(UR, 'term.38', b)
b = title('An eye on the page') + notebook(430, 150, 270, 340, 3) + eye(220, 300, 1.4) + arrow(300, 330, 410, 330) + T(220, 400, 'look closely', 's') + T(565, 540, 'then write it down', 's')
put(UR, 'term.39', b)
b = title('A clock and a question') + clock(300, 320, 130, 4, 20) + T(580, 380, '?', 't').replace('class="t"', 'class="t" style="font-size:240px"')
put(UR, 'term.42', b)
b = title('Sunlight reaches a cell') + sun(150, 300, 56) + arrow(250, 300, 400, 300) + cell(560, 300, 150, 110) + T(560, 440, 'a cell', 's')
put(UR, 'term.49', b)
b = ''
b += notebook(120, 90, 560, 470, 0) + T(160, 140, 'Date: ____  Time: ____', 's', 'start') + T(160, 170, 'Place: ____  Weather: ____', 's', 'start') + path('M300,420 Q330,300 400,250 M340,350 Q380,320 440,330', 'none', 6, '#7a5a3a') + ''.join(path(f'M{x},{y} q18,-20 36,0 q-8,24 -36,0Z', '#e8b04a') for x, y in ((380, 280), (420, 330), (330, 380))) + rect(500, 220, 160, 110, '#fffdf4', 0).replace('class="o"', 'class="o" style="stroke-width:2"') + ''.join(thin(500, 220 + k * 27, 660, 220 + k * 27, INK, 1.5) for k in range(1, 4)) + thin(580, 220, 580, 330, INK, 1.5) + T(160, 470, 'I notice ...', 's', 'start') + T(160, 500, 'I wonder ...', 's', 'start') + T(160, 530, 'It reminds me of ...', 's', 'start')
put(UR, 'expl.17', b.replace(title('A notebook page'), ''))
def page(x, lab, body): return notebook(x, 120, 330, 400) + T(x + 180, 165, lab, 't') + body
b = title('Look, change, look again') + page(30, 'What I saw', ''.join(el(100 + k * 40, 280 + (k % 2) * 10, 14, 10, '#8a6540') for k in range(7)) + T(200, 360, 'sparrows at 7: 7', 's').replace('7: 7', '7 am: 7')) + page(430, 'What I changed', rect(480, 220, 100, 90, '#cfe9f2', 4) + path('M480,220 L580,310 M580,220 L480,310', 'none', 4, GREY) + T(600, 360, 'new count: 11', 's').replace('600', '610'))
put(UR, 'expl.18', b)
b = title('Cherry blossom dates at Kyoto, 1,200 years') + thin(100, 480, 720, 480, INK, 4) + thin(100, 480, 100, 140, INK, 4) + T(100, 120, 'earlier', 's', 'start') + T(100, 510, 'year 800', 's', 'start') + T(720, 510, 'now', 's', 'end') + ''.join(circ(110 + k * 6.2, (250 + 34 * math.sin(k * 7.3) + 18 * math.sin(k * 2.1)) - (max(0, (k - 83)) ** 1.2 * 3) , 5, PINK) for k in range(100)) + f'<g transform="translate(330 160)">' + path('M0,40 Q-60,30 -90,50', 'none', 7, BROWN) + ''.join(flower_w(-20 - k * 22, 30 + (k % 2) * -10, .45) for k in range(3)) + '</g>'
put(UR, 'expl.16', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

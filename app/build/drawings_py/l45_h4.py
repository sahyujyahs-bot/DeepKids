"""Code-drawn diagrams for Science units: keeping balance L5, air-water-resistance L5, magnetic materials L4, adding waves L5.
python3 app/build/drawings_py/l45_h4.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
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
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def arc(cx, cy, r, d0, d1, mk=True):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def sine(x0, y0, L, amp, wl, ph=0, step=6):
    return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wl) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def stars(n=40):
    return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def clock(x, y, r, frac):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)

# ---------- reusable bits ----------
def brain(stem='#ffb347', cut=False, hypo=False):
    b = el(0, 0, 150, 105, '#f4b6c6') if not cut else el(0, 0, 150, 105, '#fbd3dd')
    for d in ('M-110,-30 Q-70,-80 -20,-40 Q20,-85 70,-40', 'M-130,10 Q-90,-20 -50,15 Q-10,-15 30,20 Q70,-5 110,25', 'M-100,55 Q-60,30 -20,60 Q20,35 50,65'):
        b += f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="4" stroke-linecap="round"/>'
    b += el(85, 78, 55, 32, '#e39ab0') + f'<path class="o" d="M10,70 L60,70 L55,185 Q35,195 20,185Z" fill="{stem}" transform="rotate(8 30 100)"/>'
    if cut: b += f'<path d="M-100,10 Q0,-60 100,10" fill="none" stroke="#c46f8a" stroke-width="6"/>'
    if hypo: b += el(-5, 38, 20, 13, '#e8593b')
    return b
def dial(r=80, nums=5, pt=40):
    b = circ(0, 0, r, '#fff')
    for k in range(nums):
        x, y = pol(0, 0, r - 22, -110 + k * 220 / (nums - 1)); b += T(round(x), round(y) + 8, str(k + 1), 's')
    x, y = pol(0, 0, r - 8, pt)
    return b + f'<line class="o" x1="0" y1="0" x2="{x:.0f}" y2="{y:.0f}" style="stroke-width:6"/>' + circ(0, 0, 9, RED)
def bacterium(s=1, tails=True):
    b = ''
    if tails:
        for k in range(3): b += wl(sine(-190, -24 + k * 24, 100, 9, 40, k), '#3b7a2c', 4)
    b += el(0, 0, 110, 50, '#9bd36b') + dot(-40, -8, 5, '#3b7a2c') + dot(50, 10, 5, '#3b7a2c')
    b += f'<path class="o n" d="M-30,0 A28,28 0 1 1 20,-20" marker-end="url(#a)" style="stroke-width:3"/>'
    return sc(b, 0, 0, s)
def float_valve():
    b = rect(0, 70, 240, 200, '#e8f0f5', 6) + rect(4, 160, 232, 106, '#7cc4ee', 2) + thin(4, 160, 236, 160, INK, 3)
    b += tube('M-40,40 L60,40 L60,75', 18, STEEL) + rect(48, 70, 24, 22, GREY, 4)
    b += f'<path d="M62,92 L170,160" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' + circ(176, 160, 28, '#fff') + circ(62, 92, 7, RED)
    return b
def bimetal(open_=True):
    b = rect(0, 60, 34, 70, GREY, 4)
    b += f'<path d="M30,90 Q120,88 190,40" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M30,84 Q120,82 190,34" fill="none" stroke="{ORG}" stroke-width="12" stroke-linecap="round"/><path d="M30,96 Q120,94 190,46" fill="none" stroke="{STEEL}" stroke-width="12" stroke-linecap="round"/>'
    b += rect(172, 120, 30, 110, GREY, 4) + circ(187, 118, 10, YEL)
    b += f'<path class="o" d="M110,230 q-26,-34 0,-64 q8,22 22,10 q18,26 -22,54Z" fill="{ORG}" transform="translate(-10 40)"/>'
    return b
def governor():
    b = tube('M120,0 L120,300', 22, STEEL) + circ(120, 40, 10, GREY)
    for sgn in (-1, 1):
        b += tube(f'M120,40 L{120+sgn*95},150', 8, GREY) + circ(120 + sgn * 95, 150, 30, '#5b5f73')
        b += tube(f'M{120+sgn*95},150 L120,170', 6, GREY)
    b += rect(100, 160, 40, 24, YEL, 4) + rect(40, 300, 160, 40, '#6b6b78', 6)
    return b
def skin(x, y, w):
    return rect(x, y, w, 50, '#f2c6a0', 0) + rect(x, y + 50, w, 220, '#e89a8a', 0)

DEFB = '<defs><marker id="b" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#ffd84a"/></marker></defs>'
U1 = 'sci.body.keeping-balance.L5'
def box(x, y, w, h, s, f='#fff'): return rect(x, y, w, h, f, 16) + T(x + w / 2, y + h / 2 + 8, s, 't')

put(U1, 'term.2', title('Feedback loop') + box(90, 120, 210, 80, 'change', '#ffe3d2') + box(500, 120, 210, 80, 'sensor', '#d8f0c8') + box(500, 400, 210, 80, 'control', '#cfe9f7') + box(90, 400, 210, 80, 'effector', '#fde6a0')
    + arrow(305, 160, 495, 160) + arrow(605, 205, 605, 395) + arrow(495, 440, 305, 440) + arrow(195, 395, 195, 205) + T(400, 310, 'goes round and round', 's'))
put(U1, 'term.3', title('Negative feedback') + rect(330, 130, 90, 360, '#fff', 30) + rect(336, 300, 78, 184, '#7cc4ee', 24) + thin(336, 300, 414, 300, INK, 4)
    + arrow(180, 470, 180, 300) + T(180, 510, 'change pushes up', 's') + curve('M430,330 C660,330 660,60 375,70 L375,118') + T(600, 460, 'loop pushes back down', 's')
    + T(250, 330, 'level', 's'))
put(U1, 'term.4', title('A sensor under the skin') + skin(80, 300, 640) + path('M400,560 C400,480 380,430 400,390 L400,330', 'none', 10, '#f6c744').replace('class="o"', 'class="o n"')
    + ''.join(thin(400, 335, 400 + dx, 305 - dy, '#d99a00', 4) for dx, dy in ((-24, 0), (0, 4), (24, 0))) + ''.join(dot(400 + dx, 305 - dy, 6, '#d99a00') for dx, dy in ((-24, 0), (0, 4), (24, 0)))
    + wl(sine(240, 180, 320, 14, 80, 0, 5), RED, 6) + wl(sine(240, 135, 320, 14, 80, 1, 5), RED, 6) + T(400, 100, 'heat', 't') + T(620, 330, 'skin', 's') + T(560, 410, 'nerve ending', 's', 'start') + thin(550, 400, 410, 340, INK, 2))
put(U1, 'term.5', title('Brainstem: a control centre') + sc(brain(), 380, 260, 1.1)
    + arrow(80, 330, 220, 330) + T(110, 305, 'signals in', 's') + arrow(430, 480, 700, 480) + T(620, 455, 'orders out', 's') + T(470, 400, 'brainstem', 's', 'start') + thin(465, 395, 415, 395, INK, 2))
put(U1, 'term.6', title('A sweat gland') + skin(100, 250, 600) + tube('M400,250 L400,330', 14, '#f6c744') + tube('M400,330 C330,340 330,380 400,380 C470,380 470,420 400,420 C330,420 330,460 400,460 C460,462 460,500 400,500', 16, '#e8593b')
    + path('M382,250 Q400,236 418,250', 'none', 6) + drop(400, 180, 1.4) + T(400, 125, 'sweat', 's') + T(580, 400, 'coiled tube', 's', 'start') + thin(575, 395, 475, 420, INK, 2) + T(250, 232, 'skin surface', 's'))
put(U1, 'term.8', title('Set point: the heat you choose') + circ(400, 340, 105, '#fff') + ''.join(thin(*pol(400, 340, 105, a), *pol(400, 340, 85, a), INK, 4) for a in (-100, -35, 35, 100))
    + f'<line class="o" x1="400" y1="340" x2="{pol(400,340,90,35)[0]:.0f}" y2="{pol(400,340,90,35)[1]:.0f}" style="stroke-width:8"/>' + circ(400, 340, 12, RED)
    + T(*[round(v) for v in pol(400, 340, 175, -100)], 'silk') + T(*[round(v) for v in pol(400, 340, 175, -35)], 'wool') + T(*[round(v) for v in pol(400, 340, 175, 35)], 'cotton') + T(*[round(v) for v in pol(400, 340, 175, 100)], 'linen')
    + arc(400, 340, 135, -20, 20).replace('class="o n"', 'class="o n" style="stroke:#e8593b;stroke-width:6"') + T(400, 560, 'turn the dial to the heat you want', 's'))
put(U1, 'term.9', title('Error: how far off we are') + rect(300, 110, 60, 340, '#fff', 30) + circ(330, 470, 50, '#fff') + rect(318, 250, 24, 210, RED, 4) + circ(330, 470, 38, RED)
    + thin(360, 250, 470, 250, INK, 4) + T(480, 258, 'now', 't', 'start') + thin(360, 160, 470, 160, INK, 4) + T(480, 168, 'wanted', 't', 'start')
    + f'<path class="o n" d="M440,162 L458,162 L458,248 L440,248" style="stroke-width:5"/>' + T(600, 212, 'error', 't', 'start') + thin(560, 205, 462, 205, INK, 3))
put(U1, 'term.10', title('Disturbance: warm air gets in') + rect(280, 110, 240, 400, '#e8f0f5', 10) + rect(300, 130, 200, 360, '#cfe9f7', 4) + ''.join(thin(300, y, 500, y, INK, 4) for y in (250, 370))
    + f'<polygon class="o" points="280,110 170,150 170,470 280,510" fill="#d8dde6"/>' + rect(180, 270, 14, 60, GREY, 6) + ''.join(curve(f'M690,{y} q-30,-26 -62,0 t-62,0 t-62,0 t-62,0') for y in (200, 300, 400)) + T(640, 160, 'warm air', 's') + T(400, 560, 'the fridge must work harder', 's'))
put(U1, 'term.11', title('Closed loop: the answer comes back') + rect(130, 130, 220, 330, '#e8f0f5', 30) + rect(136, 220, 208, 234, '#ff9a6b', 26) + tube('M200,440 q20,20 40,0 t40,0', 10, RED) + T(240, 330, 'hot water', 's')
    + rect(520, 160, 160, 110, '#fff', 14) + path('M550,230 L600,190', 'none', 8) + circ(550, 230, 8, RED) + T(600, 145, 'switch', 's')
    + arrow(355, 220, 515, 210) + T(435, 195, 'too hot?', 's') + curve('M600,275 C600,420 450,500 250,490') + T(560, 540, 'power off / on', 's'))
put(U1, 'term.12', title('Open loop: one way only') + rect(250, 330, 320, 180, '#d9534f', 24) + f'<path class="o" d="M290,330 L530,330 L500,130 L320,130Z" fill="#dff1f7"/>' + rect(300, 118, 200, 24, '#4a4f66', 8)
    + f'<polygon class="o" points="380,330 420,330 440,290 360,290" fill="{GREY}"/>' + circ(340, 420, 22, '#fff') + thin(340, 420, 340, 402, INK, 5) + T(340, 540, 'switch', 's') + T(400, 205, 'jar', 's')
    + arrow(100, 420, 305, 420) + T(180, 395, 'press', 's') + T(650, 300, 'no answer', 's') + T(650, 328, 'comes back', 's'))
put(U1, 'term.13', title('Delay: the answer comes late') + ground(500, '#e6c98a') + f'<path d="M250,500 L330,230" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M250,500 L330,230" stroke="{YEL}" stroke-width="12" stroke-linecap="round"/>'
    + dashed([(250, 500), (250, 200)]) + arc(250, 500, 260, 0, 16).replace('class="o n"', 'class="o n" style="stroke-width:3"') + T(330, 205, 'already tipping', 's') + rect(520, 360, 100, 20, GREY, 5) + circ(570, 320, 85, '#fff') + rect(556, 215, 28, 18, GREY, 4)
    + ''.join(thin(*pol(570, 320, 72, a), *pol(570, 320, 85, a), INK, 3) for a in range(0, 360, 30)) + f'<path d="M570,320 L570,248 A72,72 0 0 1 595,252Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(570, 320, 595, 252, RED, 5) + circ(570, 320, 7, INK) + T(570, 450, 'hand just starting', 's'))
zz = [(70, 330), (140, 230), (210, 420), (280, 240), (350, 410), (420, 250), (490, 400), (560, 245), (630, 395), (720, 270)]
put(U1, 'term.14', title('On-off control: always wobbling') + dashed([(60, 320), (740, 320)], INK, 4) + wl(zz, RED, 7) + T(400, 520, 'too high, too low, too high...', 's') + wl([(100, 120), (150, 120)], RED, 7) + T(165, 128, 'what really happens', 's', 'start') + dashed([(100, 160), (150, 160)], INK, 4) + T(165, 168, 'the temperature we want', 's', 'start'))
put(U1, 'term.15', title('How-much control: more heat, more sweat') + sun(180, 190, 36) + drop(150, 340, 1.1, '#7cc4ee') + T(180, 420, 'a little warm', 's') + sun(560, 170, 80) + ''.join(drop(430 + (k % 4) * 80, 330 + (k // 4) * 70, 1.1, '#7cc4ee') for k in range(8)) + T(560, 520, 'very hot', 's') + T(180, 460, 'a few drops', 's'))
put(U1, 'term.16', title('Baroreceptor: a pressure sensor') + path('M280,90 Q300,300 260,560 L540,560 Q500,300 520,90Z', '#f2c6a0') + tube('M400,100 L400,550', 70, '#e8593b') + rect(366, 300, 68, 100, '#f6c744', 10)
    + ''.join(thin(366 if dx < 0 else 434, 350 + dy, (366 if dx < 0 else 434) + dx, 350 + dy * 1.4, '#a06a00', 4) for dx, dy in ((-40, -30), (-50, 0), (-40, 30), (40, -30), (50, 0), (40, 30)))
    + T(590, 190, 'artery', 's', 'start') + thin(585, 185, 440, 190, INK, 2) + T(590, 440, 'pressure patch', 's', 'start') + thin(585, 435, 438, 360, INK, 2) + T(100, 345, 'nerve', 's') + T(100, 372, 'endings', 's') + arrow(110, 300, 110, 170) + T(110, 140, 'to brain', 's'))
put(U1, 'term.17', title('Brainstem') + sc(brain('#ffb347'), 380, 250, 1.15) + T(580, 470, 'brainstem', 't', 'start') + thin(575, 462, 420, 430, INK, 3) + T(380, 560, 'keeps heartbeat, breathing, blood pressure', 's'))
put(U1, 'term.18', title('Hypothalamus') + sc(brain('#d9a0b4', cut=True, hypo=True), 380, 250, 1.15) + T(580, 480, 'hypothalamus', 't', 'start') + thin(575, 470, 380, 300, INK, 3) + T(400, 560, 'cut down the middle: a small almond-sized part', 's'))
put(U1, 'term.19', title('Thermostat: a dial inside the fridge') + rect(120, 90, 560, 440, '#eaf2f6', 10) + rect(150, 120, 500, 380, '#d6eaf3', 4) + ''.join(thin(150, y, 650, y, INK, 5) for y in (250, 380))
    + sc(dial(60, 5, 35), 540, 190, 1) + T(540, 285, 'thermostat', 's') + circ(250, 190, 22, '#f28c28') + circ(330, 200, 18, '#7ab648') + rect(230, 300, 90, 70, '#fff', 6) + rect(420, 300, 60, 70, '#bfe3f5', 6))
bs = ('M20,260 L240,260', '')
put(U1, 'term.20', title('Bimetallic strip: two metals, one bends') + rect(70, 200, 270, 40, ORG, 2) + rect(70, 240, 270, 40, STEEL, 2) + T(205, 190, 'cold: straight', 's') + T(205, 305, 'brass above, steel below', 's')
    + ''.join(f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 0 {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 0 {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
              for r, col, w in ((235, ORG, 34), (199, STEEL, 34)) for (x0, y0), (x1, y1) in [(( 580 + r * math.cos(math.radians(125)), 170 + r * math.sin(math.radians(125))), (580 + r * math.cos(math.radians(55)), 170 + r * math.sin(math.radians(55))))])
    + f'<path class="o" d="M580,560 q-36,-46 0,-90 q10,30 30,14 q26,36 -30,76Z" fill="{ORG}"/>' + T(580, 300, 'heated: bends', 's') + T(700, 540, 'flame', 's'))
put(U1, 'term.21', title('Float valve: the water level decides') + sc(float_valve(), 290, 140, 1.35) + T(160, 200, 'inlet tap', 's') + T(600, 330, 'float', 's') + T(400, 570, 'as the float rises, the tap closes', 's'))
put(U1, 'term.22', title('Governor: spinning balls') + sc(governor(), 310, 110, 1.2) + T(150, 400, 'balls fly out', 's') + T(150, 428, 'when it spins fast', 's') + T(620, 505, 'steam engine below', 's') + arc(430, 270, 150, -60, 60, False).replace('class="o n"', 'class="o n" style="stroke-dasharray:8 6;stroke-width:3"'))

# expl
put(U1, 'expl.3', title('Big things answer slowly') + ground(480, '#e6c98a')
    + f'<path d="M180,480 L250,300" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="M180,480 L250,300" stroke="{YEL}" stroke-width="14" stroke-linecap="round"/>' + dashed([(180, 480), (180, 360)]) + T(180, 520, 'short pencil', 's') + T(180, 550, 'tips quickly', 's')
    + f'<path d="M520,480 L660,130" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="M520,480 L660,130" stroke="{BROWN}" stroke-width="14" stroke-linecap="round"/>' + dashed([(520, 480), (520, 90)]) + T(540, 520, 'long stick', 's', 'start') + T(540, 550, 'tips slowly', 's', 'start')
    + clock(180, 190, 55, .12) + T(180, 280, 'short time', 's') + clock(400, 190, 55, .6) + T(400, 280, 'long time', 's'))
put(U1, 'expl.5', title('Three small loops in the body') + sc(brain('#ffb347', hypo=True), 250, 280, .95) + T(250, 520, 'brainstem and hypothalamus', 's')
    + f'<path class="o" d="M520,380 C560,330 620,350 700,340 C730,338 740,375 700,385 C640,395 600,420 560,430 C520,440 490,410 520,380Z" fill="#f6c744"/>' + T(615, 480, 'pancreas', 's')
    + ''.join(arc(cx, cy, rr, 20, 320).replace('class="o n"', 'class="o n" style="stroke-width:3;stroke:#e8593b"') for cx, cy, rr in ((245, 316, 36), (282, 405, 60), (610, 385, 95))))
put(U1, 'expl.6', title('Three loops, one idea') + sc(float_valve(), 80, 190, .55) + sc(bimetal(), 340, 190, .7) + sc(governor(), 590, 150, .5)
    + T(160, 430, 'float valve', 's') + T(430, 450, 'heat switch', 's') + T(680, 430, 'steam governor', 's') + T(400, 520, 'each answer feeds back to the cause', 's'))
put(U1, 'expl.8', title('A bacterium makes a choice') + sc(bacterium(1.25), 270, 300) + ''.join(dot(560 + (k * 47) % 170, 180 + (k * 71) % 280, 8, '#f6c744') for k in range(14)) + T(640, 520, 'sugar', 's') + arrow(450, 300, 540, 300) + T(260, 170, 'loop inside the cell', 's') + thin(260, 180, 280, 280, INK, 2) + T(150, 470, 'thin tails push', 's'))
put(U1, 'expl.10', title('Where is the dial?') + sc(brain('#ffb347'), 400, 280, 1.5) + sc(dial(70, 5, 30), 360, 330, 1) + T(480, 250, '?', 't').replace('class="t"', 'class="t" style="font-size:150px"'))
put(U1, 'expl.11', title('Do they know what they do?') + sc(dial(90, 5, 35), 200, 360, 1.0) + T(200, 500, 'thermostat', 's') + sc(bacterium(.8), 600, 360) + T(600, 460, 'bacterium', 's')
    + ''.join(circ(*c, r, '#fff') for c, r in (((260, 220), 10), ((290, 180), 16), ((340, 120), 52), ((660, 220), 10), ((690, 180), 16), ((740, 120), 52)))
    + T(340, 150, '?', 't').replace('class="t"', 'class="t" style="font-size:64px"').replace('"t"', '"t"') + T(740, 150, '?', 't').replace('class="t"', 'class="t" style="font-size:64px"'))
put(U1, 'expl.12', title('The Earth has a slow loop too') + stars(60) + circ(400, 320, 110, '#3d8fd0') + el(370, 290, 40, 30, '#7ab648', -20) + el(440, 350, 30, 45, '#7ab648', 15) + el(350, 365, 24, 16, '#7ab648', 10)
    + DEFB + ''.join(arc(400, 320, 185, a, a + 62).replace('class="o n"', 'class="o n" style="stroke:#ffd84a;stroke-width:6"').replace('url(#a)', 'url(#b)') for a in (-20, 70, 160, 250))
    + T(400, 112, 'air', 't') + T(700, 340, 'rain', 't') + T(400, 560, 'sea', 't') + T(100, 340, 'rock', 't'), '#1f2440')

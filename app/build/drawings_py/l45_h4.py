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

# ---------- shared pieces for the forces and magnet units ----------
def barrow(x1, y1, x2, y2, col, w=20):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux; hl = min(2 * w, L * .6); hw = 1.4 * w
    sx, sy = x2 - ux * hl, y2 - uy * hl; h = w / 2
    pts = [(x1 + nx * h, y1 + ny * h), (sx + nx * h, sy + ny * h), (sx + nx * hw, sy + ny * hw), (x2, y2), (sx - nx * hw, sy - ny * hw), (sx - nx * h, sy - ny * h), (x1 - nx * h, y1 - ny * h)]
    return poly([(round(a), round(b)) for a, b in pts], col)
GR, UP, FR, DR = '#e8593b', '#4aa3df', '#f28c28', '#7ab648'
def water(x, y, w, h, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7cc4ee" opacity="{op}"/>'
def waveline(x0, x1, y, amp=6, wlen=60): return wl(sine(x0, y, x1 - x0, amp, wlen, 0, 4), '#fff', 4)
def lunchbox(x, y, w=170, h=90):
    return rect(x, y, w, h, '#4aa3df', 12) + rect(x - 4, y - 14, w + 8, 30, '#2f7fb5', 8) + rect(x + w / 2 - 25, y - 30, 50, 22, GREY, 8) + circ(x + w / 2, y + 28, 7, YEL)
def mango(x, y, s=1): return sc(el(0, 0, 44, 56, '#f6a43a', 20) + el(-10, -14, 16, 26, '#d8e86a', 20) + thin(8, -50, 14, -66, '#6b4a3a', 5) + el(36, -58, 24, 10, '#5fae4a', -20), x, y, s)
def coin(x, y, r=22): return circ(x, y, r, '#f2c14e') + circ(x, y, r * .6, '#f6d57a')
def fish(x, y, s=1, f='#e0a64a'):
    b = poly([(150, 0), (230, -55), (225, 55)], '#d98a2a') + el(0, 0, 160, 62, f) + path('M-30,-58 Q20,-100 90,-52Z', '#d98a2a') + circ(-110, -12, 9, '#fff') + dot(-112, -12, 4) + path('M-150,10 Q-130,22 -112,10', 'none', 3)
    b += f'<path d="M-60,-30 Q0,10 -60,40" fill="none" stroke="#b97a22" stroke-width="3"/>'
    return sc(b, x, y, s)
def hand(x, y, s=1, f='#e9b48e'):
    b = rect(-45, -10, 90, 100, f, 24)
    for k, (dx, h) in enumerate(((-38, 70), (-13, 90), (12, 94), (36, 78))): b += rect(dx - 11, -10 - h, 22, h + 20, f, 11)
    b += sc(rect(-11, 0, 22, 70, f, 11), -40, 50, 1).replace('<g transform="translate(-40 50) scale(1)">', '<g transform="translate(-40 50) rotate(60)">')
    return sc(b, x, y, s)
def bucket(x, y, w, h, wlvl, f='#c9ced8'):
    return f'<path d="M{x},{y} L{x+w},{y} L{x+w-40},{y+h} L{x+40},{y+h}Z" fill="#fff"/>' + (f'<path d="M{x+(wlvl-y)*40/h:.0f},{wlvl} L{x+w-(wlvl-y)*40/h:.0f},{wlvl} L{x+w-40},{y+h} L{x+40},{y+h}Z" fill="#7cc4ee"/>') + f'<path class="o n" d="M{x},{y} L{x+40},{y+h} L{x+w-40},{y+h} L{x+w},{y}"/>'
def tumbler(x, y, w=80, h=110, f=STEEL): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-10},{y+h} L{x+10},{y+h}Z" fill="{f}"/>'
def boat(x, y, s=1): return sc(f'<path class="o" d="M-110,-20 L110,-20 L80,35 L-80,35Z" fill="#c9a06a"/>', x, y, s)
def chip(x, y, f='#e8e0d0'): return ''
def para(x, y, r=110, f=RED, vent=False, tilt=0):
    b = f'<path class="o" d="M{-r},0 A{r},{r*.8} 0 0 1 {r},0 Q{r*.5},{r*.2} 0,{0} Q{-r*.5},{r*.2} {-r},0Z" fill="{f}"/>'
    for k in (-.5, 0, .5): b += f'<path d="M{k*r*.9:.0f},{-r*.77:.0f} Q{k*r*.8:.0f},{-r*.2:.0f} {k*r*.8:.0f},{r*.05:.0f}" fill="none" stroke="#fff6e0" stroke-width="3" opacity=".7"/>'
    if vent: b += el(0, -r * .78, 14, 6, '#fff6e0')
    b += ''.join(thin(sx * r * .95, 4, 0, r * 1.5, INK, 2.5) for sx in (-1, -.35, .35, 1)) + coin(0, r * 1.6, 16)
    return f'<g transform="translate({x} {y}) rotate({tilt})">{b}</g>'
def swirls(x, y, n=3, s=1, col='#fff'):
    b = ''
    for k in range(n): b += f'<path d="M{x+k*55*s},{y+(k%2)*24*s} a{22*s},{22*s} 0 1 1 {-10*s},{30*s} a{12*s},{12*s} 0 1 0 {10*s},{-18*s}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>'
    return b
def hyac(x, y, s=1):
    b = ''.join(el(dx, dy, 34, 20, '#5fae4a', r) for dx, dy, r in ((-30, 0, -20), (30, 0, 20), (0, -14, 0), (-12, 12, 10), (14, 12, -10))) + thin(0, -10, 0, -52, '#3b7a2c', 5)
    b += ''.join(circ(dx, -52 + dy, 7, '#b58be0') for dx, dy in ((0, 0), (-8, 10), (8, 10), (0, 18)))
    return sc(b, x, y, s)

# ---------- story pictures (keeping balance) ----------
rivb = '#a9794a'
put(U1, 'story.2', rect(-10, 0, 820, 190, '#bfe3f5', 0) + rect(-10, 150, 820, 70, '#7ab648', 0) + rect(-10, 210, 820, 400, '#b0885a', 0)
    + ''.join(wl(sine(40 + (k * 190) % 600, 250 + k * 55, 170, 6, 56, k), '#8c6a43', 5) for k in range(6)) + ''.join(arrow(430 + k * 20, 300 + k * 90, 600 + k * 20, 300 + k * 90) for k in range(3)) + T(560, 590, 'fast, brown water', 's')
    + hyac(290, 330, 1.3) + hyac(480, 440, 1.1) + hyac(140, 250, .9) + hyac(640, 330, .8) + hyac(260, 480, .8)
    + f'<path class="o" d="M-10,420 L120,360 L250,470 L180,610 L-10,610Z" fill="#8c5a2b"/>' + rect(78, 268, 16, 120, RED, 3) + circ(86, 266, 12, '#c0392b') + T(110, 585, 'mud landing', 's', 'start') + T(660, 545, 'water hyacinth', 's') + thin(640, 530, 520, 475, INK, 2))
put(U1, 'story.4', rect(-10, 0, 820, 250, '#bfe3f5', 0) + rect(-10, 250, 820, 95, '#7ab648', 0) + f'<path class="o" d="M300,345 L330,300 L470,300 L500,345Z" fill="#a9794a"/>'
    + rect(330, 190, 140, 100, '#fffdf5', 2) + poly([(320, 190), (400, 120), (480, 190)], '#c0583b') + thin(400, 120, 400, 70, INK, 5) + thin(384, 88, 416, 88, INK, 5)
    + rect(394, 280, 12, 50, '#fff', 2) + dashed([(400, 60), (400, 335)], INK, 3) + T(560, 100, 'cross on church roof', 's') + thin(545, 100, 410, 90, INK, 2) + T(580, 310, 'white post', 's') + thin(525, 305, 412, 310, INK, 2)
    + rect(-10, 345, 820, 270, '#b0885a', 0) + wl(sine(0, 400, 800, 7, 90), '#8c6a43', 5) + wl(sine(0, 470, 800, 7, 90, 2), '#8c6a43', 5)
    + f'<path class="o" d="M-10,600 L-10,540 Q400,500 810,540 L810,600Z" fill="#c9a06a"/>' + T(400, 580, 'the two marks stay in line', 's'))
put(U1, 'story.6', rect(-10, -10, 820, 160, '#7ab648', 0) + rect(-10, 450, 820, 160, '#7ab648', 0) + rect(-10, 150, 820, 300, '#7cc4ee', 0)
    + ''.join(arrow(60 + k * 160, 210 + (k % 2) * 50, 160 + k * 160, 210 + (k % 2) * 50) for k in range(5)).replace('class="o"', 'class="o" style="stroke:#2f7fb5"') + T(120, 190, 'current', 's')
    + ''.join(sc(thin(0, 0, 0, -40, '#3b7a2c', 6) + ''.join(el(dx, -44, 34, 12, '#5fae4a', r) for dx, r in ((-30, -30), (30, 30), (0, 0))), 170 + k * 30, 120 + (k % 2) * 10) for k in range(3)) + T(165, 40, 'banana plants', 's')
    + rect(392, 135, 14, 40, RED, 3) + T(480, 120, 'landing', 's')
    + dashed([(400, 410), (200, 160)], INK, 4) + barrow(400, 420, 400, 190, '#fff', 14).replace('fill="#fff"', 'fill="#fff6e0"')
    + g(f'<path class="o" d="M0,-70 Q26,-20 18,50 L-18,50 Q-26,-20 0,-70Z" fill="#c9a06a"/>' + thin(0, -40, 0, 40, INK, 3), 400, 420, 1, -40)
    + T(250, 360, 'bow points here', 's') + T(580, 395, 'yet the boat moves straight across', 's') + T(400, 510, 'seen from above', 's'))

# ================= air and water resistance (L5) =================
U2 = 'sci.forces.air-water-resistance.L5'
def tbl(y=400): return rect(100, y, 600, 40, '#c9a06a', 4)
put(U2, 'term.4', title('Upthrust: water pushes up') + bucket(220, 230, 360, 270, 300) + tumbler(360, 220, 80, 110) + hand(400, 160, .55).replace('fill="#e9b48e"', 'fill="#e9b48e"') + barrow(400, 140, 400, 215, GR, 16)
    + barrow(400, 420, 400, 320, UP, 30) + T(520, 400, 'upthrust', 't', 'start') + T(560, 190, 'push down', 's') + T(400, 560, 'the water pushes back up on the tumbler', 's'))
put(U2, 'term.5', title('Displace: water moves out of the way') + rect(160, 500, 480, 40, '#d8dde6', 6) + water(176, 515, 448, 22) + bucket(250, 210, 300, 270, 232) + f'<path d="M388,150 L388,300" stroke="{INK}" stroke-width="4"/>'
    + f'<path class="o" d="M360,300 L416,300 L420,400 Q388,425 356,400Z" fill="#7ab648"/>' + rect(372, 276, 32, 26, GREY, 4) + thin(388, 150, 388, 276, INK, 3)
    + ''.join(drop(x, y, .7) for x, y in ((250, 270), (230, 320), (565, 300), (580, 360), (255, 390))) + T(150, 430, 'spills over', 's') + T(620, 440, 'displaced water', 's') + thin(610, 450, 600, 495, INK, 2))
put(U2, 'term.6', title('Friction: the table drags back') + tbl(380) + lunchbox(300, 290) + barrow(480, 335, 680, 335, GREEN, 18) + T(600, 305, 'pull', 't') + barrow(300, 392, 130, 392, FR, 18) + T(215, 440, 'friction', 't'))
put(U2, 'term.8', title('Gravity pulls down') + para(400, 200, 95, RED) + barrow(400, 395, 400, 530, GR, 26) + T(500, 480, 'gravity', 't', 'start'))
put(U2, 'term.9', title('Normal force: the table pushes up') + tbl(380) + lunchbox(315, 290) + barrow(400, 380, 400, 215, '#9b59b6', 26) + T(520, 300, 'normal force', 't', 'start'))
put(U2, 'term.10', title('Force diagram: one dot, two arrows') + rect(80, 330, 640, 220, '#7cc4ee', 0) + waveline(80, 720, 340) + rect(330, 270, 140, 110, '#c9a06a', 10) + barrow(400, 325, 400, 480, GR, 22) + T(450, 480, 'gravity', 's', 'start') + barrow(400, 325, 400, 175, UP, 22) + T(450, 190, 'upthrust', 's', 'start') + circ(400, 325, 8, INK))
put(U2, 'term.11', title('Balanced forces: the boat stays still') + rect(40, 330, 20, 220, '#8c5a2b', 2) + rect(-10, 330, 260, 24, '#c9a06a', 3) + rect(130, 354, 14, 200, '#8c5a2b', 2) + rect(80, 354, 14, 200, '#8c5a2b', 2) + water(0, 400, 800, 200, .9) + waveline(0, 800, 410) + boat(520, 380, 1.3)
    + barrow(520, 400, 520, 530, GR, 20) + T(560, 540, 'gravity', 's', 'start') + barrow(520, 400, 520, 270, UP, 20) + T(560, 300, 'upthrust', 's', 'start'))
put(U2, 'term.12', title('Unbalanced forces: speeding up') + mango(400, 270, 1.2) + barrow(400, 340, 400, 545, GR, 26) + T(450, 500, 'gravity', 's', 'start') + barrow(400, 195, 400, 130, UP, 14) + T(430, 150, 'air resistance (small)', 's', 'start'))
put(U2, 'term.13', title('Terminal speed: forces equal') + f'<path class="o" d="M250,150 C270,190 300,230 300,255 A50,50 0 0 1 200,255 C200,230 230,190 250,150Z" fill="{UP}"/>' + barrow(250, 290, 250, 400, GR, 20) + T(250, 440, 'gravity', 's') + barrow(250, 235, 250, 120, DR, 20) + T(250, 100, 'air resistance', 's')
    + f'<path class="o n" d="M430,500 L430,160 M430,500 L720,500"/>' + wl([(430, 500), (480, 400), (540, 330), (600, 300), (660, 295), (710, 295)], RED, 6) + dashed([(600, 300), (720, 300)], INK, 2) + T(430, 135, 'speed', 's') + T(700, 535, 'time', 's') + T(620, 270, 'stays level', 's'))
put(U2, 'term.14', title('Front area: wide or thin?') + hand(230, 330, 1.5, '#f6c744') + T(230, 500, 'flat: wide front', 's') + rect(548, 130, 24, 300, '#f6c744', 12) + T(560, 500, 'edge-on: thin front', 's') + T(400, 560, 'seen from the front', 's'))
put(U2, 'term.15', title('Streamlined: the water slides past') + fish(400, 300, 1.2) + ''.join(f'<path d="M30,{300+sgn*d} C200,{300+sgn*d} 260,{300+sgn*(d*.62+30)} 420,{300+sgn*(d*.62+30)} C600,{300+sgn*(d*.62+30)} 700,{300+sgn*d*.3} 770,{300+sgn*d*.2}" fill="none" stroke="#2f7fb5" stroke-width="4" stroke-linecap="round"/>' for sgn in (-1, 1) for d in (130, 180)) + T(400, 560, 'rohu', 't') + T(400, 100, 'flow lines join again behind the tail', 's'), '#cfeaf8')
lor = rect(250, 250, 270, 170, '#f6c744', 6) + rect(520, 310, 100, 110, '#4aa3df', 12) + rect(540, 325, 55, 38, '#cfe9f7', 6) + circ(320, 430, 36, '#2a2f45') + circ(560, 430, 36, '#2a2f45') + circ(320, 430, 14, GREY) + circ(560, 430, 14, GREY)
put(U2, 'term.16', title('Wake: swirling air behind') + ground(465, '#8f8f98') + sc(lor, 100, 0, 1).replace('translate(100 0)', 'translate(90 -10)') + swirls(60, 270, 3, 1.5) + swirls(40, 370, 3, 1.2) + T(130, 220, 'wake', 't') + arrow(700, 200, 640, 200) + T(700, 175, 'air', 's'), SKY)
put(U2, 'term.17', title('Canopy: the sheet that catches air') + f'<polygon class="o" points="250,200 560,170 620,260 300,300" fill="#f6c744"/>' + ''.join(thin(x, y, 420, 440, INK, 2.5) for x, y in ((250, 200), (560, 170), (620, 260), (300, 300))) + coin(420, 462, 24)
    + T(180, 120, 'canopy', 't') + arrow(230, 135, 330, 215) + T(600, 420, 'four threads', 's') + thin(590, 410, 520, 330, INK, 2) + T(420, 540, 'coin', 's'))
put(U2, 'term.18', title('Vent: a small hole at the top') + circ(400, 330, 190, RED) + ''.join(thin(400, 330, *pol(400, 330, 190, a), '#fff6e0', 3) for a in range(0, 360, 30)) + circ(400, 330, 190, 'none').replace('fill="none"', 'fill="none"')
    + circ(400, 330, 34, '#fff6e0') + circ(400, 330, 8, INK) + ''.join(circ(*c, 14, '#fff6e0') + dot(*c, 4) for c in ((340, 250), (460, 250), (340, 370), (460, 370))).replace('', '') + T(400, 565, 'air rises up through the vent', 's') + T(400, 112, 'seen from above', 's') + T(620, 330, 'vent', 't', 'start') + thin(610, 305, 438, 330, INK, 3))
put(U2, 'expl.1', title('A small pull moves a floating box') + ground(420, '#c9a06a')
    + rect(150, 330, 170, 90, '#4aa3df', 8) + T(235, 385, 'loaded', 's') + barrow(320, 375, 380, 375, GREEN, 14) + barrow(150, 405, 60, 405, FR, 14) + T(200, 460, 'friction holds it still', 's')
    + rect(430, 360, 350, 240, '#7cc4ee', 0) + waveline(430, 780, 368) + rect(500, 310, 150, 70, '#4aa3df', 8) + barrow(650, 345, 740, 345, GREEN, 14) + T(600, 470, 'afloat: nothing pushes', 's') + T(600, 500, 'back against the pull', 's') + thin(400, 90, 400, 590, INK, 3))
def streamrow(y, shape, wake, label, wlabel):
    b = rect(0, y - 70, 800, 140, '#cfeaf8', 0) + thin(0, y - 70, 800, y - 70, INK, 2) + ''.join(arrow(40 + k * 4, y - 40 + k * 0, 100, y - 40 + k * 0).replace('M', 'M') for k in (0,)) + T(70, y + 55, label, 's') + T(620, y + 55, wlabel, 's')
    b += shape
    for k in range(wake): b += f'<path d="M{350+k*60},{y+((k%2)*2-1)*22} a{22},{22} 0 1 1 {-8},{22} a{12},{12} 0 1 0 {8},{-14}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" opacity="{max(.35, 1-k*.12)}"/>'
    return b
put(U2, 'expl.3', title('Shape decides the wake') + streamrow(155, rect(280, 95, 24, 120, GREY, 4), 5, 'flat plate', 'big wake') + streamrow(310, circ(290, 310, 42, '#e8593b'), 3, 'ball', 'medium wake')
    + streamrow(465, f'<path class="o" d="M230,465 C250,420 330,420 380,465 C330,510 250,510 230,465Z" fill="#7ab648"/>' + poly([(380, 465), (410, 450), (410, 480)], '#7ab648').replace('class="o"', 'class="o"'), 0, 'fish shape', 'almost none')
bk = f'<path class="o" d="M-18,-90 L18,-90 L16,-60 Q40,-50 40,-20 L40,80 Q40,100 20,100 L-20,100 Q-40,100 -40,80 L-40,-20 Q-40,-50 -16,-60Z" fill="#7ab648"/>'
def pushes(cx, cy, hw=40, top=-90, bot=100):
    b = ''
    for k in (-1, 0, 1): b += barrow(cx + k * 26, cy + bot + 60, cx + k * 26, cy + bot + 8, UP, 8)
    for sgn in (-1, 1):
        for yy in (-20, 40): b += barrow(cx + sgn * (hw + 60), cy + yy, cx + sgn * (hw + 8), cy + yy, UP, 8)
    return b
put(U2, 'expl.4', title('A bottle takes the place of water') + bucket(60, 180, 300, 300, 230) + bucket(440, 180, 300, 300, 230) + sc(bk, 210, 330, 1.0).replace('fill="#7ab648"', 'fill="#7cc4ee" stroke-dasharray="9 7" opacity=".9"') + sc(bk, 590, 330, 1.0) + pushes(210, 330) + pushes(590, 330)
    + T(210, 560, 'water-shaped space: pushed up', 's') + T(590, 560, 'same push on the real bottle', 's'))
put(U2, 'expl.5', title('Deeper means a bigger push') + rect(0, 120, 800, 480, '#7cc4ee', 0) + waveline(0, 800, 125) + tumbler(300, 230, 160, 170, STEEL) + ''.join(barrow(325 + k * 50, 195, 325 + k * 50, 228, GR, 8) for k in range(4)) + T(540, 215, 'small push from above', 's', 'start')
    + ''.join(barrow(335 + k * 40, 530, 335 + k * 40, 405, UP, 12) for k in range(4)) + T(540, 520, 'big push from below', 's', 'start')
    + thin(90, 125, 90, 560, INK, 4) + ''.join(thin(80, y, 100, y, INK, 3) for y in (125, 230, 335, 440, 545)) + T(130, 150, 'surface', 's', 'start') + T(130, 555, 'deep', 's', 'start'))
def bottle(x, y, s=1, f='#7ab648'): return sc(bk.replace('#7ab648', f), x, y, s)
put(U2, 'expl.6', title('Gravity and upthrust, three bottles') + rect(60, 110, 680, 470, '#7cc4ee', 6) + waveline(60, 740, 200) + rect(60, 560, 680, 20, '#a9794a', 0)
    + bottle(180, 240, .8) + barrow(180, 240, 180, 320, GR, 14) + barrow(180, 240, 180, 160, UP, 14) + T(180, 140, 'afloat: equal', 's')
    + bottle(400, 380, .8) + barrow(400, 380, 400, 460, GR, 14) + barrow(400, 380, 400, 300, UP, 14) + T(400, 278, 'hangs: equal', 's')
    + bottle(620, 470, .8) + barrow(620, 470, 620, 550, GR, 14) + barrow(620, 470, 620, 430, UP, 14) + barrow(680, 556, 680, 516, GREY, 10) + T(620, 400, 'sunk: gravity bigger', 's') + T(680, 500, 'floor', 's'))
put(U2, 'expl.7', title('A sinking coin: the push builds up') + rect(100, 100, 300, 460, '#7cc4ee', 8)
    + ''.join(coin(250, y) + barrow(250, y + 22, 250, y + 22 + 80, GR, 12) + barrow(250, y + 22, 250, y + 22 + ul, UP, 12) for y, ul in ((150, 25), (300, 55), (450, 80)))
    + T(420, 190, 'short push up: speeds up', 's', 'start') + T(420, 340, 'longer: speeds up less', 's', 'start') + T(420, 490, 'equal: steady speed', 's', 'start')
    + f'<path class="o n" d="M580,300 L580,110"/>'.replace('M580,300 L580,110', 'M470,560 L470,570') * 0)
put(U2, 'expl.7', title('A sinking coin: the push builds up') + rect(60, 100, 260, 460, '#7cc4ee', 8)
    + ''.join(coin(190, y) + barrow(190, y + 24, 190, y + 24 + 80, GR, 12) + barrow(160, y + 24, 160, y + 24 + ul, UP, 12) for y, ul in ((150, 25), (300, 55), (450, 80)))
    + T(335, 195, 'push up is short', 's', 'start') + T(335, 345, 'longer', 's', 'start') + T(335, 495, 'equal: steady', 's', 'start')
    + f'<path class="o n" d="M570,460 L570,160 M570,460 L760,460"/>' + wl([(570, 460), (610, 360), (650, 300), (690, 280), (730, 278), (755, 278)], RED, 6) + T(570, 135, 'speed', 's') + T(740, 495, 'time', 's') + T(670, 250, 'then level', 's'))
put(U2, 'expl.8', title('Why a vent keeps a parachute steady') + para(210, 220, 110, RED, True) + barrow(210, 100, 210, 55, UP, 10).replace('M', 'M') + T(210, 470, 'with a vent: falls straight', 's') + T(210, 500, 'air rises through the hole', 's')
    + para(590, 260, 110, '#f6c744', False, 14) + arrow(500, 300, 450, 370) + T(590, 470, 'no vent: air spills', 's') + T(590, 500, 'from one edge, it tilts', 's'))

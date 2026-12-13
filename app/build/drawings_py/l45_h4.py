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
put(U1, 'term.22', title('Governor: spinning balls') + sc(governor(), 310, 110, 1.2) + T(150, 400, 'balls fly out', 's') + T(150, 428, 'when it spins fast', 's') + T(640, 565, 'steam engine below', 's') + arc(430, 270, 150, -60, 60, False).replace('class="o n"', 'class="o n" style="stroke-dasharray:8 6;stroke-width:3"'))

# expl
put(U1, 'expl.3', title('Big things answer slowly') + ground(480, '#e6c98a')
    + f'<path d="M180,480 L250,300" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="M180,480 L250,300" stroke="{YEL}" stroke-width="14" stroke-linecap="round"/>' + dashed([(180, 480), (180, 360)]) + T(180, 520, 'short pencil', 's') + T(180, 550, 'tips quickly', 's')
    + f'<path d="M520,480 L660,130" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="M520,480 L660,130" stroke="{BROWN}" stroke-width="14" stroke-linecap="round"/>' + dashed([(520, 480), (520, 90)]) + T(540, 520, 'long stick', 's', 'start') + T(540, 550, 'tips slowly', 's', 'start')
    + clock(180, 190, 55, .12) + T(180, 280, 'short time', 's') + clock(400, 190, 55, .6) + T(400, 280, 'long time', 's'))
put(U1, 'expl.5', title('Three small loops in the body') + sc(brain('#ffb347', hypo=True), 250, 280, .95) + T(250, 520, 'brainstem and hypothalamus', 's')
    + f'<path class="o" d="M520,380 C560,330 620,350 700,340 C730,338 740,375 700,385 C640,395 600,420 560,430 C520,440 490,410 520,380Z" fill="#f6c744"/>' + T(615, 520, 'pancreas', 's')
    + ''.join(arc(cx, cy, rr, 20, 320).replace('class="o n"', 'class="o n" style="stroke-width:3;stroke:#e8593b"') for cx, cy, rr in ((245, 316, 36), (282, 405, 60), (612, 385, 78))))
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
    + streamrow(465, f'<path class="o" d="M230,465 C250,420 330,420 380,465 C330,510 250,510 230,465Z" fill="#7ab648"/>' + poly([(380, 465), (410, 450), (410, 480)], '#7ab648').replace('class="o"', 'class="o"'), 0, 'fish shape', 'almost none'))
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
put(U2, 'expl.7', title('A sinking coin: the push builds up') + rect(60, 100, 260, 460, '#7cc4ee', 8)
    + ''.join(coin(190, y) + barrow(190, y + 24, 190, y + 24 + 80, GR, 12) + barrow(150, y, 150, y - ul, UP, 12) for y, ul in ((150, 25), (300, 55), (450, 80)))
    + T(335, 195, 'push up is short', 's', 'start') + T(335, 345, 'longer', 's', 'start') + T(335, 495, 'equal: steady', 's', 'start')
    + f'<path class="o n" d="M570,460 L570,160 M570,460 L760,460"/>' + wl([(570, 460), (610, 360), (650, 300), (690, 280), (730, 278), (755, 278)], RED, 6) + T(570, 135, 'speed', 's') + T(740, 495, 'time', 's') + T(670, 250, 'then level', 's'))
put(U2, 'expl.8', title('Why a vent keeps a parachute steady') + para(210, 250, 110, RED, True) + barrow(210, 165, 210, 105, UP, 12) + T(210, 500, 'with a vent: falls straight', 's') + T(210, 530, 'air rises through the hole', 's')
    + para(590, 250, 110, '#f6c744', False, 14) + arrow(500, 300, 450, 370) + T(590, 500, 'no vent: air spills', 's') + T(590, 530, 'from one edge, it tilts', 's'))
put(U2, 'expl.9', title('Squashed air in front of the capsule') + stars(50)
    + ''.join(el(300, 385, 130 - k * 20, 50 - k * 8, c) for k, c in ((0, '#ff9a3d'), (1, '#ffc24d'), (2, '#fff1a0'))).replace('class="o"', '')
    + f'<path class="o" d="M265,160 L335,160 L385,330 L215,330Z" fill="#c9ced8"/>' + circ(300, 230, 22, '#cfe9f7') + f'<path class="o" d="M215,330 Q300,385 385,330Z" fill="#5b3a2a"/>' + T(520, 420, 'glowing squashed air', 's', 'start') + thin(515, 415, 380, 405, '#fff6e0', 2)
    + barrow(300, 90, 300, 140, '#fff6e0', 10) + T(400, 110, 'falling fast', 's', 'start') + T(520, 340, 'heat shield', 's', 'start') + thin(515, 335, 360, 350, '#fff6e0', 2)
    + circ(640, 140, 110, '#fff6e0') + rect(570, 110, 140, 90, '#cfe9f7', 6) + f'<path d="M640,160 L700,90" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' + circ(700, 90, 12, GREY) + swirls(590, 140, 3, .7) + T(640, 275, 'stirring: swirls fade', 's'), '#1f2440')
put(U2, 'expl.10', title('Friction or drag?') + thin(400, 90, 400, 590, INK, 3) + T(200, 130, 'Friction', 't') + T(600, 130, 'Drag', 't')
    + f'<polygon class="o" points="60,500 340,500 340,300" fill="#c9a06a"/>' + g(rect(-45, -50, 90, 50, '#4aa3df', 6), 220, 405, 1, -27) + barrow(215, 395, 130, 345, FR, 12) + T(200, 550, 'box held still on a slope', 's') + T(200, 575, 'friction pulls it back', 's')
    + water(420, 300, 360, 240, 1) + waveline(420, 780, 306) + boat(520, 300, .7) + T(600, 230, 'still boat: no arrow', 's') + boat(680, 440, .7) + barrow(600, 440, 440, 440, DR, 12) + T(600, 575, 'fast boat: long drag arrow', 's'))
sm = ''
put(U2, 'expl.11', title('Smooth smoke, then swirls') + rect(300, 520, 200, 24, '#c9a06a', 6) + rect(396, 380, 8, 140, '#8c5a2b', 2) + circ(400, 380, 7, RED)
    + f'<path d="M400,372 L400,270" stroke="#aeb4c0" stroke-width="12" stroke-linecap="round" fill="none"/>' + f'<path d="M400,270 C400,240 370,240 372,215 C374,185 430,195 425,165 C420,135 360,140 366,105 C372,80 410,85 420,70" stroke="#aeb4c0" stroke-width="12" stroke-linecap="round" fill="none"/>'
    + swirls(430, 180, 2, 1) + T(470, 330, 'a hand\'s width of', 's', 'start') + T(470, 358, 'smooth rising smoke', 's', 'start') + T(470, 120, 'then it breaks into swirls', 's', 'start') + thin(465, 325, 410, 320, INK, 2))

# ================= magnetic materials (L4) =================
U3 = 'sci.materials.magnetic-materials.L4'
ALU, STL, COP, BRS = '#dfe3ea', '#a9b6c8', '#c9733a', '#e0b13c'
def magnet(cx, cy, w=150, h=52, rot=0, ln='N', rn='S'):
    b = f'<path class="o" d="M{-w/2},{-h/2} L0,{-h/2} L0,{h/2} L{-w/2},{h/2}Z" fill="{RED}"/><path class="o" d="M0,{-h/2} L{w/2},{-h/2} L{w/2},{h/2} L0,{h/2}Z" fill="{BLUE}"/>'
    if ln: b += T(-w / 4, 8, ln, 't') + T(w / 4, 8, rn, 't')
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{b}</g>'
def can(x, y, s=1, f=ALU, band=BLUE):
    b = rect(-30, -45, 60, 90, f, 8) + rect(-30, -22, 60, 26, band, 0) + el(0, -45, 30, 9, '#f4f6fa') + ''.join(thin(-30, k, 30, k, INK, 2) for k in (-30, 12))
    return sc(b, x, y, s)
def steelcan(x, y, s=1): return can(x, y, s, STL, '#7a8aa3')
def bottle2(x, y, s=1): return sc(rect(-18, -36, 36, 72, '#cfe9f7', 10) + rect(-8, -50, 16, 18, '#4aa3df', 3), x, y, s)
def beltline(x0, x1, y):
    return rect(x0, y, x1 - x0, 26, '#4a4f66', 13) + circ(x0 + 14, y + 13, 18, GREY) + circ(x1 - 14, y + 13, 18, GREY)
def drum(x, y, r=60, rot=0):
    b = circ(0, 0, r, '#6b6b78') + ''.join(f'<path d="M0,0 L{r*math.sin(a):.0f},{-r*math.cos(a):.0f} A{r},{r} 0 0 1 {r*math.sin(a+math.pi/3):.0f},{-r*math.cos(a+math.pi/3):.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3"/>' for a, c in ((0, RED), (math.pi * 2 / 3, RED), (math.pi * 4 / 3, RED)))
    b += ''.join(f'<path d="M0,0 L{r*math.sin(a):.0f},{-r*math.cos(a):.0f} A{r},{r} 0 0 1 {r*math.sin(a+math.pi/3):.0f},{-r*math.cos(a+math.pi/3):.0f}Z" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>' for a in (math.pi / 3, math.pi, math.pi * 5 / 3))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}{circ(0, 0, 10, INK)}</g>'
def binb(x, y, w, h, lab): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-18},{y+h} L{x+18},{y+h}Z" fill="#8f8f98"/>' + T(x + w / 2, y + h + 30, lab, 's')
def sep_line(magnet_on=False, plastics=False):
    b = beltline(40, 400, 380) + ''.join(thin(70 + k * 36, 400, 80 + k * 36, 400, '#2a2f45', 3) for k in range(0))
    b += ''.join(can(80 + k * 66, 332, .55, ALU if k % 2 else STL, BLUE if k % 2 else '#7a8aa3') for k in range(5))
    b += drum(440, 384, 58, 15) + curve('M395,300 A60,60 0 0 1 480,310').replace('<path', '<path style="stroke-width:4"')
    b += binb(600, 440, 150, 100, 'aluminium bin')
    for k, (cx, cy) in enumerate(((520, 280), (580, 262), (640, 300))): b += can(cx, cy, .5, ALU, BLUE).replace('<g', '<g', 1)
    b += f'<path d="M500,340 Q570,200 650,420" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
    if plastics: b += bottle2(430, 470, .8) + bottle2(470, 500, .7) + f'<path class="o" d="M370,525 L510,525 L490,580 L390,580Z" fill="#c9a06a"/>'
    return b
put(U3, 'intro', title('A swishing magnet moves a can') + rect(60, 430, 680, 40, '#c9a06a', 6) + rect(100, 470, 20, 100, '#8c5a2b', 2) + rect(680, 470, 20, 100, '#8c5a2b', 2) + can(520, 372, 1.3) + magnet(330, 340, 150, 52, -5) + barrow(250, 270, 440, 270, '#fff6e0', 18) + ''.join(thin(130 + k * 8, 320 + k * 34, 210 + k * 8, 320 + k * 34, GREY, 4) for k in range(2)) + barrow(590, 360, 690, 360, GREEN, 14) + T(640, 330, 'can follows', 's') + T(345, 240, 'swish!', 't'))
def plate(x, y, w=300, h=34, f='#b9c0cc'): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w+40},{y+h} L{x+40},{y+h}Z" fill="{f}"/>' + rect(x + 40, y + h, w, 16, '#95a0b2', 0)
def eddy(cx, cy, rx=70, ry=12, n=2):
    b = ''
    for k in (1, .55)[:n]:
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*k:.0f}" ry="{ry*k:.0f}" fill="none" stroke="#e8593b" stroke-width="5"/>'
        b += f'<polygon points="{cx-9},{cy+ry*k-9:.0f} {cx-9},{cy+ry*k+9:.0f} {cx+9},{cy+ry*k:.0f}" fill="#e8593b" stroke="{INK}" stroke-width="2"/>'
    return b
put(U3, 'roots.0', title('Still magnet, moving magnet, one plate') + plate(20, 420, 270) + magnet(170, 330, 130, 44) + T(170, 270, 'still', 't') + circ(310, 280, 40, '#fff') + T(310, 293, '...', 't') + circ(285, 335, 8, '#fff') + T(170, 540, 'nothing happens', 's')
    + plate(440, 420, 270) + magnet(580, 330, 130, 44) + barrow(640, 285, 740, 285, '#fff6e0', 12) + T(580, 270, 'moving', 't') + eddy(595, 440, 100, 14) + T(595, 540, 'swirls appear', 's'))
put(U3, 'term.0', title('Ferromagnetic: strong pull') + magnet(400, 230, 260, 70) + f'<path class="o" d="M388,265 L412,265 L408,430 L400,452 L392,430Z" fill="{STL}"/>' + el(400, 270, 24, 8, '#c9d2e0') + T(400, 520, 'steel nail clings to the magnet', 's') + T(560, 400, 'nail', 's') + thin(540, 395, 415, 380, INK, 2))
put(U3, 'term.1', title('Paramagnetic: a tiny pull') + magnet(400, 170, 260, 70) + rect(325, 400, 150, 80, ALU, 6) + T(400, 450, 'aluminium', 's') + barrow(400, 390, 400, 300, UP, 8) + T(540, 340, 'very weak pull', 's', 'start'))
put(U3, 'term.2', title('Diamagnetic: a tiny push') + drop(400, 250, 1.6) + magnet(400, 450, 260, 70) + barrow(400, 380, 400, 335, FR, 8) + T(520, 350, 'very weak push', 's', 'start') + T(400, 560, 'a drop of water floats above a strong magnet', 's'))
put(U3, 'term.3', title('Eddy currents swirl in metal') + plate(190, 380, 340) + magnet(400, 300, 150, 50) + barrow(480, 235, 590, 235, '#fff6e0', 12) + eddy(410, 400, 110, 16) + T(400, 530, 'swirls in the plate under a moving magnet', 's'))
def coilw(cx, cy, n=6, r=70, col=COP):
    b = ''
    for k in range(n): b += f'<ellipse cx="{cx-100+k*40}" cy="{cy}" rx="22" ry="{r}" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="{cx-100+k*40}" cy="{cy}" rx="22" ry="{r}" fill="none" stroke="{col}" stroke-width="7"/>'
    return b
put(U3, 'term.4', title('Induction: a moving magnet lights a bulb') + coilw(400, 250, 6, 55) + magnet(160, 250, 130, 44) + barrow(100, 170, 220, 170, '#fff6e0', 12) + barrow(220, 200, 100, 200, '#fff6e0', 12) + T(160, 140, 'in and out', 's')
    + tube('M310,303 L310,480 L640,480 L640,372', 8, COP) + tube('M510,250 L640,250 L640,292', 8, COP) + circ(640, 332, 40, '#fff3a0') + ''.join(thin(*pol(640, 332, 52, a), *pol(640, 332, 72, a), '#f2a516', 5) for a in range(45, 316, 45)) + T(730, 340, 'bulb', 's'))
put(U3, 'term.5', title('Conductor: lets electricity through') + coilw(240, 300, 5, 55) + T(240, 420, 'copper coil', 's')
    + tube('M470,300 L700,300', 40, '#e8593b') + f'<rect x="684" y="276" width="30" height="48" fill="{COP}" stroke="{INK}" stroke-width="3"/>' + T(590, 400, 'plastic-coated cable', 's') + T(690, 250, 'copper inside', 's'))
put(U3, 'term.6', title('Insulator: stops electricity') + rect(120, 240, 560, 120, '#e8593b', 30) + rect(110, 275, 580, 50, COP, 4) + T(400, 440, 'plastic coat', 's') + thin(400, 420, 400, 360, INK, 2)
    + wl([(140, 300), (190, 270), (230, 330), (280, 270), (330, 330), (380, 270), (430, 300)], '#f2c200', 6) + barrow(430, 300, 500, 300, '#f2c200', 14) + barrow(560, 300, 560, 255, '#f2c200', 12) + T(560, 215, 'X', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#c0392b"') + T(400, 520, 'electricity stays in the copper', 's'))
def spoon(x, y, s=1, rot=0): return g(el(0, 60, 30, 44, STL) + rect(-6, -90, 12, 140, STL, 6), x, y, s, rot)
def tawa(x, y, s=1): return sc(el(0, 0, 130, 36, '#4a4f66') + el(0, -6, 118, 26, '#6b6f86') + rect(120, -10, 110, 20, '#4a4f66', 8), x, y, s)
put(U3, 'term.7', title('Ferrous: made with iron') + spoon(190, 300, 1.4, 20) + tawa(470, 340, 1.1) + T(190, 530, 'steel spoon', 's') + T(470, 460, 'iron tawa', 's'))
def pot(x, y, s=1, f=COP): return sc(rect(-60, -45, 120, 90, f, 14) + rect(-70, -52, 140, 14, f, 7) + rect(-92, -20, 28, 12, f, 6) + rect(64, -20, 28, 12, f, 6), x, y, s)
def diya(x, y, s=1): return sc(f'<path class="o" d="M-70,-10 Q0,60 70,-10 Q40,-24 0,-24 Q-40,-24 -70,-10Z" fill="{BRS}"/>' + f'<path class="o" d="M-6,-24 Q-30,-60 0,-92 Q30,-60 6,-24Z" fill="{ORG}"/>', x, y, s)
put(U3, 'term.8', title('Non-ferrous: no iron') + can(150, 320, 1.8) + pot(400, 340, 1.3) + diya(650, 350, 1.4) + T(150, 480, 'aluminium can', 's') + T(400, 480, 'copper pot', 's') + T(650, 480, 'brass diya', 's'))
def tumbler2(x, y, s=1): return sc(f'<path class="o" d="M-45,-70 L45,-70 L36,70 L-36,70Z" fill="{STL}"/>' + thin(-30, -30, -26, 50, '#fff', 4), x, y, s)
put(U3, 'term.9', title('Stainless steel: some pull, some not') + tumbler2(190, 340, 1.3) + magnet(190, 230, 90, 36, 0, '', '') + T(190, 490, 'tumbler: sticks at rim', 's') + T(190, 518, 'and base only', 's')
    + sc(el(0, 0, 150, 30, STL) + rect(-150, -10, 300, 20, STL, 0) + el(0, 0, 100, 18, '#d6dde8'), 570, 370, 1) + magnet(570, 322, 90, 36, 0, '', '') + T(570, 490, 'pan base: sticks well', 's'))
def heap(x, y, f): return f'<path class="o" d="M{x-80},{y} Q{x-50},{y-70} {x},{y-80} Q{x+50},{y-70} {x+80},{y}Z" fill="{f}"/>' + ''.join(dot(x + dx, y - dy, 6, INK) for dx, dy in ((-30, 14), (0, 40), (28, 20), (-8, 12), (44, 8)))
put(U3, 'term.10', title('Alloy: two metals melted together') + heap(140, 300, COP) + T(140, 335, 'copper', 's') + heap(140, 470, '#b8c1cf') + T(140, 505, 'zinc', 's') + barrow(240, 270, 450, 360, '#fff6e0', 14) + barrow(240, 440, 450, 390, '#fff6e0', 14)
    + sc(f'<path class="o" d="M-70,50 Q-80,-30 0,-60 Q80,-30 70,50Z" fill="{BRS}"/>' + circ(0, 62, 14, BRS) + thin(0, -60, 0, -90, INK, 5), 580, 360, 1.3) + T(580, 490, 'brass bell', 's') + T(580, 530, 'copper + zinc = brass', 't').replace('580', '540'))
put(U3, 'term.11', title('Cold work: bend it without heat') + rect(250, 380, 300, 120, '#6b6b78', 8) + rect(200, 340, 200, 60, '#4a4f66', 6) + rect(400, 340, 150, 60, '#4a4f66', 6) + rect(550, 400, 130, 22, GREY, 8) + circ(690, 411, 18, GREY) + thin(690, 380, 690, 440, INK, 5)
    + f'<path d="M300,342 L300,250 Q300,170 380,170 L470,170 Q540,170 540,230" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/><path d="M300,342 L300,250 Q300,170 380,170 L470,170 Q540,170 540,230" fill="none" stroke="{STL}" stroke-width="16" stroke-linecap="round"/>' + el(540, 255, 20, 30, STL) + T(400, 130, 'steel spoon bent in a vice', 's') + T(400, 560, 'no flame: only force', 's'))
put(U3, 'term.12', title('Induction stove: glass top') + rect(100, 400, 600, 150, '#c9a06a', 10) + rect(120, 380, 560, 30, '#2a2f45', 6) + sc(el(0, 0, 130, 22, STL) + rect(-130, -80, 260, 80, STL, 8) + rect(130, -60, 90, 16, STL, 6), 400, 320, 1) + T(400, 480, 'cooker under the glass', 's') + T(400, 580, 'steel pan sits on the glass', 's'))
put(U3, 'term.13', title('Magnetic separator lifts steel') + beltline(40, 760, 420) + ''.join(steelcan(90 + k * 45 + (k % 2) * 10, 390 - (k % 3) * 20, .55) for k in range(7)) + rect(300, 110, 200, 90, '#6b6b78', 8) + magnet(400, 155, 180, 60, 0, '', '') + ''.join(steelcan(330 + k * 70, 270 + (k % 2) * 26, .5) for k in range(3)) + ''.join(barrow(330 + k * 70, 350, 330 + k * 70, 310, GREEN, 8) for k in range(3)) + T(640, 300, 'steel cans fly up', 's') + T(150, 495, 'mixed heap', 's'))
put(U3, 'term.14', title('Eddy current separator') + sep_line() + T(400, 190, 'spinning magnet drum', 's') + T(160, 250, 'belt', 's'))
put(U3, 'term.16', title('Rust: iron and air and water') + g(f'<path class="o" d="M-12,-130 L12,-130 L10,100 L0,130 L-10,100Z" fill="{STL}"/>' + el(0, -134, 34, 9, '#c9d2e0'), 220, 330, 1.3, 20) + g(f'<path class="o" d="M-12,-130 L12,-130 L10,100 L0,130 L-10,100Z" fill="#a0522d"/>' + el(0, -134, 34, 9, '#b8683a') + ''.join(dot(dx, dy, 6, '#8b3a1a') for dx, dy in ((-6, -60), (4, -20), (-5, 30), (5, 70))), 560, 330, 1.3, 20) + T(220, 540, 'clean new nail', 's') + T(560, 540, 'rusty nail', 's'))
def crushed(x, y, s=1, f=ALU): return sc(poly([(-40, 10), (-25, -35), (10, -20), (35, -40), (45, 5), (20, 30), (-15, 25)], f) + thin(-20, -10, 15, 5, INK, 3), x, y, s)
put(U3, 'term.17', title('Recycling: old cans become new cans') + ''.join(crushed(110 + (k % 3) * 70 + (k // 3) * 30, 440 - (k // 3) * 50, 1.0, ALU if k % 2 else '#c4cbd6') for k in range(7)) + T(190, 520, 'crushed cans', 's') + barrow(330, 380, 450, 380, '#fff6e0', 14) + ''.join(can(520 + (k % 3) * 70, 440 - (k // 3) * 90, .9, '#f4f6fa', BLUE) for k in range(6)) + T(590, 540, 'new shiny cans', 's'))
def col3(x, head, obj, arrows, lab):
    return T(x, 120, head, 't') + magnet(x, 220, 130, 44, 0, '', '') + obj + arrows + T(x, 520, lab, 's')
put(U3, 'expl.0', title('Three kinds of answer to a magnet') + col3(150, 'strong pull', f'<path class="o" d="M138,400 L162,400 L158,470 L150,490 L142,470Z" fill="{STL}"/>', barrow(150, 380, 150, 262, GREEN, 20), 'iron nail')
    + col3(400, 'very weak pull', rect(350, 400, 100, 70, ALU, 6), barrow(400, 385, 400, 330, UP, 6), 'aluminium block') + col3(650, 'very weak push', drop(650, 430, 1.4), barrow(650, 330, 650, 395, FR, 6), 'drop of water')
    + thin(275, 100, 275, 540, INK, 2) + thin(525, 100, 525, 540, INK, 2))
def tbl_can_scene(mag_x, moving, bubble):
    b = rect(60, 430, 680, 40, '#c9a06a', 6) + rect(100, 470, 20, 100, '#8c5a2b', 2) + rect(680, 470, 20, 100, '#8c5a2b', 2) + can(480, 372, 1.3) + magnet(mag_x, 345, 150, 52, 0)
    if moving: b += barrow(mag_x - 80, 270, mag_x + 40, 270, '#fff6e0', 14) + barrow(540, 360, 640, 360, GREEN, 14)
    if bubble: b += circ(600, 280, 44, '#fff') + T(600, 295, '...', 't') + circ(550, 330, 9, '#fff')
    return b
put(U3, 'expl.1', title('The can follows a moving magnet') + tbl_can_scene(220, True, False) + T(640, 330, 'follows', 's'))
put(U3, 'expl.2', title('Swirls inside the metal') + plate(160, 380, 400) + magnet(330, 290, 160, 52) + barrow(260, 220, 400, 220, '#fff6e0', 14) + eddy(380, 408, 140, 17) + T(400, 540, 'curved arrows swirl round in the plate', 's'))
put(U3, 'expl.3', title('A magnet falls slowly in a copper pipe') + rect(300, 90, 200, 440, '#d68a52', 30) + rect(325, 90, 150, 440, '#f2d9bd', 0) + magnet(400, 300, 60, 150, 0, '', '').replace('<g transform="translate(400 300) rotate(0)">', '<g transform="translate(400 300) rotate(90)">')
    + ''.join(f'<ellipse cx="400" cy="{y}" rx="68" ry="12" fill="none" stroke="#e8593b" stroke-width="5"/><polygon points="460,{y+3} 478,{y+3} 469,{y+17}" fill="#e8593b" stroke="{INK}" stroke-width="2"/>' for y in (170, 440)) + barrow(400, 330, 400, 410, GR, 12) + barrow(560, 340, 560, 250, GREEN, 18) + T(640, 300, 'push up', 's') + T(560, 400, 'copper pipe', 's').replace('560', '640') + T(220, 440, 'swirls in', 's') + T(220, 468, 'the pipe', 's'))
def slit_plate(x, slits, rings):
    b = rect(x, 200, 280, 200, '#b9c0cc', 6)
    for k in range(slits): b += rect(x + 40 + k * 28, 215, 10, 170, CREAM, 3)
    return b
put(U3, 'expl.4', title('Slits break up the swirls') + rect(60, 200, 280, 200, '#b9c0cc', 6) + ''.join(f'<ellipse cx="200" cy="300" rx="{r}" ry="{int(r*.7)}" fill="none" stroke="#e8593b" stroke-width="5"/>' for r in (110, 70, 30)) + T(200, 460, 'solid plate: big swirls', 's')
    + rect(460, 200, 280, 200, '#b9c0cc', 6) + ''.join(rect(485 + k * 26, 212, 10, 176, CREAM, 3) for k in range(9)) + ''.join(f'<ellipse cx="{498+k*26+13}" cy="{y}" rx="9" ry="12" fill="none" stroke="#e8593b" stroke-width="3"/>' for k in range(8) for y in (250, 300, 350)) + T(600, 460, 'plate with slits: tiny swirls', 's') + thin(400, 120, 400, 520, INK, 2))
put(U3, 'expl.5', title('Sorting scrap: magnet, then spinning drum') + beltline(30, 430, 440) + ''.join(steelcan(60 + k * 45, 400, .5) for k in range(3)) + ''.join(can(300 + k * 45, 400, .5, ALU, BLUE) for k in range(3)) + rect(70, 170, 170, 80, '#6b6b78', 8) + magnet(155, 205, 140, 50, 0, '', '') + ''.join(steelcan(100 + k * 55, 310 + (k % 2) * 25, .5) for k in range(3)) + ''.join(barrow(100 + k * 55, 380, 100 + k * 55, 345, GREEN, 8) for k in range(3))
    + drum(470, 450, 48, 15) + ''.join(can(540 + k * 60, 340 - (k % 2) * 30, .45, ALU, BLUE) for k in range(3)) + f'<path d="M520,400 Q600,250 690,470" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + binb(610, 480, 150, 80, '') + T(685, 585, 'aluminium bin', 's') + T(155, 130, 'steel lifted away', 's') + T(470, 540, 'spinning magnet drum', 's'))
put(U3, 'expl.6', title('An induction cooker heats the pan itself') + rect(100, 430, 600, 110, '#c9a06a', 10) + rect(120, 410, 560, 24, '#2a2f45', 6) + coilw(400, 480, 6, 30).replace('stroke-width="14"', 'stroke-width="10"') + T(400, 565, 'coil under the glass', 's')
    + sc(el(0, 0, 130, 20, STL) + rect(-130, -70, 260, 70, STL, 8) + rect(130, -50, 90, 16, STL, 6), 400, 400, 1) + ''.join(f'<path d="M{400+d*sgn},470 C{400+d*sgn*2.2},{430} {400+d*sgn*1.8},{360} {400+d*sgn*.8},{336}" fill="none" stroke="#e8593b" stroke-width="4" stroke-dasharray="9 6"/>' for d in (50, 100) for sgn in (-1, 1)) + T(400, 250, 'field lines pass into the steel pan', 's'))
put(U3, 'expl.7', title('Where a magnet sticks on a tumbler') + tumbler2(400, 320, 2.2) + ''.join(dot(400 + dx, 168, 8, RED) for dx in (-80, 80)) + ''.join(dot(400 + dx, 474, 8, RED) for dx in (-60, 0, 60)) + T(580, 170, 'rim: sticks', 's', 'start') + thin(570, 165, 495, 168, INK, 2) + T(580, 480, 'base: sticks', 's', 'start') + thin(570, 475, 470, 474, INK, 2) + T(580, 330, 'smooth wall: none', 's', 'start') + thin(570, 325, 480, 320, INK, 2))
put(U3, 'expl.9', title('Rust flakes off; iron lies underneath') + g(f'<path class="o" d="M-30,-190 L30,-190 L24,170 L0,230 L-24,170Z" fill="#a0522d"/>' + f'<path class="o" d="M-12,-190 L12,-190 L10,150 L0,190 L-10,150Z" fill="{STL}"/>' + ''.join(el(dx, dy, 9, 6, '#6b3a1a', 30) for dx, dy in ((-24, -120), (22, -60), (-22, 20), (24, 90), (-18, 140))) + el(0, -194, 44, 11, '#b8683a'), 330, 310, 1.1, 18)
    + T(590, 190, 'brown flaky rust', 's', 'start') + thin(585, 190, 450, 240, INK, 2) + T(590, 400, 'grey iron core', 's', 'start') + thin(585, 395, 400, 330, INK, 2))
def rover(x, y, s=1):
    b = rect(-90, -50, 180, 60, '#e8e0d0', 10) + rect(-30, -90, 70, 40, '#c9ced8', 6) + ''.join(circ(dx, 25, 24, '#2a2f45') + circ(dx, 25, 8, GREY) for dx in (-70, 0, 70))
    b += tube('M90,-20 L150,-60 L190,-20', 8, GREY) + rect(180, -22, 46, 30, '#6b6b78', 6) + dot(196, -8, 5, '#2a2f45')
    return sc(b, x, y, s)
put(U3, 'expl.10', rect(-10, 0, 820, 360, '#f2b79a', 0) + rect(-10, 360, 820, 250, '#c0583b', 0) + title('A rover with a magnet on its arm') + rover(340, 330, 1.6)
    + ''.join(dot(x, y, 3, '#2a2f45') for x, y in ((640, 380), (360, 470), (190, 540), (600, 520), (90, 430))) + T(640, 200, 'dark dust clings', 's') + thin(640, 215, 640, 260, INK, 2) + T(400, 575, 'iron-rich dust on a red plain', 's') + ''.join(dot(x, y, 4, '#2a2f45') for x, y in ((650, 300), (668, 296), (684, 312), (660, 322), (676, 330), (690, 300), (655, 336), (700, 322))))
put(U3, 'expl.11', title('A can answers only a moving magnet') + rect(30, 420, 340, 30, '#c9a06a', 6) + can(260, 372, 1.0) + magnet(120, 330, 110, 44, 0) + circ(290, 230, 46, '#fff') + T(290, 245, '...', 't') + circ(250, 290, 9, '#fff') + T(200, 490, 'still magnet: nothing', 's')
    + rect(430, 420, 340, 30, '#c9a06a', 6) + can(660, 372, 1.0) + magnet(500, 330, 110, 44, 0) + barrow(450, 280, 560, 280, '#fff6e0', 12) + barrow(690, 400, 760, 400, GREEN, 12) + T(600, 490, 'moving magnet: can rolls', 's') + thin(400, 100, 400, 560, INK, 2))
put(U3, 'story.4', title('Cans leap, bottles drop') + sep_line(False, True).replace('', '') + T(300, 570, 'plastic bottles drop into the basket', 's').replace('300', '250'))

# ================= adding waves (L5) =================
U4 = 'sci.sound.adding-waves.L5'
def wv(x0, x1, y, amp, wlen, ph=0, col=BLUE, w=7): return wl(sine(x0, y, x1 - x0, amp, wlen, ph, 4), col, w)
def pk(x0, wlen, ph, y, amp, kind, xmax, col=RED, r=10):
    # kind 'crest' -> sin=-1, 'trough' -> sin=+1
    b = ''; base = (-math.pi / 2 if kind == 'crest' else math.pi / 2) - ph
    k = math.ceil(-base / (2 * math.pi) - 1e-9)
    while True:
        i = wlen * (base / (2 * math.pi) + k); k += 1
        if x0 + i > xmax: break
        if i >= 0: b += dot(x0 + i, y + (-amp if kind == 'crest' else amp), r, col)
    return b
def ear(x, y, s=1, f='#e9b48e'):
    return sc(f'<path class="o" d="M0,-90 C70,-100 100,-40 80,20 C70,60 30,70 30,110 C30,150 -30,150 -40,100 L-40,60 C-80,40 -90,-70 0,-90Z" fill="{f}"/><path d="M0,-55 C40,-60 55,-20 40,10 C30,30 10,40 10,60" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>', x, y, s)
def headphone(x, y, s=1):
    return sc(f'<path d="M-130,40 C-130,-130 130,-130 130,40" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M-130,40 C-130,-130 130,-130 130,40" fill="none" stroke="#6b6b78" stroke-width="18" stroke-linecap="round"/>' + rect(-165, 10, 70, 110, '#e8593b', 26) + rect(95, 10, 70, 110, '#e8593b', 26), x, y, s)
def mic(x, y, s=1): return sc(rect(-22, -60, 44, 90, '#6b6b78', 22) + ''.join(thin(-22, k, 22, k, '#c9ced8', 3) for k in (-40, -20, 0)) + f'<path d="M-40,0 A40,40 0 0 0 40,0" fill="none" stroke="{INK}" stroke-width="6"/>' + thin(0, 40, 0, 80, INK, 6) + rect(-30, 76, 60, 10, '#4a4f66', 4), x, y, s)
def fork(x, y, s=1, rot=0): return g(f'<path d="M-24,-120 L-24,10 Q-24,34 0,34 Q24,34 24,10 L24,-120" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M-24,-120 L-24,10 Q-24,34 0,34 Q24,34 24,10 L24,-120" fill="none" stroke="{STEEL}" stroke-width="10" stroke-linecap="round"/>' + rect(-9, 32, 18, 90, STEEL, 5), x, y, s, rot)
def cap_wave(x0, y, L, amp, wlen, ph=0, col=BLUE): return wv(x0, x0 + L, y, amp, wlen, ph, col)

# intro
def fan(x):
    return f'<line x1="{x}" y1="0" x2="{x}" y2="95" stroke="{INK}" stroke-width="8"/>' + rect(x - 24, 90, 48, 26, '#6b6b78', 8) + ''.join(el(x + dx, 140 + dy, 60, 14, '#c9a06a', r) for dx, dy, r in ((-70, 0, -8), (70, 0, 8)))
env = [(x, 480 + 62 * math.sin(x / 11) * math.cos(x / 105)) for x in range(80, 721, 4)]
put(U4, 'intro', title('Two fans, one swelling hum') + rect(0, 0, 800, 18, '#8c8c98', 0) + sc(fan(170) + fan(630), 0, 40) + ''.join(arc(170, 200, 60 + k * 45, 40, 140, False).replace('class="o n"', 'class="o n" style="stroke:#4aa3df;stroke-width:5"') for k in range(3)) + ''.join(arc(630, 200, 60 + k * 45, -140, -40, False).replace('class="o n"', 'class="o n" style="stroke:#4aa3df;stroke-width:5"') for k in range(3))
    + wl(env, BLUE, 6) + T(400, 390, 'the two add: loud, soft, loud, soft', 's') + thin(80, 480, 720, 480, GREY, 2))
put(U4, 'term.0', title('A plate that buzzes') + rect(250, 480, 300, 40, '#6b6b78', 6) + ''.join(f'<path d="M390,480 L390,170 L410,170 L410,480Z" fill="{STEEL}" stroke="{INK}" stroke-width="4" transform="rotate({a} 400 480)" opacity="{o}"/>' for a, o in ((-6, .35), (6, .35), (0, 1))) + ''.join(thin(300 - k * 12, 200 + k * 30, 340 - k * 6, 200 + k * 30, INK, 4) + thin(460 + k * 12, 200 + k * 30, 500 + k * 6, 200 + k * 30, INK, 4) for k in range(3)) + T(400, 565, 'it shakes: buzz', 's').replace('it shakes', 'the plate shakes'))
put(U4, 'term.1', title('A pebble makes a ring') + water(0, 150, 800, 450, .9).replace('opacity="0.9"', 'opacity=".55"') + ''.join(f'<ellipse cx="400" cy="380" rx="{r}" ry="{int(r*.35)}" fill="none" stroke="{BLUE}" stroke-width="{7-k}"/>' for k, r in enumerate((40, 110, 190, 270, 350))) + circ(400, 190, 18, GREY) + barrow(400, 210, 400, 335, '#fff6e0', 10) + T(400, 570, 'rings spread outwards', 's'), CREAM)
b = ''
for row in range(5):
    for k in range(13):
        x = 70 + k * 56 + 18 * math.sin(k * math.pi / 3.2 * 1) * (1 if True else 0)
        b += dot(x, 190 + row * 50, 8, '#4aa3df')
put(U4, 'term.2', title('Sound squeezes and spreads air') + b + ''.join(rect(70 + k * 56 + 10, 150, 6, 270, 'none', 0).replace('fill="none"', 'fill="none" stroke="none"') for k in range(0)) + T(200, 470, 'squeezed', 's') + T(305, 470, 'spread out', 's').replace('305', '330') + barrow(80, 530, 720, 530, GREEN, 14) + T(400, 565, 'sound travels this way', 's'))
w0 = 190
put(U4, 'term.3', title('Crests: the tops') + wv(40, 760, 300, 90, 240, 0) + pk(40, 240, 0, 300, 90, 'crest', 760) + T(400, 520, 'each dot is a crest', 's'))
put(U4, 'term.4', title('Troughs: the bottoms') + wv(40, 760, 300, 90, 240, 0) + pk(40, 240, 0, 300, 90, 'trough', 760, BLUE) + T(400, 520, 'each dot is a trough', 's'))
put(U4, 'term.5', title('Wavelength: crest to crest') + wv(40, 760, 340, 90, 330, 0) + pk(40, 330, 0, 340, 90, 'crest', 760) + dashed([(205 - 0, 250), (205, 170)], INK, 3) + dashed([(535, 250), (535, 170)], INK, 3) + barrow(215, 180, 525, 180, GREEN, 8) + barrow(525, 180, 215, 180, GREEN, 8) + T(370, 150, 'wavelength', 't'))
put(U4, 'term.6', title('Amplitude: how tall') + wv(40, 760, 200, 90, 250, 0) + thin(40, 200, 760, 200, GREY, 2) + T(120, 120, 'tall: loud', 's') + wv(40, 760, 450, 35, 250, 0, GREEN) + thin(40, 450, 760, 450, GREY, 2) + T(120, 530, 'small: quiet', 's') )
put(U4, 'term.7', title('Frequency: crests per second') + wv(40, 520, 350, 40, 120, 0) + rect(560, 260, 14, 250, '#8c5a2b', 2) + circ(567, 255, 12, RED) + clock(660, 180, 70, .08) + T(660, 285, 'one second', 's') + ''.join(arrow(480 - k * 0, 300, 545, 300) for k in range(1)) + T(300, 470, 'count the crests passing the post', 's'))
put(U4, 'term.8', title('Hertz: waves per second') + fork(220, 300, 1.5) + wv(330, 330, 300, 0, 10) + T(560, 330, '440', 't').replace('class="t"', 'class="t" style="font-size:120px"') + T(560, 400, 'hertz', 't') + T(220, 520, 'tuning fork', 's'))
st = ''.join(rect(100 + k * 75, 470 - k * 50, 75, 50 + k * 50, '#c9a06a', 0) for k in range(8))
def note(x, y, f=RED): return circ(x, y, 17, f) + thin(x + 16, y, x + 16, y - 70, INK, 5)
put(U4, 'term.9', title('High note, low note') + st + note(180, 440 - 0) + T(190, 370, 'low', 't') + note(640, 100 + 50 + 0, BLUE) + T(560, 130, 'high', 't'))
def rings(cx, cy, n=5, step=40, col=BLUE): return ''.join(circ(cx, cy, step * (k + 1), 'none').replace('fill="none"', f'fill="none" stroke="{col}" stroke-width="5"').replace('class="o"', '') for k in range(n))
put(U4, 'term.10', title('Two sets of rings cross') + rings(300, 310, 5, 40, BLUE) + rings(500, 310, 5, 40, RED) + dot(300, 310, 8) + dot(500, 310, 8) + T(400, 570, 'where they cross, they add or cancel', 's'))
put(U4, 'term.11', title('In step: crests side by side') + wv(40, 760, 180, 60, 240, 0) + wv(40, 760, 430, 60, 240, 0, RED) + pk(40, 240, 0, 180, 60, 'crest', 760, INK, 8) + pk(40, 240, 0, 430, 60, 'crest', 760, INK, 8) + ''.join(dashed([(40 + 60 + 240 * k, 120), (40 + 60 + 240 * k, 370)], GREY, 2) for k in range(3)) + T(400, 560, 'crest meets crest', 's'))
put(U4, 'term.12', title('Out of step: crest meets trough') + wv(40, 760, 180, 60, 240, 0) + wv(40, 760, 430, 60, 240, math.pi, RED) + pk(40, 240, 0, 180, 60, 'crest', 760, INK, 8) + pk(40, 240, math.pi, 430, 60, 'trough', 760, INK, 8) + ''.join(dashed([(40 + 60 + 240 * k, 120), (40 + 60 + 240 * k, 370)], GREY, 2) for k in range(3)) + T(400, 560, 'crest meets trough', 's'))
put(U4, 'term.13', title('A wave carries energy') + water(0, 360, 800, 240, .4) + wv(40, 760, 350, 30, 200, 0) + ''.join(circ(x, y, r, '#fff3a0').replace('class="o"', 'class="o"') for x, y, r in ((660, 300, 34),)) + ''.join(thin(*pol(660, 300, 48, a), *pol(660, 300, 66, a), '#f2a516', 5) for a in range(0, 360, 45)) + barrow(120, 250, 540, 250, '#fff6e0', 16) + T(330, 215, 'the wave moves on, carrying the glow', 's'))
put(U4, 'term.14', title('Noise cancelling: a flipped wave') + headphone(400, 230, 1.5) + wv(165, 245, 330, 26, 40, 0, '#fff6e0', 6) + wv(555, 635, 330, 26, 40, math.pi, '#fff6e0', 6) + T(240, 475, 'noise in', 's') + T(560, 475, 'flipped copy', 's'))
put(U4, 'term.15', title('A microphone catches sound') + mic(240, 300, 2) + wv(330, 700, 300, 40, 90, 0) + T(240, 520, 'microphone', 's') + T(520, 380, 'sound wave', 's'))
put(U4, 'term.16', title('A chip on a board') + rect(120, 130, 560, 340, '#3b8f5a', 18) + ''.join(thin(130, 160 + k * 38, 280, 160 + k * 38, '#f6c744', 4) + thin(520, 160 + k * 38, 670, 160 + k * 38, '#f6c744', 4) for k in range(8)) + rect(300, 200, 200, 200, '#2a2f45', 10) + ''.join(thin(300, 226 + k * 40, 276, 226 + k * 40, STEEL, 8) + thin(500, 226 + k * 40, 524, 226 + k * 40, STEEL, 8) for k in range(4)) + circ(320, 220, 7, '#9aa0ab') + T(400, 510, 'a small chip', 's'))
put(U4, 'term.17', title('A rogue wave stands tall') + water(0, 330, 800, 270, .5) + wl([(x, 400 + 22 * math.sin(x / 38) - 190 * math.exp(-((x - 400) / 55) ** 2)) for x in range(20, 781, 4)], BLUE, 7) + T(400, 570, 'one wave much taller than the rest', 's'))
put(U4, 'term.18', title('Standing wave: a rope with one loop') + rect(60, 220, 30, 220, '#6b6b78', 6) + rect(710, 220, 30, 220, '#6b6b78', 6) + wl([(90 + i, 330 - 90 * math.sin(math.pi * i / 620)) for i in range(0, 621, 4)], BLUE, 8) + wl([(90 + i, 330 + 90 * math.sin(math.pi * i / 620)) for i in range(0, 621, 4)], BLUE, 4).replace('stroke="#4aa3df"', 'stroke="#4aa3df" opacity=".5"') + dot(90, 330, 10) + dot(710, 330, 10) + T(400, 520, 'one loop between two fixed ends', 's'))
def loops(x0, x1, y, n, amp):
    L = x1 - x0
    return wl([(x0 + i, y - amp * math.sin(n * math.pi * i / L)) for i in range(0, int(L) + 1, 3)], BLUE, 7) + wl([(x0 + i, y + amp * math.sin(n * math.pi * i / L)) for i in range(0, int(L) + 1, 3)], BLUE, 4).replace('stroke="#4aa3df"', 'stroke="#4aa3df" opacity=".5"')
put(U4, 'term.19', title('Nodes: the still points') + rect(60, 200, 24, 200, '#6b6b78', 6) + rect(716, 200, 24, 200, '#6b6b78', 6) + loops(84, 716, 300, 2, 90) + ''.join(dot(84 + k * 316, 300, 12, RED) for k in range(3)) + T(400, 480, 'red dots stay still', 's'))
put(U4, 'term.20', title('One, two, three loops') + ''.join(loops(100, 700, y, n, 45) + dot(100, y, 8) + dot(700, y, 8) + T(60, y + 8, str(n), 't') for y, n in ((150, 1), (320, 2), (490, 3))))
put(U4, 'term.21', title('Many loops: a high overtone') + rect(60, 210, 24, 180, '#6b6b78', 6) + rect(716, 210, 24, 180, '#6b6b78', 6) + loops(84, 716, 300, 6, 70) + T(400, 480, 'more loops, higher note', 's'))
put(U4, 'term.22', title('Microwaves bounce inside the oven') + rect(120, 150, 560, 340, '#c9ced8', 16) + rect(150, 180, 380, 280, '#2a2f45', 8) + wv(165, 515, 320, 40, 70, 0, '#ffd84a', 5) + rect(560, 180, 90, 200, '#9aa0ab', 6) + circ(605, 430, 18, RED) + el(340, 440, 80, 10, '#fff6e0') + T(400, 555, 'waves fill the box and warm the food', 's'))
put(U4, 'term.23', title('Beats: swell and fade') + thin(40, 300, 760, 300, GREY, 2) + wl([(x, 300 + 110 * math.sin(x / 9) * math.cos(x / 70)) for x in range(40, 761, 3)], BLUE, 5) + wl([(x, 300 - 110 * abs(math.cos(x / 70))) for x in range(40, 761, 6)], RED, 3).replace('stroke="#e8593b"', 'stroke="#e8593b" stroke-dasharray="8 6"') + wl([(x, 300 + 110 * abs(math.cos(x / 70))) for x in range(40, 761, 6)], RED, 3).replace('stroke="#e8593b"', 'stroke="#e8593b" stroke-dasharray="8 6"') + T(400, 520, 'loud, soft, loud, soft: beats', 's'))
put(U4, 'term.24', title('A pure tone: one smooth wave') + fork(180, 300, 1.4) + wv(320, 760, 300, 90, 140, 0) + T(540, 460, 'smooth wave', 's') + T(180, 520, 'tuning fork', 's'))
put(U4, 'term.25', title('Spectrum: how much of each pitch') + thin(80, 480, 740, 480, INK, 4) + thin(80, 480, 80, 120, INK, 4) + ''.join(rect(120 + k * 80, 480 - h, 50, h, c, 4) for k, (h, c) in enumerate(((330, RED), (240, ORG), (150, YEL), (90, GREEN), (160, BLUE), (60, '#9b59b6'), (30, GREY)))) + T(400, 540, 'low pitch  ->  high pitch', 's') + T(60, 110, 'strength', 's', 'start'))
put(U4, 'term.26', title('Spectrogram: time across, pitch up') + rect(100, 120, 600, 360, '#1f2440', 4) + ''.join(wl([(100 + i, 440 - (k * 70) - 12 * math.sin(i / 60 + k)) for i in range(10, 591, 6)], c, 6) for k, c in ((0, '#ffd84a'), (1, '#ffe98a'), (2, '#ffd84a'), (3, '#fff3b8'), (4, '#ffd84a'))) + thin(100, 480, 700, 480, INK, 4) + thin(100, 480, 100, 120, INK, 4) + T(400, 530, 'time', 's') + T(60, 300, 'pitch', 's').replace('x="60"', 'x="60"') + arrow(60, 260, 60, 150))
put(U4, 'term.27', title('Cochlea: a coiled tube') + ''.join(f'<path d="M400,300 ' + ' '.join(f'L{400+ (14*(t/10)**1) * math.cos(t/10 * 1) * 1:.0f},{300 + 14 * (t/10) * math.sin(t/10):.0f}' for t in range(0, 1)) + '"/>' for _ in range(0)) + f'<path d="' + 'M' + ' L'.join(f'{400 + (18 + 11 * th) * math.cos(th):.0f},{320 + (18 + 11 * th) * math.sin(th):.0f}' for th in [i / 10 for i in range(0, 130)]) + f'" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/><path d="' + 'M' + ' L'.join(f'{400 + (18 + 11 * th) * math.cos(th):.0f},{320 + (18 + 11 * th) * math.sin(th):.0f}' for th in [i / 10 for i in range(0, 130)]) + f'" fill="none" stroke="#f4b6c6" stroke-width="32" stroke-linecap="round"/>' + T(400, 570, 'a tube coiled like a snail shell', 's'))
put(U4, 'term.28', title('Basilar membrane: narrow to wide') + f'<path class="o" d="M80,290 L720,230 L720,370 L80,310Z" fill="#f4b6c6"/>' + T(120, 360, 'narrow, stiff', 's', 'start') + T(720, 420, 'wide, floppy', 's', 'end') + T(120, 220, 'high notes here', 's', 'start') + T(720, 190, 'low notes here', 's', 'end') + barrow(300, 470, 600, 470, '#fff6e0', 14) + T(450, 520, 'strip widens along the cochlea', 's'))
put(U4, 'term.29', title('Residue pitch: the missing low note') + thin(80, 480, 740, 480, INK, 4) + rect(130, 380, 80, 100, 'none', 4).replace('fill="none"', 'fill="none" stroke-dasharray="9 7"') + ''.join(rect(290 + k * 130, 480 - h, 80, h, c, 4) for k, (h, c) in enumerate(((220, BLUE), (300, GREEN), (260, ORG)))) + ''.join(T(170 + k * 160 + (0 if k == 0 else -30 * (3 - k) * 0), 520, f, 's') for k, f in enumerate(('200',))) + T(330, 520, '600', 's') + T(460, 520, '800', 's') + T(590, 520, '1000', 's') + T(170, 350, 'missing', 's') + T(400, 565, 'hertz', 's'))
put(U4, 'term.30', title('A thin beam of light') + rect(60, 270, 150, 60, '#4a4f66', 14) + circ(210, 300, 8, RED) + f'<polygon points="215,297 640,298 640,302 215,303" fill="#e8593b" stroke="#e8593b" stroke-width="3"/>' + rect(640, 150, 40, 300, '#c9a06a', 4) + circ(640, 300, 26, '#ffd1c4') + circ(640, 300, 12, RED) + T(135, 370, 'laser', 's') + T(520, 360, 'thin beam', 's') + T(660, 490, 'wall', 's'))
def lshape(det):
    b = rect(120, 380, 640, 60, '#c9ced8', 16) + rect(250, 60, 60, 380, '#c9ced8', 16) + rect(130, 392, 620, 36, '#f4f6fa', 10) + rect(262, 70, 36, 360, '#f4f6fa', 10)
    b += f'<line x1="70" y1="410" x2="720" y2="410" stroke="#e8593b" stroke-width="5"/><line x1="280" y1="410" x2="280" y2="80" stroke="#e8593b" stroke-width="5"/>'
    b += rect(30, 385, 60, 50, '#4a4f66', 10) + T(60, 460, 'laser', 's') + f'<polygon class="o" points="262,432 300,392 298,428 264,392" fill="#9bd0ee" opacity="0"/>' + thin(262, 430, 300, 390, INK, 7)
    b += rect(738, 380, 14, 60, STEEL, 3) + rect(250, 52, 60, 14, STEEL, 3) + T(700, 480, 'end mirror', 's') + T(400, 100, 'end mirror', 's', 'start')
    if det: b += rect(250, 480, 60, 56, '#6b6b78', 8) + circ(280, 508, 16, '#fff3a0') + T(380, 515, 'detector: faint glow', 's', 'start') + thin(280, 440, 280, 480, '#e8593b', 4)
    return b
put(U4, 'term.31', title('A beam splits down two tunnels') + sc(lshape(False), 0, 40))
put(U4, 'expl.21', title('Two beams meet again at the detector') + sc(lshape(True), 0, 20, .95))
put(U4, 'term.32', title('Ripples from two crashing stars') + stars(70) + ''.join(el(400, 300, 70 + k * 60, 40 + k * 36, 'none').replace('class="o"', '').replace('fill="none"', 'fill="none" stroke="#9bd0ee" stroke-width="3" opacity="%.2f"' % (1 - k * .18)) for k in range(5)) + circ(375, 292, 22, '#fff3a0') + circ(425, 308, 22, '#ffb347') + f'<path d="M375,292 Q400,250 430,285 M425,308 Q400,350 370,318" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="6 5"/>' + T(400, 565, 'ripples in space itself', 's'), '#1f2440')
put(U4, 'term.33', title('A dark shape bends the light') + stars(70) + circ(400, 310, 80, '#000') + f'<path d="M270,310 A130,130 0 0 1 530,310" fill="none" stroke="#fff6e0" stroke-width="6" stroke-linecap="round"/><path d="M270,310 A130,130 0 0 0 530,310" fill="none" stroke="#fff6e0" stroke-width="6" stroke-linecap="round" opacity=".6"/>' + T(400, 520, 'black hole: stars behind it are smeared into arcs', 's'), '#1f2440')
put(U4, 'term.34', title('An atom: a simple picture') + el(400, 310, 220, 90, 'none').replace('class="o"', '').replace('fill="none"', f'fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"') + circ(400, 310, 34, RED) + circ(620, 310, 14, BLUE) + T(400, 520, 'a tiny ball with a dot circling it', 's') + T(400, 555, 'not to scale', 's'))
# expl
put(U4, 'expl.0', title('Sound and ripples both carry a wiggle') + rect(80, 420, 120, 24, '#6b6b78', 4) + rect(130, 200, 22, 230, STEEL, 4) + g(el(0, 40, 22, 34, STEEL) + rect(-5, -90, 10, 100, STEEL, 4), 40, 240, 1, -60) + ''.join(arc(152, 300, 40 + k * 40, 50, 130, False).replace('class="o n"', 'class="o n" style="stroke:#4aa3df;stroke-width:5"') for k in range(1, 5)) + ear(330, 300, .9) + T(240, 520, 'sound travels', 's')
    + thin(440, 100, 440, 560, INK, 2) + bucket(470, 280, 260, 220, 330) + wl(sine(484, 330, 230, 6, 60, 0, 4), '#fff', 4) + f'<path class="o" d="M590,322 Q610,302 640,320 Q620,340 590,322Z" fill="#5fae4a"/>' + barrow(615, 295, 615, 250, GREEN, 8) + barrow(615, 345, 615, 360, GREEN, 8) + ''.join(f'<ellipse cx="615" cy="332" rx="{r}" ry="{r//4}" fill="none" stroke="{BLUE}" stroke-width="3"/>' for r in (50, 90)) + T(600, 540, 'the leaf only bobs', 's'))
put(U4, 'expl.1', title('Crests and troughs on a rope') + rect(40, 250, 24, 200, '#8c5a2b', 4) + wv(64, 760, 350, 70, 280, 0) + pk(64, 280, 0, 350, 70, 'crest', 760, RED) + pk(64, 280, 0, 350, 70, 'trough', 760, GREEN) + T(140, 262, 'crest', 's') + T(344, 470, 'trough', 's') + thin(64, 350, 760, 350, GREY, 2) + thin(204, 200, 204, 270, INK, 2) + thin(484, 200, 484, 270, INK, 2)
    + rect(204, 175, 280, 24, '#f6c744', 3) + ''.join(thin(204 + k * 28, 175, 204 + k * 28, 190 + (k % 2) * 4, INK, 2) for k in range(11)) + T(344, 155, 'wavelength', 't'))
put(U4, 'expl.2', title('Wave height and wave count') + wv(40, 500, 170, 28, 120, 0, GREEN) + T(270, 105, 'small amplitude', 's') + wv(40, 500, 400, 80, 120, 0) + T(270, 300, 'big amplitude', 's') + rect(540, 100, 14, 360, '#8c5a2b', 2) + circ(547, 90, 10, RED) + clock(670, 230, 70, .25) + T(670, 330, 'count the waves', 's') + T(670, 358, 'passing in a second', 's'))
put(U4, 'expl.3', title('Adding two waves in a tank') + rect(160, 90, 480, 230, '#7cc4ee', 20) + ''.join(f'<circle cx="{x}" cy="205" r="{r}" fill="none" stroke="#fff" stroke-width="3"/>' for x in (290,) for r in (20, 45, 70, 95)) + ''.join(f'<circle cx="{x}" cy="205" r="{r}" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="6 5"/>' for x in (510,) for r in (20, 45, 70, 95)) + T(400, 345, 'two sets of rings cross', 's')
    + rect(80, 410, 70, 90, GREEN, 3) + rect(80, 355, 70, 55, 'none', 3).replace('fill="none"', 'fill="#f6c744"') + T(115, 460, '3 cm', 's') + T(260, 395, '+ 2 cm', 's') + T(260, 430, '= 5 cm', 't') + T(115, 540, 'crest + crest', 's')
    + rect(480, 410, 70, 60, GREEN, 3) + rect(480, 470, 70, 60, '#e8593b', 3) + T(515, 450, 'crest', 's') + T(515, 505, 'trough', 's') + T(660, 440, '= flat line', 't') + thin(560, 470, 760, 470, INK, 4) + T(600, 575, 'crest + trough', 's'))
put(U4, 'expl.5', title('Beats: loud patches and flat patches')
    + ''.join(rect(50 + k * 180, 178, 80, 72, BLUE, 3) + T(90 + k * 180, 225, '4', 't') + T(180 + k * 180, 240, '0', 't') for k in range(4)) + thin(40, 250, 760, 250, INK, 4) + dashed([(40, 214), (760, 214)], RED, 3) + T(400, 150, 'dotted line: average = 2', 's')
    + ''.join(wv(50 + k * 180, 130 + k * 180, 420, 70, 40, 0) + thin(130 + k * 180, 420, 230 + k * 180, 420, BLUE, 6) for k in range(4)) + T(400, 540, 'tall wave: bar of 4. flat: bar of 0.', 's') + T(400, 570, 'the ear hears the average: loud, soft, loud', 's'))
put(U4, 'expl.7', title('Inside a noise-cancelling headphone') + '<path class="o" d="M60,150 Q60,80 160,80 L300,80 Q400,80 400,150 L400,420 Q400,490 300,490 L160,490 Q60,490 60,420Z" fill="#e8593b"/>' + rect(90, 120, 280, 330, '#f6e3d0', 24) + circ(60, 250, 16, '#2a2f45') + T(60, 215, 'mic', 's') + rect(120, 150, 90, 70, '#2a2f45', 8) + T(165, 250, 'chip', 's') + f'<path class="o" d="M230,300 L300,340 L300,420 L230,460Z" fill="{STEEL}"/>' + rect(300, 320, 40, 120, '#6b6b78', 6) + T(270, 520, 'speaker', 's')
    + T(600, 120, 'noise', 's') + wv(460, 740, 160, 28, 56, 0, RED, 5) + T(600, 250, 'copy', 's') + wv(460, 740, 290, 28, 56, math.pi, BLUE, 5) + T(600, 380, 'sum: nearly flat', 's') + thin(460, 430, 740, 430, GREEN, 6))
put(U4, 'expl.8', title('Long waves need a bigger quiet zone') + circ(210, 290, 170, 'none').replace('class="o"', '').replace('fill="none"', 'fill="#4aa3df" fill-opacity=".25" stroke="#4aa3df" stroke-width="4" stroke-dasharray="9 7"') + ear(210, 290, 1.0) + T(210, 505, '100 hertz', 't') + T(210, 540, 'quiet zone 34 cm', 's')
    + ear(600, 290, 1.0) + circ(600, 290, 9, '#4aa3df') + T(600, 505, '3,400 hertz', 't') + T(600, 540, 'quiet zone 1 cm', 's') + thin(405, 110, 405, 560, INK, 2))
put(U4, 'expl.9', title('A rogue wave builds') + water(0, 380, 800, 220, .5) + wl([(x, 400 + 16 * math.sin(x / 30) - 140 * math.exp(-((x - 500) / 50) ** 2)) for x in range(20, 781, 4)], BLUE, 7) + boat(190, 385, .9) + T(500, 205, 'twice as tall', 's') + barrow(500, 215, 500, 250, GREEN, 8)
    + circ(660, 165, 90, '#fff') + ''.join(wv(590, 730, 165, a, 46, 0, c, 4) for a, c in ((24, '#9b59b6'), (18, GREEN), (14, ORG))) + T(660, 285, 'small waves line up', 's'))
def tube_open(x, y, w, n):
    b = rect(x, y - 36, w, 72, '#fff', 14)
    for sgn in (-1, 1): b += wl([(x + i, y + sgn * 30 * abs(math.cos(n * math.pi * i / w))) for i in range(0, int(w) + 1, 3)], BLUE, 4)
    return b
def tube_closed(x, y, w, m):
    b = rect(x, y - 36, w, 72, '#fff', 14) + rect(x - 6, y - 36, 12, 72, '#6b6b78', 3)
    for sgn in (-1, 1): b += wl([(x + i, y + sgn * 30 * abs(math.sin(m * math.pi / 2 * i / w))) for i in range(0, int(w) + 1, 3)], BLUE, 4)
    return b
put(U4, 'expl.12', title('Standing waves in two kinds of tube') + T(210, 120, 'open tube', 't') + T(590, 120, 'closed at one end', 't')
    + ''.join(tube_open(60, 200 + 130 * (n - 1), 300, n) + T(40, 208 + 130 * (n - 1), str(n), 't', 'end') for n in (1, 2, 3))
    + ''.join(tube_closed(440, 200 + 130 * k, 300, m) + T(420, 208 + 130 * k, str(m), 't', 'end') for k, m in enumerate((1, 3, 5))) + thin(400, 95, 400, 560, INK, 2))
def speaker(x, y): return rect(x, y, 100, 130, '#4a4f66', 12) + circ(x + 50, y + 80, 34, '#9aa0ab') + circ(x + 50, y + 80, 12, '#2a2f45') + circ(x + 50, y + 30, 12, '#9aa0ab')
def bars(x0, y0, items, w=36, gap=16, mx=130):
    b = thin(x0 - 10, y0, x0 + len(items) * (w + gap), y0, INK, 3)
    for k, (h, c, lab) in enumerate(items):
        b += rect(x0 + k * (w + gap), y0 - h, w, h, c, 3)
        if lab: b += T(x0 + k * (w + gap) + w / 2, y0 + 26, lab, 's')
    return b
put(U4, 'expl.15', title('The ear fills in a missing low note') + speaker(40, 110) + T(90, 100, '1,000', 's') + speaker(40, 300) + T(90, 290, '1,200', 's') + wv(160, 290, 175, 16, 36, 0, BLUE, 4) + wv(160, 290, 365, 16, 36, 0, RED, 4) + mic(340, 270, 1.1)
    + rect(470, 90, 250, 190, '#2a2f45', 12) + bars(500, 250, ((110, BLUE, ''), (110, RED, ''))) + T(595, 310, 'microphone: two bars', 's').replace('595', '595')
    + circ(500, 470, 82, '#fff') + circ(570, 400, 12, '#fff') + circ(600, 380, 8, '#fff') + rect(485, 440, 30, 70, 'none', 3).replace('fill="none"', 'fill="none" stroke-dasharray="7 6"') + T(500, 535, '200?', 's') + ear(690, 440, .6) + T(660, 565, 'listener hears 200', 's'))
put(U4, 'expl.16', title('Waves 1, 3, 5 add up to a square wave') + ''.join(wl([(40 + i, y - a * math.sin(2 * math.pi * i / wlen)) for i in range(0, 721, 3)], c, 5) + T(24, y + 8, str(n), 't', 'end') for n, y, a, wlen, c in ((1, 110, 40, 180, BLUE), (3, 215, 14, 60, GREEN), (5, 305, 8, 36, ORG)))
    + T(400, 160, '+', 't') + T(400, 260, '+', 't') + thin(40, 365, 760, 365, GREY, 2) + wl([(40 + i, 480 - 62 * (math.sin(2 * math.pi * i / 180) + math.sin(6 * math.pi * i / 180) / 3 + math.sin(10 * math.pi * i / 180) / 5)) for i in range(0, 721, 2)], RED, 7) + T(400, 575, 'sum: nearly square', 's'))
put(U4, 'expl.17', title('Three voices, three spectra') + T(180, 100, 'flute', 't') + bars(100, 330, ((220, BLUE, ''),), 40) + T(130, 360, 'one tall bar', 's') + T(540, 100, 'veena', 't') + bars(420, 330, ((200, RED, ''), (160, ORG, ''), (120, YEL, ''), (95, GREEN, ''), (70, BLUE, ''), (50, '#9b59b6', '')), 26, 12) + T(540, 360, 'a row of bars', 's')
    + rect(80, 410, 640, 150, '#1f2440', 8) + ''.join(thin(110 + k * 20, 540 - k * 14, 640 + k * 5, 440 - k * 6 + 30 * 0, '#ffd84a', 4) for k in range(0)) + ''.join(wl([(110 + i, y0 - i * s0) for i in range(0, 420, 10)], c, 4) for y0, s0, c in ((548, .32, '#ffd84a'), (528, .24, '#fff3b8'), (508, .17, '#ffd84a'), (488, .1, '#fff3b8'))) + T(400, 400, 'koel: bright lines that climb', 's'))
put(U4, 'expl.18', title('The cochlea uncoiled') + '<path class="o" d="M80,290 L720,230 L720,370 L80,310Z" fill="#f4b6c6"/>' + '<path class="o" d="M130,293 Q150,255 170,290Z" fill="#e8593b"/>' + T(150, 340, 'high note', 's') + '<path class="o" d="M590,276 Q640,200 690,270Z" fill="#e8593b"/>' + T(640, 410, 'low note', 's') + T(110, 230, 'narrow end', 's') + T(690, 190, 'wide end', 's') + T(400, 520, 'each pitch makes a bump at its own place', 's'))
put(U4, 'expl.20', title('A long wave gives a sharp pitch') + wv(40, 460, 170, 55, 55, 0) + thin(40, 170, 460, 170, GREY, 2) + thin(540, 250, 740, 250, INK, 3) + rect(634, 90, 12, 160, BLUE, 2) + T(640, 290, 'sharp pitch', 's')
    + wv(190, 300, 440, 45, 55, 0, GREEN) + thin(40, 440, 460, 440, GREY, 2) + thin(540, 530, 740, 530, INK, 3) + wl([(550 + i, 530 - 100 * math.exp(-((i - 100) / 55) ** 2)) for i in range(0, 201, 4)], GREEN, 6) + T(640, 570, 'blurred pitch', 's') + T(250, 520, 'tiny burst', 's') + T(250, 270, 'long steady wave', 's'))
put(U4, 'story.2', title('How headphones cancel noise') + headphone(230, 280, 1.0) + sc(mic(0, 0, 1), 85, 430, .5) + T(85, 500, 'tiny mic', 's') + T(560, 110, 'noise', 's') + wv(420, 740, 150, 28, 60, 0, RED, 5) + T(560, 250, 'copy', 's') + wv(420, 740, 290, 28, 60, math.pi, BLUE, 5) + T(560, 400, 'sum: nearly flat', 's') + thin(420, 440, 740, 440, GREEN, 6))
put(U4, 'story.3', title('A hum on the phone screen') + rect(240, 80, 320, 480, '#2a2f45', 40) + rect(262, 130, 276, 380, '#1f2440', 10) + ''.join(wl([(272 + i, 480 - k * 55 - 3 * math.sin(i / 20 + k)) for i in range(0, 256, 8)], '#ffd84a' if k % 2 == 0 else '#fff3b8', 4) for k in range(7)) + T(150, 260, 'many thin', 's') + T(150, 288, 'bright lines', 's') + T(650, 330, 'time ->', 's') + T(650, 160, 'pitch up', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

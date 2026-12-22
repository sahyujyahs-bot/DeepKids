"""Code-drawn set-up and 'spot it around you' pictures (batch h512): simple objects, tools and plans.
Flat style with a bold dark outline. Made-up examples are labelled as examples.
python3 app/build/drawings_py/map_h512.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK, el, circ, dot, poly, line, g

CREAM, PAPER, RED, ORG, YEL, BLUE, GREEN, PURPLE = '#fff6e0', '#ffffff', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#8a4fb3'
STEEL, STEEL2, WOOD, WOOD2, SKY, NIGHT = '#c9ced8', '#e4e8ef', '#c98f55', '#a8703c', '#cfe9f7', '#1f2a5c'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def PL(ps, f, sw=4): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def LN(ps, col=INK, w=4, dash=None):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def PA(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def E(cx, cy, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {cx} {cy})"/>'
def C(cx, cy, r, f, sw=4): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def TX(x, y, s, size=22, col=INK, a='middle', w=700, fam='sans-serif'):
    halo = ';paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round' if col in (INK, RED, '#4b5068') else ''
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px {fam};fill:{col}{halo}">{s}</text>'
def rules(x, y, w, n, step, col='#9fc1e8'): return ''.join(LN([(x, y + i * step), (x + w, y + i * step)], col, 2) for i in range(n))
def arrow(x1, y1, x2, y2, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 20
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return LN([(x1, y1), (x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a))], INK, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
def pencil(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + R(0, -7, 90, 14, YEL, 2, 3) + PL([(90, -7), (112, 0), (90, 7)], '#f2d9b0', 3) + PL([(104, -3), (112, 0), (104, 3)], INK, 1) + R(-10, -7, 14, 14, '#f4a6a0', 3, 3) + '</g>')
def notebook(x, y, w, h, n=7):
    return R(x, y, w, h, PAPER, 6) + rules(x + 14, y + 40, w - 28, n, (h - 56) // n) + LN([(x + 30, y + 6), (x + 30, y + h - 6)], RED, 2)

# ---------- stargazing: Pleiades above a coconut palm ----------
U = 'sci.sky.stargazing.L3'
b = R(0, 0, 800, 600, NIGHT, 0, 0)
rn = random.Random(3)
for _ in range(60): b += dot(rn.randint(10, 790), rn.randint(10, 380), rn.choice([1.5, 2, 2.5]), '#cfd6f5')
b += R(0, 520, 800, 80, '#14193a', 0, 0)
b += PA('M200,530 C215,430 225,360 215,270', 'none', 16, '#0c0f24') + PA('M200,530 C215,430 225,360 215,270', 'none', 8, '#0c0f24')
for ang, ln in ((-160, 120), (-130, 110), (-100, 100), (-70, 105), (-40, 115), (-10, 125), (-175, 85), (-5, 85)):
    a = math.radians(ang); x1, y1 = 215 + ln * math.cos(a), 270 + ln * math.sin(a) + 40
    b += PA(f'M215,270 Q{(215 + x1) / 2:.0f},{255 + (y1 - 270) * .1:.0f} {x1:.0f},{y1:.0f}', 'none', 11, '#0c0f24')
b += C(212, 285, 9, '#0c0f24', 0) + C(224, 292, 8, '#0c0f24', 0)
for x, y, r in ((480, 150, 9), (520, 128, 8), (565, 140, 9), (545, 175, 8), (500, 190, 7), (590, 190, 6), (455, 205, 5)):
    b += f'<circle cx="{x}" cy="{y}" r="{r * 2.4}" fill="#cfd6f5" opacity=".18"/>' + dot(x, y, r * .62, '#ffffff')
b += TX(520, 270, 'A small tight group of stars', 26, '#ffffff') + TX(400, 565, 'seen above a coconut palm', 22, '#cfd6f5')
put(U, 'spot.1', b)

# ---------- adding waves: phone with spectrogram + notebook ----------
U = 'sci.sound.adding-waves.L5'
b = notebook(430, 110, 300, 400, 8) + pencil(520, 470, -12)
for i, (w) in enumerate((140, 100, 170, 90)): b += LN([(480, 175 + i * 45), (480 + w, 175 + i * 45)], INK, 3)
b += R(90, 90, 250, 430, '#2b3150', 34) + R(108, 130, 214, 340, '#101526', 8, 3) + C(215, 495, 10, '#2b3150', 3)
cols = ['#2c1a5a', '#7a2a8a', '#d6455a', '#f28c28', '#f6e27a']
sp = ''
rr = random.Random(8)
for xi in range(10):
    for yi in range(17):
        lvl = 4 if yi in (12, 8, 5) and rr.random() < .6 else (3 if yi in (12, 8) else (rr.choice([0, 0, 1, 1, 2]) if yi > 3 else 0))
        if yi in (12, 8, 5): lvl = max(lvl, 3 if xi % 3 else 2)
        sp += f'<rect x="{120 + xi * 19}" y="{140 + yi * 19}" width="19" height="19" fill="{cols[min(lvl, 4)]}"/>'
b += sp + LN([(120, 468), (310, 468)], '#ffffff', 2) + TX(215, 112, 'Spectrogram', 18, '#ffffff')
b += TX(215, 560, 'Phone app', 22) + TX(580, 560, 'Notebook', 22)
put(U, 'setup.p1.0', b + title('Learn to read a spectrogram'))

# ---------- doppler: list of six movers ----------
U = 'sci.sound.doppler-and-shock.L5'
b = R(150, 80, 500, 480, PAPER, 8) + LN([(185, 86), (185, 554)], RED, 2)
b += TX(215, 125, 'Mover', 24, INK, 'start') + TX(610, 125, 'Speed', 24, INK, 'end') + LN([(200, 140), (630, 140)], INK, 3)
for i, nm in enumerate(('Cyclist', 'Fast train', 'Passenger jet', 'Supersonic jet', 'Rocket', 'Speed of sound')):
    y = 195 + i * 66
    b += TX(215, y, f'{i + 1}. {nm}', 24, INK, 'start', 600) + LN([(450, y + 6), (625, y + 6)], '#7a85a8', 3, '2 9')
put(U, 'setup.p1.0', b + title('Six movers, speeds still blank'))

# ---------- music: a sum on paper ----------
U = 'sci.sound.music.L5'
b = notebook(130, 100, 540, 400, 7) + TX(400, 285, '3 × 2 + 2 × 1', 52) + TX(400, 360, '= 6 + 2 = 8', 52, RED) + pencil(470, 450, -8)
put(U, 'setup.a1.2', b + title('Check the sum: 8 beats'))

# ---------- crystals: window glass and kalkandu ----------
U = 'sci.states.crystals.L5'
b = R(60, 120, 330, 380, '#b98a5a', 6) + R(86, 146, 278, 328, '#d8f0fb', 4) + LN([(225, 146), (225, 474)], INK, 5) + LN([(86, 310), (364, 310)], INK, 5)
b += LN([(110, 230), (170, 170)], '#ffffff', 8) + LN([(120, 260), (210, 175)], '#ffffff', 5)
b += TX(225, 540, 'Window glass', 24)
def crystal(x, y, w, h, rot, f):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + PL([(-w / 2, -h * .25), (-w * .2, -h / 2), (w * .3, -h / 2), (w / 2, -h * .2), (w * .35, h / 2), (-w * .3, h / 2)], f, 3) + LN([(-w * .2, -h / 2), (-w * .1, h / 2)], '#ffffff', 2) + '</g>'
cx = ''
for x, y, w, h, r, f in ((580, 390, 130, 80, 0, '#f7e6c4'), (520, 360, 90, 70, 20, '#f1d9a8'), (640, 345, 100, 80, -18, '#fbeed2'), (570, 300, 110, 90, 8, '#f6dfb4'), (500, 430, 70, 50, -25, '#f9ebca'), (670, 420, 80, 55, 18, '#f1d9a8')):
    cx += crystal(x, y, w, h, r, f)
b += cx + TX(580, 540, 'Kalkandu (rock sugar)', 24)
put(U, 'spot.1', b + title('Glass and a sugar crystal lump'))

# ---------- floating: boat at a jetty with a painted line ----------
U = 'sci.states.floating-and-sinking.L5'
b = R(0, 0, 800, 600, '#e6f4fb', 0, 0) + R(0, 330, 800, 270, '#7cc3e4', 0, 0)
for x in (60, 160, 260): b += R(x, 250, 22, 280, WOOD2, 3)
b += R(0, 330, 800, 270, '#7cc3e4', 0, 0, 'opacity=".55"') + R(20, 220, 330, 32, WOOD, 4)
b += PL([(370, 340), (780, 340), (730, 440), (430, 440)], '#e8593b', 5) + PL([(370, 340), (780, 340), (775, 360), (375, 360)], '#ffffff', 4)
b += R(520, 285, 120, 55, '#f6c744', 4) + LN([(560, 285), (560, 240)], INK, 5)
b += LN([(412, 392), (748, 392)], '#ffffff', 7) + LN([(700, 384), (700, 400)], INK, 3)
b += R(0, 412, 800, 188, '#7cc3e4', 0, 0, 'opacity=".7"') + LN([(0, 412), (800, 412)], '#ffffff', 3)
b += PA('M0,470 q25,-14 50,0 ' + 't50,0 ' * 15, 'none', 3, '#ffffff')
b += arrow(600, 520, 585, 400) + TX(600, 560, 'Line painted on the boat’s side', 22)
put(U, 'spot.5', b + title('A boat at the jetty'))

# ---------- atoms: magnified newspaper photo, coloured dots ----------
U = 'sci.the-very-small.atoms.L3'
b = R(40, 90, 440, 440, '#f1ecdc', 6) + ''.join(LN([(70, 400 + i * 22), (450, 400 + i * 22)], '#8d8a80', 4) for i in range(4))
b += R(70, 120, 380, 250, '#cdd6e0', 3) + E(260, 260, 110, 80, '#a8c4a0', 3) + C(230, 235, 35, '#e8a07a', 3) + LN([(70, 350), (450, 300)], '#9bb0c4', 6)
b += '<defs><clipPath id="lens"><circle cx="580" cy="300" r="165"/></clipPath></defs><g clip-path="url(#lens)"><rect x="415" y="135" width="330" height="330" fill="#ffffff"/>'
rr = random.Random(2)
cols = {0: '#18c4d8', 1: '#e0307f', 2: '#f6d21c', 3: '#2b2b3a'}
for i in range(15):
    for j in range(15):
        x, y = 428 + i * 22, 150 + j * 22
        v = (i + j) % 4
        g_ = (abs(i - 7) + abs(j - 7)) / 14
        for k, (dx, dy, col) in enumerate(((0, 0, cols[0]), (8, 3, cols[1]), (3, 8, cols[2]), (11, 11, cols[3]))):
            r = 2.5 + 4.5 * (1 - g_) * (1 if k != 3 else .7) + (k % 2) * .6
            b += f'<circle cx="{x + dx - 5}" cy="{y + dy - 5}" r="{r:.1f}" fill="{col}" opacity=".9"/>'
b += '</g>' + f'<circle cx="580" cy="300" r="165" fill="none" stroke="{INK}" stroke-width="12"/>' + PL([(695, 418), (715, 398), (790, 480), (770, 510)], '#7a4a2a', 4)
b += TX(260, 570, 'Newspaper photo', 22) + TX(580, 560, 'Under a lens: tiny dots', 22)
put(U, 'spot.0', b + title('A picture made of dots'))

# ---------- balls and ripples: bucket with two sets of rings ----------
U = 'sci.the-very-small.balls-and-ripples.L3'
b = PL([(150, 190), (650, 190), (590, 520), (210, 520)], '#7fa6d6', 5) + E(400, 190, 250, 70, '#5b86bb', 5) + E(400, 192, 232, 60, '#a9dcf3', 3)
b += PA('M170,260 Q400,360 630,260', 'none', 0)
for cx, cy, col in ((320, 195, INK), (480, 190, INK)):
    for r in (14, 32, 52, 74):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * 1.2}" ry="{r * .38}" fill="none" stroke="#ffffff" stroke-width="4"/><ellipse cx="{cx}" cy="{cy}" rx="{r * 1.2}" ry="{r * .38}" fill="none" stroke="#3d7fb0" stroke-width="2" opacity=".7"/>'
b += PA('M150,190 C100,120 700,120 650,190', 'none', 6, '#555d78') + LN([(210, 330), (590, 330)], '#5b86bb', 4)
b += TX(400, 565, 'Two sets of rings cross each other', 24)
put(U, 'spot.4', b + title('Ripples crossing in a bucket'))

# ---------- unfinished theories: orange in a sheet making a dip ----------
U = 'sci.the-very-small.unfinished-theories.L5'
b = ''
dip = 'M70,230 C230,245 300,250 330,330 Q400,420 470,330 C500,250 570,245 730,230'
b += PA(dip + ' L730,250 C570,266 500,270 470,350 Q400,440 330,350 C300,270 230,266 70,250Z', '#e8593b', 5)
for k in range(1, 8):
    t = k / 8; x = 70 + 660 * t
    b += ''
b += E(400, 328, 50, 50, ORG, 5).replace('rx="50" ry="50"', 'rx="50" ry="50"') + PA('M375,300 q10,-14 30,-6', 'none', 4, '#ffd9a0') + PA('M398,276 q8,-12 20,-8', 'none', 4, '#3f8a3a')
b += TX(130, 190, 'Sheet, held at the corners', 22, INK, 'start') + TX(400, 460, 'Orange', 24) + arrow(400, 442, 400, 385)
b += LN([(70, 140), (70, 215)], INK, 3, '4 8') + LN([(730, 140), (730, 215)], INK, 3, '4 8')
put(U, 'setup.a1.1', b + title('A heavy orange makes a dip'))

# ---------- reduce/reuse: shelf of tins ----------
U = 'sci.waste.reduce-reuse-recycle.L3'
b = R(60, 400, 680, 26, WOOD, 4) + R(90, 426, 20, 100, WOOD2, 3) + R(690, 426, 20, 100, WOOD2, 3)
def tin(x, y, w, h, body, lab, lid=True):
    s = R(x, y, w, h, '#cdd3dd', 4) + R(x - 4, y - 8, w + 8, 14, '#b2bac8', 3)
    s += body + R(x + 8, y + h * .45, w - 16, h * .32, '#fff6e0', 3) + TX(x + w / 2, y + h * .45 + h * .22, lab, 18)
    return s
def heap(x, y, w, f, dots=None):
    s = f'<path d="M{x},{y} Q{x + w / 2},{y - 38} {x + w},{y}Z" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    return s
b += tin(100, 250, 130, 150, heap(106, 244, 118, '#e8b030'), 'Turmeric')
b += tin(250, 280, 110, 120, heap(256, 274, 98, '#a8794a'), 'Cumin')
b += tin(380, 255, 130, 145, ''.join(C(410 + (i % 3) * 30, 244 - (i // 3) * 6 + (i % 2) * 4, 11, c, 3) for i, c in enumerate((RED, BLUE, YEL, GREEN, PURPLE, ORG))), 'Buttons')
b += tin(530, 290, 110, 110, heap(536, 284, 98, '#c8402b'), 'Chilli')
b += R(40, 130, 720, 22, WOOD, 4) + R(60, 152, 18, 40, WOOD2, 3) + R(722, 152, 18, 40, WOOD2, 3)
b += TX(400, 570, 'Old tins used again for spices and buttons', 24)
put(U, 'spot.4', b + title('A shelf of reused tins'))

# ---------- water cycle L3: steel lid with drops ----------
U = 'sci.water.water-cycle.L3'
b = E(400, 380, 300, 100, '#aab2c0', 5) + E(400, 365, 270, 82, STEEL, 4) + E(400, 360, 250, 70, STEEL2, 3) + C(400, 262, 24, '#aab2c0', 4) + E(400, 262, 8, 5, STEEL2, 2)
rr = random.Random(11)
for _ in range(44):
    a, r = rr.random() * 6.28, rr.random() ** .5
    x, y = 400 + 235 * r * math.cos(a), 362 + 62 * r * math.sin(a)
    s = rr.choice([6, 8, 10, 12])
    b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s}" ry="{s * .8:.0f}" fill="#d8f0fb" stroke="#4aa3df" stroke-width="2.5"/><circle cx="{x - s * .3:.0f}" cy="{y - s * .3:.0f}" r="{s * .22:.1f}" fill="#fff"/>'
b += TX(400, 520, 'A steel lid, turned over, covered in shining drops', 24)
put(U, 'spot.0', b + title('Drops on a lid'))

# ---------- water cycle L5: drain from house to stream (plan) ----------
U = 'sci.water.water-cycle.L5'
b = R(0, 0, 800, 600, '#dcebc4', 0, 0) + R(40, 110, 220, 190, '#e8a07a', 5) + PL([(40, 110), (150, 70), (260, 110)], '#c9503a', 5) + R(120, 200, 40, 60, WOOD2, 3)
drain = 'M200,300 L200,470 Q200,505 235,505 L600,505'
b += PA(drain, 'none', 24, INK) + PA(drain, 'none', 16, '#b9b4a6') + PA(drain, 'none', 6, '#7cc3e4')
b += PA('M600,60 C560,200 700,280 630,400 C590,480 650,560 620,600', 'none', 74, INK) + PA('M600,60 C560,200 700,280 630,400 C590,480 650,560 620,600', 'none', 66, '#7cc3e4')
b += PA('M582,150 q10,-12 20,0 M650,300 q10,-12 20,0 M610,450 q10,-12 20,0', 'none', 3, '#ffffff')
b += arrow(260, 505, 560, 505)
b += TX(150, 175, 'House', 24) + TX(300, 560, 'Drain', 24) + TX(740, 330, 'Stream', 24)
b += TX(400, 160, 'Seen from above', 20, INK, 'middle', 600)
put(U, 'spot.5', b + title('From the drain to the stream'))

# ---------- forecasting: steel spoon lifting a lump of salt from a dabba ----------
U = 'sci.weather.forecasting.L3'
b = E(260, 470, 180, 36, '#aab2c0', 5) + R(80, 330, 360, 140, STEEL, 5) + E(260, 330, 180, 44, '#aab2c0', 5) + E(260, 332, 160, 36, '#f4f4ee', 3)
b += E(200, 335, 24, 10, '#ffffff', 3) + E(310, 332, 20, 8, '#ffffff', 3)
b += LN([(110, 360), (110, 450)], '#ffffff', 6) + PL([(520, 545), (540, 525), (650, 330), (630, 320)], STEEL, 4)
b += E(655, 250, 66, 86, STEEL, 5, 25) + E(655, 250, 50, 68, STEEL2, 3, 25)
for x, y, w in ((645, 232, 34), (672, 250, 28), (640, 270, 26)): b += PL([(x - w / 2, y), (x - w / 4, y - w / 2), (x + w / 3, y - w / 2.5), (x + w / 2, y + w / 5), (x, y + w / 2.4)], '#ffffff', 3)
b += TX(250, 540, 'Steel dabba of salt', 24) + TX(600, 575, 'A lump on the spoon', 24)
put(U, 'spot.5', b + title('Salt that has gone lumpy'))

# ---------- edge of life: stall with a bowl of sprouts ----------
U = 'sci.what-is-life.edge-of-life.L3'
b = ''
for i in range(8): b += PL([(60 + i * 85, 100), (145 + i * 85, 100), (140 + i * 85, 175), (65 + i * 85, 175)], RED if i % 2 == 0 else '#fff6e0', 4)
b += R(60, 175, 680, 14, '#a8703c', 3) + R(70, 190, 14, 330, WOOD2, 3) + R(716, 190, 14, 330, WOOD2, 3)
b += R(50, 380, 700, 30, WOOD, 4) + R(60, 410, 680, 120, '#e3b277', 4)
b += PA('M250,380 L270,500 L530,500 L550,380Z', '#c9503a', 4) + E(400, 380, 150, 30, '#e8793b', 4) + E(400, 380, 132, 22, '#6e3b22', 3)
rr = random.Random(6)
for _ in range(34):
    x, y = 290 + rr.random() * 220, 358 + rr.random() * 36
    a = rr.random() * 6.28
    b += PA(f'M{x:.0f},{y:.0f} q{12 * math.cos(a):.0f},{-10:.0f} {16 * math.cos(a + 1):.0f},{6 * math.sin(a):.0f}', 'none', 4, '#f3f0d8') + E(f'{x:.0f}', f'{y:.0f}', 6, 4, '#8fc25a', 2, int(a * 20))
b += TX(400, 565, 'Fresh moong sprouts at a street stall', 24)
put(U, 'spot.1', b + title('A bowl of sprouts'))


# ---------- body parts: tongue cleaner and toothbrush ----------
U = 'sci.body.body-parts.L3'
b = PA('M150,350 C150,150 450,150 450,350', 'none', 26, INK) + PA('M150,350 C150,150 450,150 450,350', 'none', 18, STEEL) + PA('M165,330 C175,200 300,170 380,200', 'none', 4, '#ffffff')
b += E(150, 360, 14, 14, STEEL, 4) + E(450, 360, 14, 14, STEEL, 4)
b += f'<g transform="translate(160 480) rotate(-8)">' + PL([(0, -12), (360, -16), (470, -12), (470, 12), (360, 16), (0, 12)], '#4aa3df', 4) + R(380, -20, 110, 18, '#f4f4ee', 3) + ''.join(LN([(390 + i * 14, -20), (390 + i * 14, -40)], '#ffffff', 5) + LN([(390 + i * 14, -20), (390 + i * 14, -38)], '#3b7fbf', 2) for i in range(7)) + '</g>'
b += TX(300, 300, 'Tongue cleaner', 24) + TX(400, 570, 'Toothbrush', 24)
put(U, 'spot.6', b + title('A tongue cleaner and a toothbrush'))

# ---------- breathe: lamp in haze, faint sun ----------
U = 'sci.body.how-we-breathe.L3'
b = R(0, 0, 800, 600, '#e3dccb', 0, 0) + ''.join(C(560, 190, r, '#fff0c0', 0).replace('<circle', '<circle opacity=".25"') for r in (120, 90)) + C(560, 190, 52, '#fbf1cf', 0)
b += R(0, 480, 800, 120, '#8d8a80', 0, 0) + R(0, 480, 800, 8, '#6a675e', 0, 0) + R(250, 200, 20, 290, '#4b5068', 3) + PL([(215, 200), (305, 200), (285, 160), (235, 160)], '#4b5068', 4)
b += f'<circle cx="260" cy="245" r="95" fill="#ffe28a" opacity=".3"/><circle cx="260" cy="245" r="60" fill="#ffe28a" opacity=".4"/>' + E(260, 225, 28, 36, '#fff3b8', 4) + R(236, 200, 48, 8, '#4b5068', 2)
b += f'<rect x="0" y="0" width="800" height="600" fill="#d8d0bd" opacity=".35"/>'
b += TX(260, 545, 'Street lamp in a haze', 24) + TX(560, 280, 'Sun, faint', 22) + TX(400, 575, 'haze makes the lamp glow and the sun pale', 20, '#4b5068', 'middle', 600)
put(U, 'spot.2', b + title('A hazy street'))

# ---------- breathe: mango leaf with a magnifier ----------
U = 'sci.body.how-we-breathe.L3'
leafp = 'M80,420 C180,260 420,230 640,330 C520,470 250,500 80,420Z'
b = PA(leafp, '#8fbf70', 5) + PA('M80,420 C260,370 460,350 640,330', 'none', 6, '#e9f0c6')
for t in (.18, .3, .42, .55, .68, .8):
    x = 80 + 560 * t; y = 420 - 90 * t - 38 * math.sin(math.pi * t) * 0 
    cx_, cy_ = 80 + 560 * t, 420 + (330 - 420) * t - 0
    b += LN([(cx_ - 18, cy_ - 4 + 0), (cx_ + 20, cy_ - 72 + 34 * t)], '#d2e5a8', 3) + LN([(cx_ - 18, cy_ - 4), (cx_ + 8, cy_ + 66 - 20 * t)], '#d2e5a8', 3)
b += LN([(40, 440), (82, 420)], '#8a6a3a', 8)
b += f'<circle cx="540" cy="210" r="86" fill="#cfe9f7" opacity=".55" stroke="{INK}" stroke-width="10"/>' + LN([(600, 270), (700, 370)], '#7a4a2a', 18) + LN([(600, 270), (700, 370)], INK, 4)
b += LN([(505, 160), (545, 135)], '#ffffff', 8) + TX(400, 560, 'The underside of a mango leaf, with a magnifier', 22)
put(U, 'spot.4', b + title('Looking at a leaf closely'))

# ---------- kitchen science: warm cupboard vs cool floor ----------
U = 'sci.changes.kitchen-science.L5'
def cup(x, y):
    return f'<g transform="translate({x} {y})">' + PL([(-34, -50), (34, -50), (26, 0), (-26, 0)], '#f4f4ee', 4) + E(0, -50, 34, 8, '#e0dccd', 3) + E(0, 2, 38, 8, '#c9503a', 3) + '</g>'
b = R(60, 110, 330, 380, WOOD, 6) + R(80, 130, 290, 340, '#e9c9a0', 4) + R(80, 300, 290, 12, WOOD2, 3) + cup(225, 300) + R(80, 130, 20, 340, WOOD2, 0, 0)
b += TX(225, 535, 'Warm cupboard', 24) + R(440, 450, 330, 40, '#b9b4a6', 4) + cup(605, 450) + TX(605, 535, 'Cool floor', 24)
b += TX(605, 190, 'Two cups, covered', 22) + TX(605, 220, 'same milk, same curd', 22)
put(U, 'setup.p1.2', b + title('Warm place and cool place'))

# ---------- electrochemistry: galvanised bucket ----------
U = 'sci.chemistry.electrochemistry.L5'
b = PL([(200, 190), (600, 190), (540, 500), (260, 500)], '#aeb5c2', 5) + E(400, 190, 200, 38, '#8d95a5', 5) + E(400, 194, 184, 28, '#6f7686', 3) + E(400, 500, 140, 22, '#8d95a5', 4).replace('<ellipse', '<ellipse opacity="0"')
b += PA('M200,190 C150,90 650,90 600,190', 'none', 7, '#6f7686')
rr = random.Random(4)
for i in range(70):
    x = rr.uniform(235, 565); y = rr.uniform(215, 480)
    k = 6 + rr.random() * 12; n = rr.choice([5, 6, 7])
    ps = []
    for j in range(n * 2):
        a = j * math.pi / n; r = k if j % 2 == 0 else k * .35
        ps.append((x + r * math.cos(a + i), y + r * math.sin(a + i) * 1.0))
    b += f'<polygon points="{" ".join(f"{px:.0f},{py:.0f}" for px, py in ps)}" fill="{rr.choice(["#dfe3ea", "#c6ccd7", "#eef0f4"])}" stroke="#8d95a5" stroke-width="1.6"/>'
b += TX(400, 550, 'A grey galvanised bucket with a frost-like pattern', 24)
put(U, 'spot.2', b + title('Zinc coating, close up'))

# ---------- electrochemistry: zinc block beside a propeller ----------
U = 'sci.chemistry.electrochemistry.L5'
b = R(0, 0, 800, 600, '#9dd0e8', 0, 0) + PL([(0, 60), (500, 60), (440, 360), (0, 380)], '#35507a', 5) + LN([(0, 330), (440, 330)], '#e8593b', 10)
b += R(440, 190, 150, 28, '#6f7686', 4) + PL([(500, 150), (560, 150), (560, 190), (500, 190)], '#35507a', 4)
b += R(590, 195, 60, 18, '#6f7686', 4)
for ang in (-70, 50, 170): b += f'<g transform="translate(650 204) rotate({ang})">' + PA('M0,0 C10,-30 20,-100 0,-130 C-24,-100 -26,-30 0,0Z', '#d9a63a', 4) + '</g>'
b += C(650, 204, 14, '#b4832a', 4)
b += R(310, 160, 90, 130, '#9aa1ae', 4) + C(330, 185, 7, '#4b5068', 3) + C(380, 265, 7, '#4b5068', 3) + C(330, 265, 7, '#4b5068', 3) + C(380, 185, 7, '#4b5068', 3)
for x, y, r in ((345, 215, 8), (365, 235, 6), (352, 250, 5), (372, 205, 5), (338, 240, 4)): b += E(x, y, r, r * .7, '#6f7686', 2)
b += TX(355, 130, 'Zinc block', 24) + TX(650, 100, 'Propeller', 24) + R(0, 400, 800, 200, '#5aa7cf', 0, 0, 'opacity=".5"')
b += TX(400, 570, 'Bolted to the hull beside the propeller', 24)
put(U, 'spot.7', b + title('Under the boat'))

# ---------- kinds of reactions: brass lamp with a green patch ----------
U = 'sci.chemistry.kinds-of-reactions.L5'
b = E(400, 500, 150, 30, '#c79a2a', 5) + PA('M290,500 C300,440 330,420 360,400 L440,400 C470,420 500,440 510,500', '#e0b43c', 5) + R(375, 300, 50, 100, '#e0b43c', 6)
b += PA('M250,230 C250,300 330,310 400,310 C470,310 550,300 550,230Z', '#e0b43c', 5) + E(400, 230, 150, 30, '#c79a2a', 5) + E(400, 232, 118, 20, '#7a4a1a', 3)
b += PL([(545, 225), (620, 195), (610, 240), (550, 245)], '#e0b43c', 4) + E(400, 215, 8, 18, '#ffb02e', 3).replace('<ellipse', '<ellipse opacity="0"') + PA('M400,230 L400,150 q-20,-40 0,-70 q20,30 0,70', '#ffb02e', 4)
b += LN([(310, 470), (335, 430)], '#fff2b0', 6) + LN([(255, 255), (290, 285)], '#fff2b0', 6)
for x, y, rx, ry in ((345, 485, 34, 14), (395, 478, 24, 11), (315, 508, 22, 8), (445, 492, 20, 9), (370, 440, 14, 8)): b += E(x, y, rx, ry, '#4a9a7a', 2)
b += TX(400, 555, 'Brass lamp: dull green patch near the base', 24) + arrow(180, 450, 300, 490)+ TX(150, 430, 'Green patch', 22)
put(U, 'spot.2', b + title('A brass lamp, not so shiny'))

# ---------- community: red post box ----------
U = 'sci.community.community-and-helpers.L3'
b = R(0, 520, 800, 80, '#b9b4a6', 0, 0) + R(380, 330, 40, 200, '#4b5068', 4) + R(300, 150, 200, 190, RED, 6) + PA('M300,150 C300,70 500,70 500,150Z', '#c93a22', 6) + R(335, 210, 130, 18, INK, 4, 4)
b += R(345, 250, 110, 70, '#fff6e0', 3) + LN([(360, 270), (440, 270)], INK, 3) + LN([(360, 292), (420, 292)], INK, 3) + LN([(300, 340), (500, 340)], '#8a2a18', 8)
b += TX(400, 565, 'A red post box on a pole', 24) + arrow(580, 200, 475, 218) + TX(640, 190, 'Slot for letters', 22)
put(U, 'spot.2', b + title('A post box at the corner'))

# ---------- simple circuits: cell holder with red and black wires ----------
U = 'sci.electricity.simple-circuits.L3'
b = R(160, 200, 300, 170, '#2b3150', 14) + R(180, 220, 260, 55, '#101526', 8, 3) + R(180, 295, 260, 55, '#101526', 8, 3)
b += R(170, 235, 10, 25, '#c9ced8', 2) + R(170, 310, 10, 25, '#c9ced8', 2)
for y in (220, 295): b += R(188, y + 8, 244, 39, '#8a90a8', 8, 3).replace('fill="#8a90a8"', 'fill="#6f7690"')
b += PA('M164,335 C100,335 90,430 120,490 C140,520 200,520 240,540', 'none', 12, '#222') + PA('M164,252 C90,252 60,200 80,160 C100,120 180,110 240,100', 'none', 12, RED)
b += R(240, 88, 40, 24, '#c9ced8', 3) + R(240, 528, 40, 24, '#c9ced8', 3)
b += TX(520, 130, 'Red wire', 26, RED, 'start') + TX(520, 540, 'Black wire', 26, INK, 'start') + TX(310, 420, 'Cell holder', 24)
put(U, 'spot.6', b + title('A holder for two cells'))

# ---------- static charge: five lines, gap against time (example) ----------
U = 'sci.electricity.static-and-charge.L5'
b = R(100, 80, 600, 470, PAPER, 8) + LN([(170, 140), (170, 470), (650, 470)], INK, 5)
for i in range(1, 6): b += LN([(170, 470 - i * 55), (650, 470 - i * 55)], '#cfd6e6', 2) + TX(155, 476 - i * 55, str(i * 2), 18, INK, 'end', 600)
lc = [RED, ORG, GREEN, BLUE, PURPLE]
for i, c in enumerate(lc):
    y0 = 130 + i * 10
    b += LN([(250, 470 - (5.4 - .25 * i) * 55), (410, 470 - (4.5 - .3 * i) * 55), (590, 470 - (3.6 - .3 * i) * 55)], c, 6)
    b += R(190 + i * 100, 508, 18, 18, c, 3, 3) + TX(214 + i * 100, 524, f'Day {i + 1}', 18, INK, 'start', 600)
b += TX(225, 497, '10 s', 18, INK, 'middle', 600) + TX(410, 497, '1 min', 18, INK, 'middle', 600) + TX(610, 497, '3 min', 18, INK, 'middle', 600)
b += TX(70, 290, 'Gap (cm)', 20).replace('<text', '<text transform="rotate(-90 70 290)"', 1) + TX(400, 128, 'Example shape only, not real results', 20, INK, 'middle', 600)
put(U, 'setup.p1.3', b + title('One line for each day'))

# ---------- sources and saving: notebook table of dates and readings ----------
U = 'sci.energy.sources-and-saving.L4'
b = R(120, 90, 560, 440, PAPER, 8) + LN([(150, 96), (150, 524)], RED, 2)
b += LN([(170, 150), (660, 150)], INK, 4) + LN([(170, 205), (660, 205)], INK, 2)
for i in range(1, 8): b += LN([(170, 205 + i * 44), (660, 205 + i * 44)], '#9fc1e8', 2)
b += LN([(300, 130), (300, 515)], INK, 3) + LN([(480, 130), (480, 515)], INK, 3)
b += TX(235, 185, 'Date', 24) + TX(390, 185, 'Reading', 24) + TX(570, 185, 'Units used', 24)
for i in range(7): b += TX(235, 240 + i * 44, f'Day {i + 1}', 20, INK, 'middle', 600)
b += pencil(540, 560, -5)
put(U, 'setup.p1.1', b + title('A meter week table'))

# ---------- work and power: tally of hours beside a fan, bulb, geyser ----------
U = 'sci.energy.work-and-power.L5'
def fan(x, y):
    s = ''
    for a in (0, 120, 240): s += f'<g transform="translate({x} {y}) rotate({a})">' + PL([(10, -16), (100, -22), (100, 22), (10, 16)], '#4aa3df', 4) + '</g>'
    return s + C(x, y, 22, '#2b3150', 4)
def bulb(x, y):
    return PA(f'M{x - 30},{y + 40} C{x - 70},{y - 10} {x - 50},{y - 70} {x},{y - 70} C{x + 50},{y - 70} {x + 70},{y - 10} {x + 30},{y + 40}Z', '#fff3a8', 4) + R(x - 28, y + 40, 56, 26, STEEL, 4) + LN([(x - 12, y + 30), (x - 8, y - 10), (x, y + 6), (x + 8, y - 10), (x + 12, y + 30)], '#f28c28', 3)
def geyser(x, y):
    return R(x - 45, y - 70, 90, 130, '#e8eef6', 18) + C(x, y - 20, 14, '#e8593b', 3) + R(x - 30, y + 60, 12, 24, STEEL, 3) + R(x + 18, y + 60, 12, 24, STEEL, 3) + R(x - 40, y - 82, 80, 14, '#aeb5c2', 3)
def tally(x, y, n):
    s = ''
    for k in range(n):
        if k < 4: s += LN([(x + k * 14, y), (x + k * 14, y + 44)], INK, 4)
        else: s += LN([(x - 6, y + 40), (x + 52, y + 6)], INK, 4)
    return s
b = R(80, 90, 640, 440, PAPER, 8) + LN([(110, 96), (110, 524)], RED, 2)
for i, (fn, nm, n, sc) in enumerate(((fan, 'Fan', 5, .62), (bulb, 'Bulb', 3, .75), (geyser, 'Geyser', 1, .72))):
    y = 200 + i * 125
    b += f'<g transform="translate(200 {y}) scale({sc})">' + fn(0, 0) + '</g>' + TX(330, y + 8, nm, 24, INK, 'start')
    b += LN([(440, y + 38), (680, y + 38)], '#9fc1e8', 2) + tally(470, y - 6, n)
b += TX(560, 135, 'Hours on today (example)', 22)
put(U, 'setup.p1.2', b + title('A tally of hours'))

# ---------- conservation: lawn half mowed ----------
U = 'sci.environment.conservation.L3'
b = R(60, 90, 680, 440, '#8cc766', 6) + R(60, 90, 340, 440, '#57a44a', 0, 0)
b += ''.join(LN([(60, 120 + i * 48), (400, 120 + i * 48)], '#6cb85c', 6) for i in range(9))
rr = random.Random(9)
for _ in range(120):
    x, y = rr.uniform(405, 730), rr.uniform(100, 520)
    b += LN([(x, y), (x + rr.uniform(-5, 5), y - rr.uniform(10, 22))], '#3f8a3a', 3)
b += R(60, 90, 680, 440, 'none', 6) + LN([(400, 90), (400, 530)], INK, 3, '10 8')
b += R(230, 290, 110, 70, RED, 8) + C(250, 372, 18, '#2b3150', 4) + C(320, 372, 18, '#2b3150', 4) + LN([(340, 300), (440, 215)], INK, 7) + LN([(430, 205), (470, 230)], INK, 9)
for x, y in ((130, 250), (170, 370), (110, 440), (300, 200)): b += E(x, y, 26, 10, '#a8d878', 3)
b += TX(230, 565, 'Mowed', 24) + TX(570, 565, 'Not yet mowed', 24) + TX(400, 78, 'Seen from above', 18, INK, 'middle', 600)
put(U, 'spot.1', b + title('A lawn half mowed'))

# ---------- fossils: cement bag and limestone ----------
U = 'sci.evolution.fossils-and-extinction.L4'
b = R(0, 470, 800, 130, '#c8c2b0', 0, 0) + PL([(90, 470), (95, 190), (150, 170), (240, 190), (320, 170), (350, 190), (345, 470)], '#d9d4c8', 5)
b += R(120, 250, 200, 100, '#4aa3df', 4, 4) + TX(220, 312, 'CEMENT', 38, W := '#ffffff', 'middle', 800) + LN([(95, 215), (345, 215)], '#aaa597', 4)
b += PL([(420, 470), (440, 380), (520, 330), (600, 340), (690, 380), (730, 470)], '#f0ede4', 5)
for pts_ in ([(440, 470), (470, 420), (540, 410), (570, 470)], [(540, 410), (580, 350), (650, 370), (680, 440), (640, 470), (570, 470)], [(600, 470), (640, 430), (720, 440), (730, 470)]): b += PL(pts_, '#ffffff', 4)
b += LN([(480, 395), (520, 370)], '#d4d0c2', 3) + LN([(600, 375), (640, 400)], '#d4d0c2', 3)
b += TX(220, 530, 'Cement bag', 24) + TX(575, 530, 'Heap of white limestone', 24)
put(U, 'spot.5', b + title('Cement and limestone'))

# ---------- story of life: rusty grille with raindrops ----------
U = 'sci.evolution.story-of-life.L3'
b = R(0, 0, 800, 600, '#d7e4ec', 0, 0) + R(60, 90, 680, 28, '#c25a1e', 5) + R(60, 480, 680, 28, '#c25a1e', 5) + R(60, 290, 680, 18, '#c25a1e', 5)
for i in range(11): b += R(80 + i * 62, 118, 18, 362, '#d0742c', 4) + PL([(80 + i * 62, 118), (89 + i * 62, 100), (98 + i * 62, 118)], '#b34c14', 3)
rr = random.Random(12)
for _ in range(40):
    x, y = rr.uniform(80, 720), rr.uniform(120, 470)
    b += E(f'{x:.0f}', f'{y:.0f}', rr.uniform(5, 14), rr.uniform(4, 9), '#8f3a0e', 0).replace('stroke-width="0"', 'stroke-width="0" opacity=".55"')
for _ in range(34):
    x = 89 + rr.randint(0, 10) * 62 + rr.choice([-4, 4]) * 0; y = rr.uniform(130, 470)
    x = 80 + rr.randint(0, 10) * 62 + 9
    b += f'<g transform="translate({x} {y:.0f})"><path d="M0,-11 C8,0 9,6 0,10 C-9,6 -8,0 0,-11Z" fill="#cfe9f7" stroke="#4aa3df" stroke-width="2.5"/><circle cx="-2.5" cy="1" r="2" fill="#fff"/></g>'
b += TX(400, 560, 'A rusty orange balcony grille with raindrops', 24)
put(U, 'spot.0', b + title('Rust and rain'))

# ---------- grain journey strip: eight empty boxes ----------
U = 'sci.food.where-food-comes-from.L4'
b = R(30, 200, 740, 200, '#f4e7c6', 6)
for i in range(8): b += R(46 + i * 90, 226, 80, 100, PAPER, 6, 4)
for x in (230, 500): b += PL([(x, 190), (x + 40, 190), (x + 40, 410), (x, 410)], '#ffffff', 0).replace('fill="#ffffff"', 'fill="#ffffff" opacity=".4"').replace('stroke-width="0"', 'stroke-width="0"') + LN([(x, 195), (x, 405)], '#b8b0a0', 2, '6 5')
b += LN([(50, 360), (750, 360)], '#b8b0a0', 2) + TX(400, 140, 'A long strip of joined paper', 24) + TX(400, 460, 'Eight boxes in a row, one for each step', 24)
b += pencil(300, 520, -4)
put(U, 'setup.p1.0', b + title('The grain journey strip'))

# ---------- flight L5: dart plane with bigger wings, clips along the body ----------
U = 'sci.forces.flight.L5'
b = PL([(80, 300), (640, 300), (260, 130), (230, 300)], '#ffffff', 5) + PL([(80, 300), (640, 300), (260, 470), (230, 300)], '#ffffff', 5)
b += LN([(80, 300), (680, 300)], INK, 5) + PL([(80, 300), (200, 300), (190, 275)], '#dfe7f2', 3) + PL([(80, 300), (200, 300), (190, 325)], '#dfe7f2', 3)
for x in (330, 410, 490, 570):
    b += f'<g transform="translate({x} 300)">' + R(-7, -26, 14, 52, 'none', 7, 5) .replace('stroke="#1f2440"', 'stroke="#8a90a8"') + R(-3, -17, 8, 34, 'none', 4, 4).replace('stroke="#1f2440"', 'stroke="#8a90a8"') + '</g>'
b += TX(230, 90, 'Bigger wings', 24) + arrow(230, 100, 260, 160) + TX(450, 540, 'Four paper clips, moved along the body', 24)
put(U, 'setup.ch1.1', b + title('Paper dart: more wing, clips moved'))

# ---------- charpai with sagging rope ----------
U = 'sci.forces.stretching-springs.L5'
b = R(0, 470, 800, 130, '#d9cdb0', 0, 0)
for x in (110, 650): b += PL([(x, 330), (x + 40, 330), (x + 36, 470), (x + 4, 470)], WOOD2, 4)
for x in (80, 600): b += R(x, 300, 120, 30, WOOD, 4)
b += R(100, 295, 600, 24, WOOD, 4)
b += PA('M130,320 C250,400 550,400 670,320', 'none', 9, '#e3cf9a') + PA('M130,320 C250,400 550,400 670,320', 'none', 3, '#a58a4a')
b += PA('M200,320 C300,382 500,382 600,320', 'none', 7, '#e3cf9a') + PA('M200,320 C300,382 500,382 600,320', 'none', 3, '#a58a4a')
b += TX(400, 245, 'The rope sags in the middle', 24) + arrow(400, 262, 400, 372) + TX(400, 540, 'An old charpai, seen from the side', 24)
put(U, 'spot.3', b + title('A charpai'))

# ---------- springs: band resting loose in a small box ----------
U = 'sci.forces.stretching-springs.L5'
b = R(140, 280, 520, 200, '#d3a56a', 8) + PL([(140, 280), (180, 230), (620, 230), (660, 280)], '#e6c18c', 5) + R(140, 280, 520, 14, '#a8703c', 0, 3)
b += E(400, 380, 120, 36, YEL, 8, -8) + E(400, 380, 120, 36, 'none', 3, -8).replace('stroke="#1f2440"', 'stroke="#b88a10"') + PA('M290,395 C330,420 470,415 520,385 C540,350 470,330 400,345 C330,330 290,360 290,395', 'none', 6, '#e0a010')
b += R(285, 300, 230, 90, 'none', 0, 0)
b += R(290, 420, 220, 44, '#fff6e0', 4) + TX(400, 452, 'Band 1', 24) + TX(400, 530, 'The band rests loose in a small box', 24)
put(U, 'setup.p1.1', b + title('Rest it, loose and labelled'))

# ---------- gene editing: bananas, one cut ----------
U = 'sci.frontiers.gene-editing.L4'
def banana(x, y, rot, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + PA('M-120,0 C-60,70 60,70 120,-10 C125,-22 110,-24 105,-18 C50,40 -50,40 -105,-22 C-118,-28 -128,-14 -120,0Z', '#f6d33a', 5) + R(-132, -30, 20, 14, '#6e8a3a', 3, 3) + '</g>'
b = ''.join(banana(260, 230 + i * 44, -8 + i * 5) for i in range(4))
b += E(590, 320, 120, 110, '#fbefc0', 5) + E(590, 320, 105, 95, '#fff9e0', 3)
for a in (0, 120, 240): b += LN([(590, 320), (590 + 70 * math.cos(math.radians(a + 30)), 320 + 62 * math.sin(math.radians(a + 30)))], '#e8d9a0', 3)
for dx, dy in ((0, 0), (36, 18), (-30, 28), (10, -32), (-26, -22)): b += dot(590 + dx, 320 + dy, 2.5, '#6a5a3a')
b += TX(260, 520, 'A bunch of bananas', 24) + TX(590, 480, 'One cut open', 24) + TX(590, 515, 'no big seeds inside', 22)
put(U, 'spot.2', b + title('Bananas without seeds'))

# ---------- gene editing: a longer guide with one tick ----------
U = 'sci.frontiers.gene-editing.L4'
seq = 'ACGTTAGCCATGGATTACAGGCTAAGCTTGACCAGTCATGCGATACGATCAGTTGACAGGTCAAGCTTAGGCAACGTGTCA'
guide = 'GATTACAGGC'
assert seq.count(guide) == 1, seq.count(guide)
b = R(70, 120, 660, 330, PAPER, 8)
per = 26; rows = [seq[i:i + per] for i in range(0, len(seq), per)]
at = seq.index(guide)
for r, row in enumerate(rows):
    y = 190 + r * 70
    b += LN([(95, y + 14), (705, y + 14)], '#d6dbea', 2)
    for c, ch in enumerate(row):
        i = r * per + c; x = 105 + c * 23
        if at <= i < at + len(guide): b += R(x - 11, y - 22, 23, 34, '#ffe8a0', 3, 0)
        b += TX(x, y, ch, 22, INK, 'middle', 600, 'monospace')
r0, c0 = divmod(at, per)
if c0 + len(guide) <= per:
    x0 = 105 + c0 * 23 - 12; y0 = 190 + r0 * 70
    b += R(x0, y0 - 24, len(guide) * 23 + 2, 38, 'none', 6, 4).replace('stroke="#1f2440"', f'stroke="{RED}"') + LN([(x0 + len(guide) * 23 + 46, y0 - 36), (x0 + len(guide) * 23 + 58, y0 - 22), (x0 + len(guide) * 23 + 84, y0 - 52)], '#2c9a4a', 7)
b += TX(400, 500, f'Guide: {guide}  (a longer guide, one tick)', 24, INK, 'middle', 700, 'monospace') + TX(400, 540, 'only one place in the page matches', 22)
put(U, 'setup.ch1.2', b + title('A longer guide matches once'))

# ---------- medicine: cards in rows, two matching circled ----------
U = 'sci.frontiers.medicine-of-tomorrow.L4'
cols4 = [RED, BLUE, YEL, GREEN]
rr = random.Random(21)
cards = []
while len(cards) < 11:
    c = tuple(rr.randrange(4) for _ in range(3))
    if c not in cards: cards.append(c)
cards.insert(7, cards[2]); 
b = ''
for i, c in enumerate(cards):
    x, y = 110 + (i % 4) * 150, 110 + (i // 4) * 130
    b += R(x, y, 120, 100, PAPER, 10) + ''.join(C(x + 28 + k * 32, y + 50, 12, cols4[v], 3) for k, v in enumerate(c))
for i in (2, 7):
    x, y = 110 + (i % 4) * 150, 110 + (i // 4) * 130
    b += f'<rect x="{x - 10}" y="{y - 10}" width="140" height="120" rx="18" fill="none" stroke="{RED}" stroke-width="7"/>'
b += TX(400, 545, 'Two cards with all three dots the same', 24)
put(U, 'setup.a1.1', b + title('Look for a match'))

# ---------- medicine: page with an eye lens in the middle ----------
U = 'sci.frontiers.medicine-of-tomorrow.L4'
b = R(130, 80, 540, 450, PAPER, 8) + LN([(160, 86), (160, 524)], RED, 2)
b += PA('M400,170 C500,230 500,370 400,430 C300,370 300,230 400,170Z', '#cfe9f7', 5) + PA('M400,190 C440,250 440,350 400,410', 'none', 3, '#ffffff')
b += LN([(240, 250), (330, 285)], '#e8a317', 4) + LN([(240, 300), (322, 300)], '#e8a317', 4) + LN([(240, 350), (330, 315)], '#e8a317', 4)
b += LN([(470, 285), (560, 262)], '#e8a317', 4, '2 8') + LN([(470, 300), (560, 300)], '#e8a317', 4, '2 8') + LN([(470, 315), (560, 338)], '#e8a317', 4, '2 8')
b += arrow(400, 475, 400, 436) + TX(400, 505, 'Eye lens', 26)
put(U, 'setup.p1.0', b + title('One treatment, drawn in the middle'))

# ---------- genomes: lifted fingerprints taped on paper ----------
U = 'sci.genetics.reading-genomes.L4'
def tape(x, y, w, h): return R(x, y, w, h, '#eef4f8', 4, 3, 'fill-opacity=".85"')
def loop_(cx, cy):
    s = ''
    for k in range(1, 8): s += PA(f'M{cx - 8 * k},{cy + 40} C{cx - 8 * k},{cy - 40 - k * 2} {cx + 8 * k},{cy - 40 - k * 2} {cx + 8 * k},{cy + 20 - k * 4}', 'none', 3, '#3a3f5c')
    return s
def whorl(cx, cy): return ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{6 + 8 * k}" ry="{5 + 7 * k}" fill="none" stroke="#3a3f5c" stroke-width="3"/>' for k in range(6))
def arch(cx, cy): return ''.join(PA(f'M{cx - 52},{cy + 35 - k * 12} C{cx - 20},{cy + 35 - k * 12 - 30 + k * 3} {cx + 20},{cy + 35 - k * 12 - 30 + k * 3} {cx + 52},{cy + 35 - k * 12}', 'none', 3, '#3a3f5c') for k in range(0, 6))
b = R(90, 100, 620, 390, PAPER, 8)
for i, (fn, nm) in enumerate(((loop_, 'Loop'), (whorl, 'Whorl'), (arch, 'Arch'))):
    cx = 215 + i * 185
    b += tape(cx - 70, 160, 140, 230) + f'<defs><clipPath id="fp{i}"><rect x="{cx - 66}" y="164" width="132" height="222"/></clipPath></defs><g clip-path="url(#fp{i})">' + fn(cx, 270) + '</g>'
    b += TX(cx, 430, nm, 26)
put(U, 'setup.a2.2', b + title('Three kinds of print on tape'))

# ---------- genomes: 5 x 5 x 5 = 125 ----------
U = 'sci.genetics.reading-genomes.L4'
b = notebook(130, 100, 540, 400, 7) + TX(400, 290, '5 × 5 × 5 = 125', 64) + pencil(460, 440, -8)
put(U, 'setup.ch1.1', b + title('How many different tags?'))

# ---------- adaptations: slices of lotus stem ----------
U = 'sci.habitats.adaptations.L3'
def slice_(cx, cy, r, n=8):
    s = C(cx, cy, r, '#f3e6c4', 5)
    for k in range(n):
        a = 2 * math.pi * k / n + .3
        s += E(round(cx + r * .6 * math.cos(a)), round(cy + r * .6 * math.sin(a)), r * .17, r * .2, '#ffffff', 3)
    for k in range(4):
        a = 2 * math.pi * k / 4 + .8
        s += E(round(cx + r * .22 * math.cos(a)), round(cy + r * .22 * math.sin(a)), r * .07, r * .08, '#ffffff', 2.5)
    return s
b = slice_(230, 280, 150) + slice_(570, 210, 95, 7) + slice_(580, 400, 75, 6)
b += TX(230, 480, 'A slice of lotus stem', 24) + TX(580, 520, 'A ring of round holes', 24)
put(U, 'spot.7', b + title('Lotus stem, cut across'))

# ---------- diseases: fruit stall, cut fruit under a cloth ----------
U = 'sci.health.how-diseases-spread.L4'
b = R(40, 360, 720, 36, WOOD, 4) + R(70, 396, 20, 150, WOOD2, 3) + R(710, 396, 20, 150, WOOD2, 3) + R(60, 396, 680, 90, '#e3b277', 4)
b += E(250, 345, 150, 24, '#f4f4ee', 4)
for i, x in enumerate((180, 230, 280, 330)): b += PL([(x - 22, 345), (x + 22, 345), (x, 290)], '#ef5a6a' if i % 2 == 0 else '#f6a840', 4)
b += PA('M90,350 C100,230 400,200 410,350Z', '#bfe6e0', 4) + LN([(140, 300), (200, 260)], '#e4f6f3', 5) + LN([(240, 250), (330, 270)], '#e4f6f3', 5)
b += PA('M90,350 C95,342 105,360 115,350 C125,342 135,360 145,350', 'none', 3, INK)
b += E(570, 345, 130, 22, '#f4f4ee', 4) + PL([(500, 340), (540, 300), (580, 340)], '#4aa83f', 4) + C(590, 320, 26, '#f6c744', 4) + C(640, 330, 22, '#e8593b', 4)
b += TX(250, 440, 'Cut fruit, covered with a cloth', 22) + TX(570, 440, 'Whole fruit', 22) + TX(400, 570, 'A fruit stall', 24)
put(U, 'spot.3', b + title('Covered cut fruit'))

# ---------- hygiene: sacks of reetha and shikakai ----------
U = 'sci.health.hygiene.L3'
def sack(x, y, f, contents):
    return PA(f'M{x - 90},{y + 150} C{x - 110},{y + 60} {x - 90},{y - 10} {x - 80},{y - 20} L{x + 80},{y - 20} C{x + 90},{y - 10} {x + 110},{y + 60} {x + 90},{y + 150}Z', f, 5) + E(x, y - 20, 80, 16, '#6e4a2a', 4) + contents
reetha = ''.join(C(300 + ((i * 29) % 140) - 70 + 0, 165 + (i % 3) * 8, 14, '#9a6a2e', 3) for i in range(5))
reetha = ''.join(C(x, y, 14, '#a8742f', 3) + dot(x - 4, y - 4, 3, '#d9a566') for x, y in ((240, 160), (275, 150), (310, 158), (345, 150), (258, 175), (295, 172), (330, 175)))
shika = ''.join(PA(f'M{x - 20},{y} C{x - 6},{y - 16} {x + 6},{y - 16} {x + 20},{y} ', 'none', 12, INK) + PA(f'M{x - 20},{y} C{x - 6},{y - 16} {x + 6},{y - 16} {x + 20},{y}', 'none', 7, '#5b3a1c') for x, y in ((530, 160), (565, 150), (600, 160), (550, 178), (585, 176)))
b = R(0, 480, 800, 120, '#c8c2b0', 0, 0) + sack(300, 200, '#d9b97a', '') + reetha + sack(570, 200, '#c9a269', '') + shika
b += R(220, 260, 160, 50, '#fff6e0', 4) + TX(300, 295, 'Reetha', 26) + R(490, 260, 160, 50, '#fff6e0', 4) + TX(570, 295, 'Shikakai', 26)
b += TX(400, 540, 'Dried soapnut (reetha) and pods (shikakai), sold by the sack', 22)
put(U, 'spot.1', b + title('Sacks in a small shop'))

# ---------- colour: white cloud, thick grey cloud, rooftops ----------
U = 'sci.light.colour.L5'
def cloud(x, y, s, f):
    return f'<g transform="translate({x} {y}) scale({s})">' + PA('M-110,40 C-150,40 -150,-10 -105,-10 C-105,-60 -40,-70 -20,-35 C0,-80 80,-70 80,-15 C130,-20 140,40 100,40Z', f, 5) + '</g>'
b = R(0, 0, 800, 600, SKY, 0, 0) + cloud(210, 190, 1.2, '#ffffff') + cloud(590, 170, 1.5, '#7b8191')
for x, h, w, f in ((0, 110, 120, '#d98c7a'), (110, 150, 100, '#e8b58f'), (200, 90, 130, '#c9a36a'), (320, 130, 110, '#e8a07a'), (430, 100, 120, '#d98c7a'), (540, 160, 90, '#e9b58f'), (620, 110, 180, '#c9a36a')):
    b += R(x, 500 - h, w, h + 100, f, 0, 4) + R(x + w / 2 - 14, 500 - h + 24, 28, 34, '#4b5068', 3)
b += R(0, 495, 800, 105, '#8d8a80', 0, 0)
b += TX(210, 90, 'White cloud', 26) + TX(590, 90, 'Thick grey cloud', 26)
put(U, 'spot.2', b + title('Two clouds over the rooftops'))

# ---------- what is light: solar calculator by a window ----------
U = 'sci.light.what-is-light.L5'
b = R(40, 80, 330, 360, '#b98a5a', 6) + R(64, 104, 282, 312, '#fff3b0', 4) + LN([(205, 104), (205, 416)], INK, 4) + LN([(64, 260), (346, 260)], INK, 4)
b += PL([(64, 416), (170, 416), (330, 250), (230, 250)], '#fff9d8', 0).replace('fill="#fff9d8"', 'fill="#ffffff" opacity=".55"')
b += R(0, 470, 800, 130, '#c98f55', 0, 0) + LN([(0, 470), (800, 470)], INK, 4)
b += R(430, 130, 270, 350, '#2b3150', 22) + R(470, 155, 190, 40, '#3d4a8a', 6, 3) + ''.join(LN([(470 + k * 38, 155), (470 + k * 38, 195)], '#8d9ad8', 2) for k in range(1, 5)) + LN([(470, 175), (660, 175)], '#8d9ad8', 2)
b += R(458, 215, 214, 56, '#a8c8a0', 8) + TX(655, 258, '8', 38, INK, 'end', 800, 'monospace')
for r in range(4):
    for c in range(4): b += R(458 + c * 55, 290 + r * 46, 44, 34, '#e8eef6' if c < 3 else ORG, 6, 3)
b += TX(565, 112, 'Solar panel', 22) + TX(565, 530, 'Small solar calculator', 24) + TX(205, 495, 'Sunlight from the window', 22)
put(U, 'spot.5', b + title('A calculator that runs on light'))

# ---------- magnets: old bank card with a dark stripe ----------
U = 'sci.magnets.magnets-and-materials.L4'
b = R(120, 130, 560, 350, '#4a6fb5', 30) + R(120, 190, 560, 70, '#2a2a36', 0, 4) + R(160, 300, 300, 52, '#f4f4ee', 6, 3) + ''.join(LN([(170, 318 + k * 14), (450, 318 + k * 14)], '#c8c8d0', 2) for k in range(3))
b += R(490, 300, 90, 52, '#f4f4ee', 6, 3) + R(160, 390, 120, 22, '#8aa4d6', 5, 3)
b += TX(400, 110, 'Back of an old bank card', 24) + arrow(640, 560, 600, 262) + TX(560, 560, 'Dark stripe', 24, INK, 'end')
put(U, 'spot.3', b + title('A card with a dark stripe'))

# ---------- poles: cupboard door with a small catch ----------
U = 'sci.magnets.poles.L4'
b = R(150, 70, 500, 470, WOOD, 6) + R(150, 70, 250, 470, '#e0b07a', 5) + R(400, 70, 250, 470, '#e0b07a', 5) + R(370, 260, 12, 70, STEEL, 3) + R(418, 260, 12, 70, STEEL, 3)
b += R(340, 90, 120, 46, '#cfd3db', 5) + R(375, 136, 50, 22, '#2b3150', 4) + R(375, 90, 50, 18, '#c9503a', 3)
b += TX(400, 565, 'A cupboard door held shut by a small catch', 24) + arrow(640, 120, 470, 112) + TX(650, 100, 'Catch', 24, INK, 'start')
put(U, 'spot.1', b + title('A cupboard that stays closed'))

# ---------- magnetic materials: bin with crushed cans ----------
U = 'sci.materials.magnetic-materials.L4'
def can(x, y, rot, sq=.55):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sq} 1)">' + R(-34, -50, 68, 100, '#dfe3ea', 12) + LN([(-34, -30), (34, -30)], '#aeb5c2', 4) + LN([(-34, 30), (34, 30)], '#aeb5c2', 4) + LN([(-14, -46), (-14, 46)], '#ffffff', 5) + '</g>'
b = ''
for x, y, r in ((290, 215, -25), (370, 190, 15), (460, 215, 40), (330, 255, 60), (430, 250, -50), (400, 235, 90), (500, 245, 10)): b += can(x, y, r, .75)
b += PL([(220, 260), (620, 260), (580, 520), (260, 520)], '#2e8bc4', 6) + R(210, 245, 420, 30, '#2272a6', 4) + LN([(300, 300), (320, 490)], '#5aaee0', 6) + LN([(520, 300), (500, 490)], '#5aaee0', 6)
b += TX(420, 565, 'A recycling bin with crushed aluminium cans', 24)
put(U, 'spot.4', b + title('Crushed cans in the bin'))

# ---------- using materials: bamboo scaffolding ----------
U = 'sci.materials.using-materials.L3'
b = R(0, 520, 800, 80, '#b9b4a6', 0, 0) + R(70, 120, 300, 400, '#d7cfc0', 5) + ''.join(R(95 + c * 90, 150 + r * 105, 50, 60, '#8fb5cc', 4) for r in range(3) for c in range(3))
bam = '#c9b74a'
def pole(x1, y1, x2, y2):
    return LN([(x1, y1), (x2, y2)], INK, 15) + LN([(x1, y1), (x2, y2)], bam, 9)
for x in (130, 330, 480, 680): b += pole(x, 530, x, 135)
for y in (440, 330, 220, 150): b += pole(100, y, 710, y)
for x in (130, 330, 480, 680):
    for y in (440, 330, 220, 150): b += C(x, y, 9, '#5b3a1c', 3) + C(x, y, 3, '#d9a566', 0)
b += R(400, 120, 6, 410, 'none', 0, 0) + TX(400, 570, 'Bamboo poles tied together with rope round a building', 24)
b += TX(225, 105, 'Building', 22) + TX(580, 105, 'Bamboo scaffold', 22)
put(U, 'spot.5', b + title('Scaffolding made of bamboo'))

# ---------- human nature: table with circled boxes ----------
U = 'sci.me-and-others.human-nature.L4'
b = R(100, 100, 600, 400, PAPER, 8) + LN([(100, 180), (700, 180)], INK, 4) + LN([(300, 100), (300, 500)], INK, 4) + LN([(500, 100), (500, 500)], INK, 4)
for i in range(1, 5): b += LN([(100, 180 + i * 64), (700, 180 + i * 64)], '#9fc1e8', 2)
b += TX(400, 160, 'Person 2', 26) + TX(200, 160, 'Person 1', 26) + TX(600, 160, 'Person 3', 26)
for x, y in ((400, 276), (400, 340), (600, 404), (200, 212)): b += f'<ellipse cx="{x}" cy="{y}" rx="80" ry="26" fill="none" stroke="{RED}" stroke-width="6"/>'
b += TX(400, 550, 'Rules that differ are circled', 24)
put(U, 'setup.a2.2', b + title('One game, three versions'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

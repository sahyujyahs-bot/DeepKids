"""Code-drawn diagrams for Science units: measuring things L4, safe practical work L4, enzymes L4, molecules of life L4.
python3 app/build/drawings_py/l45_h34.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import insects_l3
from insects_l3 import el, circ, dot, line, poly, text, g, arrow, curve, INK

def wrap(body):
    return insects_l3.wrap(body).replace('</defs>', '<marker id="b" markerWidth="10" markerHeight="10" refX="3" refY="5" orient="auto"><path d="M10,0 L0,5 L10,10z" fill="#1f2440"/></marker></defs>', 1)

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP, WHITE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b6fc4', '#ffffff'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def BIG(x, y, s, size=56, a='middle', col=INK): return f'<text class="t" x="{x}" y="{y}" text-anchor="{a}" style="font-size:{size}px;fill:{col}{';stroke:none' if col != INK else ''}">{s}</text>'
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def dbl(x1, y1, x2, y2):
    return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)" marker-start="url(#b)"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def leaf(cx, cy, rx, ry, rot=0, f='#5fae4a'): return el(cx, cy, rx, ry, f, rot) + f'<line class="o" x1="{cx - rx * .8}" y1="{cy}" x2="{cx + rx * .8}" y2="{cy}" transform="rotate({rot} {cx} {cy})" style="stroke-width:2.5"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def ruler(x, y, w, h=60, n=10, f='#f6d98a', lab=True, minor=True):
    b = rect(x, y, w, h, f, 4)
    for i in range(n + 1):
        xx = x + w * i / n
        b += thin(xx, y, xx, y + h * .5, INK, 3)
        if lab and i % 2 == 0 and n <= 20: b += f'<text class="s" x="{xx}" y="{y + h * .5 + 20}" text-anchor="{'start' if i == 0 else 'end' if i == n else 'middle'}" style="font-size:16px;stroke-width:3px">{i}</text>'
        if minor and i < n: b += thin(xx + w / n / 2, y, xx + w / n / 2, y + h * .3, INK, 2)
    return b
def balance(cx=400, cy=300, L='', R='', tilt=0, span=170, drop=110):
    a = math.radians(tilt); dy = span * math.sin(a); dx = span * math.cos(a)
    lx, ly, rx, ry = cx - dx, cy - dy, cx + dx, cy + dy
    b = rect(cx - 70, cy + 190, 140, 22, '#7a5230') + rect(cx - 9, cy, 18, 195, '#7a5230', 4)
    b += line([(lx, ly), (rx, ry)], 9, 'stroke="#555a66"') + circ(cx, cy, 14, YEL)
    for px, py, body in ((lx, ly + drop, L), (rx, ry + drop, R)):
        b += thin(px, py - drop, px - 65, py, INK, 3) + thin(px, py - drop, px + 65, py, INK, 3)
        b += sc(body, px, py)
        b += path(f'M{px-72},{py} L{px+72},{py} A72,28 0 0 1 {px-72},{py}Z', '#d9dde6')
    return b
def onion(x, y, s=1, f='#b8452e'):
    return sc(path('M0,-34 C10,-22 28,-14 28,6 A28,26 0 0 1 -28,6 C-28,-14 -10,-22 0,-34Z', f) + thin(0, -34, 0, -44, INK, 4) + thin(-8, -10, -8, 22, '#7a2a1c', 2) + thin(8, -10, 8, 22, '#7a2a1c', 2), x, y, s)
def weight(x, y, s=1, w=70, label='', f='#4b4f5c'):
    b = path(f'M{-w/2},0 L{-w/2+10},-{w*.45:.0f} L{w/2-10},-{w*.45:.0f} L{w/2},0Z', f) + path(f'M-12,-{w*.45:.0f} A12,14 0 0 1 12,-{w*.45:.0f}', 'none')
    if label: b += f'<text x="0" y="-{w*.12:.0f}" text-anchor="middle" style="font:700 18px sans-serif;fill:#fff">{label}</text>'
    return sc(b, x, y, s)
def tomato(x, y, s=1): return sc(circ(0, 0, 26, '#e04030') + path('M-10,-24 L0,-18 L10,-24 L0,-30Z', GREEN), x, y, s)
def bottle(x, y, w, h, fill=SKY, level=.7, cap='#e8593b'):
    b = path(f'M{x-w/2},{y} L{x-w/2},{y-h*.7} Q{x-w/2},{y-h*.8} {x-w*.2},{y-h*.85} L{x-w*.2},{y-h} L{x+w*.2},{y-h} L{x+w*.2},{y-h*.85} Q{x+w/2},{y-h*.8} {x+w/2},{y-h*.7} L{x+w/2},{y}Z', WHITE)
    lv = h * .8 * level
    b += f'<path d="M{x-w/2+3},{y-3} L{x-w/2+3},{y-lv} L{x+w/2-3},{y-lv} L{x+w/2-3},{y-3}Z" fill="{fill}"/>'
    return b + rect(x - w * .22, y - h - 14, w * .44, 16, cap, 3)
def tumbler(x, y, w, h, level=.7, fill=SKY, marks=0):
    b = f'<path d="M{x-w/2},{y-h} L{x-w/2+w*.08},{y} L{x+w/2-w*.08},{y} L{x+w/2},{y-h}" class="o" fill="{WHITE}"/>'
    ly = y - h * level
    b += f'<path d="M{x-w/2+w*.08*(1-level)+2},{ly} L{x-w/2+w*.08+2},{y-3} L{x+w/2-w*.08-2},{y-3} L{x+w/2-w*.08*(1-level)-2},{ly}Z" fill="{fill}"/>'
    for i in range(marks): b += thin(x + w / 2 - 22, y - h * (i + 1) / (marks + 1), x + w / 2 - 4, y - h * (i + 1) / (marks + 1), INK, 2)
    return b
def thermo(x, y, h=300, level=.5):
    b = rect(x - 12, y - h, 24, h, WHITE, 12) + circ(x, y + 10, 24, RED)
    b += f'<rect x="{x-5}" y="{y-h*level}" width="10" height="{h*level}" fill="{RED}"/>'
    return b
def kscale(cx, cy, reading='0', s=1, pan=True):
    b = path('M-110,0 L110,0 L120,70 L-120,70Z', '#8fd0c8') + rect(-60, 14, 120, 40, '#dff6e0', 6)
    b += f'<text x="0" y="46" text-anchor="middle" style="font:700 30px monospace;fill:{INK}">{reading}</text>'
    if pan: b = path('M-90,-14 L90,-14 L80,-4 L-80,-4Z', '#d9dde6') + b
    return sc(b, cx, cy, s)
def clockface(x, y, r, h=0, m=0):
    b = circ(x, y, r, WHITE)
    for i in range(12):
        a = i * 30; p1 = pol(x, y, r * .85, a); p2 = pol(x, y, r * .95, a); b += thin(p1[0], p1[1], p2[0], p2[1], INK, 3)
    ph = pol(x, y, r * .5, h * 30 + m / 2); pm = pol(x, y, r * .8, m * 6)
    return b + thin(x, y, ph[0], ph[1], INK, 5) + thin(x, y, pm[0], pm[1], INK, 3) + dot(x, y, 4)
def egg(x, y, s=1): return sc(el(0, 0, 20, 26, '#fff1dc'), x, y, s)
def beads(n, x, y, dx, r, cols, dy=0):
    return ''.join(circ(x + i * dx, y + (math.sin(i * .9) * dy if dy else 0), r, cols[i % len(cols)]) for i in range(n))

# ================= measuring things L4 =================
M = 'sci.how-we-know.measuring-things.L4'
def matchbox(x, y, s=1):
    return sc(rect(0, 0, 150, 60, '#e8593b', 4) + rect(10, 8, 130, 44, '#f6c744', 3) + T(75, 38, 'MATCHES', 's') , x, y, s)
put(M, 'term.2', rect(60, 150, 260, 200, WHITE) + BIG(190, 290, '5 ?', 90) + T(190, 390, 'five what?', 's')
    + rect(440, 150, 300, 200, WHITE) + BIG(590, 270, '5 cm', 80) + matchbox(520, 380, 1) + T(590, 480, 'now we know', 's'))
def forearm(col='#e8b48a'):
    return tube('M170,360 L470,330', 70, col) + el(560, 322, 70, 34, col, -5) + tube('M600,316 L660,306', 18, col) + tube('M600,326 L665,326', 18, col) + tube('M596,336 L650,348', 16, col)
flowers = ''.join(circ(190 + i * 40, 290 - i * 3 + (8 if i % 2 else 0), 15, WHITE) + dot(190 + i * 40, 290 - i * 3 + (8 if i % 2 else 0), 4, YEL) for i in range(12))
put(M, 'term.4', forearm() + flowers + dbl(150, 450, 690, 450) + T(150, 495, 'elbow', 's', 'start') + T(690, 495, 'fingertip', 's', 'end') + T(400, 120, 'A jasmine string, one arm long', 't'))
put(M, 'term.5', tube('M130,170 L250,410', 70, '#e8b48a') + tube('M250,410 L520,330', 70, '#e8b48a') + el(590, 312, 70, 34, '#e8b48a', -15)
    + dot(250, 410, 8, RED) + dot(660, 292, 8, RED) + f'<line x1="250" y1="410" x2="660" y2="292" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/>'
    + T(250, 500, 'elbow', 's') + T(660, 250, 'fingertip', 's') + T(430, 480, 'one arm length', 't'))
def stick(x, y, w, f='#f6d98a'): return ruler(x, y, w, 40, 10, f, False, False)
put(M, 'term.6', rect(40, 120, 330, 330, '#f1c9a5') + rect(430, 120, 330, 330, '#bfe3f5') + T(205, 160, 'City A', 't') + T(595, 160, 'City B', 't')
    + stick(70, 250, 270) + stick(460, 250, 270) + dbl(70, 330, 340, 330) + dbl(460, 330, 730, 330) + T(205, 380, '1 metre', 's') + T(595, 380, '1 metre', 's') + BIG(400, 300, '=', 70))
put(M, 'term.7', balance(400, 250, onion(0, -6, 1) + onion(-34, -6, .9) + onion(34, -6, .9) + onion(0, -44, .9), weight(0, -2, 1.1, 90, '1 kg')) + T(400, 560, 'Beam level: they weigh the same', 's'))
put(M, 'term.8', title('An iron weight, stamped') + weight(400, 450, 3.4, 110, '') + circ(400, 390, 42, '#e8c36a') + T(400, 398, 'SEAL', 's') + T(400, 540, 'the stamp on the base shows it is checked', 's'))
put(M, 'term.10', ground(530, '#d9c9a0') + rect(240, 90, 220, 440, '#b07a45', 6) + rect(270, 120, 160, 160, '#c58e55', 4) + rect(270, 310, 160, 190, '#c58e55', 4) + circ(430, 330, 16, '#ffd84a')
    + rect(500, 330, 40, 200, '#f6d98a', 3) + thin(500, 330, 515, 330) + thin(500, 380, 520, 380) + thin(500, 430, 520, 430) + thin(500, 480, 520, 480)
    + dbl(590, 335, 590, 525) + T(610, 440, 'about 1 m', 's', 'start') + T(150, 580, 'a metre stick from floor to handle', 's', 'start'))
put(M, 'term.11', BIG(250, 160, 'kilo', 90, col=RED) + BIG(550, 160, 'metre', 90, col=BLUE) + T(250, 205, 'a thousand', 's') + T(550, 205, 'the unit', 's') + arrow(250, 240, 330, 340) + arrow(550, 240, 470, 340)
    + BIG(400, 440, 'kilometre', 100))
dots = ''.join(circ(110 + (i % 25) * 17, 200 + (i // 25) * 17, 6, '#4aa3df') for i in range(200))
put(M, 'term.12', title('kilo means a thousand') + dots + T(310, 380, '1,000 dots (a heap)', 's') + BIG(630, 330, 'kilo', 80, col=RED) + BIG(630, 430, '= 1000', 50))
put(M, 'term.13', title('1 metre = 100 centimetres') + ruler(40, 230, 720, 100, 100, '#f6d98a', False, False).replace('stroke-width="3"', 'stroke-width="2"')
    + T(40, 380, '0', 's') + T(760, 380, '100 marks', 's', 'end') + T(400, 460, 'each small mark is 1 centimetre', 's'))
dr = ''.join(sc(path('M0,-14 C8,-2 11,4 11,8 A11,11 0 0 1 -11,8 C-11,4 -8,-2 0,-14Z', BLUE), 330 + (i % 10) * 40, 340 + (i // 10) * 40, 1) for i in range(20))
put(M, 'term.14', bottle(130, 500, 120, 300, SKY, .85) + T(130, 550, '1 litre', 's') + BIG(240, 330, '=', 60) + dr + T(530, 470, 'and so on, 1,000 drops', 's') + T(530, 510, 'of a millilitre each (drawn big)', 's'))
put(M, 'term.15', title('Length: end to end') + rect(120, 150, 560, 50, '#f2c14e', 6) + path('M680,150 L740,175 L680,200Z', '#e8b48a') + rect(100, 150, 30, 50, '#f4a6b8', 4)
    + ruler(120, 280, 560, 70, 14, '#f6d98a') + dbl(120, 240, 680, 240) + T(400, 440, 'a pencil is about 14 cm long', 's'))
put(M, 'term.18', path('M300,500 L300,220 Q400,150 500,220 L500,500Z', '#d9d2c0') + rect(320, 250, 160, 70, WHITE, 4) + T(400, 285, 'MYSURU', 's') + BIG(400, 400, '24', 70) + T(400, 450, 'km', 't') + ground(500, '#8fb85a') + T(400, 100, 'A roadside milestone', 't'))
put(M, 'term.19', rect(180, 230, 440, 200, '#b84a6a', 20) + el(180, 330, 40, 100, '#e07f9d') + el(180, 330, 18, 46, '#b84a6a')
    + path('M300,230 L360,230 Q380,330 360,430 L300,430 Q320,330 300,230Z', YEL) + path('M440,230 L500,230 Q520,330 500,430 L440,430 Q460,330 440,230Z', YEL)
    + path('M500,430 Q540,500 600,470 Q660,440 700,500', 'none', 22, INK) + path('M500,430 Q540,500 600,470 Q660,440 700,500', 'none', 14, YEL)
    + T(400, 560, "A tailor's soft tape bends round cloth", 's'))
put(M, 'term.20', balance(400, 250, bottle(0, -2, 60, 130, SKY, .8) + T(0, 36, '', 's'), weight(0, -2, 1.2, 100, '1 kg')) + T(400, 560, 'one kilogram of water: about 1 litre', 's'))
put(M, 'term.21', rect(150, 250, 220, 230, WHITE, 8) + T(260, 340, 'SUGAR', 't') + T(260, 380, '1 kg', 't') + weight(580, 480, 1.7, 110, '1 kg') + BIG(465, 380, '=', 60) + T(400, 560, 'same weight, different things', 's'))
clip = path('M0,0 L0,50 A12,12 0 0 0 24,50 L24,-14 A22,22 0 0 0 -20,-14 L-20,60', 'none')
put(M, 'term.22', balance(400, 250, sc(clip.replace('class="o"', 'class="o" style="stroke:#555a66;stroke-width:5"'), 0, -52, .9), '') + T(400, 560, 'a paper clip weighs about 1 gram', 's'))
put(M, 'term.23', ground(440, '#8a8f9a') + rect(100, 300, 240, 100, '#e8593b', 6) + rect(340, 330, 90, 70, '#f6c744', 6) + circ(160, 410, 30, '#333') + circ(260, 410, 30, '#333') + circ(380, 410, 30, '#333')
    + rect(500, 250, 200, 100, '#2b2f3a', 6) + '<text x="600" y="312" text-anchor="middle" style="font:700 34px monospace;fill:#7aff9a">12400</text>' + rect(520, 350, 160, 90, '#6b6f7a', 4) + T(600, 400, 'kg', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + T(400, 540, 'a weighbridge weighs the whole lorry', 's'))
put(M, 'term.24', tumbler(220, 480, 120, 320, .85) + tumbler(550, 480, 360, 110, .46) + T(220, 540, 'tall tumbler', 's') + T(550, 540, 'wide bowl', 's') + T(400, 90, 'Same water, different shapes', 't') + BIG(400, 330, '=', 70))
put(M, 'term.25', title('1 litre = 1000 cubic centimetres') + poly([(110, 330), (310, 330), (310, 530), (110, 530)], '#bfe3f5') + poly([(110, 330), (170, 280), (370, 280), (310, 330)], '#d9efff') + poly([(310, 330), (370, 280), (370, 480), (310, 530)], '#9cc9e4')
    + T(210, 570, '10 cm', 's') + bottle(560, 530, 130, 330, SKY, .85) + T(560, 570, '1 litre', 's') + BIG(430, 440, '=', 60))
put(M, 'term.26', title('A syrup cap with two marks') + path('M280,320 L250,440 Q400,500 550,440 L520,320Z', '#e8593b') + el(400, 320, 120, 28, '#f0705a') + el(400, 320, 100, 20, '#f6c744')
    + thin(262, 385, 538, 385, INK, 4) + thin(256, 425, 544, 425, INK, 4) + T(580, 385, 'upper mark', 's', 'start') + T(580, 430, 'lower mark', 's', 'start').replace('x="580"', 'x="580"'))
put(M, 'term.27', title('A jug with marks') + path('M280,130 L280,500 Q280,520 300,520 L500,520 Q520,520 520,500 L520,130 Z', WHITE) + path('M281,300 L281,500 Q281,518 300,518 L500,518 Q519,518 519,500 L519,300Z', SKY, 3, '#4aa3df')
    + ''.join(thin(480, 150 + i * 70, 520, 150 + i * 70, INK, 3) for i in range(5)) + ''.join(T(468, 156 + i * 70, str(5 - i) + '00', 's', 'end') for i in range(5)) + path('M520,160 Q600,160 600,240 Q600,300 520,300', 'none', 14) + T(400, 580, 'read the line at the top of the water', 's'))
put(M, 'term.28', clockface(210, 270, 130, 3, 0) + T(210, 450, 'the clock tells the time', 's') + path('M470,380 L470,430 Q470,460 500,460 L640,460 Q670,460 670,430 L670,380Z', '#b0b6c2') + el(570, 380, 100, 20, '#d9dde6') + el(570, 380, 82, 12, '#cde8f8') + egg(545, 372, 1) + T(570, 510, 'egg in the pan', 's'))
put(M, 'term.31', title('A bowl clock') + path('M150,300 L650,300 L610,520 L190,520Z', '#b0b6c2') + path('M152,320 L648,320 L610,516 L190,516Z', SKY) + path('M280,300 Q400,430 520,300Z', '#c9733a')
    + el(400, 300, 120, 14, '#d89455') + circ(400, 395, 7, INK) + T(400, 570, 'water slowly fills the bowl through a tiny hole', 's'))
put(M, 'term.34', rect(220, 120, 360, 400, '#8a8f9a', 12) + rect(260, 160, 280, 120, '#1f2440', 8) + '<text x="400" y="240" text-anchor="middle" style="font:700 64px monospace;fill:#7aff9a">9 192</text>'
    + rect(300, 330, 200, 130, '#cfe8ff', 40) + path('M320,395 L480,395', 'none', 10, '#7aa8ff') + T(400, 570, 'an atomic clock cabinet', 's'))
put(M, 'term.35', thermo(200, 450, 330, .55) + tumbler(450, 480, 120, 110, .8, '#d9944a') + tumbler(640, 480, 120, 110, .8, '#bfe3f5') + T(450, 530, 'hot tea', 's') + T(640, 530, 'cold water', 's')
    + title('A thermometer measures hotness'))
def scale_marks(x, y, h, vals, top, bot, col=INK):
    b = ''
    for v in vals:
        yy = y + h - (v - bot) / (top - bot) * h
        b += thin(x, yy, x + 36, yy, col, 4) + T(x + 50, yy + 8, str(v), 's', 'start')
    return b
put(M, 'term.36', rect(300, 90, 30, 400, WHITE, 15) + circ(315, 500, 40, RED) + f'<rect x="308" y="150" width="14" height="350" fill="{RED}"/>' + scale_marks(335, 110, 360, [0, 37, 100], 100, 0) + T(520, 575, '0 ice, 37 body, 100 boiling', 's'))
put(M, 'term.39', title('Four tools, four things measured') + ruler(70, 130, 280, 50, 14, '#f6d98a') + T(210, 220, 'length', 's') + path('M520,110 L520,230 Q520,250 540,250 L640,250 Q660,250 660,230 L660,110Z', WHITE) + path('M522,170 L522,230 Q522,248 540,248 L640,248 Q658,248 658,230 L658,170Z', SKY) + T(590, 290, 'volume', 's')
    + balance(210, 350, weight(0, -2, .8, 60), tomato(0, -26, 1), 0, 100, 70) + T(210, 585, 'mass', 's') + thermo(590, 520, 200, .5) + T(590, 585, 'temperature', 's'))
put(M, 'term.40', rect(300, 90, 30, 400, WHITE, 15) + circ(315, 500, 40, RED) + f'<rect x="308" y="270" width="14" height="230" fill="{RED}"/>'
    + ''.join(thin(335, 130 + i * 50, 371, 130 + i * 50, INK, 3) + T(385, 138 + i * 50, str(42 - i), 's', 'start') for i in range(8))
    + path('M450,130 Q490,130 490,150 L490,330 Q490,350 450,350', 'none', 6, '#e8593b') + T(510, 250, 'fever range', 's', 'start') + T(510, 280, '35 to 42', 't', 'start'))
put(M, 'term.41', title('The smallest gap between two marks') + ruler(60, 250, 680, 120, 17, '#f6d98a', False, False) + f'<rect x="{60+680*5/17-4}" y="236" width="{680/17+8}" height="148" rx="8" fill="none" stroke="{RED}" stroke-width="6"/>'
    + T(60 + 680 * 5.5 / 17, 480, 'least count: one tiny step', 's'))
put(M, 'term.42', ruler(120, 330, 560, 80, 14, '#f6d98a') + thin(400, 330, 400, 410, RED, 5) + el(400, 190, 90, 50, WHITE) + circ(400, 190, 30, '#6b4a3a') + dot(400, 190, 14) + thin(400, 245, 400, 322, BLUE, 4) + arrow(400, 245, 400, 320)
    + T(400, 100, 'look straight down at the mark', 's') + rect(560, 460, 160, 70, WHITE, 6) + T(640, 508, 'read: 7 cm', 's') + arrow(430, 440, 556, 480) + T(300, 540, 'eye level with the mark', 's', 'end').replace('x="300"', 'x="140"').replace('text-anchor="end"', 'text-anchor="start"'))
put(M, 'term.43', title('Zero before weighing') + kscale(400, 360, '0', 1.5) + T(400, 570, 'empty pan, screen says 0', 's'))
put(M, 'term.47', ground(500, '#8fb85a') + poly([(480, 500), (620, 330), (780, 500)], '#7d8a6a') + poly([(160, 500), (200, 360), (240, 500)], '#555a66', ) + rect(180, 330, 40, 40, '#e8593b', 4) + thin(160, 500, 200, 380, INK, 6) + thin(240, 500, 200, 380, INK, 6) + thin(200, 500, 200, 380, INK, 6)
    + f'<line x1="222" y1="345" x2="560" y2="372" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>' + T(200, 300, 'tripod instrument', 's') + T(620, 300, 'distant hill', 's') + title('Measuring a far-off hill'))
fern = ''
for i in range(7):
    fern += el(210 + i * 8, 230 + i * 45, 80 - i * 6, 14, '#5fae4a', -20) + el(210 - i * 8 + 40, 230 + i * 45, 80 - i * 6, 14, '#5fae4a', 200)
put(M, 'term.48', title('Same shape, again and again') + thin(210, 190, 210, 520, '#3f7d35', 7) + ''.join(el(210 - 62 + 18 * (0), 230 + i * 44, 64 - i * 4, 13, '#5fae4a', 15) + el(272 + 0, 230 + i * 44, 64 - i * 4, 13, '#5fae4a', -15) for i in range(6))
    + circ(560, 360, 190, '#f0f7e8') + thin(240, 230, 400, 260, INK, 2) + sc(thin(0, 0, 0, 300, '#3f7d35', 7) + ''.join(el(-66, 40 + i * 55, 80 - i * 7, 16, '#5fae4a', 15) + el(66, 40 + i * 55, 80 - i * 7, 16, '#5fae4a', -15) for i in range(5)), 560, 215, .85))
put(M, 'term.49', f'<rect width="800" height="600" fill="#1c2250"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(45))
    + path('M60,330 L720,330', 'none', 10, '#ffd84a') + path('M700,310 L750,330 L700,350Z', '#ffd84a') + circ(80, 330, 24, '#ffd84a') + BIG(400, 250, 'light', 50, col='#fff6e0') + BIG(400, 440, '300 000 km every second', 38, col='#fff6e0') + T(400, 520, 'the fastest speed there is', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
put(M, 'term.50', rect(200, 60, 400, 480, '#f6c744', 14) + BIG(400, 160, 'RAGI', 56) + T(400, 220, 'flour', 't') + rect(250, 270, 300, 120, WHITE, 8) + T(290, 340, 'Net', 's', 'start')
    + f'<ellipse cx="450" cy="332" rx="85" ry="40" fill="none" stroke="{RED}" stroke-width="6"/>' + BIG(450, 350, '60 g', 38) + T(400, 590, 'circled: the amount in the packet', 's'))
put(M, 'term.51', ground(470, '#8fb85a') + poly([(210, 470), (560, 470), (600, 500), (230, 500)], '#5e8a49') + rect(180, 230, 36, 240, '#8a5a2b', 4) + circ(198, 170, 80, '#4f9a3a')
    + poly([(660, 470), (672, 470), (700, 500), (688, 500)], '#5e8a49') + rect(640, 380, 12, 90, '#f6d98a', 2) + sun(60, 90, 32) + T(400, 560, 'tall tree, long shadow: short stick, short shadow', 's'))
put(M, 'term.52', title('A square corner') + rect(180, 130, 440, 340, '#3f7bbf', 6) + rect(180, 130, 40, 340, '#2c5a8f', 4) + rect(220, 458, 400, 12, '#fff1c9', 0) + T(400, 300, 'BOOK', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    + f'<path d="M180,470 L180,430 L220,430 L220,470" fill="none" stroke="{RED}" stroke-width="6"/>' + circ(0, 0, 0, 'none') + T(250, 540, 'the small square marks a right angle', 's', 'start').replace('x="250"', 'x="200"'))
put(M, 'term.53', ground(480, '#e8d9a8') + rect(430, 230, 14, 250, '#8a5a2b', 3) + poly([(437, 480), (437, 495), (100, 500), (100, 485)], '#9a8a60') + sun(660, 100, 40) + T(250, 440, 'shadow falls left', 's') + T(520, 360, 'stick', 's', 'start') + T(400, 570, 'the Sun is on the right, so the shadow points away from it', 's'))
put(M, 'term.54', f'<rect width="800" height="600" fill="{SKY}"/>' + ground(470, '#8fb85a') + circ(180, 440, 28, '#c0392b') + path('M155,440 Q180,420 205,440', 'none', 3) + path('M200,380 Q400,120 600,360', 'none', 4, INK, 'stroke-dasharray="10 9"') + circ(430, 215, 28, '#c0392b') + path('M405,215 Q430,195 455,215', 'none', 3)
    + T(430, 160, 'moving ball', 's') + T(180, 520, 'ball at rest', 's') + T(400, 580, 'speed is how far it goes in a second', 's'))
put(M, 'term.56', f'<rect width="800" height="600" fill="#1c2250"/>' + circ(400, 300, 70, '#9ad0ff') + circ(400, 300, 38, '#4aa3df') + circ(400, 300, 14, '#f6d98a') + ''.join(path(f'M{pol(400,300,95,a)[0]:.0f},{pol(400,300,95,a)[1]:.0f} q10,-14 20,0 t20,0 t20,0', 'none', 4, '#ffd84a') for a in (30, 100, 160, 250, 320)).replace('<path class="o"', '<path class="o"')
    + T(400, 100, 'An atom: a tiny cloud', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + T(400, 550, 'waves of light leave it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
# ---- measuring: explainers
cubes = ''.join(rect(60 + sum(14 + k * 9 for k in range(i)) + i * 8, 400 - (14 + i * 9) * 2.2, (14 + i * 9) * 2.2, (14 + i * 9) * 2.2, '#c9c3b0', 3) for i in range(7))
cx_ = 60; cubes = ''
for i, v in enumerate((1, 2, 4, 8, 16, 32, 64)):
    sz = 22 + i * 12; cubes += rect(cx_, 380 - sz, sz, sz, '#d8d2c0', 3) + T(cx_ + sz / 2, 410, str(v), 's'); cx_ += sz + 14
put(M, 'expl.3', cubes + balance(560, 110, '', '', 0, 110, 60).replace('', '').replace('', '') if False else cubes + T(400, 460, '1, 2, 4, 8, 16, 32, 64', 't') + T(400, 510, 'each cube is twice the one before', 's')
    + sc(balance(0, 0, rect(-26, -40, 40, 40, '#d8d2c0', 3), rect(-30, -26, 26, 26, '#d8d2c0', 3) + rect(2, -20, 20, 20, '#d8d2c0', 3), 0, 130, 70), 600, 60, .55) + T(260, 52, 'Stone weights double each time', 't'))
def lad(x, y, w, label, col): return rect(x, y, w, 66, col, 10) + T(x + w / 2, y + 42, label, 't')
put(M, 'expl.5', title('Each step up: a bigger unit') + lad(250, 110, 300, 'kilo (1000)', '#f4a6b8') + lad(250, 230, 300, 'the plain unit', '#f6c744') + lad(250, 350, 300, 'centi (1/100)', '#bfe3f5') + lad(250, 470, 300, 'milli (1/1000)', '#c8e6a8')
    + ''.join(sc(arrow(0, 50, 0, 0), 215, y) + T(180, y + 33, t, 's', 'end') for y, t in ((180, 'x 1000'), (300, 'x 100'), (420, 'x 10'))))
put(M, 'expl.7', balance(250, 260, tomato(-30, -26, 1) + tomato(30, -26, 1) + tomato(0, -52, 1), weight(0, -2, 1.1, 90, '1 kg'), 0, 140, 90).replace('', '') + kscale(610, 380, '1000 g', .8) + T(610, 560, 'digital scale', 's') + T(250, 560, 'balance and weight', 's') + title('Two ways to find one kilogram'))
def letter(x, y): return sc(rect(0, 0, 90, 56, WHITE, 4) + path('M0,0 L45,32 L90,0', 'none'), x, y)
put(M, 'expl.11', title('A letter needs the right scale') + rect(80, 330, 260, 30, '#8fd0c8', 10) + rect(100, 358, 220, 50, '#6bb0a8', 4) + rect(180, 366, 100, 32, '#dff6e0', 6) + '<text x="230" y="391" text-anchor="middle" style="font:700 24px monospace">0.0</text>' + letter(165, 262)
    + T(210, 440, 'bathroom scale: reads 0.0', 's') + kscale(590, 360, '20 g', 1.1) + letter(545, 292) + T(590, 480, 'kitchen scale: 20 g', 's') + T(400, 560, 'a letter is too light for the bathroom scale', 's'))
put(M, 'expl.16', f'<rect width="800" height="600" fill="#1c2250"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(40)) + circ(600, 430, 150, '#c9573a') + circ(560, 400, 20, '#a94428') + circ(640, 470, 14, '#a94428')
    + path('M90,260 L210,300 L180,330 L60,290Z', '#d9dde6') + path('M180,330 L230,360 L160,350Z', '#f2a516') + path('M60,290 L30,270 L60,260Z', '#e8593b') + path('M130,300 L260,400', 'none', 3, '#ffd84a', 'stroke-dasharray="8 7"')
    + rect(30, 440, 340, 120, '#2b3275', 10) + T(200, 480, 'Control room A', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(200, 525, '1 000 pounds', 's').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"')
    + rect(430, 40, 340, 100, '#2b3275', 10) + T(600, 80, 'Control room B', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(600, 118, '1 000 newtons', 's').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"'))

# ================= safe practical work L4 =================
S = 'sci.how-we-know.safe-practical-work.L4'
def page(x, y, w, h, lines=0, f='#fffdf5'):
    b = rect(x, y, w, h, f, 6) + rect(x, y, 22, h, '#c0452e', 4)
    for i in range(lines): b += thin(x + 40, y + 70 + i * 34, x + w - 16, y + 70 + i * 34, '#9fb3d6', 2)
    return b
def spoon(x, y, s=1, rot=0, heap=False):
    b = path('M0,0 L0,-120', 'none', 10, '#b0b6c2') + el(0, 12, 20, 28, '#c9ced8')
    if heap: b += path('M-16,0 Q0,-30 16,0Z', '#fff')
    return g(b, x, y, s, rot)
def bean(x, y, s=1, h=1):
    b = thin(0, 0, 0, -120 * h, '#3f7d35', 8) + el(-30, -60 * h, 32, 14, '#5fae4a', 20) + el(30, -90 * h, 32, 14, '#5fae4a', -20) + el(0, -125 * h, 24, 12, '#5fae4a', 0)
    return sc(b + path('M-50,0 L50,0 L38,50 L-38,50Z', '#c9733a'), x, y, s)
def stopwatch(x, y, r, label):
    return circ(x, y, r, WHITE) + rect(x - 12, y - r - 22, 24, 22, '#b0b6c2', 4) + ''.join(thin(*pol(x, y, r * .8, a * 30), *pol(x, y, r * .92, a * 30), INK, 3) for a in range(12)) + f'<text x="{x}" y="{y+10}" text-anchor="middle" style="font:700 {int(r*.4)}px monospace;fill:{INK}">{label}</text>'
def cup(x, y, w=110, h=100, f='#bfe3f5', lvl=.7): return tumbler(x, y, w, h, lvl, f)
def tick(x, y, s=1): return sc(path('M-14,0 L-4,12 L16,-12', 'none', 7, '#3f9a3a'), x, y, s)
def cross(x, y, r=40): return thin(x - r, y - r, x + r, y + r, RED, 10) + thin(x - r, y + r, x + r, y - r, RED, 10)
def target(x, y, r): return circ(x, y, r, WHITE) + circ(x, y, r * .66, '#e8593b') + circ(x, y, r * .33, WHITE) + circ(x, y, r * .12, '#e8593b')
def arrowshot(x, y, ang=0): return g(thin(0, 0, -90, 0, '#8a5a2b', 6) + poly([(0, 0), (-12, -8), (-12, 8)], INK) + poly([(-90, 0), (-104, -10), (-96, 0), (-104, 10)], '#e8593b'), x, y, 1, ang)
put(S, 'term.1', title('Equipment on the table') + rect(60, 390, 680, 30, '#b07a45', 6) + cup(150, 390) + spoon(290, 390, 1) + rect(400, 345, 90, 44, '#2b2f3a', 8) + rect(408, 350, 74, 34, '#7aa8ff', 3) + page(560, 300, 150, 90, 0).replace('x="560"', 'x="560"'))
put(S, 'term.2', title('Measure what changes') + bean(130, 340, 1.3) + T(130, 420, 'height', 's') + sc(clockface(0, 0, 60), 400, 300) + T(400, 420, 'time', 's') + cup(640, 380, 120, 110, '#bfe3f5', .6) + T(640, 420, 'water', 's').replace('y="420"', 'y="420"')
    + BIG(130, 150, '12 cm', 34) + BIG(400, 160, '5 days', 34) + BIG(640, 220, '200 mL', 34))
put(S, 'term.3', rect(100, 480, 600, 28, '#b07a45', 6) + bean(300, 480, 2.2, 1) + ruler(450, 100, 60, 380, 1, '#f6d98a', False, False).replace('', '') if False else rect(100, 530, 600, 28, '#b07a45', 6) + bean(300, 420, 2.2, 1) + rect(420, 190, 44, 340, '#f6d98a', 3) + ''.join(thin(420, 520 - i * 32, 440 if i % 5 else 452, 490 - i * 34, INK, 2) for i in range(10)) + T(520, 330, 'ruler stands', 's', 'start') + T(520, 360, 'next to the plant', 's', 'start') + title('Measure its height'))
put(S, 'term.4', title('Fill to the 200 mark') + path('M300,130 L300,500 Q300,520 320,520 L480,520 Q500,520 500,500 L500,130Z', WHITE) + path('M302,420 L302,500 Q302,518 320,518 L480,518 Q498,518 498,500 L498,420Z', SKY)
    + ''.join(thin(440, 520 - 80 * i - 20, 500, 520 - 80 * i - 20, INK, 3) for i in range(4)) + ''.join(T(430, 520 - 80 * i - 12, str(i * 100 + 100) if True else '', 's', 'end') for i in range(4)) + thin(340, 420, 520, 420, RED, 4) + T(540, 428, 'water to here', 's', 'start'))
put(S, 'term.5', title('Weigh it') + kscale(400, 360, '85 g', 1.7) + egg(400, 330, 0) + path('M335,338 Q400,240 465,338Z', '#f2e8c8') + T(400, 570, 'an idli on the plate: read the number', 's'))
put(S, 'term.6', title('Use a thermometer') + thermo(300, 450, 340, .55) + tumbler(520, 480, 180, 220, .8, '#f4c8a0') + rect(512, 200, 16, 0, 'none', 0).replace('fill="none"', '') + T(520, 540, 'warm water', 's') + T(300, 540, '', 's'))
put(S, 'term.7', title('Small and large spoons') + spoon(220, 440, 1) + bottle(570, 480, 130, 360, SKY, .85) + T(220, 500, 'teaspoon', 's') + T(570, 530, 'bottle 1 litre', 's') + T(400, 330, 'about 5 of these are 25', 's').replace('', ''))
put(S, 'term.8', title('Big marks, tiny marks') + path('M110,140 L110,460 Q110,480 130,480 L260,480 Q280,480 280,460 L280,140Z', WHITE) + ''.join(thin(220, 160 + i * 60, 280, 160 + i * 60, INK, 3) for i in range(6)) + T(195, 520, 'jug: marks every 100', 's')
    + path('M480,300 L500,460 Q500,480 520,480 L560,480 Q580,480 580,460 L600,300Z', WHITE) + ''.join(thin(555, 320 + i * 20, 590, 320 + i * 20, INK, 2) for i in range(8)) + T(540, 520, 'medicine cup: marks every 1', 's'))
put(S, 'term.9', title('Start at zero') + ruler(100, 280, 600, 90, 15, '#f6d98a') + thin(100, 250, 100, 390, RED, 3) + rect(0, 0, 0, 0, 'none') + arrow(400, 160, 148, 278).replace('', '') + T(400, 150, 'zero is a little in from the end', 's') + T(100, 430, 'edge', 's'))
put(S, 'term.11', title('41 °C: a fever') + thermo(300, 480, 360, .75) + thin(340, 150, 390, 150, RED, 5) + T(400, 160, '41', 't', 'start') + f'<path d="M440,150 L400,150" stroke="{RED}" stroke-width="0"/>' + arrow(560, 150, 400, 150) + T(580, 156, 'pointer', 's', 'start'))
put(S, 'term.12', title('A digital kitchen thermometer') + path('M300,230 L330,480 Q330,500 350,500 L450,500 Q470,500 500,480 L520,230Z', '#c9ced8') + rect(380, 100, 40, 330, '#2b2f3a', 8) + rect(340, 90, 120, 60, '#dff6e0', 8) + '<text x="400" y="132" text-anchor="middle" style="font:700 34px monospace">64.5</text>' + T(400, 570, 'probe stands in a steel tumbler', 's'))
put(S, 'term.13', title('A stopwatch on a phone') + rect(250, 90, 300, 440, '#2b2f3a', 28) + rect(268, 130, 264, 360, '#fffdf5', 10) + BIG(400, 330, '42.6', 80) + T(400, 380, 'seconds', 's') + circ(400, 510, 8, '#555a66'))
put(S, 'term.16', title('Keep sharp things away') + rect(200, 200, 400, 260, '#b07a45', 10) + rect(220, 220, 360, 200, '#8a5a2b', 6) + circ(400, 440, 14, '#ffd84a') + f'<g opacity=".35">{path("M290,310 L460,310 L490,330 L460,350 L290,350Z", "#c9ced8")}</g>' + T(400, 520, 'closed drawer: the knife stays inside', 's'))
put(S, 'term.20', title('Plan before you start') + page(90, 110, 620, 380, 0) + thin(130, 190, 690, 190, '#9fb3d6', 3) + thin(340, 130, 340, 470, '#9fb3d6', 3) + thin(500, 130, 500, 470, '#9fb3d6', 3)
    + T(235, 165, 'What could hurt', 's') + T(420, 165, 'Who', 's') + T(595, 165, 'My plan', 's'))
put(S, 'term.21', title('Hot is risky, cold is safe') + path('M120,300 L120,450 Q120,470 140,470 L330,470 Q350,470 350,450 L350,300Z', '#8a8f9a') + path('M130,240 Q170,200 150,160 M200,240 Q240,200 220,160 M270,240 Q310,200 290,160', 'none', 6, '#bfc6d4') + cross(235, 380, 70) + cup(560, 470, 130, 130, '#bfe3f5', .8) + tick(660, 350, 2))
put(S, 'term.22', title('Plastic, not glass') + path('M120,300 L140,470 L300,470 L320,300Z', '#dff0ff') + cross(220, 390, 80) + path('M520,300 L540,470 L680,470 L700,300Z', '#f4a6b8') + tick(620, 270, 2) + T(220, 520, 'glass', 's') + T(610, 520, 'plastic', 's'))
put(S, 'term.25', title('Make it safer, in order') + ''.join(rect(180, 100 + i * 105, 440, 78, ['#f4a6b8', '#f6c744', '#bfe3f5', '#c8e6a8'][i], 10) + T(400, 150 + i * 105, w, 't') for i, w in enumerate(('1  Remove', '2  Swap', '3  Separate', '4  Protect'))) + ''.join(sc(arrow(0, 0, 0, 24), 160, 178 + i * 105) for i in range(3)) + T(100, 60, 'best', 's', 'start') + T(100, 540, 'last', 's', 'start').replace('y="540"', 'y="570"'))
put(S, 'term.28', title('A drop of water') + path('M400,130 C470,230 520,290 520,350 A120,120 0 0 1 280,350 C280,290 330,230 400,130Z', '#bfe3f5') + circ(540, 400, 100, WHITE) + ''.join(circ(500 + (i * 29) % 80, 370 + (i * 47) % 60, 5, '#4aa3df') for i in range(9)) + T(540, 535, 'zoom: tiny dots', 's'))
put(S, 'term.29', title('Ready? Tick the list') + page(110, 120, 320, 380, 0) + ''.join(tick(170, 210 + i * 70, 1.4) + thin(210, 210 + i * 70, 400, 210 + i * 70, '#9fb3d6', 3) for i in range(4)) + rect(480, 400, 220, 22, '#c9ced8', 6) + cup(590, 400, 90, 90, '#bfe3f5', .6))
put(S, 'term.34', title('Write a prediction') + page(150, 110, 420, 360, 0) + T(190, 200, 'I predict 30 seconds', 's', 'start') + T(190, 240, 'because...', 's', 'start') + ''.join(thin(190, 280 + i * 40, 540, 280 + i * 40, '#9fb3d6', 2) for i in range(4))
    + g(thin(0, 0, 0, 160, '#c0452e', 14) + poly([(-7, 0), (7, 0), (0, -22)], '#f2d29b'), 640, 340, 1, 25))
put(S, 'term.36', title('Known results point to the unknown') + ''.join(rect(90, 120 + i * 120, 180, 70, '#bfe3f5', 10) + T(180, 165 + i * 120, ['result 1', 'result 2', 'result 3'][i], 's') + arrow(270, 155 + i * 120, 480, 250 + i * 50) for i in range(3)) + BIG(580, 340, '?', 200, col=RED))
put(S, 'term.37', title('A cup of tea') + path('M240,300 L260,470 Q260,490 280,490 L440,490 Q460,490 460,470 L480,300Z', '#f5e6d3') + el(360, 300, 120, 20, '#d9944a') + path('M480,330 Q570,330 560,400 Q550,450 465,430', 'none', 18, '#f5e6d3') + g(thin(0, 0, 0, 160, '#b0b6c2', 8), 400, 270, 1, 25)
    + path('M300,230 Q320,190 300,150 M360,230 Q380,190 360,150 M420,230 Q440,190 420,150', 'none', 6, '#f2a516') + T(400, 560, 'warm colours: tea is hot', 's'))
crys = lambda x, y, s: sc(poly([(0, -40), (30, -20), (30, 20), (0, 40), (-30, 20), (-30, -20)], '#fff') + poly([(0, -40), (30, -20), (0, 0), (-30, -20)], '#e8f2ff'), x, y, s)
put(S, 'term.38', title('A heap of rock salt') + ''.join(crys(250 + (i % 4) * 50 - (i // 4) * 20, 430 - (i // 4) * 40, 1) for i in range(10)) + BIG(580, 380, '?', 220, col=RED) + T(580, 450, 'what will happen?', 's'))
put(S, 'term.39', title('Sugar grains up close') + ''.join(sc(poly([(0, -50), (45, -25), (45, 25), (0, 50), (-45, 25), (-45, -25)], '#fff') + poly([(0, -50), (45, -25), (0, 0), (-45, -25)], '#dfeeff') + thin(0, 0, 0, 50, INK, 2), 150 + (i % 4) * 170, 190 + (i // 4) * 150 + (i % 2) * 20, 1.2) for i in range(8)) + T(400, 560, 'flat shiny faces', 's'))
put(S, 'term.41', title('Result') + page(160, 100, 480, 400, 0) + T(210, 180, 'Result', 't', 'start') + el(430, 330, 110, 70, 'none').replace('fill="none"', f'fill="none" stroke="{RED}"') + BIG(430, 350, '52 s', 58))
put(S, 'term.43', title('Close to the target, or far?') + target(250, 330, 140) + arrowshot(250, 330, 0) + circ(260, 335, 6, INK) + target(560, 330, 140) + circ(660, 260, 6, INK) + T(250, 520, 'near the centre', 's') + T(560, 520, 'far from it', 's'))
put(S, 'term.45', title('Three results: how spread out?') + thin(100, 400, 700, 400, INK, 5) + ''.join(thin(100 + i * 75, 390, 100 + i * 75, 410, INK, 4) + T(100 + i * 75, 445, str(48 + i), 's') for i in range(9)) + circ(100 + 75 * 1, 400, 14, RED) + circ(100 + 75 * 3, 400, 14, RED) + circ(100 + 75 * 5.2, 400, 14, RED) + dbl(175, 330, 490, 330) + T(330, 300, 'spread', 's'))
put(S, 'term.46', title('The middle one is raised') + ''.join(rect(110 + i * 220, 300 - (50 if i == 1 else 0), 180, 150, '#bfe3f5' if i != 1 else '#f6c744', 10) + BIG(200 + i * 220, 400 - (50 if i == 1 else 0), str(41 + i * 3), 50) for i in range(3)) + T(400, 520, 'the middle value', 's'))
put(S, 'term.47', title('Which one is true?') + stopwatch(400, 320, 140, '52.1') + T(400, 520, 'three timings: 51.8  52.1  52.4', 's'))
put(S, 'term.52', title('Small start, big difference later') + path('M120,330 Q400,320 680,170', 'none', 8, '#4aa3df') + path('M120,335 Q400,340 680,500', 'none', 8, '#e8593b') + circ(120, 333, 14, '#f6c744') + T(300, 260, 'almost together', 's') + T(620, 330, 'far apart', 's'))
put(S, 'term.53', title('Sugar spreads through water') + ''.join(cup(140 + i * 260, 440, 150, 240, '#bfe3f5', .85) + ''.join(circ(90 + i * 260 + (k * 37) % (60 + i * 50), 290 + (k * 29) % (30 + 100 * i) + (150 - 100 * i if i == 0 else 0), 4, '#fff').replace('class="o"', 'class="o" style="stroke-width:1.5"') for k in range(14)) + T(140 + i * 260, 500, ['start', 'spreading', 'spread out'][i], 's') for i in range(3)))
put(S, 'term.54', title('Half the dots faded: ?') + ''.join(circ(110 + (i % 5) * 100, 220 + (i // 5) * 110, 28, '#4aa3df' if i % 2 else '#d6e8f3') for i in range(10)) + BIG(680, 360, '?', 140, col=RED) + T(400, 540, 'what are the faded ones?', 's'))
put(S, 'term.55', title('Three things, three kinds') + rect(100, 300, 120, 100, '#8a8f9a', 30) + el(100 + 60, 395, 60, 12, '#6b6f7a') + path('M300,260 L320,420 L460,420 L480,260Z', '#dff0ff') + path('M302,330 L316,415 L464,415 L478,330Z', SKY) + leaf(620, 340, 80, 40, 20) + T(160, 460, 'stone', 's') + T(390, 460, 'water', 's') + T(620, 460, 'leaf', 's'))
put(S, 'expl.0', title('Everyday things are equipment') + rect(60, 430, 680, 28, '#b07a45', 6) + ''.join(rect(x, 430 - 6, 0, 0, 'none') for x in ()) + cup(160, 430, 110, 120, '#bfe3f5', .7) + T(160, 500, 'equipment', 's') + spoon(300, 430, 1) + T(300, 500, 'equipment', 's')
    + kscale(450, 400, '0', .6) + T(450, 500, 'equipment', 's') + sc(clockface(0, 0, 50), 620, 360) + T(620, 500, 'equipment', 's'))
put(S, 'expl.13', title('Predict, with a reason') + page(70, 130, 420, 330, 0) + T(110, 230, 'I predict ... because ...', 's', 'start') + f'<ellipse cx="263" cy="233" rx="52" ry="20" fill="none" stroke="{RED}" stroke-width="5"/>' + T(110, 290, 'my reason is the key', 's', 'start')
    + cup(580, 480, 140, 190, '#bfe3f5', .8) + spoon(580, 330, .8, 0, True))
put(S, 'expl.15', title('Compare the prediction') + rect(80, 230, 250, 90, WHITE, 10) + T(205, 285, 'Predicted 40 s', 's') + rect(470, 230, 250, 90, WHITE, 10) + T(595, 285, 'Result 52 s', 's')
    + path('M205,335 L205,370 L595,370 L595,335', 'none', 5) + T(400, 420, 'difference 12 s, too short', 't'))
put(S, 'expl.17', title('Ask three questions') + BIG(400, 190, '?', 130, col=RED) + ''.join(arrow(400, 215, x, 330) for x in (150, 400, 650)) + ''.join(rect(x - 110, 340, 220, 70, '#bfe3f5', 10) + T(x, 385, w, 's') for x, w in ((150, 'my reason?'), (400, 'my tool?'), (650, 'my doing?'))) + cup(150, 540, 60, 80, '#bfe3f5', .7) + sc(ruler(0, 0, 120, 30, 6, '#f6d98a', False, False), 340, 480, 1) + spoon(650, 500, .6))
put(S, 'expl.18', f'<rect width="800" height="600" fill="#1c2250"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(40)) + circ(250, 300, 36, '#4aa3df')
    + T(250, 370, 'Neptune', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + tick(250, 430, 2) + f'<circle cx="530" cy="300" r="26" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="6 6"/>' + BIG(530, 320, '?', 50, col='#fff6e0') + T(530, 370, 'Vulcan', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    + T(400, 90, 'A prediction that came true, and one that did not', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"'))
put(S, 'expl.19', title('Forecasts drift apart') + circ(100, 320, 10, YEL) + path('M110,318 Q250,310 380,300', 'none', 6, '#4aa3df') + path('M380,300 Q560,230 700,150', 'none', 6, '#4aa3df') + path('M110,322 Q250,330 380,320', 'none', 6, '#e8593b') + path('M380,320 Q560,420 700,500', 'none', 6, '#e8593b') + T(240, 260, 'run together', 's') + T(600, 330, 'swing apart', 's'))
put(S, 'story.3', title('Forecast and result') + page(160, 90, 480, 430, 0) + ''.join(T(200, 170 + i * 70, w, 's', 'start') for i, w in enumerate(('forecast 1:  ______', 'result 1:  ______', 'forecast 2:  ______', 'result 2:  ______'))) + thin(200, 480, 600, 480, '#9fb3d6', 3) + T(200, 465, 'one empty line:', 's', 'start'))

# ================= molecule helpers =================
BEADC = ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#9b6fc4', '#f28c28']
def chain(pts, cols=BEADC, r=17, link=True):
    b = ''
    if link: b += '<polyline points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    return b + ''.join(circ(x, y, r, cols[i % len(cols)]) for i, (x, y) in enumerate(pts))
def hexring(cx, cy, r, col='#4aa3df', o=False):  # o: no label
    pts = [pol(cx, cy, r, 30 + 60 * i) for i in range(6)]
    b = poly(pts, col)
    if o: b += T(cx, cy + 8, 'O', 's')
    return b
def watermol(cx, cy, s=1):
    return sc(circ(0, 0, 28, '#e8593b') + circ(-34, 26, 16, WHITE) + circ(34, 26, 16, WHITE) + thin(-12, 16, -26, 22, INK, 4), cx, cy, s)
def enzyme(cx, cy, s=1, col='#9b6fc4'):
    return sc(path('M-70,0 C-80,-60 -30,-80 0,-60 L12,-30 L48,-30 L58,-62 C95,-72 105,-20 88,22 C72,72 -20,82 -60,52 C-76,36 -72,16 -70,0Z', col) + circ(-20, 20, 8, '#c9a6e8') + circ(30, 36, 6, '#c9a6e8'), cx, cy, s)
def scissors(cx, cy, s=1, rot=0):
    b = thin(0, 0, 70, -26, '#8a8f9a', 10) + thin(0, 0, 70, 26, '#8a8f9a', 10) + path('M0,0 L-50,34', 'none', 8, INK) + path('M0,0 L-50,-34', 'none', 8, INK) + circ(-62, 40, 18, 'none').replace('fill="none"', 'fill="#e8593b"') + circ(-62, -40, 18, '#e8593b') + circ(0, 0, 6, YEL)
    return g(b, cx, cy, s, rot)
def cellshape(cx, cy, r=100, nucleus=True):
    b = circ(cx, cy, r, '#f9d9d9')
    if nucleus: b += circ(cx - 10, cy - 10, r * .35, '#c9a6e8')
    return b + circ(cx + r * .4, cy + r * .35, r * .14, '#7ab648') + circ(cx - r * .45, cy + r * .4, r * .12, '#f6c744') + circ(cx + r * .45, cy - r * .4, r * .1, '#4aa3df')
def dna(x, y, h, w=100, n=8, cols=('#e8593b', '#4aa3df', '#f6c744', '#7ab648')):
    b = ''
    for i in range(n + 1):
        yy = y + h * i / n; xo = w / 2 * math.sin(i * .9)
        b += thin(x - xo, yy, x + xo, yy, cols[i % 4], 8)
    p1 = ' '.join(f'{x + w / 2 * math.sin(h * j / 40 / h * n * .9):.0f},{y + h * j / 40:.0f}' for j in range(41))
    p2 = ' '.join(f'{x - w / 2 * math.sin(h * j / 40 / h * n * .9):.0f},{y + h * j / 40:.0f}' for j in range(41))
    return b + f'<polyline points="{p1}" fill="none" stroke="{INK}" stroke-width="6"/><polyline points="{p2}" fill="none" stroke="{INK}" stroke-width="6"/>'
def bowl(cx, cy, w, h, f='#e8dcc0', inner='#fff'):
    return path(f'M{cx-w/2},{cy} Q{cx-w/2+8},{cy+h} {cx},{cy+h} Q{cx+w/2-8},{cy+h} {cx+w/2},{cy}Z', f) + el(cx, cy, w / 2, h * .22, inner)
def stomach(cx, cy, s=1, f='#f4a6b8'):
    return sc(path('M-80,-90 C-30,-110 40,-90 80,-30 C130,40 70,110 -20,100 C-90,95 -70,20 -70,-20 C-70,-50 -90,-60 -80,-90Z', f) + path('M-80,-90 L-86,-140', 'none', 18, '#f4a6b8').replace('class="o"', 'class="o"'), cx, cy, s)
def blobchain(cx, cy, n=10, r=14, cols=BEADC, rad=70, turns=1.5):
    pts = [(cx + (rad - i * 2) * math.cos(i * 0.9), cy + (rad - i * 2) * math.sin(i * 0.9)) for i in range(n)]
    return chain(pts, cols, r)

E = 'sci.life-chemistry.enzymes.L4'
put(E, 'term.2', title('A long chain, coiled') + chain([(400 + 120 * math.cos(i * .75), 110 + i * 15) for i in range(28)], ['#f6c744', '#e8593b'], 16) + T(400, 580, 'starch: a chain of sugar beads, coiled', 's'))
put(E, 'term.4', title('One small ring') + hexring(400, 300, 120, '#4aa3df') + T(400, 520, 'a single sugar ring', 's'))
put(E, 'term.5', title('Two rings joined') + hexring(300, 300, 100, '#4aa3df') + hexring(480, 300, 100, '#f6c744') + T(400, 520, 'a sugar made of two rings', 's'))
put(E, 'term.6', title('Water: three balls') + watermol(400, 280, 3) + T(400, 520, 'one big ball, two small balls', 's'))
put(E, 'term.7', title('A protein: a chain folded') + chain([(400 + (140 - i * 6) * math.cos(i * 1.2), 300 + (110 - i * 4) * math.sin(i * 1.2)) for i in range(18)], BEADC, 20) + T(400, 560, 'a folded chain of coloured beads', 's'))
put(E, 'term.9', title('An enzyme') + enzyme(400, 310, 2.2) + T(400, 520, 'enzyme: a folded protein with a pocket', 's') + arrow(560, 210, 480, 270) + T(600, 200, 'pocket', 's'))
put(E, 'term.10', title('Milk becomes curd') + bowl(180, 330, 260, 160, '#e8dcc0', '#fff') + T(180, 540, 'milk', 's') + bowl(620, 330, 260, 160, '#e8dcc0', '#fffbea') + ''.join(circ(570 + i * 25, 328 + (i % 2) * 6, 7, '#fff1c9') for i in range(5)) + arrow(330, 360, 470, 360) + T(620, 540, 'curd', 's'))
put(E, 'term.12', title('Enzyme meets starch') + chain([(120 + i * 38, 400 + 20 * math.sin(i)) for i in range(12)], ['#f6c744'], 15) + enzyme(400, 220, 1.3) + arrow(400, 290, 400, 360) + T(400, 520, 'the enzyme finds the starch chain', 's'))
put(E, 'term.13', title('Fits the pocket') + enzyme(400, 380, 2.4) + chain([(472, 130), (472, 190)], ['#f6c744'], 22) + circ(472, 300, 22, '#f6c744') + arrow(472, 215, 472, 270) + T(400, 580, 'a piece of starch fits the pocket', 's'))
put(E, 'term.17', title('Cut into short pieces') + clockface(120, 140, 60, 3, 0) + ''.join(chain([(220 + j * 50, 230 + i * 60) for j in range(2)], ['#f6c744'], 17) for i in range(5)) + ''.join(chain([(480 + j * 50, 230 + i * 60) for j in range(2)], ['#f6c744'], 17) for i in range(5)) + ''.join(thin(430, 200 + i * 60, 430, 235 + i * 60, RED, 4) for i in range(5)) + T(400, 580, 'time passes: more pieces cut', 's'))
put(E, 'term.18', title('Body heat: 37') + thermo(400, 470, 340, .37) + scale_marks(430, 130, 340, [0, 37, 100], 100, 0) + T(400, 580, 'enzymes work best near the heat of the body', 's'))
put(E, 'term.19', title('Too hot: the fold is lost') + chain([(160 + (60 - i * 2) * math.cos(i * 1.2), 300 + (60 - i * 2) * math.sin(i * 1.2)) for i in range(12)], BEADC, 16) + arrow(280, 300, 400, 300) + chain([(440 + i * 24, 300 + 70 * math.sin(i * 1.7)) for i in range(14)], BEADC, 14) + T(220, 450, 'folded', 's') + T(600, 450, 'loosened and tangled', 's'))
put(E, 'term.20', title('Acid: low pH') + circ(300, 290, 135, '#f6e05a') + circ(300, 290, 108, '#fff4a8') + ''.join(thin(*pol(300, 290, 10, a), *pol(300, 290, 106, a), '#f6e05a', 5) for a in range(0, 360, 45)) + rect(540, 150, 60, 300, WHITE, 4) + ''.join(rect(540, 150 + i * 50, 60, 50, ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#9b6fc4'][i], 0) for i in range(6)) + T(680, 190, 'acid', 's') + T(680, 430, 'base', 's') + T(300, 500, 'lemon is sour: acid', 's'))
put(E, 'term.21', title('Food and acid in the stomach') + stomach(400, 320, 1.8) + ''.join(circ(360 + (i * 37) % 120, 330 + (i * 53) % 80, 16, ['#f6c744', '#e8593b', '#7ab648'][i % 3]) for i in range(6)) + ''.join(sc(path('M0,-8 L4,0 L-4,0Z', '#f2e24a'), 340 + (i * 41) % 160, 300 + (i * 29) % 120, 1.2) for i in range(5)) + T(400, 560, 'strong acid inside', 's'))
put(E, 'term.22', title('Pepsin cuts protein') + stomach(400, 300, 2.2, '#f9d0d6') + chain([(300 + i * 36, 330) for i in range(4)], BEADC, 15) + chain([(460 + i * 36, 330) for i in range(2)], BEADC[4:], 15) + scissors(445, 300, .6, 90) + T(400, 580, 'pepsin: an enzyme that cuts protein', 's'))
put(E, 'term.24', title('Cut a chain') + chain([(130 + i * 50, 300) for i in range(7)], BEADC, 20) + scissors(360, 290, 1.4, 90) + T(400, 480, 'an enzyme cuts a chain into pieces', 's'))
put(E, 'term.25', title('Cut a fat') + circ(300, 300, 40, '#f6c744') + path('M300,340 Q300,420 360,450', 'none', 10, '#f2a516') + path('M270,330 Q220,420 260,470', 'none', 10, '#f2a516') + path('M330,330 Q380,380 450,380', 'none', 10, '#f2a516') + scissors(430, 360, 1, 40) + T(400, 560, 'a fat: a head with three tails', 's'))
put(E, 'term.26', title('Milk sugar: two rings') + tumbler(180, 450, 120, 180, .8, WHITE) + hexring(450, 300, 70, '#4aa3df') + hexring(590, 300, 70, '#f6c744') + scissors(520, 290, .8, 90) + T(520, 420, 'a pair of rings is cut apart', 's'))
put(E, 'term.29', title('A cell, with small parts') + cellshape(400, 310, 190) + T(400, 580, 'parts inside: nucleus and more', 's'))
put(E, 'term.30', title('A twisted ladder') + dna(400, 90, 440, 160, 10) + T(400, 580, 'DNA: coloured steps', 's'))
put(E, 'term.31', title('A single chain') + chain([(100 + i * 50, 300 + 40 * math.sin(i * .8)) for i in range(14)], ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'], 20) + T(400, 520, 'RNA: one chain of four colours', 's'))
put(E, 'term.35', title('A sprouting moong') + ground(500, '#d9c9a0') + el(400, 440, 90, 55, '#7ab648') + path('M400,395 Q430,330 410,290', 'none', 14, WHITE) + el(412, 284, 22, 14, '#9ccf6a') + T(400, 560, 'moong seed with a small white shoot', 's'))
put(E, 'term.36', title('Ragi malt powder') + bowl(400, 340, 360, 150, '#8a5a2b', '#7a4a22') + el(400, 340, 160, 30, '#6a3a1a') + T(400, 560, 'sprouted ragi, dried and ground', 's'))
put(E, 'term.37', title('Risen batter') + bowl(400, 330, 340, 160, '#d9d2c0', '#fff6e0') + ''.join(circ(290 + (i * 61) % 220, 325 + (i * 7) % 12, 9 + i % 3 * 3, 'none').replace('fill="none"', 'fill="#fffdf0"') for i in range(9)) + T(400, 560, 'bubbles: the batter has risen', 's'))
put(E, 'term.38', title('A yeast cell, magnified') + circ(380, 320, 120, '#f2e8c8') + circ(510, 220, 55, '#f2e8c8') + circ(380, 320, 40, '#d9c9a0') + T(400, 560, 'a round cell with a small bud', 's'))
put(E, 'term.39', title('Mould on bread') + path('M150,200 Q150,130 400,130 Q650,130 650,200 L650,460 Q650,480 630,480 L170,480 Q150,480 150,460Z', '#e8c07a') + ''.join(circ(x, y, r, '#f6f6f0') for x, y, r in ((300, 260, 30), (350, 330, 22), (420, 250, 34), (470, 320, 26), (540, 270, 20), (500, 390, 30), (380, 400, 18), (260, 360, 24))) + T(400, 560, 'a white fuzzy patch', 's'))
put(E, 'term.40', title('A pocket blocked') + path('M250,300 C240,240 300,220 330,240 L345,270 L395,270 L410,240 C450,225 480,290 460,330 C440,390 330,400 290,370 C260,350 255,320 250,300Z', '#9b6fc4') + poly([(345, 270), (395, 270), (395, 330), (345, 330)], RED) + chain([(600, 200), (620, 230)], ['#f6c744'], 22) + arrow(580, 260, 480, 280).replace('', '') + T(400, 520, 'a plug-shaped molecule fills the pocket', 's'))
put(E, 'expl.1', title('Amylase snips starch') + circ(400, 140, 0, 'none') + chain([(120 + i * 48, 380 + 22 * math.sin(i)) for i in range(5)], ['#f6c744'], 18) + enzyme(400, 300, 1.15) + chain([(500, 370), (548, 392)], ['#f6c744'], 18).replace('', '') + chain([(610 + i * 48, 395 + 22 * math.sin(i + 5)) for i in range(3)], ['#f6c744'], 18)
    + T(400, 190, 'amylase', 's') + T(400, 540, 'it cuts the chain into short pieces', 's'))
put(E, 'expl.3', title('With and without the enzyme') + clockface(200, 270, 100, 3, 0) + rect(120, 130, 160, 34, WHITE, 6) + T(200, 155, 'crores of years', 's') + T(200, 420, 'without the enzyme', 's')
    + stopwatch(600, 290, 90, '0.5 s') + T(600, 420, 'with the enzyme', 's') + T(600, 130, 'under a second', 's'))
put(E, 'expl.8', title('Where each enzyme works') + rect(60, 150, 200, 280, '#f4a6b8', 20) + T(160, 200, 'mouth', 't') + T(160, 250, 'amylase works', 's') + rect(300, 150, 200, 280, '#f9d0d6', 20) + T(400, 200, 'stomach', 't') + T(400, 250, 'strong acid:', 's') + T(400, 280, 'amylase stops,', 's') + T(400, 310, 'pepsin works', 's')
    + rect(540, 150, 200, 280, '#f6c744', 20) + T(640, 200, 'small intestine', 's') + T(640, 250, 'acid cancelled:', 's') + T(640, 280, 'new amylase', 's') + arrow(262, 290, 296, 290) + arrow(502, 290, 536, 290))
put(E, 'expl.16', title('A medicine in the pocket') + enzyme(360, 320, 2) + poly([(344, 226), (380, 226), (380, 280), (344, 280)], RED) + T(330, 150, 'medicine molecule', 's') + arrow(330, 165, 355, 225) + chain([(620, 180), (650, 215)], ['#f6c744'], 22) + arrow(600, 260, 520, 280).replace('', '') + T(640, 150, 'usual substrate', 's') + T(400, 560, 'it bounces off outside', 's'))

M2 = 'sci.life-chemistry.molecules-of-life.L4'
L = M2
put(L, 'term.0', title('Water') + watermol(400, 290, 3.2) + T(400, 520, 'three small balls joined', 's'))
put(L, 'term.1', title('Water and sugar') + watermol(190, 300, 2) + hexring(560, 300, 130, '#4aa3df') + T(190, 460, 'water: small', 's') + T(560, 480, 'sugar: larger', 's'))
put(L, 'term.2', title('Foods with sugars and starch') + ''.join(circ(150 + i * 40 + (j * 20), 300 + j * 30, 62, '#f6f1e6') for i in range(0) for j in range(0)) + circ(180, 340, 90, WHITE) + circ(180, 340, 62, '#f6f1e6') + path('M310,330 Q400,240 490,330Z', '#e8c07a') + el(400, 335, 90, 12, '#d9a95a') + path('M590,300 L750,300 L730,420 L610,420Z', WHITE) + el(670, 300, 80, 12, '#fff') + ''.join(poly([(630 + i * 20, 330), (645 + i * 20, 330), (645 + i * 20, 345), (630 + i * 20, 345)], '#fff') for i in range(3)) + T(180, 470, 'rice', 's') + T(400, 470, 'roti', 's') + T(670, 470, 'sugar', 's'))
put(L, 'term.4', title('A leaf makes sugar') + leaf(300, 330, 150, 70, -20) + sun(130, 110, 38) + ''.join(arrow(180 + i * 25, 150 + i * 20, 250 + i * 25, 250 + i * 20).replace('', '') for i in range(2)) + hexring(580, 300, 70, '#f6c744') + arrow(420, 320, 500, 310) + T(580, 410, 'a small sugar ring', 's'))
put(L, 'term.5', title('Glucose and fructose joined') + hexring(300, 300, 100, '#4aa3df') + hexring(480, 300, 100, '#f6c744') + T(300, 450, 'glucose', 's') + T(480, 450, 'fructose', 's'))
put(L, 'term.6', title('Milk sugar: two rings') + tumbler(200, 460, 160, 240, .85, WHITE) + T(200, 510, 'milk', 's') + hexring(460, 300, 80, '#4aa3df') + hexring(610, 300, 80, '#f6c744') + T(535, 440, 'lactose: two rings joined', 's'))
put(L, 'term.7', title('Starch: identical beads, coiled') + chain([(400 + 120 * math.cos(i * .75), 110 + i * 15) for i in range(28)], ['#f6c744'], 16) + T(400, 580, 'every bead is the same', 's'))
put(L, 'term.8', title('Different beads in a string') + chain([(100 + i * 50, 300 + 40 * math.sin(i * .8)) for i in range(14)], BEADC, 20) + T(400, 520, 'a string of beads of different colours', 's'))
put(L, 'term.9', title('Iodine') + path('M340,300 L340,470 Q340,500 370,500 L430,500 Q460,500 460,470 L460,300Z', '#7a4a22') + rect(370, 250, 60, 50, '#7a4a22', 6) + rect(385, 150, 30, 100, WHITE, 6) + path('M385,200 L415,200 L415,250 L385,250Z', '#7a4a22') + path('M395,250 L405,250 L400,285Z', '#e8593b') + T(400, 560, 'a brown bottle with a dropper', 's'))
put(L, 'term.12', title('A potato sprouts') + el(400, 340, 160, 110, '#c9a06a') + ''.join(circ(300 + i * 100, 330 + (i % 2) * 40, 8, '#8a6a3a') + path(f'M{300+i*100},{330+(i%2)*40} q{10-i*8},-50 {20-i*12},-90', 'none', 9, '#f2f2c8') for i in range(3)) + T(400, 520, 'shoots grow from the eyes', 's'))
put(L, 'term.13', title('Straight chains bundled') + ''.join(path(f'M80,{250 + i * 26} L720,{250 + i * 26}', 'none', 14, ['#f6c744', '#e8c07a'][i % 2]) for i in range(5)) + T(400, 520, 'parallel chains, like threads in a rope', 's'))
put(L, 'term.16', title('Ghee') + path('M240,300 L260,460 Q260,480 280,480 L520,480 Q540,480 540,460 L560,300Z', '#b0b6c2') + el(400, 300, 160, 28, '#d9dde6') + el(400, 300, 140, 20, '#f6d44a') + path('M270,310 Q400,360 530,310 L520,340 Q400,400 280,340Z', '#f6d44a') + T(400, 560, 'ghee: fat, solid in a cool kitchen', 's'))
put(L, 'term.17', title('Oil and water') + path('M200,260 L220,470 Q220,490 240,490 L560,490 Q580,490 600,470 L620,260Z', '#dff0ff') + path('M206,330 L220,470 Q220,488 240,488 L560,488 Q580,488 600,470 L614,330Z', SKY) + ''.join(circ(260 + (i * 71) % 300, 300 + (i * 13) % 30, 13 + i % 3 * 4, '#f6d44a') for i in range(6)) + T(400, 560, 'oil floats as round drops', 's'))
put(L, 'term.19', title('Check the label') + rect(250, 100, 300, 400, WHITE, 14) + T(400, 160, 'Nutrition', 't') + ''.join(thin(280, 200 + i * 44, 520, 200 + i * 44, '#9fb3d6', 2) for i in range(5)) + T(300, 235, 'Protein', 's', 'start') + T(500, 235, '6 g', 's', 'end') + T(300, 279, 'Fat', 's', 'start') + T(500, 279, '4 g', 's', 'end') + T(300, 323, 'Sugar', 's', 'start') + T(500, 323, '12 g', 's', 'end')
    + f'<ellipse cx="450" cy="318" rx="70" ry="24" fill="none" stroke="{RED}" stroke-width="6"/>')
put(L, 'term.20', title('A cell has a skin') + circ(400, 310, 190, '#f9d9d9').replace('stroke-width', 'stroke-width') + f'<circle cx="400" cy="310" r="175" fill="none" stroke="{INK}" stroke-width="4"/>' + circ(380, 290, 52, '#c9a6e8') + T(400, 580, 'its skin is a double line', 's'))
put(L, 'term.21', title('A cell: skin and parts') + cellshape(400, 310, 190) + T(400, 580, 'a round cell with a skin and small parts', 's'))
put(L, 'term.23', title('Twenty different beads') + ''.join(circ(65 + (i % 10) * 74, 250 + (i // 10) * 90, 29, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#9b6fc4', '#f28c28', '#f4a6b8', '#2d9a8a', '#8a5a2b', '#999fb0'][(i * 3 + i // 10) % 10]) for i in range(20)) + T(400, 520, '20 kinds of bead make every protein', 's'))
put(L, 'term.26', title('Three chains wound together') + ''.join(path(f'M80,{300 + 40 * math.sin(a)} ' + ' '.join(f'L{80 + t * 12},{300 + 50 * math.sin(a + t * .5):.0f}' for t in range(1, 54)), 'none', 14, c) for a, c in ((0, '#e8593b'), (2.1, '#4aa3df'), (4.2, '#f6c744'))) + T(400, 520, 'like strands twisted into a rope', 's'))
put(L, 'term.27', title('Haemoglobin carries oxygen') + el(400, 310, 190, 120, '#e8593b') + el(400, 310, 80, 40, '#c0392b') + ''.join(circ(*pol(400, 310, 205 + (i % 2) * 8, a), 20, '#bfe3f5') for i, a in enumerate(range(20, 360, 40))) + T(400, 580, 'a red blood cell holding oxygen bubbles', 's'))
put(L, 'term.30', title('Three pulses') + ''.join(rect(60 + i * 240, 200, 200, 210, '#f1e2c0', 24) + circ(160 + i * 240, 300, 60, ['#8a5a2b', '#7ab648', '#a02d2d'][i]) + T(160 + i * 240, 450, ['toor', 'moong', 'rajma'][i], 't') for i in range(3)))
ox_end = pol(300, 310, 190, 76)
put(L, 'term.31', title('Air: mostly nitrogen') + circ(300, 310, 190, '#9ab0d0') + f'<path d="M300,310 L300,120 A190,190 0 0 1 {ox_end[0]:.0f},{ox_end[1]:.0f}Z" fill="#e8593b" stroke="{INK}" stroke-width="4"/>' + rect(520, 200, 40, 30, '#9ab0d0', 4) + T(575, 225, 'nitrogen: 78 in 100', 's', 'start') + rect(520, 260, 40, 30, '#e8593b', 4) + T(575, 285, 'oxygen: 21 in 100', 's', 'start') + T(575, 335, 'a little of other gases', 's', 'start'))
put(L, 'term.36', title('Vanaspati: a warning') + path('M280,200 L300,480 L500,480 L520,200Z', '#c9ced8') + el(400, 200, 120, 20, '#e8ecf2') + rect(310, 280, 180, 100, WHITE, 8) + T(400, 340, 'VANASPATI', 's') + path('M650,150 L720,270 L580,270Z', YEL) + BIG(650, 245, '!', 70) + T(400, 560, 'a tin with a warning mark', 's'))
put(L, 'term.40', title('A twisted ladder') + dna(400, 90, 440, 160, 10) + T(400, 580, 'DNA: coloured steps', 's'))
put(L, 'term.41', title('A single chain') + chain([(100 + i * 50, 300 + 40 * math.sin(i * .8)) for i in range(14)], ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'], 20) + T(400, 520, 'RNA: one chain of coloured beads', 's'))
put(L, 'term.44', title('Sago pearls') + bowl(400, 300, 380, 170, '#e8dcc0', '#fffdf0') + ''.join(circ(260 + (i * 43) % 280, 292 + (i * 17) % 14, 15, 'none').replace('fill="none"', 'fill="#fffdf5"') for i in range(10)) + T(400, 560, 'a bowl of white sago pearls', 's'))
put(L, 'term.45', title('Rock salt and soil') + poly([(120, 440), (200, 300), (320, 310), (370, 440)], '#f1f1f0') + poly([(200, 300), (320, 310), (270, 260)], '#fff') + path('M450,440 Q520,300 600,440Z', '#7a5230') + ''.join(circ(480 + i * 20, 430, 8, '#5a3a20') for i in range(4)) + T(240, 500, 'rock salt', 's') + T(540, 500, 'soil', 's'))
put(L, 'expl.0', title('Zoom into a sugar crystal') + poly([(80, 330), (140, 290), (220, 290), (260, 330), (200, 380), (120, 380)], WHITE) + circ(420, 300, 90, '#f4f4f4') + circ(420, 300, 90, 'none').replace('fill="none"', 'fill="#f1f1f1"')
    + ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' for x1, y1, x2, y2 in ((230, 300, 340, 250), (230, 360, 340, 350)))
    + sc(hexring(0, 0, 70, '#4aa3df') + circ(-30, 20, 12, '#e8593b') + circ(40, -20, 12, '#e8593b'), 640, 300, 1.4) + T(420, 430, 'zoom', 's') + T(640, 460, 'one sugar molecule: a ring of balls', 's').replace('x="640"', 'x="590"') + arrow(520, 300, 560, 300))
def swatch_row(y):
    return ''.join(rect(120 + i * 150, y, 30, 24, c, 4) + T(158 + i * 150, y + 20, w, 's', 'start') for i, (c, w) in enumerate((('#bfe3f5', 'water'), ('#f6c744', 'starch, sugar'), ('#f28c28', 'fat'), ('#e8593b', 'protein')))) if False else ''.join(rect(40 + i * 190, y, 30, 24, c, 4) + T(78 + i * 190, y + 20, w, 's', 'start') for i, (c, w) in enumerate((('#bfe3f5', 'water'), ('#f6c744', 'starch, sugar'), ('#f28c28', 'fat'), ('#e8593b', 'protein'))))
def bar(y, label, parts):
    b = T(60, y + 34, label, 's', 'start'); x = 200
    for w, c in parts: b += rect(x, y, w, 50, c, 0); x += w
    return b
def pct(y, label, vals):
    return bar(y, label, [(v * 5.2, c) for v, c in zip(vals, ('#bfe3f5', '#f6c744', '#f28c28', '#e8593b'))])
put(L, 'expl.1', title('What foods are made of (in 100 parts)') + pct(110, 'rice', (12, 78, 1, 7)) + pct(200, 'groundnut', (7, 16, 49, 26)) + pct(290, 'milk', (87, 5, 4, 3)) + pct(380, 'egg', (75, 1, 10, 13)) + swatch_row(480) + T(400, 560, 'bars are roughly right: foods differ a lot', 's'))
put(L, 'expl.4', title('Iodine turns starch blue-black') + path('M60,300 L740,300', 'none', 0) + ''.join(circ(150 + 80 * math.cos(i * .8) * 0 + i * 30 if False else 120 + i * 30, 220 + 55 * math.sin(i * .9), 17, '#f6c744') for i in range(0)) + chain([(110 + i * 34, 200 + 45 * math.sin(i * .8)) for i in range(11)], ['#f6c744'], 15) + ''.join(circ(110 + i * 34, 200 + 45 * math.sin(i * .8) + 0, 6, '#1f2440') for i in range(0, 11, 2))
    + T(300, 300, 'iodine beads lined up inside the coil', 's') + el(580, 400, 130, 70, '#f1d9a8') + circ(560, 395, 22, '#2b2a55') + T(580, 520, 'potato slice with a blue-black spot', 's'))
put(L, 'expl.7', title('A fat has three tails') + circ(150, 300, 40, '#f6c744') + ''.join(path(f'M{150},{300+dy} L{180+i*30},{300+dy*1.1} L{210+i*30},{320+dy*1.1} L{240+i*30},{300+dy*1.1} L{270+i*30},{320+dy*1.1} L{300+i*30},{300+dy*1.1}', 'none', 8, '#f2a516') for i, dy in ((0, -30), (0, 0), (0, 30))) + T(250, 440, 'a head and three tails', 's') + bowl(580, 300, 240, 130, '#d9d2c0', '#e8a84a') + ''.join(circ(500 + i * 40, 302 + (i % 2) * 5, 11 + i % 2 * 3, '#f6d44a') for i in range(5)) + T(580, 480, 'rasam with oil drops on top', 's'))
put(L, 'expl.14', title('Milk and curd') + tumbler(180, 450, 140, 250, .85, WHITE) + T(180, 500, 'milk', 's') + bowl(560, 330, 260, 130, '#d9d2c0', '#fff6e0') + T(560, 500, 'curd', 's') + ''.join(hexring(120 + i * 0, 0, 0) for i in range(0))
    + sc(hexring(0, 0, 22, '#4aa3df') + sc(hexring(0, 0, 0), 0, 0) , 150, 260) + sc(hexring(0, 0, 22, '#f6c744'), 190, 260) + sc(hexring(0, 0, 18, '#4aa3df'), 520, 310) + sc(hexring(0, 0, 18, '#f6c744'), 560, 310) + sc(hexring(0, 0, 18, '#4aa3df'), 600, 330) + sc(hexring(0, 0, 18, '#f6c744'), 640, 330))
put(L, 'expl.15', title('Butter and sugar: a fair weigh') + balance(400, 270, rect(-34, -36, 68, 36, '#f6d44a', 4), ''.join(rect(-50 + i * 34, -30, 30, 30, WHITE, 3) for i in range(3)), 0, 160, 100) + T(400, 560, 'same mass on each pan', 's'))

"""Code-drawn diagrams for Science units: big bang L4, inside the atom L4, light wave or packet L4, molecules L4, nucleus L4,
solids-liquids-gases L4 (kit flat-lay).
python3 app/build/drawings_py/l45_h529.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
NIGHT = '#16224a'
DK = '<style>.d{font:700 24px sans-serif;fill:#fff6e0;paint-order:stroke;stroke:#16224a;stroke-width:6px;stroke-linejoin:round}.e{font:600 20px sans-serif;fill:#fff6e0;paint-order:stroke;stroke:#16224a;stroke-width:5px;stroke-linejoin:round}.w{fill:none;stroke:#fff6e0;stroke-width:3;stroke-linecap:round}.o{stroke:#cfd8f5}</style>'
def put(uid, key, body, bgc=CREAM):
    out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + DEFS + (DK if bgc == NIGHT else '') + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def dcirc(cx, cy, r, col=INK, w=3): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s, c='t'): return T(400, 52, s, c)
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=4): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
MK = {c: f'm{i}' for i, c in enumerate((INK, '#e8593b', '#4aa3df', '#fff6e0', '#f6c744', '#7ab648', '#f28c28', '#8a4ac8'))}
DEFS = '<defs>' + ''.join(f'<marker id="{i}" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" refX="13" refY="8" orient="auto"><path d="M0,1 L15,8 L0,15z" fill="{c}"/></marker>' for c, i in MK.items()) + '</defs>'
def arr(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#{MK.get(col, "m0")})"/>'
def sunr(x, y, r=40, n=12):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26), '#f2a516', 5) for a in [k * 2 * math.pi / n for k in range(n)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}" vector-effect="non-scaling-stroke"/>', x, y, s)
def ball(x, y, r, f, mark=None, mc='#fff'):
    b = circ(x, y, r, f)
    if mark in ('+', 'p'):
        k = r * .5; b += thin(x - k, y, x + k, y, mc, max(3, r * .22)) + thin(x, y - k, x, y + k, mc, max(3, r * .22))
    if mark == '-': b += thin(x - r * .5, y, x + r * .5, y, mc, max(3, r * .22))
    return b
def lbl(x, y, s, c='s'): return T(x, y, s, c)
def stars(n=40, seed=3, dark=True):
    import random; r = random.Random(seed); return ''.join(dot(r.randint(10, 790), r.randint(10, 590), r.choice((1.5, 2, 2.5)), '#fff6e0') for _ in range(n))
def spiral(cx, cy, s=1, col='#c9b8ff', rot=0):
    b = f'<ellipse cx="{cx}" cy="{cy}" rx="{34*s}" ry="{12*s}" fill="{col}" transform="rotate({rot} {cx} {cy})"/>'
    for sg in (0, 180):
        pts = []
        for i in range(30):
            t = i / 29; a = math.radians(sg + t * 200); rr = (6 + t * 40) * s
            x, y = rr * math.cos(a), rr * math.sin(a) * .45
            c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            pts.append((cx + x * c - y * sn, cy + x * sn + y * c))
        b += wl(pts, col, max(2, 4 * s))
    return b + dot(cx, cy, 5 * s, '#fff6e0')
# nucleus cluster: balls packed (list of (x,y) offsets) for n balls of radius r
def pack(n, r):
    pts = [(0, 0)]; ring = 1
    while len(pts) < n:
        cnt = 6 * ring
        for k in range(cnt):
            if len(pts) >= n: break
            a = 2 * math.pi * k / cnt + ring * .4; pts.append((2 * r * .98 * ring * math.cos(a), 2 * r * .98 * ring * math.sin(a)))
        ring += 1
    return pts[:n]
def nuc(cx, cy, p, n, r=16, order=None, mark=True):
    pts = pack(p + n, r); kinds = ['p'] * p + ['n'] * n
    if order == 'mix': kinds = [('p' if i % 2 == 0 else 'n') for i in range(p + n)]; kinds = (['p'] * p + ['n'] * n) if p != n else kinds
    import random; rr = random.Random(p * 7 + n); rr.shuffle(kinds)
    b = ''
    for (dx, dy), k in zip(pts, kinds): b += ball(cx + dx, cy + dy, r, RED if k == 'p' else '#8fb8e8', '+' if k == 'p' and mark else None)
    return b
def nuc_lit(cx, cy, p, n, r=16):
    return nuc(cx, cy, p, n, r)
def electron(x, y, r=11): return circ(x, y, r, '#5ab0f0') + thin(x - r * .5, y, x + r * .5, y, '#fff', 3)
def water(cx, cy, s=1, ring=False):
    b = line([(cx, cy), (cx - 55 * s, cy + 40 * s)], 6) + line([(cx, cy), (cx + 55 * s, cy + 40 * s)], 6)
    b += circ(cx, cy, 34 * s, RED) + circ(cx - 62 * s, cy + 46 * s, 20 * s, '#fff') + circ(cx + 62 * s, cy + 46 * s, 20 * s, '#fff')
    if ring: b += f'<circle cx="{cx-62*s}" cy="{cy+46*s}" r="{30*s}" fill="none" stroke="#e8a010" stroke-width="5"/><circle cx="{cx+62*s}" cy="{cy+46*s}" r="{30*s}" fill="none" stroke="#e8a010" stroke-width="5"/>'
    return b
def tumbler(cx, y, w=70, h=90, lvl=.7):
    top = y; return (f'<path class="o" d="M{cx-w/2},{top} L{cx-w/2+8},{top+h} L{cx+w/2-8},{top+h} L{cx+w/2},{top} Z" fill="#e9f1f5"/>'
        f'<path d="M{cx-w/2+3},{top+h*(1-lvl)} L{cx-w/2+9},{top+h-4} L{cx+w/2-9},{top+h-4} L{cx+w/2-3},{top+h*(1-lvl)} Z" fill="#8cc9ee"/>')

B, EA = 'sci.story-of-universe.big-bang.L4', 'sci.the-very-small.inside-the-atom.L4'

# ---------- big bang L4 ----------
import random
r_ = random.Random(5)
def galaxies(n, seed, x0=40, x1=760, y0=90, y1=470):
    rr = random.Random(seed); b = ''
    for _ in range(n):
        b += spiral(rr.randint(x0, x1), rr.randint(y0, y1), rr.choice((.35, .45, .6)), rr.choice(('#c9b8ff', '#ffd9a0', '#a8d8ff')), rr.randint(-40, 40))
    return b
put(B, 'term.0', stars(30) + galaxies(26, 11) + circ(400, 520, 16, '#4aa3df') + dot(394, 515, 5, '#7ab648')
    + f'<path d="M30,555 L30,575 L770,575 L770,555" fill="none" stroke="#fff6e0" stroke-width="4"/>' + T(400, 568, 'everything there is', 'd').replace('y="568"', 'y="560"')
    + T(400, 40, 'Earth: a tiny dot', 'd'), NIGHT)
# 1 ten blocks
bl = ''
for i in range(10):
    bl += rect(25 + i * 75, 230, 70, 90, ['#f6c744', '#f28c28'][i % 2]) + T(60 + i * 75, 268, '10', 's') + T(60 + i * 75, 296, 'crore', 's')
put(B, 'term.1', title('10 blocks of 10 crore') + bl + T(400, 395, '10 crore x 10 = 100 crore', 't') + T(400, 445, '= 1 billion', 't')
    + f'<path class="o n" d="M30,345 L30,360 L770,360 L770,345"/>')
# 2 coins
def coins(cx, cy, n_cols, h, w=14):
    b = ''
    for c in range(n_cols):
        for k in range(h): b += f'<ellipse class="o" cx="{cx+c*w}" cy="{cy-k*7}" rx="{w/2+2}" ry="5" fill="{YEL if k%2 else "#f0b429"}" style="stroke-width:2"/>'
    return b
big = ''
for c in range(14):
    hh = 8 + int(20 * math.sin(math.pi * (c + .5) / 14))
    big += coins(50 + c * 20, 470, 1, hh, 20)
big += '' 
put(B, 'term.2', title('1 crore and 1 lakh') + big + T(190, 520, '1 crore of coins', 't')
    + coins(560, 470, 1, 4, 14) + coins(574, 470, 1, 5, 14) + coins(588, 470, 1, 4, 14) + T(575, 520, '1 lakh', 't')
    + T(400, 570, '1 crore = 100 lakh', 's') + T(400, 110, 'Big pile = 1 crore. Small pile = 1 lakh', 's'))
# 4 timeline
grad = ('<defs><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#ffb347"/><stop offset=".35" stop-color="#d9622b"/><stop offset=".7" stop-color="#5a3a66"/><stop offset="1" stop-color="#16224a"/></linearGradient></defs>')
put(B, 'term.4', grad + rect(30, 180, 740, 240, 'url(#tg)', 14)
    + ''.join(circ(60, 300, 20 + k * 14, '#ffe08a').replace('class="o"', 'opacity=".25"') for k in range(3))
    + spiral(560, 260, .6) + spiral(660, 340, .5, '#ffd9a0', 25) + spiral(700, 250, .45, '#a8d8ff', -20) + spiral(610, 370, .4)
    + arr(60, 470, 740, 470) + T(130, 455, 'hot', 't') + T(670, 455, 'cool', 't') + T(400, 540, '13.8 billion years', 't') + title('From the start until now'))
# 5 expansion dots
put(B, 'term.5', rect(60, 120, 680, 130, '#fff') + rect(60, 330, 680, 130, '#fff')
    + ''.join(circ(130 + i * 70, 185, 14, ORG) for i in range(5)) + ''.join(circ(110 + i * 145, 395, 14, ORG) for i in range(5))
    + ''.join(arr(130 + i * 145 + 10, 450 - 0, 215 + i * 145, 450) for i in range(0)) + ''.join(arr(135 + i * 145, 435, 205 + i * 145, 435) for i in range(4))
    + T(400, 100, 'earlier', 's') + T(400, 310, 'later', 's') + T(400, 520, 'the gaps grow: expansion', 't').replace('y="520"', 'y="525"'))
# 6 light-year
put(B, 'term.6', stars(40, 9) + sunr(110, 300, 45) + circ(700, 300, 14, '#fff6e0')
    + ''.join(thin(700 + math.cos(a) * 20, 300 + math.sin(a) * 20, 700 + math.cos(a) * 34, 300 + math.sin(a) * 34, '#fff6e0', 3) for a in [k * math.pi / 4 for k in range(8)])
    + thin(170, 300, 665, 300, '#ffe14a', 8) + '<g stroke="#fff6e0" stroke-width="4">' + ''.join(f'<line x1="{x}" y1="288" x2="{x}" y2="312"/>' for x in (170, 665)) + '</g>'
    + T(110, 390, 'Sun', 'd') + T(700, 390, 'far star', 'd') + T(417, 260, 'light travels for 1 year', 'd') + T(417, 470, 'distance: 1 light-year', 'd')
    + T(417, 520, '(a distance, not a time)', 'e'), NIGHT)
# 7 bus
def bus(x, y, s=1):
    b = rect(0, -60, 150, 70, '#f28c28', 10) + ''.join(rect(10 + i * 34, -48, 26, 24, '#cfeaf7', 3) for i in range(4)) + circ(32, 12, 14, '#333') + circ(120, 12, 14, '#333') + dot(32, 12, 5, '#ccc') + dot(120, 12, 5, '#ccc')
    return g(b, x, y, s)
put(B, 'term.7', thin(20, 250, 780, 250, '#555', 6) + bus(60, 235, 1.1)
    + ''.join(thin(300 + i * 150, 240, 300 + i * 150, 275, INK, 4) for i in range(2)) + T(300, 300, 'start', 's') + T(450, 300, '60 km', 's')
    + circ(660, 140, 55, '#fff') + thin(660, 140, 660, 105, INK, 5) + thin(660, 140, 685, 155, INK, 5) + T(660, 225, '2 hours', 's')
    + T(400, 395, '60 km / 2 hours', 't') + T(400, 455, '= 30 km per hour', 't') + title('Speed'))
# 8 cups
def cup(cx, cy, hot):
    b = f'<path class="o" d="M{cx-70},{cy-50} L{cx-55},{cy+70} L{cx+55},{cy+70} L{cx+70},{cy-50} Z" fill="#ffd9a8"/>'
    b += f'<path class="o n" d="M{cx+68},{cy-30} q45,5 30,40 q-10,20 -35,18"/>'
    rr = random.Random(2 if hot else 4)
    n, L = (11, 30) if hot else (5, 12)
    pts = [(cx + rr.randint(-45, 45), cy + rr.randint(-30, 45)) for _ in range(n)]
    for (x, y) in pts:
        b += circ(x, y, 6, RED if hot else BLUE)
        a = rr.uniform(0, 6.28); b += arr(x, y, x + L * math.cos(a), y + L * math.sin(a), RED if hot else BLUE, 3)
    return b
def steam(cx, cy): return ''.join(f'<path d="M{cx+k},{cy} q-14,-18 0,-34 q14,-16 0,-32" fill="none" stroke="#9aa" stroke-width="5" stroke-linecap="round"/>' for k in (-30, 0, 30))
put(B, 'term.8', g(cup(0, 0, True), 210, 330, 1.35) + steam(210, 210) + g(cup(0, 0, False), 590, 330, 1.35) + T(210, 480, 'hot', 't') + T(590, 480, 'cool', 't')
    + T(210, 520, 'fast, big arrows', 's') + T(590, 520, 'slow, small arrows', 's') + title('Heat is moving particles'))
# 9 thermometer
put(B, 'term.9', rect(330, 70, 40, 400, '#fff', 20) + rect(338, 280, 24, 190, RED, 12) + circ(350, 500, 40, RED)
    + thin(280, 480, 330, 480, INK, 5) + T(260, 487, 'absolute zero', 's', 'end') + T(260, 515, 'lowest possible', 's', 'end')
    + thin(280, 450, 330, 450, INK, 3).replace('stroke="#1f2440"', 'stroke="#1f2440" opacity="0"')
    + rect(500, 255, 110, 140, '#e9f1f5', 8) + T(555, 305, 'freezer', 's') + T(555, 335, '-18 C', 's') + thin(370, 330, 500, 330, INK, 3)
    + T(555, 235, 'a freezer is far above', 's').replace('x="555"', 'x="565"')
    + circ(520, 480, 6, '#555') + T(600, 470, 'deep space', 's') + T(600, 497, 'is just above', 's') + thin(370, 487, 505, 487, INK, 3) + title('Temperature has a floor'))
# ---- atoms (big bang) ----
def atom_orbits(cx, cy, R, n, nuc_svg, ph=0):
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + nuc_svg
    for k in range(n):
        a = ph + 2 * math.pi * k / n; b += electron(cx + R * math.cos(a), cy + R * math.sin(a))
    return b
put(B, 'term.10', atom_orbits(400, 300, 190, 3, circ(400, 300, 8, RED), .5) + T(400, 80, 'An atom is mostly empty space', 't')
    + T(400, 385, 'nucleus', 's') + thin(400, 365, 400, 312, INK, 2) + T(620, 150, 'electron', 's') + thin(595, 160, 560, 195, INK, 2))
put(B, 'term.11', nuc(400, 300, 5, 5, 38) + T(400, 520, 'nucleus', 't') + T(400, 80, 'The centre of an atom', 't')
    + circ(130, 150, 22, RED).replace('class="o"', 'class="o"') + T(170, 158, 'proton (+)', 's', 'start') + circ(130, 210, 22, '#8fb8e8') + T(170, 218, 'neutron', 's', 'start'))
out[B + '__term.11'] = out[B + '__term.11'].replace(circ(130, 150, 22, RED), ball(130, 150, 22, RED, '+'))
put(B, 'term.12', f'<circle cx="400" cy="300" r="250" fill="none" stroke="#c8d6e8" stroke-width="4" stroke-dasharray="8 8"/>' + ball(400, 300, 70, RED, '+') + T(400, 440, 'proton', 't') + T(400, 540, 'hydrogen atom (faint outline)', 's')
    + title('One proton'))
put(B, 'term.13', nuc(400, 280, 2, 2, 50) + T(400, 480, 'helium nucleus', 't') + ball(150, 150, 25, RED, '+') + T(190, 158, 'proton', 's', 'start') + circ(150, 210, 25, '#8fb8e8') + T(190, 218, 'neutron', 's', 'start')
    + title('2 protons + 2 neutrons'))
# 14 free electron
put(B, 'term.14', nuc(220, 300, 1, 0, 26) + f'<circle cx="220" cy="300" r="90" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + electron(220 + 63, 300 - 63, 13)
    + T(220, 440, 'atom', 's') + thin(560, 260, 700, 190, INK, 3).replace('stroke-width="3"', 'stroke-width="3" opacity="0"') + electron(620, 210, 15)
    + ''.join(thin(600 - k * 8, 225 + k * 3, 490 - k * 8, 285 + k * 3, '#9ac', 4).replace('x2', 'x2') for k in (0,))
    + T(620, 170, 'free electron', 's') + T(290, 220, 'electron', 's', 'start') + title('Bound and free'))
# 15 water, hydrogen ring
put(B, 'term.15', water(260, 250, 1.7, True) + T(190, 440, 'hydrogen', 't').replace('x="190"', 'x="250"') + tumbler(620, 260, 130, 170, .7) + T(620, 480, 'water', 't')
    + T(400, 60, 'Water holds hydrogen', 't'))
# 16 helium atom
put(B, 'term.16', atom_orbits(400, 300, 170, 2, nuc(400, 300, 2, 2, 28), .8) + T(400, 70, 'Helium atom', 't') + T(640, 150, 'electron', 's') + thin(615, 160, 560, 195, INK, 2)
    + ball(120, 480, 22, RED, '+') + T(155, 488, 'proton', 's', 'start') + circ(120, 535, 22, '#8fb8e8') + T(155, 543, 'neutron', 's', 'start'))
# 17 deuterium
put(B, 'term.17', nuc(250, 280, 1, 1, 55).replace('cx="250"', 'cx="250"') + nuc(580, 280, 1, 0, 55) + T(250, 440, 'deuterium', 't') + T(250, 475, '1 proton + 1 neutron', 's') + T(580, 440, 'ordinary hydrogen', 't') + T(580, 475, '1 proton', 's') + title('Two kinds of hydrogen nucleus'))
# 18 lithium atom + phone battery
bat = rect(0, 0, 70, 110, '#8fa0b4', 10) + rect(24, -12, 22, 12, '#555', 3) + T(35, 65, 'Li', 's')
put(B, 'term.18', atom_orbits(300, 300, 160, 3, nuc(300, 300, 3, 4, 17), .3) + g(bat, 640, 380, 1.1) + T(300, 540, 'lithium atom', 't') + T(300, 70, 'Lithium', 't') + T(640, 330, 'in a phone battery', 's')
    + T(300, 520, '', 's'))
# 19 prism spectrum
rainbow = ['#e8393b', '#f28c28', '#f6e044', '#58b848', '#3a9ae0', '#4a4ac8', '#8a4ac8']
spec = ''.join(f'<rect x="{480}" y="{190+i*30}" width="260" height="30" fill="{c}"/>' for i, c in enumerate(rainbow))
dl = ''.join(f'<line x1="{x}" y1="190" x2="{x}" y2="400" stroke="#1f2440" stroke-width="4"/>' for x in (540, 590, 650, 695))
put(B, 'term.19', thin(40, 295, 250, 295, '#fff', 14).replace('stroke="#fff"', 'stroke="#fff" opacity="1"') + thin(40, 295, 250, 295, '#d8d8e0', 6)
    + poly([(250, 220), (250, 370), (370, 295)], '#cfe8f5') + '<polygon points="370,295 480,190 480,400" fill="#fff" opacity=".6"/>'.replace('class="o"', 'class="o"') + thin(370, 295, 480, 295, '#fff', 3).replace('480,295', '480,295')
    + spec + dl + ''.join(arr(x, 450, x, 408) for x in (540, 590, 650, 695)) + T(618, 490, 'dark lines', 's') + T(610, 150, 'spectrum', 't') + T(145, 340, 'white light', 's')
    + T(310, 420, 'prism', 's'))
# 20 photon
put(B, 'term.20', f'<polygon points="0,200 800,300 0,400" fill="#ffe9a8" opacity=".7"/>' + wl(sine(180, 300, 180, 38, 60), '#f2a516', 7) + arr(380, 300, 560, 300, INK, 4)
    + T(270, 380, 'photon', 't') + T(470, 340, 'path', 's') + T(400, 520, 'a tiny packet of light', 's') + title('Photon'))
# 21 microwave vs visible
put(B, 'term.21', wl(sine(60, 270, 680, 55, 340), '#8f8f98', 6) + wl(sine(60, 440, 680, 55, 85), '#58b848', 6)
    + T(400, 100, 'microwave: long wavelength', 's')
    + f'<path d="M145,150 L145,162 L485,162 L485,150" fill="none" stroke="{INK}" stroke-width="3"/>' + T(315, 190, 'one wavelength', 's')
    + T(400, 380, 'visible light: much shorter', 's')
    + f'<path d="M81,520 L81,508 L166,508 L166,520" fill="none" stroke="{INK}" stroke-width="3"/>' + T(124, 550, 'one wavelength', 's'))
# 22 oldest light
put(B, 'term.22', f'<circle cx="400" cy="300" r="205" fill="#2a1a3a" stroke="#ffb06a" stroke-width="26" opacity=".95"/><circle cx="400" cy="300" r="205" fill="none" stroke="#ffd9a0" stroke-width="8" opacity=".6"/>'
    + circ(400, 300, 12, '#4aa3df') + dot(396, 297, 4, '#7ab648') + T(400, 345, 'Earth', 'e') + T(400, 60, 'the oldest light, from all around', 'd')
    + thin(400, 108, 400, 70, '#fff6e0', 0) + T(400, 570, 'a faint even glow', 'd'), NIGHT)
# 23 satellite
sat = rect(-22, -16, 44, 32, '#d5d9e0', 4) + rect(-92, -10, 60, 20, '#3a6fb8', 2) + rect(32, -10, 60, 20, '#3a6fb8', 2) + ''.join(thin(-92 + k * 15, -10, -92 + k * 15, 10, '#cfe0f5', 2) + thin(32 + k * 15, -10, 32 + k * 15, 10, '#cfe0f5', 2) for k in range(1, 4)) + thin(0, -16, 0, -34, INK, 3) + circ(0, -38, 5, RED)
put(B, 'term.23', f'<ellipse cx="400" cy="300" rx="280" ry="170" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 8"/>' + circ(400, 300, 52, '#4aa3df') + f'<path d="M370,285 q20,-20 40,-8 q8,20 -10,30 q-20,2 -30,-22z" fill="#7ab648"/>'
    + g(sat, 650, 250, 1, -25) + T(400, 560, 'satellite', 'd') + T(400, 380, 'Earth', 'e') + title('A satellite orbits Earth', 'd') + stars(25, 4), NIGHT)
# 25 sun and earth
put(B, 'term.25', sunr(210, 310, 120, 18) + circ(210, 310, 120, '#ffc933') + circ(650, 310, 12, '#4aa3df') + dot(647, 307, 4, '#7ab648') + T(210, 510, 'star: the Sun', 't') + T(650, 380, 'Earth', 's') + title('The Sun is a star'))
# 26 quasar
put(B, 'term.26', spiral(400, 310, 3.4, '#6e60b0', 15) + ''.join(thin(400 + math.cos(a) * 40, 310 + math.sin(a) * 40, 400 + math.cos(a) * 190, 310 + math.sin(a) * 190, '#fff6e0', 3) for a in [k * math.pi / 6 + .2 for k in range(12)])
    + circ(400, 310, 26, '#fff6e0').replace('class="o"', 'opacity=".95"') + f'<circle cx="400" cy="310" r="42" fill="#fff6e0" opacity=".35"/>' + T(400, 565, 'quasar: a very bright centre', 'd') + stars(30, 8) + title('A distant galaxy', 'd'), NIGHT)
# 28 steady state
def panel(x, y, pts, extra=''):
    return rect(x, y, 320, 300, '#16224a', 8) + ''.join(spiral(x + px, y + py, .38, col, 10) for px, py, col in pts) + extra
young = [(60, 80, '#c9b8ff'), (130, 70, '#ffd9a0'), (210, 100, '#a8d8ff'), (90, 190, '#ffd9a0'), (240, 220, '#c9b8ff')]
old = [(40, 60, '#c9b8ff'), (160, 50, '#ffd9a0'), (280, 100, '#a8d8ff'), (60, 220, '#ffd9a0'), (270, 255, '#c9b8ff')]
new_ = [(110, 140, '#fff6e0'), (210, 170, '#fff6e0'), (160, 250, '#fff6e0'), (230, 60, '#fff6e0')]
put(B, 'term.28', panel(60, 140, young) + panel(420, 140, old + new_) + arr(385, 290, 400, 290) + T(220, 110, 'young', 't') + T(580, 110, 'old', 't')
    + T(400, 530, 'Steady State: new matter appears in the gaps', 's') + T(400, 565, 'so it always looks the same', 's') + title('An older idea'))
# 29 graph rising
put(B, 'term.29', arr(120, 540, 120, 60, INK, 4) + arr(120, 540, 720, 540, INK, 4) + f'<path d="M122,538 C140,538 160,300 168,60" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
    + T(150, 560, 'start', 's') + T(450, 580, 'time', 's') + T(60, 300, 'density', 's').replace('x="60"', 'x="62"') + T(300, 130, 'goes off the page:', 's', 'start') + T(300, 160, 'a singularity', 't', 'start')
    + T(300, 195, '(our maths stops working)', 's', 'start'))
# 30 inflation
put(B, 'term.30', circ(70, 350, 8, '#ffd9a0') + circ(215, 350, 30, '#ffc070') + circ(420, 350, 70, '#f2a05a') + circ(670, 350, 110, '#e07a3a')
    + arr(90, 350, 170, 350) + arr(255, 350, 335, 350) + arr(500, 350, 545, 350)
    + T(70, 400, 'tiny', 's') + T(215, 420, 'bigger', 's') + T(420, 465, 'huge', 's') + T(670, 495, 'enormous', 's') + T(400, 120, 'proposed inflation:', 't') + T(400, 160, 'very fast growth, early on', 's'))
# 31 electron cloud
def cloud(cx, cy, R, seed=3, n=260):
    rr = random.Random(seed); b = ''
    for _ in range(n):
        d = abs(rr.gauss(0, R * .38)); a = rr.uniform(0, 6.283)
        if d > R: continue
        b += f'<circle cx="{cx + d*math.cos(a):.0f}" cy="{cy + d*math.sin(a):.0f}" r="3.5" fill="#4a9ae0" opacity=".55"/>'
    return b
put(B, 'term.31', f'<circle cx="400" cy="300" r="210" fill="#cfe5f7" opacity=".5"/><circle cx="400" cy="300" r="130" fill="#9ecbee" opacity=".5"/>' + cloud(400, 300, 220) + circ(400, 300, 8, RED)
    + T(400, 540, 'electron cloud: where it might be', 't') + T(400, 70, 'Thick near the centre, thin outside', 's') + T(650, 305, 'nucleus', 's') + thin(610, 300, 414, 300, INK, 2))
# 32 particle antiparticle
put(B, 'term.32', ball(150, 300, 50, '#4aa3df', '-') + ball(650, 300, 50, '#e8593b', '+') + arr(215, 300, 330, 300) + arr(585, 300, 470, 300)
    + ''.join(thin(400 + math.cos(a) * 30, 300 + math.sin(a) * 30, 400 + math.cos(a) * 85, 300 + math.sin(a) * 85, '#ffd23a', 6) for a in [k * math.pi / 6 for k in range(12)]) + circ(400, 300, 26, '#fff6e0')
    + T(150, 390, 'particle', 't') + T(650, 390, 'antiparticle', 't') + T(400, 440, 'flash of light', 's') + title('Meeting'))
# 36 wavelength
put(B, 'term.36', wl(sine(100, 320, 300, 60, 150, 0), RED, 7) + wl(sine(400, 320, 300, 60, 60, 0), BLUE, 7)
    + f'<path d="M212,215 L212,227 L362,227 L362,215" fill="none" stroke="{INK}" stroke-width="3"/>' + T(287, 200, 'one wavelength', 's')
    + f'<path d="M445,215 L445,227 L505,227 L505,215" fill="none" stroke="{INK}" stroke-width="3"/>' + T(475, 200, 'shorter', 's') + T(250, 440, 'red: long', 't') + T(550, 440, 'blue: short', 't') + title('Wavelength'))

# ---------- inside the atom L4 ----------
def zoomcircle(cx, cy, r, inner): return circ(cx, cy, r, '#fff') + inner
put(EA, 'term.0', title('Zooming in on a gold ring')
    + circ(130, 300, 95, '#fff') + f'<circle cx="130" cy="300" r="62" fill="none" stroke="#e8b923" stroke-width="22"/><circle cx="130" cy="300" r="62" fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/>'
    + circ(400, 300, 95, '#f3d66a') + ''.join(circ(334 + c * 22, 236 + r * 22, 8, '#e8b923').replace('class="o"', 'class="o" style="stroke-width:2"') for r in range(7) for c in range(7) if (c - 3) ** 2 + (r - 3) ** 2 <= 11)
    + circ(670, 300, 95, '#fff') + circ(670, 300, 62, '#f2b81e') + f'<ellipse cx="650" cy="278" rx="18" ry="12" fill="#fff" opacity=".5"/>'
    + arr(230, 300, 295, 300) + arr(500, 300, 565, 300) + T(130, 440, 'ring', 's') + T(400, 440, 'metal surface', 's') + T(670, 440, 'atom', 't')
    + T(400, 530, 'each view is much closer', 's'))
# 1 copper wire
put(EA, 'term.1', f'<rect x="40" y="250" width="720" height="20" fill="#2a8a5a" opacity="0"/>' + path('M60,150 C250,100 500,200 740,140', 'none', 18, '#c8743a').replace('class="o"', 'class="o"') + path('M60,150 C250,100 500,200 740,140', 'none', 8, '#e8a066')
    + ''.join(circ(80 + i * 56, 380, 22, '#e08a4a') for i in range(12)) + T(400, 480, 'element: copper', 't') + T(400, 525, 'every atom is the same kind', 's') + T(400, 280, 'a copper wire', 's')
    + T(400, 330, 'a row of its atoms:', 's').replace('y="330"', 'y="320"'))
# 2 particle spray
rr = random.Random(7); sp = ''
for k in range(26):
    a = rr.uniform(0, 6.283); d = rr.uniform(70, 230); x, y = 400 + d * math.cos(a), 300 + d * math.sin(a)
    sp += thin(x - 40 * math.cos(a) * .8, y - 40 * math.sin(a) * .8, x - 6 * math.cos(a), y - 6 * math.sin(a), '#ffd23a', 3) + circ(x, y, 7, '#fff6e0').replace('class="o"', 'stroke="#fff6e0" stroke-width="1"')
put(EA, 'term.2', sp + circ(400, 300, 26, '#fff6e0').replace('class="o"', '') + f'<circle cx="400" cy="300" r="42" fill="#fff6e0" opacity=".3"/>' + T(400, 570, 'particles', 'd') + title('Bright point, flying particles', 'd'), NIGHT)
# 3 comb & paper
comb = rect(-110, -18, 220, 36, '#3a6fb8', 6) + ''.join(thin(-100 + k * 13, 18, -100 + k * 13, 42, '#3a6fb8', 7) for k in range(16))
put(EA, 'term.3', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + g(comb, 400, 140, 1.3, 0)
    + ''.join(rect(260 + i * 70, 430 + (i % 2) * 8, 34, 16, '#fff', 2) for i in (0, 4)) + ''.join(g(rect(-17, -8, 34, 16, '#fff', 2), 350 + i * 90, y, 1, a) + arr(350 + i * 90, y - 20, 350 + i * 90 + (400 - 350 - i * 90) * .15, y - 80, '#f28c28') for i, y, a in ((0, 370, -15), (1, 300, 20), (2, 380, 10)))
    + ''.join(rect(180 + i * 100, 450, 34, 16, '#fff', 2) for i in (0, 5)) + T(400, 560, 'electric charge pulls the paper', 't') + title('A charged comb'))
# 4 / 5 plus & minus
put(EA, 'term.4', circ(400, 260, 130, RED).replace('class="o"', 'class="o"') + thin(330, 260, 470, 260, '#fff', 26) + thin(400, 190, 400, 330, '#fff', 26) + T(400, 470, 'positive', 't'), '#ffffff')
put(EA, 'term.5', circ(400, 260, 130, BLUE) + thin(330, 260, 470, 260, '#fff', 26) + T(400, 470, 'negative', 't'), '#ffffff')
# 6 attract / 7 repel
put(EA, 'term.6', ball(200, 280, 80, RED, '+') + ball(600, 280, 80, BLUE, '-') + arr(300, 280, 380, 280) + arr(500, 280, 420, 280) + T(400, 440, 'attract', 't') + T(400, 480, 'opposites pull together', 's') + title('Unlike charges'))
strip = lambda x, d: g(rect(-14, 0, 28, 120, '#e8d9a0', 4) + thin(-14, 30, 14, 30, '#c8b878', 2), x, 90, 1, d)
put(EA, 'term.7', ball(280, 380, 70, RED, '+') + ball(520, 380, 70, RED, '+') + arr(220, 380, 150, 380) + arr(580, 380, 650, 380) + T(400, 500, 'repel', 't') + T(400, 540, 'the same signs push apart', 's')
    + thin(300, 70, 300, 150, INK, 3).replace('y1="70"', 'y1="70"') + strip(300, 15).replace('translate(300 90)', 'translate(300 90)') + thin(500, 70, 500, 150, INK, 3) + strip(500, -15) + T(400, 250, 'two tape strips with the same charge', 's') + title('Like charges'))
# 8 electron tiny vs big
put(EA, 'term.8', circ(190, 300, 7, BLUE) + thin(185, 300, 195, 300, '#fff', 2) + circ(570, 300, 140, '#d9dde6') + ball(570, 300, 16, RED, '+') + T(190, 350, 'electron', 't') + T(570, 495, 'hydrogen atom', 't')
    + T(400, 100, 'An electron has about 1/1800 of the mass', 's') + T(400, 130, 'of the lightest atom, hydrogen', 's') + T(190, 385, 'tiny', 's') + T(400, 575, 'drawing not to scale', 's'))
# 9 balance
def tumb(cx, y, full): return tumbler(cx, y, 80, 100, .85 if full else 0)
put(EA, 'term.9', thin(400, 180, 400, 480, INK, 8) + rect(340, 480, 120, 20, '#8f8f98', 4) + thin(160, 230, 640, 190, INK, 8).replace('160,230', '160,215').replace('640,190', '640,245')
    + f'<path d="M160,215 L120,300 L200,300Z M640,245 L600,330 L680,330Z" fill="none" stroke="{INK}" stroke-width="3"/>'
    + rect(100, 300, 120, 12, STEEL, 4) + rect(580, 330, 120, 12, STEEL, 4)
    + tumbler(160, 205, 80, 95, 0).replace('#e9f1f5', STEEL) + tumbler(640, 235, 80, 95, .9).replace('#e9f1f5', STEEL)
    + T(160, 355, 'empty', 's') + T(640, 385, 'full of water', 's') + T(400, 560, 'more matter: more mass', 't') + title('Mass'))
# 10 mango falling
put(EA, 'term.10', f'<rect x="0" y="500" width="800" height="100" fill="#6aa84f" stroke="{INK}" stroke-width="4"/>'
    + rect(150, 190, 26, 320, '#8a5a2b', 4) + circ(160, 150, 75, '#4f9a3a') + circ(95, 190, 50, '#58a844') + circ(225, 190, 50, '#58a844') + circ(160, 120, 50, '#58a844')
    + f'<path class="o" d="M290,230 C260,215 245,260 270,290 C295,315 330,270 290,230Z" fill="#f2b81e"/>' + f'<path d="M292,230 q8,-18 20,-22" stroke="#4f9a3a" stroke-width="6" fill="none"/>'
    + arr(280, 320, 280, 420, INK, 4) + arr(430, 490, 430, 430, INK, 2) + T(300, 370, 'pull on mango', 's', 'start') + T(450, 455, 'tiny pull on Earth', 's', 'start')
    + T(650, 555, 'Earth', 't') + title('Gravity pulls both ways'))
# 12 plum pudding
rr = random.Random(9)
put(EA, 'term.12', circ(220, 300, 170, '#ffb3c6') + ''.join(circ(220 + d * math.cos(a), 300 + d * math.sin(a), 13, BLUE).replace('class="o"', 'class="o" style="stroke-width:2.5"') + thin(220 + d * math.cos(a) - 6, 300 + d * math.sin(a), 220 + d * math.cos(a) + 6, 300 + d * math.sin(a), '#fff', 2.5) for d, a in ((90, .3), (110, 1.4), (60, 2.5), (120, 3.5), (80, 4.4), (130, 5.4), (30, 4), (40, 1)))
    + T(220, 520, 'plum pudding model', 't') + ball(450, 220, 20, '#ffb3c6') + T(485, 228, 'dough: positive', 's', 'start') + ball(450, 300, 14, BLUE, '-') + T(485, 308, 'raisins: electrons', 's', 'start') + title('An old idea (Thomson, 1904)'))
# 13 radioactive atom
put(EA, 'term.13', circ(300, 300, 150, '#e8ecf5') + nuc(300, 300, 5, 6, 22) + circ(560, 190, 11, '#f28c28') + thin(540, 205, 490, 235, '#f28c28', 5) + arr(570, 180, 640, 150, '#f28c28') + T(300, 500, 'radioactive atom', 't') + T(610, 250, 'a particle flies out', 's')
    + title('Radioactive'))
# 14 gold foil
put(EA, 'term.14', rect(385, 100, 30, 400, '#f2c230', 4) + rect(30, 255, 80, 90, '#8f8f98', 6) + T(70, 305, 'source', 's')
    + ''.join(arr(120, y, 700, y, BLUE, 2) for y in (130, 190, 250, 350, 410, 470))
    + arr(120, 300, 378, 300, BLUE, 2) + arr(378, 300, 170, 215, BLUE, 2) + arr(420, 330, 600, 420, BLUE, 2).replace('x1="420"', 'x1="420"')
    + T(400, 70, 'gold foil test', 't') + T(580, 540, 'most go straight through', 's') + T(230, 540, 'a few bounce back', 's') + thin(200, 520, 190, 250, INK, 0))
# 15 nucleus tiny dot in cloud
put(EA, 'term.15', circ(400, 300, 230, '#dcebfa') + f'<circle cx="400" cy="300" r="140" fill="#bcd8f2" opacity=".6"/>' + circ(400, 300, 6, RED) + thin(400, 300, 540, 120, INK, 2) + T(555, 112, 'nucleus', 't', 'start')
    + T(400, 580, 'the cloud: the whole atom', 's') + T(400, 40, 'The nucleus is tiny next to its atom', 's'))
# 16 proton highlighted
put(EA, 'term.16', nuc(330, 300, 5, 6, 40).replace('', '') + thin(430, 205, 500, 140, INK, 2) + T(510, 140, 'proton (+)', 't', 'start') + title('A nucleus'))
# 17 neutron and protons
put(EA, 'term.17', ball(250, 300, 65, RED, '+') + ball(380, 300, 65, RED, '+') + circ(540, 300, 65, '#8fb8e8') + T(315, 410, 'proton', 't').replace('x="315"', 'x="315"') + T(540, 410, 'neutron', 't') + T(400, 500, 'they touch each other', 's') + title('Neutron and protons'))
# 18 carbon isotopes
put(EA, 'term.18', nuc(130, 290, 6, 6, 21) + nuc(400, 290, 6, 7, 21) + nuc(670, 290, 6, 8, 21)
    + T(130, 420, 'carbon-12', 't') + T(130, 455, '6 neutrons', 's') + T(400, 420, 'carbon-13', 't') + T(400, 455, '7 neutrons', 's') + T(670, 420, 'carbon-14', 't') + T(670, 455, '8 neutrons', 's')
    + T(400, 530, 'isotopes: same 6 protons (red), different neutrons (blue)', 's') + title('Isotopes of carbon'))
# 19 strong force
pr = nuc(400, 300, 6, 0, 38)
put(EA, 'term.19', pr + ''.join(arr(400 + 200 * math.cos(a), 300 + 200 * math.sin(a), 400 + 110 * math.cos(a), 300 + 110 * math.sin(a), '#7ab648', 3) for a in [k * math.pi / 3 + .5 for k in range(6)])
    + T(400, 530, 'strong force: holds the nucleus together', 't') + T(400, 565, 'it pulls inwards; the plus signs alone would push apart', 's') + title('A nucleus of protons'))
# 20 ladder drop / 21 energy levels
put(EA, 'term.21', ''.join(rect(200, 120 + i * 105, 400, 16, '#8a9bb5', 4) + T(160, 135 + i * 105, f'level {4-i}', 's', 'end') for i in range(4))
    + arr(400, 135, 400, 330, '#f6c744', 6).replace('stroke-width="6"', 'stroke-width="6"') + f'<path d="M430,260 q15,-20 30,0 q15,20 30,0 q15,-20 30,0" fill="none" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>'
    + T(560, 300, 'light given out', 's', 'start') + T(400, 570, 'energy level', 't') + circ(400, 330, 0, '#fff') + circ(400, 353, 0, '#fff') + title('A step down gives out light'))
# 22 electron cloud ball
put(EA, 'term.22', f'<circle cx="400" cy="300" r="215" fill="#cfe0f5"/>' + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="#5a8fd0" opacity=".18"/>' for r in (190, 160, 130, 100, 70, 45)) + circ(400, 300, 7, RED)
    + thin(400, 300, 580, 150, INK, 2) + T(590, 140, 'nucleus', 's', 'start') + T(400, 560, 'electron cloud', 't') + T(400, 50, 'Dark and thick near the middle, pale at the edge', 's'))
# 25 ion
put(EA, 'term.25', atom_orbits(300, 320, 150, 3, nuc(300, 320, 4, 4, 18), .6) + thin(90, 120, 150, 120, RED, 14) + thin(120, 90, 120, 150, RED, 14) + arr(470, 320, 700, 270, '#4aa3df', 3) + electron(730, 262, 16) + T(660, 370, 'electron leaves', 's')
    + T(300, 540, 'ion: an atom that lost an electron', 't') + title('Ion'))
# 26 radioactivity: plate & rock
rock = f'<path class="o" d="M-70,40 L-85,-10 L-45,-55 L15,-65 L70,-25 L80,35 L30,60Z" fill="#6b7280"/><path d="M-30,-20 l20,10 l-5,20 l-20,-5z" fill="#c8e04a" stroke="{INK}" stroke-width="2"/>'
put(EA, 'term.26', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + f'<rect class="o" x="80" y="410" width="260" height="60" fill="#bfc4d4"/>' + f'<rect x="130" y="422" width="110" height="36" fill="#1f2440" opacity=".9"/>'
    + T(210, 395, 'photographic plate: dark patch', 's') + g(rock, 590, 420, 1.1) + ''.join(thin(590 + 40 * math.cos(a), 400 + 40 * math.sin(a), 590 + 90 * math.cos(a), 400 + 90 * math.sin(a), '#e8b923', 4) for a in (-2.5, -2.0, -1.5, -1.0, -3.0))
    + T(330, 535, 'it was wrapped in black paper: the rays got through', 's') + T(590, 575, 'uranium rock', 's') + title('Radioactivity'))
# 27 half-life
def dots(x, y, n, ghost, r=14, cols=4):
    b = ''
    for i in range(n + ghost):
        cx, cy = x + (i % cols) * 34, y + (i // cols) * 34
        b += circ(cx, cy, r, RED) if i < n else f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="4 4"/>'
    return b
put(EA, 'term.27', dots(60, 200, 8, 0) + dots(330, 200, 4, 4) + dots(600, 200, 2, 6) + arr(235, 230, 300, 230) + arr(505, 230, 570, 230)
    + T(130, 370, '8 left', 't') + T(400, 370, '4 left', 't') + T(670, 370, '2 left', 't') + T(130, 320, 'start', 's') + T(400, 320, 'after 1 half-life', 's') + T(670, 320, 'after 2 half-lives', 's')
    + T(400, 520, 'half-life: time for half to change', 't') + title('Half and half again'))
# 28 radiation sign
sign = rect(-120, -120, 240, 240, '#f6d02f', 14) + ''.join(f'<path d="M0,0 L{60*math.sin(math.radians(a-30)):.0f},{-60*math.cos(math.radians(a-30)):.0f} A60,60 0 0 1 {60*math.sin(math.radians(a+30)):.0f},{-60*math.cos(math.radians(a+30)):.0f}Z" fill="{INK}" transform="scale(1.45)"/>' for a in (0, 120, 240)) + circ(0, 0, 16, INK)
put(EA, 'term.28', g(sign, 400, 280, 1.2) + T(400, 520, 'radiation warning sign', 't'), '#ffffff')
# 29 proton with quarks
put(EA, 'term.29', circ(400, 290, 190, '#f7b4a4') + circ(330, 330, 38, '#4aa3df') + circ(470, 330, 38, '#e8593b') + circ(400, 210, 38, '#e8593b')
    + T(400, 218, 'up', 's') + T(470, 338, 'up', 's') + T(330, 338, 'down', 's') + thin(485, 190, 620, 150, INK, 2).replace('485,190', '485,190') + T(640, 150, 'quark', 't', 'start') + T(400, 540, 'proton: 3 quarks inside', 't') + title('Inside a proton'))
# 31 bar magnet field
magnet = rect(-130, -28, 130, 56, RED, 4) + rect(0, -28, 130, 56, BLUE, 4) + T(-65, 8, 'N', 't') + T(65, 8, 'S', 't')
fl = ''
for k in (100, 180, 240):
    fl += f'<path d="M270,300 C180,{300-k} 620,{300-k} 530,300" fill="none" stroke="#555" stroke-width="3" stroke-dasharray="3 5"/><path d="M270,300 C180,{300+k} 620,{300+k} 530,300" fill="none" stroke="#555" stroke-width="3" stroke-dasharray="3 5"/>'
put(EA, 'term.31', f'<rect x="60" y="100" width="680" height="400" fill="#fff" stroke="{INK}" stroke-width="4"/>' + fl + g(magnet, 400, 300, 1) + T(400, 545, 'iron filings line up: the magnet\'s field', 's') + T(400, 570, '', 's') + T(400, 70, 'Magnetic field', 't'))
# 32 electron positron
put(EA, 'term.32', ball(150, 300, 36, '#4aa3df', '-') + ball(650, 300, 36, '#e8593b', '+') + arr(200, 300, 330, 300) + arr(600, 300, 470, 300)
    + ''.join(thin(400 + math.cos(a) * 30, 300 + math.sin(a) * 30, 400 + math.cos(a) * 85, 300 + math.sin(a) * 85, '#ffd23a', 6) for a in [k * math.pi / 6 for k in range(12)]) + circ(400, 300, 26, '#fff6e0')
    + T(150, 370, 'electron', 't') + T(650, 370, 'positron', 't') + T(400, 440, 'flash of light', 's') + title('Electron meets positron'))
# 33 positron electron + PET machine
pet = rect(-100, -70, 200, 140, '#d5dbe4', 20) + circ(0, 0, 40, '#2a3550') + T(0, 100, 'PET scanner', 's')
put(EA, 'term.33', ball(110, 250, 36, '#e8593b', '+') + ball(190, 250, 36, '#4aa3df', '-') + T(150, 330, 'positron and electron', 's') + g(pet, 560, 270, 1.3) + T(150, 370, 'same size, opposite charge', 's') + title('A pair'))
# 35 evidence: marbles & hidden shape
put(EA, 'term.35', rect(60, 150, 440, 300, '#d6a56c', 8) + f'<path d="M230,230 L370,230 L400,330 L330,400 L250,380Z" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="8 7"/>'
    + ''.join(circ(80 + 0, y, 11, '#4aa3df') for y in (200, 290, 380)) + arr(100, 200, 200, 200, INK, 2) + arr(100, 290, 235, 290, INK, 2) + arr(240, 290, 150, 360, INK, 2) + arr(100, 380, 250, 372, INK, 2) + arr(255, 372, 330, 450, INK, 2)
    + g(circ(0, 0, 55, '#cfeaf7') + thin(38, 38, 75, 75, INK, 12) , 640, 230, 1) + f'<path d="M610,215 L660,215 L670,250 L640,270 L610,255Z" fill="none" stroke="{INK}" stroke-width="3"/>' + T(640, 340, 'sketch of the shape', 's') + T(280, 490, 'hidden shape: the bounces are the evidence', 's') + title('Evidence'))
# 36 scatter
put(EA, 'term.36', circ(400, 300, 36, RED)
    + arr(60, 240, 360, 280, BLUE, 2) + arr(60, 300, 355, 300, BLUE, 2) + arr(60, 360, 360, 330, BLUE, 2)
    + arr(445, 270, 700, 150, BLUE, 2) + arr(442, 300, 720, 300, BLUE, 2) + arr(445, 335, 700, 460, BLUE, 2) + T(400, 400, 'target', 's').replace('y="400"', 'y="375"') + T(400, 560, 'scatter: the dots spread out after the hit', 's') + title('Scatter'))

# ---------- molecules L4 ----------
M = 'sci.the-very-small.molecules.L4'
def bond(x1, y1, x2, y2, w=10): return thin(x1, y1, x2, y2, INK, w)
def mol(x, y, r, f, letter=None):
    b = circ(x, y, r, f)
    if letter: b += T(x, y + r * .3, letter, 's' if r < 34 else 't').replace('class="s"', 'class="s"')
    return b
def h2o(cx, cy, s=1, labels=False, lettered=False):
    ox, oy = cx, cy; hx = 70 * s; hy = 52 * s
    b = bond(ox, oy, ox - hx, oy + hy) + bond(ox, oy, ox + hx, oy + hy) + circ(ox, oy, 38 * s, RED) + circ(ox - hx, oy + hy, 22 * s, '#fff') + circ(ox + hx, oy + hy, 22 * s, '#fff')
    if lettered: b += f'<text x="{ox}" y="{oy+10*s}" text-anchor="middle" style="font:700 {26*s:.0f}px sans-serif;fill:#fff">O</text>' + ''.join(f'<text x="{x}" y="{oy+hy+9*s:.0f}" text-anchor="middle" style="font:700 {20*s:.0f}px sans-serif;fill:#1f2440">H</text>' for x in (ox - hx, ox + hx))
    return b
put(M, 'term.0', circ(400, 300, 190, '#dcebfa') + f'<circle cx="400" cy="300" r="120" fill="#bcd8f2" opacity=".6"/>' + circ(400, 300, 22, '#6b7280') + thin(400, 300, 640, 130, INK, 2) + T(650, 130, 'nucleus', 't', 'start')
    + thin(300, 260, 130, 140, INK, 2) + T(40, 130, 'electrons', 't', 'start').replace('x="40"', 'x="120"') + T(400, 560, 'the faint cloud: electrons', 's') + title('Inside one atom'))
put(M, 'term.1', h2o(260, 230, 2, lettered=True) + drop(630, 330, 3.2) + T(260, 480, 'molecule', 't') + T(260, 430, 'oxygen (red) + 2 hydrogen (white)', 's') + T(630, 480, 'a drop of water', 's') + title('A water molecule'))
def TW(x, y, s_, size=30, col='#fff'): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {size}px sans-serif;fill:{col}">{s_}</text>'
boxes = ''
for i, (c, n, sy, tc) in enumerate((('#fff', 'hydrogen', 'H', INK), (RED, 'oxygen', 'O', '#fff'), ('#2a2a35', 'carbon', 'C', '#fff'), ('#4a6fd8', 'nitrogen', 'N', '#fff'))):
    x = 40 + i * 180; boxes += rect(x, 180, 160, 240, '#fff', 12) + circ(x + 80, 275, 46, c) + TW(x + 80, 287, sy, 34, tc) + T(x + 80, 375, n, 's')
put(M, 'term.2', boxes + T(400, 500, 'elements: each kind of atom', 't') + title('Four elements'))
put(M, 'term.3', drop(400, 290, 6) + TW(400, 345, 'H<tspan style="font-size:22px" dy="8">2</tspan><tspan dy="-8">O</tspan>', 40, INK) + T(160, 110, 'hydrogen: H', 's') + circ(160, 160, 28, '#fff') + TW(160, 171, 'H', 28, INK) + thin(190, 175, 300, 250, INK, 3)
    + T(640, 110, 'oxygen: O', 's') + circ(640, 160, 28, RED) + TW(640, 171, 'O', 28) + thin(610, 175, 500, 260, INK, 3) + T(400, 520, 'compound: different elements joined', 't'))
put(M, 'term.4', rect(150, 120, 500, 180, '#fff', 16) + TW(400, 250, 'H<tspan style="font-size:70px" dy="22">2</tspan><tspan dy="-22">O</tspan>', 120, INK) + f'<circle cx="398" cy="250" r="34" fill="none" stroke="{RED}" stroke-width="6"/>'
    + arr(560, 380, 450, 305, RED, 3) + T(570, 420, 'two hydrogens', 't') + drop(220, 430, 2.2) + T(400, 560, 'small number = how many atoms', 's'))
put(M, 'term.5', circ(400, 270, 110, '#fff') + TW(400, 305, 'H', 100, INK) + T(400, 450, 'hydrogen', 't') + ''.join(f'<path d="M{560+k*30},330 q-20,-20 0,-40 q20,-20 0,-40" fill="none" stroke="#9ab" stroke-width="5" stroke-linecap="round"/>' for k in (0, 1, 2)) + T(640, 400, 'a light gas', 's') + title('Hydrogen'))
put(M, 'term.6', circ(400, 290, 100, RED) + TW(400, 322, 'O', 90) + thin(320, 350, 250, 410, INK, 10) + thin(470, 350, 540, 410, INK, 10) + T(400, 500, 'oxygen: two bonds', 't') + title('Oxygen'))
def sticks(cx, cy, r, angs, L=70): return ''.join(thin(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), cx + (r + L) * math.cos(math.radians(a)), cy + (r + L) * math.sin(math.radians(a)), INK, 9) for a in angs)
put(M, 'term.7', sticks(250, 280, 80, (45, 135, 225, 315), 70) + circ(250, 280, 80, '#2a2a35') + TW(250, 305, 'C', 70) + T(250, 480, 'carbon: four bonds', 't')
    + f'<path class="o" d="M520,380 L560,330 L620,340 L650,390 L600,430 L540,420Z" fill="#2a2a35"/>' + T(585, 470, 'charcoal', 's') + f'<path class="o" d="M680,300 C640,270 630,340 660,380 C700,410 740,350 680,300" fill="#f2b81e"/>' + T(690, 440, 'mango', 's') + title('Carbon'))
put(M, 'term.8', sticks(250, 280, 70, (90, 210, 330), 60) + circ(250, 280, 70, '#4a6fd8') + TW(250, 305, 'N', 64) + T(250, 480, 'nitrogen: three bonds', 't')
    + bond(560, 305, 660, 305, 24) + circ(550, 305, 40, '#4a6fd8') + circ(670, 305, 40, '#4a6fd8') + T(610, 400, 'two joined N: air', 's') + title('Nitrogen'))
put(M, 'term.9', circ(400, 300, 150, '#dcebfa') + circ(400, 300, 20, RED) + f'<circle cx="400" cy="300" r="150" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + electron(506, 194, 14)
    + T(580, 150, 'electron', 't', 'start') + thin(520, 185, 575, 150, INK, 2) + T(400, 520, 'nucleus in the middle', 's') + title('An electron circles the nucleus'))
put(M, 'term.10', bond(300, 300, 500, 300, 30) + circ(280, 300, 80, RED) + circ(520, 300, 60, '#fff') + T(400, 455, 'bond', 't') + thin(400, 430, 400, 312, INK, 3) + title('A bond joins atoms'))
put(M, 'term.11', f'<ellipse cx="400" cy="300" rx="230" ry="125" fill="#bcd8f2" opacity=".8"/>' + circ(250, 300, 70, RED) + circ(550, 300, 70, '#fff') + electron(380, 285, 13) + electron(420, 315, 13)
    + T(400, 470, 'covalent bond: sharing electrons', 't') + T(400, 510, 'the two electrons belong to both atoms', 's') + title('Shared cloud'))
put(M, 'term.12', ''.join(thin(300, y, 520, y, INK, 8) for y in (292, 318)) + ''.join(thin(x0, y, x1, y, INK, 8) for y in (292, 318) for x0, x1 in ((165, 220),)) + circ(270, 305, 62, '#2a2a35') + TW(270, 325, 'C', 54) + circ(570, 305, 62, RED) + TW(570, 325, 'O', 54)
    + circ(110, 305, 62, RED) + TW(110, 325, 'O', 54) + T(400, 190, 'double bond: two sticks', 't') + arr(400, 205, 400, 275, INK, 2) + T(400, 460, 'carbon dioxide: O = C = O', 's'))
def plus(x, y, k=20, col=RED): return thin(x - k, y, x + k, y, col, 10) + thin(x, y - k, x, y + k, col, 10)
def minus(x, y, k=20, col=BLUE): return thin(x - k, y, x + k, y, col, 10)
put(M, 'term.13', circ(400, 290, 140, '#e9d9f0') + f'<path d="M400,150 A140,140 0 0 1 400,430 Z" fill="#9a6fc0"/>' + f'<circle cx="400" cy="290" r="140" fill="none" stroke="{INK}" stroke-width="4"/>'
    + plus(320, 290) + minus(480, 290, 20, '#fff') + T(320, 480, 'less dark', 's') + T(480, 480, 'darker', 's')
    + T(400, 550, 'electric charge: unequal sharing', 't') + title('One side more negative'))
put(M, 'term.14', h2o(400, 230, 2.4, lettered=True) + plus(232, 455) + plus(568, 455) + minus(400, 112) + T(400, 530, 'polar molecule: oxygen side negative, hydrogen side positive', 's') + title('Water is polar').replace('y="52"', 'y="40"'))
put(M, 'term.15', h2o(150, 190, 1.0, lettered=True) + h2o(580, 150, 1.0, lettered=True) + h2o(330, 400, 1.0, lettered=True)
    + dashed([(222, 244), (310, 365)], BLUE, 4) + dashed([(512, 202), (360, 368)], BLUE, 4) + T(380, 280, 'hydrogen bond', 's') + T(150, 300, 'water molecule', 's')
    + T(400, 560, 'dotted lines: hydrogen bonds between molecules', 's') + title('Water molecules cling'))
# 16 coin with dome
put(M, 'term.16', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + f'<ellipse class="o" cx="400" cy="460" rx="190" ry="26" fill="#d9a441"/>' + f'<path d="M240,455 C250,320 550,320 560,455 Z" fill="#8cc9ee" stroke="{INK}" stroke-width="4"/>'
    + ''.join(arr(x0, y0, x1, y1, INK, 3) for x0, y0, x1, y1 in ((250, 420, 290, 365), (560, 420, 515, 365), (310, 360, 370, 335), (490, 360, 430, 335))) + T(400, 150, 'The surface pulls inward', 't') + T(400, 195, 'like a stretched skin: surface tension', 's') + T(400, 555, 'a coin', 's') + title(''))
# 17 soap molecule
put(M, 'term.17', circ(230, 300, 60, '#e8593b') + wl(sine(290, 300, 280, 22, 100), '#6b4a3a', 10) + T(230, 410, 'head: loves water', 's') + T(430, 410, 'tail: loves oil', 's') + title('A soap molecule'), '#ffffff')
# 18 dense vs not dense
rr = random.Random(1)
def packed(x, y, n, spread):
    b = rect(x, y, 300, 300, '#fff', 8)
    pts = []
    for _ in range(2000):
        if len(pts) >= n: break
        px, py = x + 20 + rr.random() * 260, y + 20 + rr.random() * 260
        if all((px - a) ** 2 + (py - b2) ** 2 > spread ** 2 for a, b2 in pts): pts.append((px, py))
    return b + ''.join(circ(px, py, 12, BLUE) for px, py in pts)
put(M, 'term.18', packed(60, 140, 36, 31) + packed(440, 140, 9, 31) + T(210, 500, 'dense', 't') + T(590, 500, 'not dense', 't') + T(400, 570, 'same box, different number of balls', 's') + title('Density'))
# 20 ozone
put(M, 'term.20', ball(150, 270, 30, RED) + ball(230, 270, 30, RED) + bond(180, 270, 200, 270, 8) + T(190, 340, 'oxygen, O2', 's')
    + circ(480, 200, 34, RED) + circ(430, 250, 34, RED).replace('', '') + circ(560, 250, 34, RED) + bond(480, 200, 440, 240) + bond(480, 200, 550, 240) + T(495, 340, 'ozone, O3', 's')
    + f'<rect x="0" y="430" width="800" height="24" fill="#9fd3a0" opacity=".7"/>' + T(400, 425, 'thin ozone layer, high above', 's') + circ(400, 600, 100, '#4aa3df') + T(400, 585, 'Earth', 's') + title('Ozone and oxygen'))
# 21 UV
cols = ['#e8393b', '#f28c28', '#f6e044', '#58b848', '#3a9ae0', '#4a4ac8', '#8a4ac8']
put(M, 'term.21', ''.join(rect(60 + i * 60, 130, 60, 120, c, 0) for i, c in enumerate(cols)) + f'<rect x="480" y="130" width="140" height="120" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
    + T(250, 285, 'visible: red to violet', 's') + T(550, 285, 'ultraviolet: invisible', 's') + f'<rect x="0" y="350" width="800" height="30" fill="#9fd3a0" opacity=".8"/>' + T(400, 405, 'ozone layer absorbs most ultraviolet', 's')
    + arr(550, 300, 550, 345, '#8a4ac8', 3) + circ(400, 600, 110, '#4aa3df') + T(400, 540, 'Earth', 's') + title('Sunlight and ultraviolet'))
# 22 reaction
def h2(x, y): return bond(x - 18, y, x + 18, y, 10) + circ(x - 20, y, 20, '#fff') + circ(x + 20, y, 20, '#fff')
def o2(x, y): return bond(x - 22, y, x + 22, y, 10) + circ(x - 24, y, 26, RED) + circ(x + 24, y, 26, RED)
put(M, 'term.22', h2(110, 200) + h2(110, 320) + T(60, 200, '', 's') + o2(250, 260) + arr(340, 260, 450, 260, INK, 4) + h2o(540, 215, .75) + h2o(540, 390, .75) + T(110, 400, '2 hydrogen molecules', 's') + T(250, 345, '1 oxygen molecule', 's')
    + T(560, 500, '2 water molecules', 's') + T(400, 565, 'chemical reaction: atoms rejoin in a new way', 't') + title('Hydrogen + oxygen -> water').replace(' -> ', ' makes '))
# 23 isomers
def eth(cx, cy): return ''.join(circ(cx + dx, cy + dy, 22, c) for dx, dy, c in ((-60, 0, '#2a2a35'), (0, 0, '#2a2a35'), (60, 0, RED)))
put(M, 'term.23', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>'
    + bond(150, 300, 210, 300, 8) + bond(210, 300, 270, 300, 8) + circ(150, 300, 26, '#2a2a35') + circ(210, 300, 26, '#2a2a35') + circ(270, 300, 26, RED) + bond(270, 300, 320, 300, 8) + circ(325, 300, 17, '#fff')
    + bond(150, 300, 150, 250, 6) + circ(150, 245, 15, '#fff') + bond(210, 300, 210, 250, 6) + circ(210, 245, 15, '#fff') + bond(150, 300, 105, 330, 6) + circ(100, 335, 15, '#fff') + bond(210, 300, 210, 350, 6) + circ(210, 355, 15, '#fff') + bond(150, 300, 150, 350, 6) + circ(150, 355, 15, '#fff')
    + T(220, 440, 'ethanol', 't') + T(220, 395, '', 's')
    + circ(560, 300, 26, RED) + bond(560, 300, 510, 300, 8) + bond(560, 300, 610, 300, 8) + circ(500, 300, 26, '#2a2a35') + circ(620, 300, 26, '#2a2a35')
    + ''.join(bond(x, 300, x + dx, 300 + dy, 6) + circ(x + dx, 300 + dy + (6 if dy else 0), 15, '#fff') for x, dx, dy in ((500, -40, -45), (500, -10, 55), (500, -50, 30), (620, 40, -45), (620, 10, 55), (620, 55, 30)))
    + T(560, 440, 'dimethyl ether', 't') + T(400, 540, 'the same atoms, joined in a different order', 's').replace('class="s"', 'class="s"') + title('Isomers'))
put(M, 'term.25', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + h2o(400, 280, 2.0, lettered=True) + T(400, 520, '', 's')
    + T(180, 140, 'shows which atoms are joined', 's') + arr(240, 160, 300, 240, INK, 2) + T(620, 140, 'colour and motion: left out', 's') + T(400, 560, 'a model is a helpful picture, not the real thing', 's') + title('A ball-and-stick model'))
put(M, 'term.26', ''.join(thin(400 + 0, 270, 400 + dx, 270 + dy, INK, 10) for dx, dy in ((-100, 70), (100, 70), (-40, -110), (40, -110)) if False) + ''.join(bond(300, 280, 300 + dx, 280 + dy, 10) for dx, dy in ((-110, 60), (100, 70), (-40, -110), (70, -100)))
    + ''.join(circ(300 + dx, 280 + dy, 24, '#fff') for dx, dy in ((-110, 60), (100, 70), (-40, -110), (70, -100))) + circ(300, 280, 44, '#2a2a35') + TW(300, 293, 'C', 36)
    + f'<path class="o" d="M520,470 L720,470 L710,500 L530,500Z" fill="#8f8f98"/>' + f'<path d="M620,460 C590,420 640,400 620,350 C680,400 660,430 620,460Z" fill="#f28c28" stroke="{INK}" stroke-width="3"/>' + T(620, 540, 'gobar gas stove', 's') + T(300, 450, 'methane, CH4'.replace('CH4', 'CH4'), 't') + title('Methane: 1 carbon, 4 hydrogen'))
# 27 polymer
beads = ''
pts = [(60 + i * 24, 300 + 80 * math.sin(i / 3.2) * (1 if i < 20 else .6) + (i * 2 if i > 20 else 0)) for i in range(30)]
cl = ['#f28c28', '#4aa3df'][0]
put(M, 'term.27', wl(pts, INK, 6) + ''.join(circ(x, y, 17, '#f28c28') for x, y in pts) + T(400, 480, 'polymer: a long chain of repeating units', 't') + f'<path class="o" d="M630,120 L700,120 L710,230 L620,230Z" fill="#fff" opacity=".85"/>' + T(665, 270, 'polythene bag', 's') + title('A polymer'))
# 28 protein folded
prot = [(250 + 95 * math.cos(t) + 45 * math.cos(3 * t), 290 + 85 * math.sin(t) + 40 * math.sin(2 * t)) for t in [i * 0.33 for i in range(20)]]
rbc = f'<ellipse class="o" cx="620" cy="300" rx="85" ry="85" fill="#c0392b"/><ellipse cx="620" cy="300" rx="40" ry="40" fill="#a02a20"/>'
put(M, 'term.28', wl(prot, INK, 6) + ''.join(circ(x, y, 13, ['#f28c28', '#4aa3df', '#7ab648', '#e8593b'][i % 4]) for i, (x, y) in enumerate(prot)) + rbc + T(620, 440, 'red blood cell', 's') + T(250, 520, 'protein: haemoglobin', 't') + T(250, 470, 'a chain folded into a shape', 's') + title('A folded protein'))
# 29 amino acid
put(M, 'term.29', circ(200, 300, 40, '#f28c28') + thin(160, 300, 130, 300, INK, 7) + circ(122, 300, 10, '#fff') + thin(240, 300, 270, 300, INK, 7) + circ(278, 300, 10, '#fff') + T(200, 400, 'one amino acid', 's')
    + ''.join(circ(430 + i * 85, 300, 40, c) for i, c in enumerate(('#f28c28', '#4aa3df', '#7ab648'))) + ''.join(bond(470 + i * 85, 300, 475 + i * 85, 300, 8) for i in range(2)) + T(515, 400, 'joined into a chain', 's') + T(400, 520, 'amino acid: a bead with a hook on each side', 't').replace('class="t"', 'class="s"') + title('Amino acids'))
# 30 DNA double helix
dna = ''
for k in range(14):
    y = 100 + k * 32; ph = k * .6; x1 = 400 + 70 * math.sin(ph); x2 = 400 - 70 * math.sin(ph)
    dna += thin(x1, y, x2, y, ['#f28c28', '#4aa3df', '#7ab648', '#e8593b'][k % 4] if abs(math.cos(ph)) > .3 else '#bbb', 8)
dna = ''.join(thin(400 + 70 * math.sin(k * .9), 100 + k * 32, 400 - 70 * math.sin(k * .9), 100 + k * 32, ['#f28c28', '#4aa3df', '#7ab648', '#e8593b'][k % 4], 9) for k in range(14))
s1 = [(400 + 70 * math.sin(t * .6 / 32 * 32 / 32 * 1), 100 + t) for t in range(0, 417, 6)]
s1 = [(400 + 70 * math.sin((y - 100) / 32 * .9), y) for y in range(100, 520, 4)]
s2 = [(400 - 70 * math.sin((y - 100) / 32 * .9), y) for y in range(100, 520, 4)]
cell = f'<ellipse class="o" cx="640" cy="300" rx="110" ry="85" fill="#cfe9c9"/>' + circ(640, 300, 38, '#6b7fb8') + T(640, 440, 'a cell', 's')
put(M, 'term.30', dna + wl(s1, '#1f2440', 7) + wl(s2, '#8a4ac8', 7) + cell + T(400, 570, 'DNA: a twisted ladder in the cell', 't').replace('class="t"', 'class="s"') + title('DNA'))
# 31 collagen triple helix
ropes = ''
for c, col in enumerate(('#e8593b', '#f28c28', '#f6c744')):
    pts = [(80 + x, 300 + 40 * math.sin(x / 50 + c * 2.09)) for x in range(0, 460, 5)]
    ropes += wl(pts, INK, 18) + wl(pts, col, 10)
skin = rect(570, 190, 190, 70, '#f4c9a8', 8) + rect(570, 260, 190, 80, '#e8a88a', 8) + rect(600, 340, 130, 40, '#fff', 4) + T(665, 232, 'skin', 's') + T(665, 305, 'tissue', 's') + T(665, 368, 'tendon', 's')
put(M, 'term.31', ropes + skin + T(310, 440, 'collagen: three chains wound together', 't').replace('class="t"', 'class="s"') + title('Collagen'))
# 32 banana mango bag
bag = f'<path class="o" d="M130,150 L670,150 L690,520 L110,520Z" fill="#e8d4a8"/>'
banana = f'<path class="o" d="M230,380 C260,470 360,470 430,400 C380,440 290,430 260,360Z" fill="#f6d232"/>'
mango = f'<path class="o" d="M540,350 C500,310 480,400 530,450 C590,490 640,410 540,350Z" fill="#5fae4a"/>'
put(M, 'term.32', bag + banana + mango + ''.join(arr(400 + k * 15, 395 + k * 10, 480, 410 + k * 5, '#f28c28', 3) for k in (-1, 0)) + T(330, 335, 'ripe banana', 's') + T(560, 310, 'unripe mango', 's') + T(400, 100, 'ethylene: a gas from the banana', 's')
    + T(400, 570, 'it helps the mango ripen', 's') + title(''))
# 34 xray crystallography
spots = ''.join(circ(640 + dx, 300 + dy, 9, INK) for dx, dy in ((0, 0), (-50, 0), (50, 0), (0, -50), (0, 50), (-50, -50), (50, 50), (50, -50), (-50, 50), (-100, 0), (100, 0), (0, -100), (0, 100)))
put(M, 'term.34', rect(40, 250, 90, 100, '#8f8f98', 8) + T(85, 305, 'X-ray', 's').replace('class="s"', 'class="s"') + T(85, 375, 'source', 's') + arr(130, 300, 320, 300, '#8a4ac8', 5) + poly([(330, 270), (380, 255), (400, 300), (385, 345), (335, 335)], '#cfeaf7')
    + arr(405, 300, 560, 300, '#8a4ac8', 3) + rect(560, 170, 160, 260, '#1f2440', 6) + ''.join(circ(640 + dx, 300 + dy, 8, '#fff6e0') for dx, dy in ((0, 0), (-45, 0), (45, 0), (0, -50), (0, 50), (-45, -50), (45, 50), (45, -50), (-45, 50))).replace('class="o"', '')
    + T(365, 400, 'crystal', 's') + T(640, 465, 'spots on a screen', 's') + T(400, 540, 'X-ray crystallography', 't') + title(''))
# 35 clock parts
parts = ''
for i, (c, r) in enumerate((('#cfd3dc', 38), ('#cfd3dc', 28), ('#f6d232', 34), ('#cfd3dc', 22), ('#e8593b', 26))):
    parts += circ(120 + i * 135, 400, r, c) + ''.join(thin(120 + i * 135 + math.cos(a) * r * .5, 400 + math.sin(a) * r * .5, 120 + i * 135 + math.cos(a) * r * .9, 400 + math.sin(a) * r * .9, INK, 3) for a in [k * 1.05 for k in range(6)])
put(M, 'term.35', parts + circ(400, 190, 90, '#fff') + TW(400, 225, '?', 100, RED)
    + T(400, 520, 'parts', 't') + T(400, 565, 'take it apart to see how it works', 's') + title('Understanding by looking at parts'))
# 36 drop vs river
put(M, 'term.36', h2o(150, 270, 1.2, lettered=True) + T(150, 420, 'one molecule: not wet', 's') + f'<path class="o" d="M300,250 C400,200 520,320 780,260 L780,400 C520,460 400,340 300,400Z" fill="#8cc9ee"/>' + T(540, 450, 'many molecules: wet', 's') + T(400, 540, 'wetness only appears when many gather', 's') + title('Wetness'))
# 37 heavy hydrogen
def glass(x, col, n, seed):
    rr = random.Random(seed)
    return f'<path class="o" d="M{x-90},200 L{x-75},430 L{x+75},430 L{x+90},200Z" fill="#dff1fb"/>' + ''.join(circ(x + rr.randint(-62, 62), rr.randint(250, 405), 9, col) for _ in range(n))
put(M, 'term.37', glass(200, '#ffffff', 12, 1) + glass(600, '#8f8f98', 12, 2) + T(200, 480, 'ordinary hydrogen', 's') + T(600, 480, 'heavy hydrogen', 's')
    + arr(260, 300, 540, 300, INK, 3) + arr(540, 340, 260, 340, INK, 3) + T(400, 280, 'swap places', 's') + T(400, 560, 'atoms of hydrogen trade places all the time', 's') + title('Two kinds of hydrogen in water'))
# 38 vibration
put(M, 'term.38', h2o(250, 250, 1.8, lettered=True) + ''.join(arr(250 + dx - 0, 250 + dy, 250 + dx + 0, 250 + dy, INK, 2) for dx, dy in ()) + ''.join(thin(x - 30, y, x + 30, y, '#e8a010', 5) + thin(x - 30, y, x - 20, y - 8, '#e8a010', 5) + thin(x + 30, y, x + 20, y - 8, '#e8a010', 5) for x, y in ((140, 330), (360, 330)))
    + ''.join(f'<path d="M{590+k*35},400 q-24,-24 0,-48 q24,-24 0,-48 q-24,-24 0,-48" fill="none" stroke="#9ab" stroke-width="7" stroke-linecap="round"/>' for k in (0, 1, 2)) + T(620, 480, 'steam', 's') + T(250, 480, 'every atom keeps moving to and fro', 's').replace('x="250"', 'x="260"') + title('Vibration'))
# 39 drop on a coin, pressure
put(M, 'term.39', f'<rect x="0" y="470" width="800" height="130" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + f'<ellipse class="o" cx="400" cy="460" rx="130" ry="20" fill="#d9a441"/>' + f'<path d="M300,455 C310,360 490,360 500,455Z" fill="#8cc9ee" stroke="{INK}" stroke-width="4"/>'
    + ''.join(arr(x0, y0, x1, y1, '#e8593b', 4) for x0, y0, x1, y1 in ((130, 300, 270, 380), (400, 140, 400, 335), (670, 300, 530, 380), (200, 180, 310, 350), (600, 180, 490, 350), (110, 420, 285, 440), (690, 420, 515, 440))) + T(400, 130, 'air presses in from all sides', 's') + T(400, 560, 'the drop stays rounded', 's') + title(''))
# 40 quantum cloud
rr = random.Random(21)
put(M, 'term.40', f'<ellipse cx="400" cy="300" rx="290" ry="170" fill="#cfe0f5" opacity=".7"/><ellipse cx="400" cy="300" rx="200" ry="110" fill="#9ec3ea" opacity=".6"/>' + ''.join(circ(x, y, 14, '#6b7280') for x, y in ((310, 300), (400, 270), (480, 320), (420, 340)))
    + T(400, 520, 'quantum: the electrons are a shared cloud', 't').replace('class="t"', 'class="s"') + title('Cloud around several nuclei'), '#ffffff')
# 41 hydrogen flame
put(M, 'term.41', f'<path class="o" d="M300,460 C240,380 340,340 320,250 C390,310 400,380 370,420 C400,400 440,430 390,460Z" fill="#9ad0f5"/>' + f'<path d="M320,460 C290,420 340,400 330,350 C370,390 360,420 350,445Z" fill="#fff" opacity=".8"/>'
    + ''.join(arr(300 + 90 * math.cos(a), 360 + 90 * math.sin(a), 300 + 160 * math.cos(a), 360 + 160 * math.sin(a), '#f28c28', 3) for a in (-1.2, -.6, 0, .6, 3.8, 4.4, 3.2)) + tumbler(600, 330, 90, 130, .7) + T(600, 500, 'water: the result', 's') + T(300, 540, 'energy given out: light and heat', 't').replace('class="t"', 'class="s"') + title('Hydrogen burning'))

# ---------- light wave or packet L4 ----------
LW = 'sci.the-very-small.light-wave-or-packet.L4'
feather = ''.join(f'<path d="M{-60+k*3},{-120+abs(k)*4} Q{-70-k*4},0 {-40+k*2},{110}" fill="none" stroke="#2a8a8a" stroke-width="5" opacity=".7"/>' for k in range(-8, 9, 2))
feather = f'<path class="o" d="M0,-150 C90,-110 100,60 0,150 C-100,60 -90,-110 0,-150Z" fill="#2a8aa8"/>' + circ(0, -10, 40, '#1f4aa0') + f'<ellipse cx="0" cy="-10" rx="22" ry="30" fill="#2a8a5a"/><ellipse cx="0" cy="-10" rx="8" ry="14" fill="#e8c14a"/>' + thin(0, 150, 0, 200, '#6b4a3a', 7)
put(LW, 'term.29', f'<ellipse class="o" cx="190" cy="430" rx="130" ry="46" fill="#e8b012"/>' + f'<path d="M110,420 C150,330 230,330 270,420Z" fill="#f6c734" stroke="{INK}" stroke-width="4"/>' + g(feather, 600, 300, 1.05, 0)
    + ''.join(arr(190 + k * 26, 330, 190 + k * 40, 220, '#f6c744', 3) for k in (-1, 0, 1)) + ''.join(arr(600 + k * 30, 128, 600 + k * 52, 82, BLUE, 3) for k in (-2, 0, 2))
    + T(190, 520, 'pigment', 't') + T(190, 555, 'chemical colour', 's') + T(600, 520, 'structure', 't') + T(600, 555, 'tiny layers bend the light', 's') + title('Two ways to make colour'))
# ---------- solids-liquids-gases L4 kit ----------
SL = 'sci.states.solids-liquids-gases.L4'
pack_ = rect(60, 150, 120, 190, '#fff', 8) + T(120, 215, 'corn', 's') + T(120, 245, 'flour', 's') + f'<rect x="75" y="165" width="90" height="30" fill="#f6d232"/>'
bowl = f'<path class="o" d="M290,190 L520,190 C510,300 440,330 405,330 C370,330 300,300 290,190Z" fill="#c9ced8"/>' + f'<ellipse cx="405" cy="190" rx="115" ry="18" fill="#e9f1f5" stroke="{INK}" stroke-width="4"/>'
jug = f'<path class="o" d="M620,170 L700,170 L690,330 L630,330Z" fill="#dff1fb"/><path d="M628,230 L692,230 L689,328 L631,328Z" fill="#8cc9ee"/><path class="o n" d="M700,200 q40,10 0,60"/>'
spoon = f'<ellipse class="o" cx="150" cy="450" rx="36" ry="22" fill="#c9ced8"/>' + thin(180, 450, 360, 450, INK, 9) + thin(180, 450, 360, 450, '#c9ced8', 4)
news = rect(420, 385, 160, 150, '#ebe5d3', 3) + ''.join(thin(435, 405 + i * 18, 565, 405 + i * 18, '#8f8f98', 3) for i in range(7)) + T(500, 430, '', 's')
cloth = f'<path class="o" d="M620,400 L760,395 L750,530 L615,520 Q640,460 620,400Z" fill="#7bbcd8"/>'
put(SL, 'flow.e2', pack_ + bowl + jug + spoon + news + cloth + T(120, 390, 'cornflour', 's').replace('y="390"', 'y="375"') + T(405, 375, 'steel bowl', 's') + T(660, 375, 'water', 's').replace('y="375"', 'y="368"') + T(200, 505, 'spoon', 's') + T(500, 560, 'newspaper', 's') + T(690, 560, 'cloth', 's')
    + title('What you need'))

# ---------- nucleus L4 (night-sky style) ----------
NU = 'sci.the-very-small.nucleus.L4'
CR = '#fff6e0'
def N(x, y, s_, c='d', a='middle'): return T(x, y, s_, c, a)
def nthin(x1, y1, x2, y2, w=2): return thin(x1, y1, x2, y2, CR, w)
def glow(x, y, r, col='#ffd98a'): return f'<circle cx="{x}" cy="{y}" r="{r*1.7}" fill="{col}" opacity=".18"/><circle cx="{x}" cy="{y}" r="{r*1.35}" fill="{col}" opacity=".25"/>'
def pball(x, y, r=40): return ball(x, y, r, RED, '+')
def nball(x, y, r=40): return circ(x, y, r, '#8fb8e8')
put(NU, 'term.0', circ(400, 300, 230, '#6f8fd0') + circ(400, 300, 190, '#8aa8e0').replace('class="o"', 'opacity=".5"') + circ(400, 300, 5, '#16224a') + nthin(405, 300, 560, 150) + N(570, 140, 'nucleus', 'd', 'start') + N(400, 585, 'a tiny dense dot in a mostly empty atom', 'e'), NIGHT)
put(NU, 'term.1', circ(400, 300, 220, '#8aa8e0').replace('class="o"', 'opacity=".55"') + circ(400, 300, 4, '#16224a') + nthin(404, 300, 590, 200) + N(600, 190, 'nucleus', 'd', 'start') + N(400, 90, 'atom', 'd') + f'<path d="M180,300 L620,300" stroke="{CR}" stroke-width="2" stroke-dasharray="4 8" opacity="0"/>' + N(400, 570, 'the dot is far smaller than the cloud', 'e'), NIGHT)
put(NU, 'term.2', glow(400, 280, 80) + pball(400, 280, 80) + N(400, 470, 'proton', 'd') + N(400, 540, 'positive charge', 'e'), NIGHT)
put(NU, 'term.3', nball(300, 290, 80) + circ(560, 290, 80, '#16224a').replace('class="o"', 'class="o" opacity=".55"') + ball(560, 290, 80, RED, '+').replace('<circle', '<circle opacity=".45"', 1) + N(300, 450, 'neutron', 'd') + N(560, 450, 'proton (faint)', 'e') + N(400, 540, 'same size, no charge', 'e'), NIGHT)
put(NU, 'term.4', nuc(400, 300, 4, 4, 22) + f'<ellipse cx="400" cy="300" rx="250" ry="150" fill="none" stroke="{CR}" stroke-width="3" stroke-dasharray="8 8"/>' + electron(400 + 250 * math.cos(-.6), 300 + 150 * math.sin(-.6), 9).replace('class="o"', 'class="o"')
    + nthin(500, 230, 600, 140) + N(610, 135, 'electron', 'd', 'start') + N(400, 490, 'electron: far smaller than the nucleus', 'e') + N(400, 540, '', 'e'), NIGHT)
def tile(x, y, art, name): return rect(x, y, 170, 250, '#f1f0e6', 12) + art + T(x + 85, y + 225, name, 's')
put(NU, 'term.5', tile(25, 170, f'<path class="o" d="M60,90 L110,60 L150,95 L140,150 L80,160Z" fill="#2a2a35" transform="translate(25,170)"/>', 'carbon')
    + tile(215, 170, ''.join(circ(300 + dx, 280 + dy, r, '#cfe0f5') for dx, dy, r in ((0, 0, 30), (30, 10, 24), (-30, 14, 22), (8, -22, 22))), 'oxygen')
    + tile(405, 170, f'<path class="o" d="M60,150 L90,95 L140,95 L160,150Z" fill="#f2c230" transform="translate(405,170)"/>', 'gold')
    + tile(595, 170, f'<path class="o" d="M70,150 L55,100 L100,70 L150,90 L160,140Z" fill="#555a66" transform="translate(595,170)"/><rect x="665" y="255" width="20" height="10" fill="#c8e04a" opacity=".8"/>', 'uranium')
    + title('Four elements', 'd'), NIGHT)
put(NU, 'term.6', nuc(210, 270, 6, 6, 24) + nuc(590, 270, 6, 8, 24) + N(210, 430, 'carbon-12', 'd') + N(210, 470, '6 + 6', 'e') + N(590, 430, 'carbon-14', 'd') + N(590, 470, '6 + 8', 'e')
    + ball(120, 540, 14, RED, '+') + N(145, 548, 'proton', 'e', 'start') + circ(300, 540, 14, '#8fb8e8') + N(325, 548, 'neutron', 'e', 'start') + title('Protons and neutrons', 'd'), NIGHT)
put(NU, 'term.7', nuc(400, 280, 5, 5, 34) + f'<circle cx="400" cy="280" r="185" fill="none" stroke="#8fe0b0" stroke-width="5"/>' + N(400, 500, 'stable', 'd') + N(400, 545, 'it stays as it is', 'e'), NIGHT)
sparks = ''.join(thin(150 * math.cos(a), 150 * math.sin(a), 190 * math.cos(a), 190 * math.sin(a), '#ffe14a', 5) for a in [k * .9 + .3 for k in range(7)])
wob = f'<path d="M0,-150 C70,-160 120,-110 135,-50 C160,10 120,80 60,115 C0,140 -70,120 -115,70 C-145,20 -130,-50 -95,-95 C-65,-135 -30,-145 0,-150Z" fill="none" stroke="#ff9a5a" stroke-width="5"/>'
put(NU, 'term.8', f'<g opacity=".45">' + nuc(150, 280, 5, 5, 34) + '</g>' + g(nuc(0, 0, 5, 5, 34) + wob + sparks, 580, 280, 1.15) + N(150, 500, 'calm, stable (faint)', 'e') + N(580, 520, 'unstable', 'd') + N(400, 565, 'it wobbles and may give out radiation', 'e'), NIGHT)
rayw = wl(sine(480, 300, 230, 22, 46), '#ffe14a', 7)
put(NU, 'term.9', nuc(250, 300, 5, 5, 28) + rayw + arr(712, 300, 760, 300, CR, 4) + N(600, 380, 'radiation', 'd') + title('A nucleus gives out radiation', 'd'), NIGHT)
rays = ''.join(arr(400 + 70 * math.cos(a), 300 + 70 * math.sin(a), 400 + 200 * math.cos(a), 300 + 200 * math.sin(a), c, 4) for a, c in zip([k * 1.05 for k in range(6)], (CR, '#f6c744', '#7ab648', '#f28c28', '#4aa3df', '#e8593b')))
put(NU, 'term.10', glow(400, 300, 45) + circ(400, 300, 45, '#ffe9a0') + rays + sunr(90, 100, 28, 10) + f'<path class="o" d="M640,470 L720,470 L700,540 L660,540Z" fill="#555a66"/><path d="M670,470 L690,470 L720,420 L640,420Z" fill="#c8e04a" opacity=".6"/>' + N(680, 580, 'torch', 'e') + N(90, 160, 'Sun', 'e') + N(400, 520, 'radiation: energy spreading out', 'd'), NIGHT)
put(NU, 'term.11', nuc(160, 300, 5, 5, 30) + nuc(380, 300, 2, 2, 14) + arr(430, 300, 520, 300, CR, 4) + rect(560, 200, 18, 200, '#f1f0e6', 3) + N(570, 440, 'paper', 'e') + N(380, 360, 'alpha particle', 'd').replace('x="380"', 'x="400"') + N(400, 520, 'stopped by a sheet of paper', 'e'), NIGHT)
put(NU, 'term.12', nuc(160, 300, 5, 5, 30) + electron(380, 300, 9) + arr(400, 300, 520, 300, CR, 4) + rect(570, 200, 18, 200, '#c9ced8', 3) + N(580, 440, 'aluminium', 'e') + N(400, 360, 'beta particle', 'd') + N(400, 520, 'stopped by thin aluminium', 'e'), NIGHT)
# 14 chain
def boxc(x, y, w, h, art, lab): return rect(x, y, w, h, '#f1f0e6', 8) + art + T(x + w / 2, y + h - 12, lab, 's')
put(NU, 'term.14', boxc(30, 200, 150, 170, f'<path class="o" d="M60,150 L50,110 L90,85 L135,100 L145,140Z" fill="#555a66" transform="translate(0,140)"/>', 'uranium')
    + N(300, 290, '...', 'd') + arr(205, 285, 255, 285, CR, 3) + arr(345, 285, 395, 285, CR, 3) + arr(445, 285, 495, 285, CR, 3)
    + boxc(500, 200, 150, 170, f'<rect class="o" x="530" y="255" width="90" height="26" fill="#9aa0ad" rx="4"/>', 'lead') + N(420, 285, '...', 'd').replace('x="420"', 'x="420"') + title('Many small steps', 'd') + N(400, 480, 'each step is a change in the nucleus', 'e'), NIGHT)
# 15 half-life graph
put(NU, 'term.15', arr(150, 470, 150, 90, INK, 3) + arr(150, 470, 740, 470, INK, 3) + wl([(150 + t * 6, 470 - 340 * .5 ** (t / 30)) for t in range(0, 91)], RED, 6)
    + dashed([(150, 300), (330, 300), (330, 470)], INK, 3) + dashed([(150, 385), (510, 385), (510, 470)], INK, 3)
    + T(110, 305, 'half', 's', 'end') + T(110, 390, 'quarter', 's', 'end') + T(110, 140, 'all', 's', 'end') + T(330, 500, 'one half-life', 's') + T(510, 500, 'two half-lives', 's')
    + T(445, 555, 'time', 's') + T(60, 280, 'amount left', 's').replace('x="60"', 'x="70"').replace('y="280"', 'y="75"') + title('Half and half again'), '#fffbe9')
# 16 paper square coin-toss
put(NU, 'term.16', f'<rect x="0" y="440" width="800" height="160" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + g(rect(-50, -50, 100, 100, '#fff', 4) + f'<rect x="-50" y="-50" width="100" height="14" fill="{RED}"/>', 200, 380, 1, 20)
    + rect(430, 200, 260, 150, '#fff', 6) + f'<rect x="430" y="200" width="130" height="150" fill="#f6c744" opacity=".8"/>' + thin(560, 200, 560, 350, INK, 4) + T(560, 400, '1 out of 2', 't') + T(200, 500, 'square lands: red side up?', 's') + T(560, 440, '', 's') + title('A chance of one half'))
# 21 dial gauge
dial = circ(0, 0, 130, '#fff') + ''.join(thin(110 * math.sin(math.radians(a)), -110 * math.cos(math.radians(a)), 126 * math.sin(math.radians(a)), -126 * math.cos(math.radians(a)), INK, 4) for a in range(-120, 121, 30))
dial += f'<path d="M{100*math.sin(math.radians(-60)):.0f},{-100*math.cos(math.radians(-60)):.0f} A100,100 0 0 1 {100*math.sin(math.radians(-20)):.0f},{-100*math.cos(math.radians(-20)):.0f}" fill="none" stroke="#7ab648" stroke-width="14"/>'
dial += thin(0, 0, 70 * math.sin(math.radians(-45)), -70 * math.cos(math.radians(-45)), RED, 6) + circ(0, 0, 10, INK) + TW(0, 70, 'mSv', 28, INK)
put(NU, 'term.21', rect(380, 400, 40, 120, '#8f8f98', 4) + rect(320, 500, 160, 24, '#8f8f98', 4) + g(dial, 400, 290, 1.25) + T(400, 565, 'millisievert: a measure of radiation dose', 't').replace('class="t"', 'class="s"') + title('Measuring dose'))
# 22 ray knocks electron out
put(NU, 'term.22', circ(430, 300, 110, '#dcebfa') + circ(430, 300, 14, '#555a66') + arr(60, 180, 360, 270, '#e8593b', 5) + N(160, 200, '', 's') + electron(430 + 200 * .8, 300 - 120 * .8 - 20, 13) + arr(520, 260, 650, 200, BLUE, 3)
    + T(190, 160, 'ray', 't') + T(640, 170, 'electron knocked out', 's') + T(400, 520, 'a fast ray can pull an electron out of an atom', 's') + title('Ionising radiation'))
out[NU + '__term.22'] = out[NU + '__term.22'].replace('<text class="s" x="160" y="200"', '<text style="display:none" x="160" y="200"')
# 23 broken DNA
dna2 = ''
for k in range(11):
    y = 80 + k * 42; x1 = 400 + 80 * math.sin(k * .8); x2 = 400 - 80 * math.sin(k * .8)
    if k == 5: dna2 += thin(x1, y, x1 - (x1 - x2) * .4, y, '#f28c28', 9) + thin(x2, y, x2 + (x1 - x2) * .4, y, '#4aa3df', 9)
    else: dna2 += thin(x1, y, x2, y, ['#f28c28', '#4aa3df', '#7ab648', '#e8593b'][k % 4], 9)
sa = [(400 + 80 * math.sin((y - 80) / 42 * .8), y) for y in range(80, 500, 4)]
sb = [(400 - 80 * math.sin((y - 80) / 42 * .8), y) for y in range(80, 500, 4)]
put(NU, 'term.23', dna2 + wl(sa, '#fff6e0', 7) + wl(sb, '#c9b8ff', 7) + arr(620, 300, 520, 290, CR, 4) + N(660, 335, 'break', 'd') + N(210, 300, 'DNA', 'd') + title('A damaged DNA rung', 'd'), NIGHT)
# 24 cell
put(NU, 'term.24', f'<ellipse class="o" cx="400" cy="300" rx="280" ry="200" fill="#bfe5b5" style="stroke:#3a8a3a;stroke-width:6"/>' + circ(400, 300, 70, '#4a5a9a') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="#f6c744" stroke="{INK}" stroke-width="3" transform="rotate({r} {x} {y})"/>' for x, y, r in ((250, 220, 20), (560, 380, -25), (270, 390, 60), (540, 210, -40)))
    + thin(500, 190, 640, 110, INK, 2) + T(660, 105, 'cell', 't', 'start').replace('x="660"', 'x="645"') + thin(450, 330, 640, 450, INK, 2) + T(650, 470, 'nucleus', 't', 'start').replace('x="650"', 'x="645"'), '#fff6e0')
# 26 charcoal and dial
dial2 = circ(0, 0, 90, '#fff') + ''.join(thin(75 * math.sin(math.radians(a)), -75 * math.cos(math.radians(a)), 86 * math.sin(math.radians(a)), -86 * math.cos(math.radians(a)), INK, 3) for a in range(-120, 121, 30)) + thin(0, 0, 55 * math.sin(math.radians(-100)), -55 * math.cos(math.radians(-100)), RED, 5) + circ(0, 0, 8, INK)
put(NU, 'term.26', f'<path d="M0,500 L800,500 L800,600 L0,600Z" fill="#d6a56c" stroke="{INK}" stroke-width="4"/>' + f'<path d="M30,500 L110,380 L290,380 L360,500" fill="none" stroke="#8a6a4a" stroke-width="5" stroke-dasharray="10 8"/>' + T(190, 355, 'Keezhadi (trench)', 's')
    + f'<ellipse class="o" cx="190" cy="470" rx="110" ry="24" fill="#e9f1f5"/>' + f'<path class="o" d="M130,460 L160,420 L215,425 L240,460Z" fill="#2a2a35"/>' + T(190, 540, 'charcoal', 's') + g(dial2, 560, 300, 1.2) + T(560, 450, 'carbon-14 left: low', 's') + T(560, 480, 'the needle sits low', 's')
    + title('Dating charcoal with carbon-14'))
# 27 energy from nucleus
heat = ''.join(wl(sine(0, 0, 200, 10, 40), '#ff9a5a' if k % 2 else '#f6c744', 5).replace('<polyline', f'<polyline transform="translate(400 300) rotate({a}) translate(60 0)"') for k, a in enumerate(range(0, 360, 45)))
put(NU, 'term.27', glow(400, 300, 40, '#ffb06a') + heat + circ(400, 300, 38, '#ffe9a0') + tumbler(700, 90, 70, 70, .7) + f'<path d="M690,80 q-14,-20 0,-36 M710,80 q-14,-20 0,-36" fill="none" stroke="{CR}" stroke-width="4"/>' + N(400, 545, 'energy: heat spreading from the nucleus', 'd') + N(700, 190, 'steam', 'e'), NIGHT)
# 28 one balance: whole heavier than the pieces
put(NU, 'term.28', thin(400, 200, 400, 480, CR, 8) + rect(330, 480, 140, 20, '#8f8f98', 4) + circ(400, 200, 10, CR) + thin(160, 240, 640, 160, CR, 8)
    + thin(160, 240, 110, 340, CR, 3) + thin(160, 240, 210, 340, CR, 3) + thin(640, 160, 590, 260, CR, 3) + thin(640, 160, 690, 260, CR, 3)
    + rect(95, 340, 130, 14, '#c9ced8', 5) + rect(575, 260, 130, 14, '#c9ced8', 5)
    + circ(160, 295, 44, '#f28c28') + circ(615, 235, 24, '#f28c28') + circ(668, 237, 21, '#f28c28') + N(160, 400, 'whole', 'd') + N(640, 330, 'pieces', 'd')
    + N(400, 555, 'the whole weighs a little more than the pieces', 'e') + title('Mass before and after', 'd'), NIGHT)
# 29 fission steps
def dropnuc(cx, cy): return circ(cx, cy, 60, '#f28c28') + ''.join(circ(cx + dx, cy + dy, 12, c) for dx, dy, c in ((-20, -15, RED), (15, -20, '#8fb8e8'), (0, 8, RED), (-25, 20, '#8fb8e8'), (25, 15, RED)))
dumb = f'<path class="o" d="M100,0 C60,-60 20,-60 12,-18 L-12,-18 C-20,-60 -60,-60 -100,0 C-60,60 -20,60 -12,18 L12,18 C20,60 60,60 100,0Z" fill="#f28c28" transform="translate(0,0)"/>'
dumb = f'<path class="o" d="M-90,0 C-90,-50 -30,-50 -14,-14 C-8,-8 8,-8 14,-14 C30,-50 90,-50 90,0 C90,50 30,50 14,14 C8,8 -8,8 -14,14 C-30,50 -90,50 -90,0Z" fill="#f28c28"/>'
put(NU, 'term.29', dropnuc(130, 280) + arr(210, 280, 260, 280, CR, 3) + g(dumb, 400, 280, 1) + arr(520, 280, 560, 280, CR, 3) + circ(640, 190, 38, '#f28c28') + circ(710, 380, 38, '#f28c28') + arr(665, 262, 652, 232, CR, 3) + arr(685, 305, 698, 335, CR, 3)
    + N(130, 400, 'nucleus', 'e') + N(400, 400, 'stretches', 'e') + N(690, 480, 'splits in two', 'e') + N(400, 90, 'fission', 'd') + N(400, 560, 'one nucleus splits into two smaller ones', 'e'), NIGHT)
# 30 chain reaction
def nd(x, y, r=26): return circ(x, y, r, '#f28c28')
def nrn(x, y): return circ(x, y, 7, CR)
put(NU, 'term.30', nd(100, 300) + ''.join(arr(135, 300, 255, 300 + dy, CR, 2) for dy in (-100, 100)) + nd(300, 200) + nd(300, 400) + ''.join(arr(335, 200 + 0, 470, 200 + dy, CR, 2) for dy in (-60, 60)) + ''.join(arr(335, 400, 470, 400 + dy, CR, 2) for dy in (-60, 60))
    + ''.join(nd(520, y) for y in (140, 260, 340, 460)) + ''.join(nrn(x, y) for x, y in ((190, 250), (190, 350), (400, 170), (400, 230), (400, 370), (400, 430))) + N(100, 360, 'one', 'e') + N(520, 530, 'four', 'e') + N(400, 80, 'chain reaction', 'd')
    + N(400, 575, 'each split frees neutrons that split more nuclei', 'e'), NIGHT)
# 31 reactor
put(NU, 'term.31', rect(0, 480, 800, 120, '#6fb3d8', 0) + f'<path class="o" d="M120,480 L120,330 C120,230 340,230 340,330 L340,480Z" fill="#e0e0e0"/>' + rect(120, 330, 220, 150, '#e0e0e0', 0).replace('rx="0"', 'rx="0"')
    + f'<path class="o" d="M470,480 C490,400 500,330 490,200 L620,200 C610,330 620,400 640,480Z" fill="#c9ced8"/>' + ''.join(f'<ellipse cx="{555+dx}" cy="{y}" rx="{r}" ry="{r*.7}" fill="#fff" opacity=".9"/>' for dx, y, r in ((0, 160, 45), (-25, 110, 38), (30, 70, 40), (-10, 30, 34)))
    + T(230, 410, 'reactor', 't') + T(555, 560, '', 's') + T(400, 575, 'a lake or sea nearby gives cooling water', 's') + title('A nuclear power station'), '#e8f3fa')
# 33 turbine
blades = ''.join(g(rect(-8, -85, 16, 85, '#c9ced8', 3), 330, 300, 1, a) for a in range(0, 360, 45))
put(NU, 'term.33', ''.join(arr(60, 240 + k * 30, 200, 270 + k * 15, '#9ab', 3) for k in range(0, 3)) + thin(330, 300, 600, 300, '#555', 14) + blades + circ(330, 300, 22, '#8f8f98') + rect(600, 230, 150, 140, '#7ab648', 10) + T(675, 308, 'generator', 's')
    + T(330, 430, 'turbine', 't') + T(130, 340, 'steam', 's') + title('Steam turns the turbine'), CREAM)
# 34 repository
put(NU, 'term.34', ''.join(rect(0, 100 + i * 70, 800, 70, c, 0) for i, c in enumerate(('#b9a98a', '#a89a80', '#8f8f98', '#7a7a85', '#6a6a75', '#5a5a65', '#4a4a55'))) + rect(330, 100, 120, 470, '#2a2a35', 0).replace('class="o"', 'opacity=".8"')
    + rect(350, 130, 80, 90, '#9aa0ad', 6) + circ(390, 175, 18, '#c8e04a').replace('class="o"', 'class="o"') + f'<rect x="360" y="190" width="60" height="10" fill="{INK}"/>' + thin(390, 100, 390, 130, INK, 4) + N(570, 210, 'used fuel in a steel drum', 'e') + nthin(420, 190, 470, 200)
    + rect(240, 520, 320, 40, '#2a2a35', 0) + arr(700, 150, 700, 550, CR, 4) + N(700, 130, 'depth', 'd') + N(160, 540, 'long tunnel', 'e') + title('Deep underground', 'd'), NIGHT)
# 35 fusion
put(NU, 'term.35', ''.join(circ(x, y, 30, '#fff6e0') + T(x, y + 8, 'H', 's') for x, y in ((90, 170), (90, 280), (200, 220), (200, 330))).replace('class="o"', 'class="o"') + ''.join(arr(x + 40, y, 440, 260, CR, 3) for x, y in ((90, 170), (90, 280), (200, 220), (200, 330)))
    + glow(560, 260, 50) + circ(560, 260, 72, '#ffc933') + T(560, 270, 'He', 't') + sunr(730, 90, 24, 8) + N(150, 420, 'hydrogen', 'd') + N(560, 380, 'helium', 'd') + N(440, 200, 'flash', 'e') + N(400, 540, 'four hydrogen nuclei join to make helium', 'e') + title('Fusion', 'd'), NIGHT)
# 37 pitchblende
put(NU, 'term.37', f'<ellipse class="o" cx="400" cy="420" rx="260" ry="50" fill="#a9a9a9"/>' + f'<path class="o" d="M230,400 L260,310 L340,260 L450,270 L540,330 L560,400 L460,430 L300,435Z" fill="#33353d"/>'
    + f'<path d="M330,350 L380,330 L420,360 L395,385 L345,382Z" fill="#c8e04a" opacity=".85"/>' + f'<path d="M440,320 L480,330 L470,355Z" fill="#c8e04a" opacity=".7"/>'
    + g(rect(-6, -70, 12, 70, '#8a5a2b', 3) + rect(-18, -92, 36, 26, '#9aa0ad', 4), 650, 470, 1, 25) + g(rect(-6, -70, 8, 70, '#c9ced8', 2) + poly([(-6, -70), (2, -70), (-2, -88)], '#c9ced8'), 590, 480, 1, -20)
    + T(400, 215, 'pitchblende ore', 't') + T(400, 520, 'uranium inside', 's').replace('y="520"', 'y="525"') + title(''))
# 39 small chance
rr = random.Random(33)
cl2 = ''.join(circ(400 + d * math.cos(a), 300 + d * math.sin(a), 3, '#8fb8e8').replace('class="o"', 'opacity=".8"') for d, a in ((abs(rr.gauss(0, 55)), rr.uniform(0, 6.28)) for _ in range(160)))
put(NU, 'term.39', f'<circle cx="400" cy="300" r="150" fill="#8aa8e0" opacity=".25"/>' + cl2 + circ(400, 300, 6, '#16224a') + circ(640, 300, 6, '#8fb8e8') + dashed([(400, 300), (640, 300)], CR, 2) + N(400, 440, 'nucleus', 'e') + N(640, 340, 'one dot far outside', 'e') + N(400, 520, 'a small chance', 'd') + title('Where the particle might be', 'd'), NIGHT)
# 40 EM wave
put(NU, 'term.40', wl(sine(40, 300, 720, 80, 360), '#ffe14a', 6) + ''.join(arr(40 + x, 300, 40 + x, 300 - 80 * math.sin(2 * math.pi * x / 360) if False else 220, BLUE, 4) for x in ()) + arr(130, 300, 130, 210, BLUE, 4) + arr(130, 300, 130, 390, BLUE, 4) + arr(490, 300, 490, 210, BLUE, 4) + arr(490, 300, 490, 390, BLUE, 4)
    + circ(310, 300, 10, RED) + circ(670, 300, 10, RED) + N(130, 180, 'electric: up and down', 'e').replace('x="130"', 'x="170"') + N(310, 450, 'magnetic: in and out', 'e').replace('x="310"', 'x="330"') + N(400, 90, 'wave', 'd') + N(400, 545, 'a light wave: electric and magnetic parts', 'e'), NIGHT)
put(NU, 'term.41', ''.join(arr(400 + 255 * math.cos(a), 300 + 255 * math.sin(a), 400 + 150 * math.cos(a), 300 + 150 * math.sin(a), '#e8593b', 7) for a in [k * math.pi / 5 for k in range(10)]) + glow(400, 300, 100, '#ffb06a') + circ(400, 300, 100, '#f28c28') + sunr(110, 100, 30, 10) + N(110, 160, 'Sun', 'e') + N(400, 575, 'pressure squeezes it', 'd'), NIGHT)
# flow.e1 flat-lay
sq = ''.join(rect(60 + (i % 8) * 24, 150 + (i // 8) * 24, 20, 20, '#fff', 2).replace('stroke-width', 'stroke-width') for i in range(64))
pencil = g(rect(-110, -9, 190, 18, '#f6c744', 3) + poly([(80, -9), (115, 0), (80, 9)], '#f4c9a8') + poly([(105, -3), (115, 0), (105, 3)], '#2a2a35') + rect(-125, -9, 18, 18, '#e8a0b0', 3), 200, 470, 1, -10)
scissors = g(circ(-32, 30, 20, '#e8593b') + circ(32, 30, 20, '#e8593b') + circ(-32, 30, 9, '#fff6e0') + circ(32, 30, 9, '#fff6e0') + thin(-26, 14, 36, -80, '#9aa0ad', 10) + thin(26, 14, -36, -80, '#9aa0ad', 10), 520, 480, 1, 5)
put(NU, 'flow.e1', title('What you need') + rect(40, 130, 230, 230, '#d9d2c0', 6) + sq + T(155, 385, '64 paper squares', 's')
    + rect(310, 150, 120, 120, '#fff', 3) + circ(370, 210, 24, RED) + T(370, 300, 'marked square', 's')
    + rect(470, 130, 290, 170, '#c9a36c', 8) + rect(480, 140, 270, 150, '#d8b684', 4) + T(615, 330, 'shoebox lid or flat box', 's')
    + pencil + T(190, 540, 'pencil', 's') + scissors + T(520, 560, 'scissors', 's') + rect(620, 400, 150, 100, '#8fa0b4', 8) + rect(630, 410, 130, 80, '#aebbcb', 4) + T(695, 535, 'tray', 's'), CREAM)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

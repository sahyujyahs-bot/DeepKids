"""Code-drawn diagrams for Science units: other worlds L5, solar system L5, stars and galaxies L5, the Sun L5.
python3 app/build/drawings_py/l45_h123.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, NIGHT, PURPLE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#1f2440', '#9b59b6'
OW, SS, SG, SU = 'sci.sky.other-worlds.L5', 'sci.sky.solar-system.L5', 'sci.sky.stars-and-galaxies.L5', 'sci.sky.the-sun.L5'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def ring(cx, cy, r, col=INK, w=3, dash=''): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def arc(cx, cy, r, d0, d1, mk=True):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40, seed=173):
    return ''.join(f'<circle cx="{(k*seed)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def earth(x, y, r):
    return circ(x, y, r, BLUE) + f'<path d="M{x-r*.5},{y-r*.4} q{r*.5},{-r*.3} {r*.7},{r*.1} q{-r*.1},{r*.5} {-r*.5},{r*.5} q{-r*.4},{-r*.1} {-r*.2},{-r*.6}z M{x+r*.2},{y+r*.3} q{r*.4},{-r*.1} {r*.45},{r*.2} q{-r*.2},{r*.35} {-r*.45},{r*.1}z" fill="{GREEN}" stroke="{INK}" stroke-width="2.5"/>' + ring(x, y, r, INK, 4)
def moon(x, y, r): return circ(x, y, r, '#d9d9d9') + dot(x - r * .3, y - r * .2, r * .18, '#b0b0b0') + dot(x + r * .3, y + r * .3, r * .22, '#b0b0b0')
def redball(x, y, r, f='#d9543a'): return circ(x, y, r, f) + dot(x - r * .3, y - r * .3, r * .18, '#e98a6e')
def glow(x, y, r, col='#ffd84a'): return circ(x, y, r * 1.5, '#fff0b0').replace('class="o"', 'class="n"') + circ(x, y, r * 1.25, '#ffe27a').replace('class="o"', 'class="n"') + circ(x, y, r, col)
def sparkle(x, y, r, col='#fff6e0'): return f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r}z" fill="{col}"/>'
def atom(x, y, s=1, nuc='#e8593b', neutron=False, ne=1, minus=False, nr=14):
    b = ring(x, y, 70 * s, GREY, 2) + circ(x, y, nr * s, nuc)
    if neutron: b += circ(x + 14 * s, y + 6 * s, 14 * s, '#b0b0b8')
    for k in range(ne):
        ex, ey = pol(x, y, 70 * s, 50 + k * 180)
        b += circ(ex, ey, 9 * s, BLUE) + (T(ex, ey + 9, '-', 't') if minus else '')
    return b
def balance(x, y, tilt=0):
    b = path(f'M{x-50},{y+170} L{x+50},{y+170} L{x},{y} Z', '#c9ced8') + thin(x - 170, y + tilt, x + 170, y - tilt, INK, 8)
    for sx, sy in ((x - 170, y + tilt), (x + 170, y - tilt)):
        b += thin(sx, sy, sx - 55, sy + 85) + thin(sx, sy, sx + 55, sy + 85) + path(f'M{sx-65},{sy+85} L{sx+65},{sy+85} Q{sx},{sy+125} {sx-65},{sy+85}Z', STEEL)
    return b + circ(x, y, 10, YEL)
def axes(x, y, w, h): return f'<polyline points="{x},{y-h} {x},{y} {x+w},{y}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
def spectrum(x, y, w, h):
    cols = ('#e8302b', '#f28c28', '#f6e03a', '#4cb04a', '#3a8fdf', '#4b3fb0', '#8a3fc0')
    return ''.join(f'<rect x="{x+i*w/7:.0f}" y="{y}" width="{w/7+1:.0f}" height="{h}" fill="{c}"/>' for i, c in enumerate(cols)) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/>'
def cut_sphere(x, y, r, layers):
    b = circ(x, y, r, layers[0][1])
    for rr, f in layers[1:]: b += circ(x, y, r * rr, f)
    return b
def factory(x, y):
    return rect(x, y, 140, 90, '#b05a3a', 4) + rect(x + 100, y - 90, 28, 95, '#8a4a30', 2) + ''.join(rect(x + 14 + i * 36, y + 20, 22, 26, '#ffd84a', 2) for i in range(3))
def cloudshape(x, y, s=1, f='#e4e4ea'):
    return g(f'<path class="o" d="M-70,25 Q-95,25 -90,0 Q-85,-25 -55,-20 Q-50,-55 -10,-50 Q25,-70 45,-35 Q85,-40 85,-5 Q95,25 60,25 Z" fill="{f}"/>', x, y, s)
def pot(x, y, s=1, water=True):
    return g(f'<path class="o" d="M-60,-40 L60,-40 L55,40 Q0,55 -55,40Z" fill="{STEEL}"/>' + ('<path d="M-52,-18 L52,-18 L50,34 Q0,48 -50,34Z" fill="#8cc9ee" stroke="#1f2440" stroke-width="3"/>' if water else '') + '<line class="o" x1="-80" y1="-30" x2="-60" y2="-30"/><line class="o" x1="60" y1="-30" x2="80" y2="-30"/>', x, y, s)
def thermo(x, y, h, lvl, col=RED):
    return rect(x - 9, y - h, 18, h, '#fff', 8) + circ(x, y + 6, 17, col) + rect(x - 4, y - h * lvl, 8, h * lvl, col, 2, 'style="stroke-width:0"')
def rocket(x, y, s=1, rot=0):
    return g(f'<path class="o" d="M0,-70 Q28,-35 22,40 L-22,40 Q-28,-35 0,-70Z" fill="#fff"/><path class="o" d="M-22,15 L-45,50 L-22,40Z M22,15 L45,50 L22,40Z" fill="{RED}"/><circle class="o" cx="0" cy="-15" r="10" fill="{SKY}"/><path class="o" d="M-14,40 L0,85 L14,40Z" fill="#ffb347"/>', x, y, s, rot)
def cycle(cx, cy, r, labels=None):
    return ''.join(arc(cx, cy, r, d + 12, d + 78) for d in (0, 90, 180, 270))
def magnet(x, y, s=1):
    return g(rect(-90, -26, 90, 52, RED, 4) + rect(0, -26, 90, 52, BLUE, 4) + T(-45, 9, 'N', 't') + T(45, 9, 'S', 't'), x, y, s)
def field(x, y):
    b = ''
    for h in (60, 110, 160):
        for sg in (-1, 1): b += f'<path d="M{x-95},{y+sg*10} C{x-95-h*1.5},{y+sg*h*1.1} {x+95+h*1.5},{y+sg*h*1.1} {x+95},{y+sg*10}" fill="none" stroke="{GREY}" stroke-width="3"/>'
    return b
def fusion4(x, y):
    b = ''.join(circ(x - 230 + (k % 2) * 40, y - 55 + (k // 2) * 80, 22, '#ff9a6a') for k in range(4)) + arrow(x - 150, y, x - 70, y)
    return b + glow(x + 20, y, 40, '#ffb347') + circ(x + 20, y, 40, '#f28c28') + ''.join(thin(x + 20 + math.cos(a) * 62, y + math.sin(a) * 62, x + 20 + math.cos(a) * 90, y + math.sin(a) * 90, '#f2a516', 5) for a in [k * math.pi / 4 + .4 for k in range(8)])

def arrowc(x1, y1, x2, y2, col='#ffd84a', w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - math.cos(a) * 16, y2 - math.sin(a) * 16
    return thin(x1, y1, hx, hy, col, w) + f'<polygon points="{x2},{y2} {hx + math.sin(a) * 12:.0f},{hy - math.cos(a) * 12:.0f} {hx - math.sin(a) * 12:.0f},{hy + math.cos(a) * 12:.0f}" fill="{col}"/>'

# ---------- Other worlds ----------
def space(uid, key, body, n=40): put(uid, key, stars(n) + body, NIGHT)
put(OW, 'term.0', ''.join(ring(400, 300, r, GREY, 3) for r in (105, 170, 235)) + sun(400, 300, 40) + circ(505, 300, 14, '#c9a27a') + circ(300, 190, 20, SKY) + circ(630, 380, 26, RED) + T(400, 560, 'planets go round the Sun', 's'))
space(OW, 'term.1', glow(330, 300, 60, '#fff3b8') + circ(520, 270, 10, '#6b6b78') + T(330, 400, 'star', 's') + T(520, 320, 'planet', 's') + T(400, 540, 'dim dot beside a bright star', 's'))
put(OW, 'term.2', circ(400, 330, 205, SKY) + circ(400, 330, 175, '#e8b27a') + dot(340, 290, 30, '#d19a62') + dot(450, 380, 40, '#d19a62') + T(400, 70, 'air: a thin layer', 's') + arrow(400, 85, 400, 118))
put(OW, 'term.3', circ(400, 290, 170, '#ff8a8a') + dot(330, 230, 25, '#ffc4c4') + thin(400, 460, 400, 540, INK, 4) + ''.join(arrow(400 + math.cos(a) * 60, 290 + math.sin(a) * 60, 400 + math.cos(a) * 128, 290 + math.sin(a) * 128) for a in [k * math.pi / 3 + .3 for k in range(6)]) + T(400, 580, 'gas pushes out on every side', 's'))
put(OW, 'term.4', spectrum(300, 230, 380, 140) + '<rect x="110" y="230" width="190" height="140" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="10 8"/>' + T(205, 310, 'infrared', 't') + T(205, 345, 'cannot see', 's') + T(330, 205, 'red', 's') + T(650, 205, 'violet', 's'))
put(OW, 'term.5', '<polygon class="o" points="100,200 700,470 100,470" fill="#c9b17a"/>' + circ(145, 168, 30, RED) + circ(660, 440, 30, RED).replace('class="o"', 'class="o" opacity=".5"') + arrow(210, 170, 500, 315).replace('class="o"', 'class="o" style="stroke-dasharray:10 8"') + T(300, 120, 'top: stored energy', 's') + T(580, 520, 'bottom: moving', 's'))
put(OW, 'term.6', '<rect x="0" y="195" width="800" height="90" fill="#dff0fa"/>' + rect(-10, 480, 820, 130, BROWN, 0) + sun(110, 80, 34) + arrow(150, 125, 235, 470).replace('class="o"', 'class="o" style="stroke:#f2a516;stroke-width:7"') + arrow(420, 470, 420, 50).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:7"') + arrow(580, 470, 580, 295).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:7"') + curve('M580,285 Q650,330 640,465').replace('class="o n"', 'class="o n" style="stroke:#e8593b;stroke-width:7"') + T(290, 150, 'sunlight in', 's') + T(520, 120, 'infrared out', 's') + T(690, 230, 'air', 's') + T(690, 380, 'some sent back', 's') + T(400, 545, 'ground', 's'))
put(OW, 'term.7', cloudshape(400, 160, 1.6) + rect(-10, 480, 820, 130, BROWN, 0) + ''.join(arrow(x, 250, x, 460).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:7"') for x in (250, 400, 550)) + T(400, 560, 'heat goes back to the ground', 's'))
put(OW, 'term.8', factory(150, 380) + cloudshape(285, 230, .6) + cloudshape(420, 160, .9) + cloudshape(580, 100, 1.1) + rect(-10, 470, 820, 140, '#8fbf5a', 0) + T(400, 565, 'gas cloud from a chimney', 's'))
put(OW, 'term.9', pot(400, 430, 2.2) + '<path d="M250,300 Q400,170 550,300" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="8 8"/>' + ''.join(dot(320 + (k * 53) % 170, 230 + (k * 37) % 55, 6, '#8fb8d8') for k in range(10)) + T(400, 130, 'invisible gas above the pot', 's'))
put(OW, 'term.10', '<path class="o" d="M350,100 L450,100 L450,230 L600,470 Q620,520 570,520 L230,520 Q180,520 200,470 L350,230Z" fill="#e8f4fb"/>' + '<path d="M255,420 L545,420 L585,480 Q590,500 565,500 L235,500 Q210,500 215,480Z" fill="#cfe8a8" stroke="#1f2440" stroke-width="3"/>' + rect(335, 80, 130, 24, STEEL, 6) + rect(300, 300, 200, 80, '#fff', 8) + T(400, 350, 'methane', 't'))
put(OW, 'term.12', cycle(400, 300, 170) + T(400, 310, 'again and again', 's'))
put(OW, 'term.14', '<ellipse class="o" cx="400" cy="470" rx="260" ry="55" fill="#8cc9ee"/>' + ''.join(wl([(x0 + 22 * math.sin(i / 25 + k), 400 - i) for i in range(0, 260, 8)], '#b8c4d0', 6) for k, x0 in enumerate((280, 400, 520))) + T(400, 575, 'steam rises from a puddle', 's'))
put(OW, 'term.15', atom(400, 300, 2.4, minus=True) + T(400, 285, '+', 't') + T(400, 560, 'hydrogen: 1 proton, 1 electron', 's') + T(400, 90, 'hydrogen atom', 't'))
put(OW, 'term.16', atom(210, 300, 1.6) + atom(590, 300, 1.6, neutron=True) + T(210, 480, 'hydrogen', 's') + T(590, 480, 'heavy hydrogen', 's') + T(590, 520, 'an extra neutron', 's') + T(400, 90, 'same atom, one heavier', 't'))
put(OW, 'term.17', ''.join(circ(400 + dx, 300 + dy, 52, c) for dx, dy, c in ((-52, -90, '#ff9a6a'), (52, -90, SKY), (-104, 0, SKY), (0, 0, '#ff9a6a'), (104, 0, '#ff9a6a'), (-52, 90, '#ff9a6a'), (52, 90, SKY))) + T(400, 570, 'balls joined into a cluster', 's'))
put(OW, 'term.20', pot(400, 330, 3) + thermo(560, 350, 220, .6) + T(640, 440, 'temperature', 's') + T(400, 80, 'how hot the water is', 't'))
space(OW, 'term.22', glow(120, 300, 70) + ''.join(dot(230 + (k * 61) % 520, 160 + (k * 83) % 280, 6, '#ffe27a') for k in range(34)) + T(500, 130, 'a stream of tiny charged dots', 's') + T(500, 500, 'from the Sun', 's'))
put(OW, 'term.23', ''.join(circ(x, y, 34, '#ffd0a8') + T(x, y + 9, '+', 't') for x, y in ((200, 220), (400, 330), (600, 220), (260, 440), (560, 450))) + T(400, 90, 'charged particles', 't'))
put(OW, 'term.24', field(400, 300) + magnet(400, 300, 1) + T(400, 560, 'curved lines of the magnet', 's'))
put(OW, 'term.25', cut_sphere(400, 300, 230, ((1, BROWN), (.85, '#e8b27a'), (.55, '#ffb347'), (.3, '#fff0a0'))) + T(400, 310, 'core', 's') + T(400, 570, 'a glowing middle', 's'))
put(OW, 'term.26', circ(400, 300, 230, '#6fae4f') + circ(400, 300, 215, '#e8b27a') + circ(400, 300, 130, '#ffb347') + circ(400, 300, 60, '#fff0a0') + arrow(660, 120, 590, 175) + T(660, 100, 'crust', 't') + T(400, 570, 'the thin outer layer', 's'))
put(OW, 'term.27', stars(30) + ''.join(f'<line x1="{x}" y1="{90 + 40 * math.sin(x / 70)}" x2="{x}" y2="{240 + 50 * math.sin(x / 55)}" stroke="{"#5fe08a" if x % 18 else "#e86a8a"}" stroke-width="9" opacity=".55" stroke-linecap="round"/>' for x in range(30, 780, 14)) + '<path class="o" d="M-10,420 Q200,380 400,420 T810,410 L810,610 L-10,610Z" fill="#f4f8ff"/>' + T(400, 540, 'green lights over snow', 's'), NIGHT)
put(OW, 'term.28', circ(400, 300, 200, '#fff') + ''.join(thin(*pol(400, 300, 170, a), *pol(400, 300, 190, a), INK, 4) for a in range(-120, 121, 30)) + thin(400, 300, *pol(400, 300, 150, 40), RED, 10) + circ(400, 300, 16, INK) + T(400, 480, 'a dial', 's'))
put(OW, 'term.29', circ(400, 880, 520, BLUE) + '<ellipse cx="400" cy="560" rx="200" ry="20" fill="#7ab648"/>'.replace('<ellipse', '<ellipse class="n"') + rocket(400, 270, 1.6) + arrow(400, 150, 400, 40).replace('class="o"', 'class="o" style="stroke:#e8593b"') + T(600, 300, 'leaves the Earth', 's'))
put(OW, 'term.30', rect(-10, 500, 820, 120, '#8fbf5a', 0) + circ(400, 150, 40, RED) + arrow(400, 230, 400, 405) + circ(400, 460, 40, RED).replace('class="o"', 'class="o" opacity=".4"') + T(520, 340, 'falls down', 's'))
put(OW, 'term.31', '<path class="o" d="M110,470 L160,250 L300,200 L420,260 L440,470Z" fill="#6b6b78"/><path class="o" d="M520,470 L545,400 L610,385 L660,430 L670,470Z" fill="#c9c9d3"/>' + rect(-10, 470, 820, 140, '#c9b17a', 0) + T(270, 540, 'heavy', 't') + T(595, 540, 'light', 't'))
put(OW, 'term.32', '<polygon class="o" points="420,600 420,180 800,180 800,600" fill="#b9936a"/>' + ''.join(thin(420, 190 + k * 80, 800, 190 + k * 80, '#8a6a46', 3) for k in range(1, 5)) + ''.join(thin(x, y, x - 12, y + 40, BLUE, 5) for x in range(60, 400, 55) for y in (80, 190, 300)) + T(220, 550, 'rain on a cliff', 's'))
put(OW, 'term.36', circ(400, 300, 200, '#fff') + '<path d="M400,100 A200,200 0 0 0 400,500Z" fill="#bfe3f5"/><path d="M400,100 A200,200 0 0 1 400,500Z" fill="#f4a08f"/>' + ring(400, 300, 200, INK, 5) + thin(400, 300, *pol(400, 300, 160, 55), INK, 9) + circ(400, 300, 14, INK) + T(280, 560, 'cold', 't') + T(520, 560, 'hot', 't'))
put(OW, 'term.37', circ(400, 270, 160, '#bfe3f5') + dot(340, 210, 25, '#e8f6fd') + thin(400, 430, 400, 530, INK, 4) + T(400, 295, 'O2', 't') + T(400, 580, 'oxygen', 't'))
put(OW, 'term.38', rect(120, 160, 560, 300, '#9ad2ee', 30) + ''.join(el(190 + (k * 97) % 430, 220 + (k * 61) % 200, 22, 15, GREEN, (k * 40) % 90) for k in range(10)) + T(400, 520, 'tiny green cells in water', 's'))
put(OW, 'term.45', wl([(60 + i, 300 - 90 * math.sin(i / 60)) for i in range(0, 681, 5)], BLUE, 7) + thin(154, 400, 531, 400, INK, 4) + thin(154, 385, 154, 415) + thin(531, 385, 531, 415) + T(342, 450, 'one wave', 's'))
put(OW, 'term.46', spectrum(100, 200, 600, 180) + T(150, 170, 'red', 't') + T(650, 170, 'violet', 't') + T(400, 440, 'a band of colours', 's'))
space(OW, 'term.47', glow(400, 300, 70, '#e0452b') + T(400, 440, 'small red star', 't') + T(400, 490, 'cooler and dimmer than the Sun', 's'))
put(OW, 'term.51', wl([(60 + i, 200 - 60 * math.sin(i / 60)) for i in range(0, 681, 5)], RED, 7) + wl([(60 + i, 440 - 60 * math.sin(i / 14)) for i in range(0, 681, 3)], PURPLE, 6) + T(400, 300, 'long wave', 't') + T(400, 540, 'short wave', 't'))
put(OW, 'term.56', ring(400, 300, 200, GREY, 4) + sun(400, 300, 50) + circ(570, 160, 24, BLUE) + T(400, 570, 'one planet on its path round the Sun', 's'))
put(OW, 'term.58', circ(220, 300, 130, '#fff') + thin(220, 300, 220, 215, INK, 8) + thin(220, 300, 280, 330, INK, 8) + ''.join(thin(*pol(220, 300, 108, a * 30), *pol(220, 300, 122, a * 30)) for a in range(12)) + rect(430, 160, 270, 280, '#fff', 12) + rect(430, 160, 270, 70, RED, 12) + ''.join(thin(460 + c * 40, 270 + r * 50, 480 + c * 40, 270 + r * 50, GREY, 6) for c in range(6) for r in range(3)) + T(215, 500, 'clock', 't') + T(565, 500, 'calendar', 't'))
put(OW, 'term.60', sun(400, 300, 120) + T(400, 560, 'the Sun sends out light', 's'))
put(OW, 'term.61', '<path class="o" d="M80,470 L130,330 L220,300 L270,360 L260,470Z" fill="#8a8a96"/>' + '<path class="o" d="M330,260 L470,260 L455,470 L345,470Z" fill="#e8f6fd"/><path d="M337,330 L463,330 L455,470 L345,470Z" fill="#8cc9ee" stroke="#1f2440" stroke-width="3"/>' + circ(620, 330, 90, '#ffb3c6') + thin(620, 420, 620, 500, INK, 4) + T(170, 530, 'stone', 's') + T(400, 530, 'water', 's') + T(620, 540, 'air', 's'))
# 6-8: pots, Earth and Mars, loop, graph, lander
def steampot(x, lab, temp, lid=False):
    b = pot(x, 400, 1.3) + ''.join(wl([(x - 40 + k * 40 + 10 * math.sin(i / 12), 330 - i) for i in range(0, 90, 6)], '#b8c4d0', 5) for k in range(3))
    if lid: b += rect(x - 85, 345, 170, 22, STEEL, 6)
    return b + T(x, 500, lab, 's') + T(x, 550, temp, 't')
put(OW, 'expl.6', title('Same water, different boiling') + steampot(150, 'seaside, open', '100&#176;C') + steampot(400, 'high mountain, open', '88&#176;C') + steampot(650, 'pressure cooker', '120&#176;C', True))
def cutball(x, y, r, layers, name):
    return cut_sphere(x, y, r, layers) + T(x, y + r + 40, name, 't')
put(OW, 'expl.9', title('A big churning core, a small one') + cutball(210, 300, 170, ((1, '#6fae4f'), (.9, '#a9794a'), (.62, '#ff9f45'), (.42, '#fff0a0')), 'Earth') + T(210, 306, 'big core', 's') + cutball(600, 300, 110, ((1, '#d9543a'), (.88, '#a9594a'), (.5, '#8a5a50')), 'Mars') + T(600, 306, 'small core', 's'))
put(OW, 'expl.13', title('Carbon dioxide in the air') + circ(110, 125, 38, '#f4e3a0') + T(110, 190, 'Venus', 's') + earth(400, 125, 38) + T(400, 190, 'Earth', 's') + redball(690, 125, 28) + T(690, 190, 'Mars', 's') + axes(110, 540, 580, 290) + wl([(110 + i * 6, 505 - 8 * (i / 96) - 150 * max(0, (i - 55) / 41) ** 2) for i in range(0, 97)], RED, 7) + T(100, 500, '280', 's', 'end') + T(100, 360, '420', 's', 'end') + T(110, 575, '1750', 's') + T(690, 575, 'today', 's') + dashed([(110, 355), (690, 355)], GREY, 2) + dashed([(110, 505), (690, 505)], GREY, 2))
tri = ((400, 170, 'hotter sea'), (610, 420, 'more water vapour'), (190, 420, 'more heat trapped'))
put(OW, 'expl.3', title('A runaway loop') + ''.join(rect(x - 100, y - 32, 200, 64, '#ffe9b8', 12) + T(x, y + 8, s) for x, y, s in tri) + arrow(470, 215, 560, 370) + arrow(500, 440, 300, 440) + arrow(150, 370, 260, 205)
    + ''.join(circ(x, y, 18, '#fff') + T(x, y + 7, 'H') for x, y in ((590, 120), (660, 90), (720, 140))) + T(630, 215, 'hydrogen drifts to space', 's'))
put(OW, 'expl.2', '<rect width="800" height="600" fill="#f6c26a"/>' + rect(-10, 440, 820, 170, '#b8693a', 0) + ''.join(el(x, 470 + (x % 40), 38, 16, '#8a4a2a') for x in (90, 300, 600, 700)) + rect(300, 330, 140, 60, STEEL, 12) + rect(330, 300, 80, 36, '#e0c050', 8) + ''.join(thin(x0, 390, x1, 450, INK, 8) for x0, x1 in ((310, 270), (430, 470))) + thin(370, 300, 370, 250, INK, 5) + thermo(650, 400, 220, .95) + T(650, 470, '465&#176;C', 't') + T(400, 100, 'Venus: a lander on the ground', 't'))

# ---------- shared pictures for the Sun and the stars ----------
def mass_balance(uid, key):
    put(uid, key, balance(400, 150, 40) + circ(230, 205, 70, '#d9a05a') + circ(570, 160, 36, '#8a8a96') + T(230, 520, 'large', 't') + T(570, 520, 'small', 't') + T(400, 575, 'the heavier side goes down', 's'))
def block_stack(uid, key):
    put(uid, key, ''.join(rect(330, 540 - (i + 1) * 9, 140, 9, ORG if i % 2 else '#f6a24a', 1, 'style="stroke-width:1.5"') for i in range(50)) + T(500, 300, '1,000 blocks', 't', 'start') + T(500, 340, 'each block is a million', 's', 'start') + T(500, 380, 'together: a billion', 's', 'start'))
def hr_graph(uid, key, bands):
    b = axes(130, 510, 580, 400) + T(420, 560, 'hotter  (left)       cooler  (right)', 's') + g(T(0, 0, 'brighter (top)   dimmer (bottom)', 's'), 70, 310, 1, -90)
    jit = lambda k, m: ((k * 37) % 21 - 10) * m / 10
    if 'band' in bands: b += ''.join(circ(190 + k * 26 + jit(k, 6), 140 + k * 17 + jit(k + 3, 12), 9, c) for k, c in zip(range(20), (BLUE, BLUE, SKY, SKY, YEL, YEL, YEL, YEL, ORG, ORG, ORG, ORG, RED, RED, RED, RED, RED, RED, RED, RED)))
    if 'giants' in bands: b += ''.join(circ(560 + (k % 3) * 40 + jit(k, 6), 150 + (k // 3) * 36, 13, c) for k, c in enumerate((ORG, RED, RED, RED, ORG, RED)))
    if 'dwarfs' in bands: b += ''.join(circ(200 + (k % 3) * 36 + jit(k, 5), 430 + (k // 3) * 30, 6, '#fff') for k in range(6))
    return b
def eclipse(uid, key):
    put(uid, key, ''.join(thin(*pol(400, 300, 130, a), *pol(400, 300, 190 + (a % 40), a), '#fff6e0', 4) for a in range(0, 360, 15)) + circ(400, 300, 128, '#8fd0ff').replace('#8fd0ff', '#fff6e0') + circ(400, 300, 108, '#12162c') + T(400, 540, 'the bright ring: the corona', 's'), '#2a2f45')
def sun_layers(x, y, r):
    return circ(x, y, r * 1.18, '#fff3c4').replace('class="o"', 'class="n"') + cut_sphere(x, y, r, ((1, '#ffd84a'), (.93, '#f6a233'), (.7, '#ffe27a'), (.25, '#ffffff')))
def sun_core_fusion(uid, key):
    put(uid, key, sun_layers(210, 310, 170) + T(210, 318, 'core', 's') + ''.join(circ(480 + (k % 2) * 46, 230 + (k // 2) * 70, 22, '#ff9a6a') for k in range(4)) + arrow(560, 300, 610, 300) + circ(690, 300, 44, '#f28c28') + ''.join(thin(*pol(690, 300, 56, a), *pol(690, 300, 85, a), '#f2a516', 5) for a in range(20, 380, 45)) + T(520, 160, 'four join into one', 's') + T(690, 400, 'and light', 's'))
def loop_spots():
    b = circ(400, 640, 330, '#ffd84a') + ''.join(f'<path d="M{400-90-k*40},325 C{400-90-k*40},{190-k*30} {400+90+k*40},{190-k*30} {400+90+k*40},325" fill="none" stroke="{RED}" stroke-width="5"/>' for k in range(3))
    return b + circ(310, 318, 26, '#5a3a2a') + circ(490, 318, 26, '#5a3a2a') + T(310, 322, 'N', 's') + T(490, 322, 'S', 's')
def spiral(x, y, r, n=2, dots=70):
    b = ''
    for arm in range(n):
        for k in range(dots):
            t = k / dots; a = t * 5 + arm * math.pi * 2 / n
            b += dot(x + math.cos(a) * r * t, y + math.sin(a) * r * t * .98, 3 + (k % 3), '#fff6e0')
    return b
def probe(x, y, s=1):
    return g(rect(-20, -15, 40, 30, '#c9ced8', 4) + rect(-70, -8, 45, 16, '#4aa3df', 2) + rect(25, -8, 45, 16, '#4aa3df', 2) + '<path class="o" d="M-10,-15 Q0,-45 10,-15" fill="#fff"/>', x, y, s)

# ---------- Solar system ----------
put(SS, 'term.11', circ(400, 300, 190, '#6fa8dc') + circ(400, 300, 100, '#ffb347') + circ(400, 300, 45, '#fff0a0') + rect(110, 285, 580, 30, '#ffe9a0', 3) + ''.join(thin(130 + k * 29, 285, 130 + k * 29, 285 + (18 if k % 5 else 28), INK, 2.5) for k in range(20)) + T(400, 560, 'width through the centre', 's'))
put(SS, 'term.13', rect(80, 400, 640, 50, '#ffe9a0', 3) + ''.join(thin(100 + k * 48, 400, 100 + k * 48, 400 + (22 if k % 2 else 34), INK, 2.5) for k in range(13)) + circ(260, 340, 38, '#6fb8ef') + dot(247, 325, 10, '#e8f6fd') + circ(480, 378, 10, '#3a3a44') + T(260, 280, 'Earth: marble', 's') + T(480, 330, 'Moon: peppercorn', 's') + T(400, 520, '1 cm = 8,000 km', 't') + T(400, 100, 'a table-top model', 't'))
space(SS, 'term.16', '<ellipse class="n" cx="330" cy="300" rx="290" ry="230" fill="#4a5a9a" opacity=".5"/>' + '<ellipse class="n" cx="330" cy="300" rx="260" ry="200" fill="#6a7ab0" opacity=".45"/>' + '<ellipse cx="330" cy="300" rx="290" ry="230" fill="none" stroke="#bfe3f5" stroke-width="4" stroke-dasharray="10 8"/>' + dot(330, 300, 6, '#ffd84a') + T(330, 340, 'Sun and planets', 's') + probe(680, 300, .8) + T(680, 360, 'spacecraft', 's') + T(330, 560, 'the Sun&#39;s bubble of wind', 's'))
put(SS, 'term.18', stars(10) + ''.join(arc(450, 170, r, -140, 100 + r % 7, False).replace('class="o n"', 'class="n" stroke="#fff6e0" stroke-width="3" opacity=".8"') for r in (50, 110, 180, 260, 340)) + sparkle(450, 170, 22, '#ffd84a') + T(450, 130, 'Pole Star', 's') + '<polygon class="o" points="-10,610 -10,480 120,430 220,500 340,420 460,500 600,440 810,500 810,610" fill="#2b2b3a"/>' + T(400, 570, 'the stars circle round one still star', 's'), NIGHT)
put(SS, 'expl.0', ''.join(f'<rect class="o" x="{x}" y="120" width="230" height="330" rx="14" fill="#fff"/>' for x in (25, 285, 545)) + glow(140, 280, 50) + arc(140, 280, 100, 30, 110) + T(140, 410, 'the Sun', 's') + T(140, 160, 'round the galaxy', 's') + sun(400, 280, 24) + ring(400, 280, 95, GREY, 2) + circ(495, 280, 20, BLUE) + arc(400, 280, 95, 40, 120) + T(400, 410, 'Earth: round Sun', 's') + circ(660, 280, 30, BLUE) + ring(660, 280, 90, GREY, 2) + circ(750, 280, 10, '#d9d9d9') + arc(660, 280, 90, 40, 120) + T(660, 410, 'Moon: round Earth', 's'))
put(SS, 'expl.2', ring(230, 300, 135, GREY, 3) + ring(230, 300, 175, GREY, 3) + earth(230, 300, 90) + rect(344, 285, 30, 30, '#c9ced8', 3) + rect(329, 292, 60, 8, BLUE, 2) + T(360, 345, 'space station', 's') + '<polygon class="o" points="52,296 74,300 52,306" fill="#c9ced8"/>' + rect(36, 285, 36, 30, STEEL, 4) + moon(710, 300, 28) + dashed([(420, 300), (670, 300)], GREY, 3) + T(560, 270, 'far away', 's') + T(710, 360, 'Moon', 's') + T(90, 350, 'satellite', 's'))
put(SS, 'expl.8', '<path class="o" d="M60,430 Q80,260 190,190 Q300,260 330,430Z" fill="#fffdf2"/>' + ''.join(el(120 + (k * 41) % 190, 320 + (k * 53) % 100, 13, 5, '#fff', (k * 37) % 180, 'style="stroke-width:2"') for k in range(24)) + '<ellipse class="o" cx="195" cy="440" rx="190" ry="26" fill="#c9ced8"/>' + T(195, 520, 'the Sun', 't') + el(520, 440, 14, 6, '#fff', 20) + T(520, 490, 'Jupiter', 't') + ''.join(el(600 + k * 22, 450 + (k % 2) * 8, 5, 3, '#fff', k * 40) for k in range(5)) + T(650, 520, 'everything else', 's') + T(400, 100, 'if the Sun were a heap of rice', 't'))
space(SS, 'expl.10', ring(400, 300, 270, '#bfe3f5', 3, '2 12').replace('stroke-width="3"', 'stroke-width="10"') + '<ellipse cx="400" cy="300" rx="110" ry="85" fill="#4a5a9a" opacity=".6" stroke="#bfe3f5" stroke-width="3"/>' + dot(400, 300, 5, '#ffd84a') + probe(400, 440, .6) + T(400, 360, 'bubble', 's') + T(400, 510, 'spacecraft', 's') + T(400, 85, 'shell of icy dots', 's'))
def earth_tilt(x, y, dark):
    return f'<g transform="translate({x} {y})">' + circ(0, 0, 40, BLUE) + f'<path d="M0,-40 A40,40 0 0 0 0,40Z" fill="#1f2440" opacity=".45" transform="rotate({dark})"/><g transform="rotate(23)">' + thin(0, -62, 0, 62, INK, 4) + dot(0, -62, 5, RED) + '</g></g>'
put(SS, 'expl.12', sun(400, 300, 40) + ring(400, 300, 180, GREY, 2) + earth_tilt(220, 300, 0) + earth_tilt(580, 300, 180) + earth_tilt(400, 120, 90) + earth_tilt(400, 480, 270) + T(220, 390, 'north leans to the Sun', 's') + T(580, 390, 'south leans to the Sun', 's') + T(400, 45, 'the axis always points the same way', 's') + T(400, 575, 'sideways on', 's'))

# ---------- Stars and galaxies ----------
space(SG, 'intro', ''.join(f'<circle cx="{150 + k * 17}" cy="{330 - k * 7 + (k * 53) % 70 - 30}" r="{2 + k % 3}" fill="#fff6e0" opacity=".{4 + k % 5}"/>' for k in range(40)) + ''.join(f'<polygon class="o" points="{x},600 {x+40},{510 - (x % 3) * 20} {x+80},600" fill="#1d3b2a"/>' for x in range(-20, 820, 55)) + sparkle(160, 150, 26, '#ff7a5a') + T(160, 205, 'red star', 's') + sparkle(430, 100, 26, '#9fd0ff') + T(430, 155, 'blue star', 's') + sparkle(650, 190, 26, '#ffe27a') + T(650, 245, 'yellow star', 's') + T(400, 40, 'the Milky Way overhead', 's'))
put(SG, 'term.0', circ(280, 300, 225, '#ffd84a') + dot(660, 300, 4, BLUE) + ring(660, 300, 12, INK, 3) + T(660, 350, 'Earth', 's') + T(280, 300, 'the Sun', 't') + T(660, 250, 'a tiny dot', 's'))
space(SG, 'term.1', glow(400, 300, 55, '#fff3b8') + ring(400, 300, 180, '#fff6e0', 3, '8 8') + circ(580, 300, 14, '#6fb8ef') + T(400, 410, 'star', 's') + T(580, 345, 'planet', 's') + T(400, 560, 'a small ball goes round a bright star', 's'))
space(SG, 'term.2', ''.join(dot(400 + math.cos(k * 2.4) * (30 + (k * 29) % 110), 300 + math.sin(k * 2.4) * (30 + (k * 29) % 110), 5, '#cfe3ff') for k in range(40)) + ''.join(arrowc(*pol(400, 300, 270, a), *pol(400, 300, 170, a)) for a in range(0, 360, 45)) + T(400, 575, 'gravity draws a cloud inward', 's'))
space(SG, 'term.3', glow(400, 300, 170) + ''.join(sparkle(400 + math.cos(k * 2.2) * (30 + (k * 23) % 110), 300 + math.sin(k * 2.2) * (30 + (k * 23) % 110), 16, '#fff') for k in range(14)) + T(400, 560, 'a star: a glowing ball of gas', 's'))
space(SG, 'term.4', earth(130, 300, 60) + moon(700, 300, 16) + arrowc(200, 300, 670, 300) + T(420, 265, 'light', 't') + T(420, 350, 'about 1 second', 't'))
space(SG, 'term.5', glow(120, 300, 70) + earth(690, 300, 22) + arrowc(200, 300, 655, 300) + T(420, 265, 'sunlight', 't') + T(420, 350, 'about 8 minutes', 't'))
block_stack(SG, 'term.7')
mass_balance(SG, 'term.8')
put(SG, 'term.9', circ(250, 300, 215, '#ffd84a') + redball(630, 300, 50) + T(250, 300, 'Sun', 't') + T(630, 395, 'red dwarf', 't') + T(630, 430, 'much smaller', 's'))
put(SG, 'term.10', circ(240, 300, 225, '#f28c28') + circ(660, 300, 40, '#ffd84a') + T(240, 300, 'giant star', 't') + T(660, 375, 'the Sun', 't'))
put(SG, 'term.12', ''.join(circ(x, 280, 85, c) for x, c in ((160, '#d9543a'), (400, '#ffd84a'), (640, '#cfe3ff'))) + T(160, 420, 'red', 't') + T(400, 420, 'yellow', 't') + T(640, 420, 'blue-white', 't') + T(640, 470, 'hottest', 't') + T(160, 470, 'coolest', 's') + T(400, 90, 'colour tells the heat', 't'))
put(SG, 'term.13', rect(110, 330, 70, 100, '#ffe27a', 20) + rect(135, 430, 20, 30, STEEL, 3) + T(145, 500, '1', 't') + rect(400, 180, 280, 220, STEEL, 24) + circ(540, 290, 85, '#fff3a8') + rect(520, 400, 40, 60, STEEL, 3) + thin(450, 470, 630, 470, INK, 5) + T(540, 530, '100,000', 't') + T(400, 90, 'one lamp, one floodlight', 't'))
put(SG, 'term.14', hr_graph(SG, 'term.14', ('band', 'giants', 'dwarfs')))
put(SG, 'term.15', hr_graph(SG, 'term.15', ('band',)))
put(SG, 'term.16', earth(230, 300, 100) + circ(570, 300, 100, '#fff') + circ(570, 300, 135, '#fff').replace('class="o"', 'class="n" opacity=".25"') + T(230, 450, 'Earth', 't') + T(570, 450, 'white dwarf', 't') + T(400, 90, 'about the same width', 't'))
put(SG, 'term.20', sun_layers(400, 300, 200) + T(400, 308, 'core', 't') + T(400, 570, 'a star cut open', 's'))
put(SG, 'term.21', fusion4(450, 300) + T(400, 520, 'four join into one, and light', 's'))
eclipse(SG, 'term.22')
space(SG, 'term.23', '<circle cx="400" cy="300" r="230" fill="#4a5a9a" opacity=".35"/>' + ''.join(sparkle(400 + math.cos(k * 2.3) * (20 + (k * 41) % 160), 300 + math.sin(k * 2.3) * (20 + (k * 41) % 150), 10 + k % 4 * 3, '#cfe3ff') for k in range(26)) + T(400, 570, 'a young cluster of hot blue-white stars', 's'))
put(SG, 'term.33', earth(400, 300, 170) + ''.join(thin(40, y, 760, y, '#ffd84a', 3) + arrow(740, y, 770, y) for y in (180, 250, 310, 370, 430)) + T(400, 560, 'neutrinos pass straight through', 's'))
space(SG, 'term.38', '<path class="o" d="M240,380 Q400,540 560,380 Z" fill="#c9ced8"/>' + thin(400, 450, 400, 560, INK, 8) + thin(330, 570, 400, 540, INK, 8) + thin(470, 570, 400, 540, INK, 8) + thin(400, 410, 400, 280, INK, 5) + circ(400, 270, 14, RED) + ''.join(wl([(x0 + i * .5, 40 + i + 6 * math.sin(i / 8)) for i in range(0, 200, 4)], '#ffd84a', 4) for x0 in (260, 340, 420, 500)) + T(560, 400, 'radio waves from space', 's'))
space(SG, 'term.39', '<path d="M400,230 L40,120 L40,260Z M400,230 L760,120 L760,260Z" fill="#ffe27a" opacity=".55"/>' + '<path class="o" d="M360,560 L380,250 L420,250 L440,560Z" fill="#fff"/>' + rect(370, 250, 60, 22, RED, 2) + rect(375, 215, 50, 36, '#ffe27a', 4) + '<polygon class="o" points="365,215 400,185 435,215" fill="#d9543a"/>' + T(400, 585, 'two beams sweep past', 's'))
put(SG, 'term.42', poly([pol(400, 300, 230 if k % 2 == 0 else 100, k * 22.5) for k in range(16)], '#ffd84a') + circ(400, 300, 70, '#fff3b8') + T(400, 580, 'a bright burst', 's'))
space(SG, 'term.44', spiral(400, 300, 260, 2, 90) + glow(400, 300, 40, '#fff3b8') + T(400, 580, 'a spiral of stars with a bright middle', 's'))
put(SG, 'term.45', '<ellipse class="o" cx="400" cy="300" rx="330" ry="38" fill="#4a5a9a"/><ellipse class="o" cx="400" cy="300" rx="110" ry="85" fill="#ffd84a"/>' + T(400, 305, 'bulge', 's') + T(620, 360, 'thin disc', 's') + T(400, 460, 'edge-on view', 't'))
space(SG, 'term.48', spiral(400, 300, 270, 2, 100) + glow(400, 300, 40, '#fff3b8') + arrowc(650, 130, 560, 200, '#fff6e0', 4) + T(660, 110, 'arm', 't') + T(400, 575, 'a pinwheel galaxy', 's'))
put(SG, 'term.49', '<ellipse cx="400" cy="300" rx="290" ry="170" fill="none" stroke="#8f8f98" stroke-width="3"/>' + circ(300, 300, 70, '#ffd84a') + circ(640, 258, 22, '#6fb8ef') + T(300, 305, 'big', 's') + T(640, 220, 'small', 's') + T(400, 540, 'the small ball follows a curved path', 's'))
put(SG, 'expl.2', glow(110, 300, 36, '#ffd84a') + redball(700, 300, 14) + dashed([(190, 300), (660, 300)], INK, 5) + probe(180, 240, .5) + T(110, 380, 'Sun', 's') + T(700, 350, 'Proxima', 's') + T(430, 265, '4.24 light-years', 't') + T(430, 345, 'a spacecraft: 75,000 years', 's'))
put(SG, 'expl.5', ''.join(f'<rect class="o" x="{x}" y="140" width="190" height="40" rx="20" fill="{c}"/>' for x, c in ((50, '#b8452f'), (305, '#f28c28'), (560, '#fff3a8'))) + ''.join(circ(x, 330, 55, c) for x, c in ((145, '#d9543a'), (400, '#ffd84a'), (655, '#cfe3ff'))) + T(145, 440, 'red star', 's') + T(145, 475, 'about 3,000&#176;C', 't') + T(400, 440, 'the Sun', 's') + T(400, 475, 'about 5,500&#176;C', 't') + T(655, 440, 'blue-white', 's') + T(655, 475, 'over 10,000&#176;C', 't') + T(400, 100, 'hotter things glow bluer', 't'))
put(SG, 'expl.7', hr_graph(SG, 'expl.7', ('band', 'giants', 'dwarfs')) + T(640, 110, 'giants', 's') + T(300, 330, 'main band', 's') + T(420, 470, 'white dwarfs', 's'))
sun_core_fusion(SG, 'expl.8')
def age_band(x0, t0):
    pts = [(x0 + 40 + t * 220, 160 + t * 300, t) for t in [i / 20 for i in range(21)] if t >= t0]
    return axes(x0, 500, 300, 360) + ''.join(circ(px, py, 6, BLUE if t < .3 else YEL if t < .7 else RED) for px, py, t in pts)
put(SG, 'expl.10', title('Two clusters, two ages') + age_band(50, 0) + T(200, 550, 'young cluster', 't') + age_band(450, .45) + ''.join(circ(x, y, 6, RED) for x, y in ((650, 250), (668, 222), (690, 205))) + ring(450 + 40 + .45 * 220, 160 + .45 * 300, 16, RED, 4) + T(600, 120, 'turn-off point', 's') + T(600, 550, 'old cluster', 't'))
put(SG, 'expl.12', circ(150, 280, 80, '#d9a05a') + ''.join(thin(75 + k, 250 + k * 5, 225 - k, 250 + k * 5, '#b87a3a', 4) for k in range(0, 3)) + circ(400, 280, 90, '#8a5a50') + redball(650, 280, 97, '#d9543a') + T(150, 420, 'Jupiter', 't') + T(150, 460, 'mass: 1', 's') + T(400, 420, 'brown dwarf', 't') + T(400, 460, 'about 13 to 80', 's') + T(650, 420, 'small red star', 't') + T(650, 460, 'over 80', 's') + T(400, 540, 'masses in Jupiters; sizes are alike', 's'))
put(SG, 'expl.14', rect(80, 250, 600, 40, '#ffd84a', 20) + ''.join(f'<rect x="{x}" y="252" width="{w}" height="36" fill="{c}"/>' for x, w, c in ((400, 280, '#f9b45a'),)) + circ(100, 270, 30, '#ffd84a') + circ(400, 270, 36, '#ffd84a') + circ(650, 270, 60, '#d9543a') + thin(400, 190, 400, 232, INK, 5) + T(400, 170, 'now', 't') + T(100, 350, 'born', 's') + T(100, 385, '4.6 billion years ago', 's') + T(650, 380, 'red giant', 's') + T(650, 415, 'in about 5 billion years', 's') + T(400, 90, 'life story of the Sun', 't'))
put(SG, 'expl.15', circ(90, 300, 45, '#ffd84a') + circ(335, 300, 140, '#d9543a') + ring(335, 300, 40, INK, 2) + ring(335, 300, 78, INK, 2) + circ(335, 300, 8, '#ffd84a') + T(335, 510, 'orbits of Mercury and Venus', 's') + T(90, 380, 'Sun now', 's') + '<circle cx="650" cy="300" r="95" fill="none" stroke="#6fb8ef" stroke-width="26" opacity=".6"/>' + circ(650, 300, 9, '#fff') + T(650, 450, 'glowing shell', 's') + T(650, 482, 'and a white dwarf', 's') + T(400, 90, 'what happens to the Sun', 't'))
put(SG, 'expl.20', ''.join(arc(400, 300, 175, d + 22, d + 68) for d in (0, 90, 180, 270)) + circ(400, 125, 62, '#c9c0e0') + T(400, 130, 'gas cloud', 's') + glow(580, 300, 26) + poly([pol(580, 300, 58 if k % 2 else 30, k * 36) for k in range(10)], '#ffd84a') + T(600, 385, 'star shining', 's') + circ(400, 475, 68, '#e8d9ff').replace('class="o"', 'class="o" stroke-dasharray="6 6"') + T(400, 480, 'shed shell', 's') + T(200, 290, 'new cloud,', 's') + T(200, 320, 'new stars', 's') + circ(170, 370, 12, '#ffd84a') + circ(205, 392, 6, BLUE) + circ(150, 410, 5, '#ffd84a'))

# ---------- The Sun ----------
def dots_box(x, n): return rect(x, 150, 280, 280, '#fff', 8) + ''.join(dot(x + 25 + (i * 53) % 230, 175 + (i * 71) % 230, 7, BLUE) for i in range(n))
put(SU, 'term.0', dots_box(60, 36) + dots_box(460, 8) + T(200, 480, 'many dots', 't') + T(600, 480, 'few dots', 't') + T(400, 90, 'same size box', 't'))
mass_balance(SU, 'term.1')
block_stack(SU, 'term.2')
put(SU, 'term.3', circ(400, 300, 150, '#ffd84a') + ''.join(arrow(*pol(400, 300, 285, a), *pol(400, 300, 175, a)) for a in range(0, 360, 45)) + T(400, 308, 'pull inward', 't'))
put(SU, 'term.5', atom(400, 300, 3, nuc=INK, nr=3) + T(400, 560, 'the nucleus: a tiny dot in the middle', 's'))
put(SU, 'term.6', atom(400, 300, 2.6, minus=True) + T(630, 160, 'electron', 't') + T(400, 560, 'it carries a minus charge', 's'))
put(SU, 'term.8', circ(400, 300, 100, '#ff9a6a') + T(400, 330, '+', 't').replace('class="t"', 'class="t" style="font-size:100px"') + T(400, 520, 'proton: plus charge', 't'))
put(SU, 'term.9', atom(400, 300, 2.6) + T(400, 560, 'hydrogen: one proton, one electron', 's'))
eclipse(SU, 'term.11')
sun_core = lambda uid, key, lab: put(uid, key, sun_layers(300, 300, 230) + lab)
sun_core(SU, 'term.12', T(300, 308, 'core', 't') + T(300, 575, 'the bright middle', 's'))
sun_core(SU, 'term.13', T(300, 210, 'radiative zone', 't') + T(300, 308, 'core', 's') + T(300, 575, 'the wide shaded ring', 's') + T(675, 300, 'energy slowly', 's') + T(675, 330, 'works its way out', 's'))
put(SU, 'term.14', rect(100, 150, 600, 300, '#f6a233', 20) + ''.join(arrow(x, 420, x, 180) for x in (200, 360)) + ''.join(arrow(x, 180, x, 420) for x in (280, 440)) + arrow(540, 420, 540, 180) + T(400, 520, 'hot parts rise, cooler parts sink', 's'))
put(SU, 'term.15', circ(400, 800, 520, '#ffd84a') + ring(400, 800, 520, '#fff6e0', 10) + arrow(640, 200, 520, 285) + T(640, 170, 'surface', 't') + T(400, 520, 'the bright edge we see', 's'))
sun_core_fusion(SU, 'term.17')
put(SU, 'term.18', rect(450, 60, 330, 500, '#e8d9b8', 6) + circ(310, 280, 100, '#ff8a8a') + thin(310, 380, 310, 500, INK, 4) + ''.join(T(465 + (i % 2) * 28, 170 + i * 50, '+', 't') for i in range(6)) + ''.join(T(395 + (i % 2) * 20, 210 + i * 40, '-', 't') for i in range(6)) + T(300, 560, 'a rubbed balloon sticks', 's'))
put(SU, 'term.20', rect(110, 230, 120, 120, '#8a8a96', 6) + arrow(260, 290, 400, 290) + poly([pol(560, 290, 140 if k % 2 == 0 else 60, k * 22.5) for k in range(16)], '#ffd84a') + circ(560, 290, 50, '#fff3b8') + T(170, 400, 'a little mass', 's') + T(560, 480, 'a lot of energy', 's'))
put(SU, 'term.21', '<path class="o" d="M310,330 A130,130 0 1 1 490,330 Q470,380 470,420 L330,420 Q330,380 310,330Z" fill="#fff3a8"/>' + rect(335, 420, 130, 60, STEEL, 6) + T(400, 330, '100', 't').replace('class="t"', 'class="t" style="font-size:60px"') + ''.join(thin(*pol(400, 230, 170, a), *pol(400, 230, 215, a), '#f2a516', 6) for a in (-70, -35, 0, 35, 70)) + T(400, 565, 'watts', 's'))
put(SU, 'term.26', magnet(250, 300, 1) + g(rect(-60, -8, 120, 16, '#8a8a96', 8), 600, 300, 1) + arrow(520, 300, 400, 300) + T(250, 380, 'magnet', 's') + T(600, 340, 'iron pin', 's') + T(400, 120, 'the magnet pulls across the gap', 't'))
put(SU, 'term.27', field(400, 300) + magnet(400, 300, 1) + T(400, 575, 'lines run from one end to the other', 's'))
put(SU, 'term.28', magnet(400, 300, 2) + T(220, 420, 'north end', 't') + T(580, 420, 'south end', 't'))
put(SU, 'term.29', circ(400, 780, 600, '#ffd84a') + circ(360, 240, 55, '#5a3a2a') + circ(360, 240, 30, '#2a1a12') + earth(610, 240, 24) + T(610, 290, 'Earth', 's') + T(360, 330, 'sunspot', 't') + T(400, 40, 'a dark patch on the bright disc', 's'))
def cycle_curve(x0, y0, years, w, peaks):
    return wl([(x0 + i * w / 300, y0 - peaks(i / 300 * years) * 190) for i in range(0, 301, 3)], RED, 6)
put(SU, 'term.31', axes(100, 500, 620, 380) + cycle_curve(100, 500, 55, 620, lambda y: .15 + .5 * abs(math.sin(math.pi * y / 11))) + thin(162, 130, 286, 130, INK, 4) + thin(162, 118, 162, 142) + thin(286, 118, 286, 142) + T(224, 105, 'about 11 years', 's') + T(410, 550, 'time', 's') + g(T(0, 0, 'sunspots', 's'), 60, 300, 1, -90))
put(SU, 'term.38', circ(400, 800, 420, '#ffd84a') + circ(330, 392, 22, '#5a3a2a') + circ(470, 392, 22, '#5a3a2a') + poly([pol(400, 260, 130 if k % 2 == 0 else 60, k * 22.5) for k in range(16)], '#fff3b8') + T(400, 570, 'a flash above a pair of sunspots', 's'))
put(SU, 'term.42', glow(130, 300, 80) + ''.join(arrowc(230, 300 + k * 60, 710, 300 + k * 85, '#f2a516', 5) for k in range(-3, 4)) + T(520, 570, 'streams of charged particles', 's'))
put(SU, 'term.44', stars(30) + ''.join(f'<line x1="{x}" y1="{90 + 30 * math.sin(x / 60)}" x2="{x}" y2="{230 + 40 * math.sin(x / 45)}" stroke="{"#5fe08a" if x % 28 else "#e86a8a"}" stroke-width="9" opacity=".55" stroke-linecap="round"/>' for x in range(30, 780, 14)) + T(400, 400, 'curtains of green and red light', 's'), NIGHT)
put(SU, 'term.45', earth(400, 300, 110) + ring(400, 300, 190, '#8f8f98', 3, '8 8') + rect(570, 235, 40, 30, '#c9ced8', 4) + rect(555, 245, 70, 10, BLUE, 2) + T(400, 560, 'a satellite goes round the Earth', 's'))
put(SU, 'expl.1', circ(400, 290, 250, '#ffd84a') + ''.join(dot(150.5 + k * 4.6, 290, 2.3, BLUE) for k in range(109)) + T(400, 190, 'the Sun', 't') + T(400, 340, '109 Earths side by side', 's') + T(400, 585, 'across the Sun&#39;s width', 's'))
def wedge(cx, cy, r, d0, d1, f):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o" d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if d1 - d0 > 180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{f}"/>'
put(SU, 'expl.4', spectrum(60, 60, 680, 130) + ''.join(thin(x, 62, x, 188, '#1f2440', w) for x, w in ((190, 3), (250, 2), (330, 3), (400, 2), (470, 3), (560, 2), (640, 3))) + T(400, 40, 'colours with thin dark lines', 's') + wedge(220, 400, 140, 0, 263, '#4aa3df') + wedge(220, 400, 140, 263, 353, '#f6c744') + wedge(220, 400, 140, 353, 360, '#e8593b') + T(220, 400, 'hydrogen', 't') + T(520, 330, 'helium', 't') + arrow(480, 340, 330, 340) + T(600, 470, 'everything else:', 's') + T(600, 500, 'a thin sliver', 's'))
put(SU, 'expl.5', sun_layers(250, 320, 210) + wl([(320, 300), (335, 270), (310, 250), (330, 220)], INK, 4) + wl([(180, 330), (165, 360), (190, 380), (170, 410)], INK, 4) + ''.join(arc(250, 320, 175, d, d + 40) for d in (30, 150, 270))
    + ''.join(thin(x, y, 480, ty, INK, 3) + T(490, ty + 6, lab, 't', 'start') for x, y, ty, lab in ((*pol(250, 320, 207, 62), 120, 'surface'), (*pol(250, 320, 170, 80), 220, 'convection zone'), (*pol(250, 320, 100, 100), 330, 'radiative zone'), (250, 325, 440, 'core'))))
sun_core_fusion(SU, 'expl.6')
put(SU, 'expl.9', balance(400, 150, 10) + ''.join(circ(x, y, 20, '#ff9a6a') + T(x, y + 7, 'H', 's') for x, y in ((205, 228), (255, 228), (205, 188), (255, 188))) + circ(570, 188, 36, '#f28c28') + T(570, 196, 'He', 't') + sparkle(690, 110, 30, '#ffd84a') + T(640, 70, 'a little mass became light', 's') + T(230, 440, 'four hydrogen', 's') + T(570, 440, 'one helium', 's'))
def spot_loop(inside):
    return loop_spots() + (f'<path d="M310,330 C310,480 490,480 490,330" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>' + T(400, 520, 'rising from inside', 's') if inside else '')
put(SU, 'expl.17', spot_loop(True) + T(400, 110, 'a magnetic loop leaves the surface', 't') + T(310, 380, 'dark spot', 's') + T(490, 380, 'dark spot', 's'))
put(SU, 'expl.18', spot_loop(False) + T(400, 110, 'field lines arch out of the Sun', 't') + '<path class="o n" d="M610,190 L610,150 A45,45 0 0 1 700,150 L700,190" style="stroke-width:30;stroke:#1f2440"/><path d="M610,190 L610,150 A45,45 0 0 1 700,150 L700,190" fill="none" stroke="#bbb" stroke-width="22"/>' + rect(598, 170, 24, 30, RED, 2) + rect(688, 170, 24, 30, BLUE, 2) + T(655, 235, 'horseshoe magnet', 's'))
def ball_lines(x, k):
    b = circ(x, 290, 90, '#ffd84a')
    if k == 0: return b + thin(x, 200, x, 380, RED, 6)
    if k == 1: return b + path(f'M{x},200 C{x+95},250 {x+95},330 {x},380', 'none', 6, RED)
    for dy in (-60, -30, 0, 30, 60):
        w = (90 ** 2 - dy ** 2) ** .5
        b += f'<path d="M{x-w:.0f},{290+dy} A{w:.0f},{w*.25:.0f} 0 0 0 {x+w:.0f},{290+dy}" fill="none" stroke="{RED}" stroke-width="5"/>'
    return b
put(SU, 'expl.16', ''.join(ball_lines(x, k) for k, x in enumerate((150, 400, 650))) + T(150, 440, 'straight', 't') + T(400, 440, 'dragged at the middle', 't') + T(650, 440, 'wound round', 't') + T(400, 80, 'a field line, turned by the spinning Sun', 't'))
put(SU, 'expl.22', axes(100, 510, 620, 380) + wl([(100 + i * 5, 330 - 14 * math.sin(i / 3.5) + i * .05) for i in range(0, 125)], ORG, 6) + wl([(100 + i * 5, 450 - 220 * (i / 124) ** 2.2 - 8 * math.sin(i / 2.5)) for i in range(0, 125)], RED, 6) + T(400, 285, 'the Sun&#39;s output: level, a slight dip', 's') + T(250, 420, 'Earth&#39;s temperature', 's') + T(110, 550, '1880', 's') + T(710, 550, 'today', 's'))
put(SU, 'expl.23', axes(100, 510, 620, 380) + wl([(100 + i * 620 / 190, 510 - (30 + (80 if not 35 <= i <= 105 else 3) * abs(math.sin(math.pi * i / 11))) * 2.4) for i in range(0, 191)], RED, 5) + thin(100 + 35 * 620 / 190, 130, 100 + 105 * 620 / 190, 130, INK, 4) + thin(100 + 35 * 620 / 190, 118, 100 + 35 * 620 / 190, 142) + thin(100 + 105 * 620 / 190, 118, 100 + 105 * 620 / 190, 142) + T(100 + 70 * 620 / 190, 105, 'almost no sunspots: 1645 to 1715', 's') + T(110, 550, '1610', 's') + T(710, 550, '1800', 's') + g(T(0, 0, 'sunspots', 's'), 60, 300, 1, -90))
put(SU, 'expl.25', '<circle cx="400" cy="900" r="610" fill="#cfe3ff" opacity=".6"/>' + circ(400, 900, 520, '#ffd84a') + thermo(200, 330, 150, .35) + thermo(600, 330, 150, .95) + T(200, 120, 'surface', 't') + T(200, 155, '5,500&#176;C', 't') + T(600, 120, 'outer layer', 't') + T(600, 155, 'over 10 lakh &#176;C', 't') + T(400, 290, 'corona', 's'))
put(SU, 'expl.26', glow(60, 300, 100) + ''.join(wl([(180, y), (370, y), (460, 300 + (y - 300) * 1.8), (760, 300 + (y - 300) * 2.0)], '#f2a516', 5) for y in (180, 230, 270, 330, 370, 420)) + earth(520, 300, 42) + ''.join(f'<path d="M{x},{300-h} Q{x-60},300 {x},{300+h}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for x, h in ((470, 70), (445, 110), (420, 150))) + circ(560, 530, 14, '#d9d9d9') + '<polygon points="574,524 770,500 770,570 574,538" fill="#bfe3f5" stroke="#1f2440" stroke-width="3"/>' + T(300, 140, 'streams from the Sun', 's') + T(600, 150, 'Earth&#39;s field turns them aside', 's') + T(580, 590, 'comet: tail points away from the Sun', 's'))
# set-up cards
def table(x, y, widths, rows, h=56, head=True):
    b = ''; cy = y
    for r, row in enumerate(rows):
        cx = x
        for w, cell in zip(widths, row):
            b += rect(cx, cy, w, h, '#ffe9b8' if (r == 0 and head) else '#fff', 2) + (T(cx + w / 2, cy + h / 2 + 8, cell, 's') if isinstance(cell, str) else cell(cx, cy, w, h))
            cx += w
        cy += h
    return b
tick = lambda cx, cy, w, h: wl([(cx + w / 2 - 14, cy + h / 2), (cx + w / 2 - 4, cy + h / 2 + 12), (cx + w / 2 + 16, cy + h / 2 - 14)], GREEN, 7)
cross = lambda cx, cy, w, h: thin(cx + w / 2 - 12, cy + h / 2 - 12, cx + w / 2 + 12, cy + h / 2 + 12, RED, 7) + thin(cx + w / 2 + 12, cy + h / 2 - 12, cx + w / 2 - 12, cy + h / 2 + 12, RED, 7)
put(SU, 'setup.e1.3', table(100, 70, (200, 200, 200), [('', 'red ring', 'blue ring')] + [(f'try {i}', '', '') for i in range(1, 6)] + [('average', '', '')]))
put(SU, 'setup.e2.3', table(140, 120, (160, 160, 160, 140), [('round', 'my guess', 'result', 'right?')] + [(str(i), '', '', t) for i, t in ((1, tick), (2, cross), (3, tick))], 80))
def grid_path():
    pts = [(1, 4), (2, 4), (2, 3), (3, 3), (3, 2), (2, 2), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (5, 3), (6, 3)]
    P = [(160 + c * 60 + 30, 120 + r * 60 + 30) for c, r in pts]
    return ''.join(thin(160, 120 + i * 60, 640, 120 + i * 60, GREY, 2) for i in range(7)) + ''.join(thin(160 + i * 60, 120, 160 + i * 60, 480, GREY, 2) for i in range(9)) + wl(P, BLUE, 4).replace('stroke-linejoin', 'stroke-dasharray="2 9" stroke-linejoin') + ''.join(dot(x, y, 5, BLUE) for x, y in P[1:-1]) + circ(*P[0], 20, GREEN) + f'<circle cx="{P[-1][0]}" cy="{P[-1][1]}" r="22" fill="none" stroke="{RED}" stroke-width="7"/>'
put(SU, 'setup.e1.2', grid_path() + T(400, 540, 'one square for each toss', 's'))
def tumbler(x, lvl):
    return f'<path class="o" d="M{x-50},300 L{x+50},300 L{x+40},460 L{x-40},460Z" fill="#e8f0f6"/>' + (f'<path d="M{x-50+(1-lvl)*0:.0f},{460-160*lvl:.0f} L{x+50-0},{460-160*lvl:.0f} L{x+40},460 L{x-40},460Z" fill="#8cc9ee" stroke="#1f2440" stroke-width="3"/>'.replace(f'{x-50:.0f},{460-160*lvl:.0f} L{x+50:.0f}', f'{x-50+10*(1-lvl):.0f},{460-160*lvl:.0f} L{x+50-10*(1-lvl):.0f}') if lvl else '')
put(SU, 'setup.e2.0', rect(80, 450, 640, 60, '#f4a6b8', 6) + thin(80, 480, 720, 480, '#d9809a', 3) + ''.join(tumbler(x, l) for x, l in ((200, 0), (400, 1 / 3), (600, 2 / 3))) + T(200, 560, 'empty', 's') + T(400, 560, 'one third', 's') + T(600, 560, 'two thirds', 's'))

put(OW, 'setup.e1.3', table(100, 120, (220, 360), [('lump', 'minute it was completely gone')] + [(n, '') for n in ('small', 'medium', 'large')], 80))
put(OW, 'setup.e1.2', rect(120, 250, 560, 250, '#e8f6fd', 24) + rect(120, 330, 560, 170, '#8cc9ee', 24) + ''.join(circ(x, 330, r, '#f4fbff') for x, r in ((250, 34), (400, 52), (560, 78))) + rect(570, 90, 130, 150, '#2a2f45', 20) + circ(635, 165, 42, '#fff') + thin(635, 165, 635, 135, INK, 5) + thin(635, 165, 655, 175, INK, 5) + T(400, 560, 'three lumps, one tub, one stopwatch', 's'))
def cup(x, label, fill):
    return f'<path class="o" d="M{x-70},280 L{x+70},280 L{x+55},470 L{x-55},470Z" fill="#e8f6fd"/>' + f'<path d="M{x-66},340 L{x+66},340 L{x+55},470 L{x-55},470Z" fill="{fill}" stroke="#1f2440" stroke-width="3"/>' + ''.join(poly([(x - 40 + k * 28, 462), (x - 30 + k * 28, 440), (x - 14 + k * 28, 462)], '#fff') for k in range(3)) + T(x, 520, label, 't')
put(OW, 'setup.e2.0', cup(230, 'vinegar', '#f2d9a8') + cup(570, 'water', '#8cc9ee') + T(400, 120, 'eggshell pieces in each cup', 't'))
put(SG, 'setup.e2.3', table(110, 100, (140, 220, 220), [('turn', 'surface', 'how warm? score')] + [(str(i + 1), n, '') for i, n in enumerate(('open', 'tyre', 'tyre', 'open'))], 80))
put(SG, 'setup.e1.3', axes(110, 500, 580, 380) + ''.join(circ(150 + k * 50, 500 - h, 11, BLUE) for k, h in enumerate((220, 90, 300, 150, 60, 260, 120, 330, 180, 70, 240))) + T(400, 560, 'same dots, heights drawn by lot: no band', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w', encoding='utf-8').write(v)

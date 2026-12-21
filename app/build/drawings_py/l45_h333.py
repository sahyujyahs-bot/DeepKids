"""Code-drawn diagrams for Science L5 units: mind, motion, nothing-and-forever, planet-earth.
python3 app/build/drawings_py/l45_h333.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PURP, NIGHT, SAND, DGREEN = '#9b7fd1', '#1d2347', '#ecd49a', '#3f8a3c'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def dcirc(cx, cy, r, col=INK, w=3): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TW(x, y, s, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:600 21px sans-serif;fill:#fff6e0">{s}</text>'
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def arc(cx, cy, r, d0, d1, mk=True):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def stars(n=40, seed=0):
    return ''.join(f'<circle cx="{(k*173+seed*31)%800}" cy="{(k*97+seed*13)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def glow(x, y, r, col='#ffe27a', n=3): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*(1+i*.45)}" fill="{col}" opacity="{.5/(i+1):.2f}"/>' for i in range(n, 0, -1))
def brainside(cx, cy, s=1, f='#f4b6c6'):
    b = path('M-150,10 C-170,-60 -110,-110 -40,-100 C0,-125 80,-115 110,-80 C165,-70 175,0 140,30 C145,60 110,75 80,60 L70,95 L35,95 L30,55 C-20,80 -90,75 -110,45 C-135,50 -155,35 -150,10Z', f)
    b += path('M-100,-60 C-70,-30 -30,-55 -5,-35 C20,-60 60,-40 90,-60', 'none', 3) + path('M-120,15 C-90,-5 -60,25 -25,5 C5,25 40,5 70,20 C90,10 115,15 125,10', 'none', 3)
    b += path('M-60,40 C-40,25 -10,45 15,30', 'none', 3)
    return sc(b, cx, cy, s)
def cloud(cx, cy, s=1, f='#fff', extra=''):
    return sc(path('M-110,30 C-150,30 -150,-25 -105,-25 C-100,-70 -45,-80 -25,-45 C0,-80 70,-70 70,-25 C120,-30 135,30 90,30Z', f, extra=extra), cx, cy, s)
def car(cx, cy, s=1, col=RED):
    b = path('M-70,0 L-70,-28 L-45,-32 L-25,-58 L35,-58 L55,-32 L75,-28 L75,0Z', col) + path('M-20,-34 L-8,-52 L12,-52 L12,-34Z', SKY) + path('M20,-34 L20,-52 L33,-52 L47,-34Z', SKY)
    b += circ(-40, 0, 17, '#444') + circ(45, 0, 17, '#444') + circ(-40, 0, 6, STEEL) + circ(45, 0, 6, STEEL)
    return sc(b, cx, cy, s)
def bubble(x, y, w, s, tail=(0, 40)):
    return rect(x - w / 2, y - 24, w, 48, '#fff', 20) + f'<polygon class="o" points="{x-8},{y+22} {x+tail[0]+4},{y+tail[1]} {x+14},{y+22}" fill="#fff"/>' + rect(x - w / 2 + 4, y + 15, 0, 0, '#fff', 0, 'style="stroke:none"') + T(x, y + 8, s)
def cellg(cx, cy, r, f='#cfe9c0', nuc=True):
    b = circ(cx, cy, r, f)
    if nuc: b += circ(cx, cy, r * .38, '#8a6bb0')
    return b
def mush(cx, cy, s=1, f=RED):
    b = rect(-14, -10, 28, 70, '#f3ead6', 8) + path('M-70,-5 C-70,-70 70,-70 70,-5Z', f) + circ(-30, -35, 8, '#fff') + circ(20, -45, 7, '#fff') + circ(40, -22, 6, '#fff')
    return sc(b, cx, cy, s)

# ======================= sci.mind.* =======================
U = 'sci.mind.brains-and-computers.L5'
put(U, 'term.11',
    title('One number, two parts')
    + '<g transform="translate(0 60)">' + tube('M400,150 m-85,0 a85,85 0 1,0 170,0 a85,85 0 1,0 -170,0', 30, '#f6a04a')
    + tube('M485,150 C485,300 450,400 340,440', 30, '#6fb4e8')
    + dcirc(400, 150, 128, RED, 4) + f'<ellipse cx="445" cy="345" rx="62" ry="135" transform="rotate(25 445 345)" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>'
    + T(190, 160, 'top loop', 't') + thin(255, 150, 285, 150) + T(640, 390, 'straight tail', 't') + thin(595, 380, 520, 360)
    + '</g>' + T(400, 560, 'Both parts are read as one 9', 's'))
put(U, 'term.16',
    title('A brain and a computer')
    + brainside(190, 290, .9) + rect(500, 190, 230, 150, '#2a2f55', 14) + rect(515, 205, 200, 120, '#8fe0c8', 6) + rect(590, 340, 50, 40, STEEL, 4) + rect(550, 380, 130, 18, STEEL, 8)
    + path('M215,380 C260,470 360,470 400,380 C430,320 450,290 500,270', 'none', 6, '#e8593b') + path('M240,370 C290,520 420,500 440,400 C455,340 470,320 500,300', 'none', 6, '#4aa3df')
    + '<polyline points="530,290 560,290 575,250 595,310 615,260 635,290 700,290" fill="none" stroke="#1f2440" stroke-width="4" stroke-linejoin="round"/>'
    + T(190, 520, 'Brain', 't') + T(615, 450, 'Screen', 't'))
U = 'sci.mind.sense-of-self.L5'
def foot(x, y, rot, op):
    return f'<g opacity="{op}" transform="translate({x} {y}) rotate({rot})">' + el(0, 0, 17, 32, '#8a6a42') + el(0, 46, 14, 17, '#8a6a42') + ''.join(circ(-13 + i * 9, -38 + abs(i - 2) * 3, 5, '#8a6a42') for i in range(5)) + '</g>'
put(U, 'term.21',
    ground(130, '#ecd49a') + title('Footprints fade')
    + ''.join(foot(300 + (i % 2) * 90 + i * 14, 520 - i * 70, 8 if i % 2 else -4, round(1 - i * .16, 2)) for i in range(6))
    + T(660, 180, 'older', 't') + T(660, 560, 'new', 't'))
put(U, 'term.25',
    '<defs><radialGradient id="gl"><stop offset="0" stop-color="#fff2a8"/><stop offset="1" stop-color="#fff2a8" stop-opacity="0"/></radialGradient></defs>'
    + f'<rect width="800" height="600" fill="{NIGHT}"/>' + brainside(400, 300, 1.8, '#3b4478')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gl)"/>' for x, y, r in ((330, 230, 60), (520, 220, 80), (470, 330, 50), (250, 320, 60)))
    + TW(400, 560, 'Parts of the brain light up as they work'), NIGHT)

U = 'sci.mind.thinking-and-memory.L5'
mango = lambda: path('M0,-45 C50,-45 60,10 20,45 C-10,60 -55,30 -50,-10 C-45,-35 -20,-45 0,-45Z', '#f2a516') + path('M0,-45 C5,-60 15,-65 30,-62 C20,-55 12,-48 0,-45Z', GREEN)
put(U, 'term.4',
    sc(mango(), 110, 360, 1.3) + ''.join(path(f'M{170+i*14},{300+i*30} c30,-25 -30,-45 20,-70', 'none', 3, '#8fb08f') for i in range(3))
    + cloud(360, 330, 1.1, '#e6f0e6') + T(360, 345, 'smell', 't') + arrow(480, 330, 540, 330)
    + rect(550, 200, 210, 270, '#fff', 10) + rect(566, 216, 178, 238, '#bfe3f5', 4)
    + rect(566, 370, 178, 84, '#9dd07a', 4) + path('M600,370 L600,320 L650,285 L700,320 L700,370Z', '#f28c28') + rect(640, 335, 20, 35, '#6b4a3a', 2) + sun(715, 260, 18)
    + T(110, 470, 'smell', 's') + T(655, 520, 'a childhood day', 't') + T(400, 70, 'Smell reaches memory quickly', 't'))
def pzl(x, y, f):
    return rect(x, y, 90, 90, f, 6) + circ(x + 90, y + 45, 15, f) + f'<rect x="{x+86}" y="{y+30}" width="8" height="30" fill="{f}"/>'
put(U, 'term.13',
    title('Memory keeps rebuilding')
    + ''.join(rect(120 + c * 100, 140 + r * 100, 94, 94, BLUE, 8) + circ(120 + c * 100 + 47, 140 + r * 100 - 2, 0, BLUE) for r in range(2) for c in range(3))
    + rect(420, 140, 94, 94, ORG, 8) + rect(520, 240, 94, 94, ORG, 8)
    + dcirc(467, 187, 62, RED) + dcirc(567, 287, 62, RED)
    + T(270, 400, 'what you knew', 't') + T(580, 400, 'new pieces', 't')
    + ''.join(circ(120 + c * 100 + 47, 140 + r * 100 + 47, 9, '#2f7fb8') for r in range(2) for c in range(3)))
put(U, 'term.14',
    title('A frame, partly filled')
    + rect(180, 110, 440, 340, '#f3d9a0', 8) + rect(210, 140, 380, 280, '#fff', 4, 'stroke-dasharray="10 8"')
    + path('M210,380 Q300,300 400,380 Q480,340 590,380 L590,420 L210,420Z', GREEN) + sun(500, 215, 30)
    + dcirc(300, 250, 38, GREY, 3)
    + T(400, 505, 'The mind fills in the gaps', 't') + T(300, 310, '?', 't'))
put(U, 'term.15',
    title('Same crash, different word')
    + ground(430, '#d9d3c0') + car(200, 420, 1.2, RED) + car(600, 420, 1.2, BLUE)
    + rect(110, 195, 180, 56, '#fff', 22) + T(200, 232, '"hit"', 't') + thin(200, 252, 200, 300, INK, 4)
    + rect(510, 195, 180, 56, '#fff', 22) + T(600, 232, '"smashed"', 't') + thin(600, 252, 600, 300, INK, 4)
    + T(400, 540, 'One word can change what you remember', 's'))
put(U, 'term.16',
    title('A word that was never there')
    + cloud(400, 280, 2, '#fff') + T(400, 235, 'bed', 't') + T(300, 290, 'tired', 't') + T(500, 290, 'rest', 't')
    + '<text x="400" y="345" text-anchor="middle" style="font:700 36px sans-serif;fill:#8f8f98;opacity:.7" stroke-dasharray="4 3">sleep</text>'
    + T(400, 530, 'The faint word was only thought of', 's'))
put(U, 'term.19',
    title('A memory softens, then sets')
    + path('M90,330 L130,260 L200,250 L250,300 L240,370 L170,395 L110,380Z', '#8f8f98') + T(170, 450, 'set', 't')
    + arrow(270, 330, 330, 330)
    + path('M370,300 C390,240 470,230 490,300 C520,350 480,400 430,390 C380,405 345,350 370,300Z', '#f4a6b8', extra='stroke-dasharray="3 7"') + T(430, 450, 'recalled: soft', 't')
    + arrow(530, 330, 590, 330)
    + path('M640,330 L680,260 L750,250 L780,300 L770,370 L700,395 L650,380Z', '#6f6f78') + T(700, 450, 'set again', 't'))
def neuron(cx, cy, s=1, f=YEL):
    b = ''.join(path(f'M0,0 q{40*math.cos(a):.0f},{40*math.sin(a):.0f} {85*math.cos(a):.0f},{85*math.sin(a):.0f}', 'none', 4) for a in [k * math.pi / 3 + .3 for k in range(6)])
    return sc(b + circ(0, 0, 16, f), cx, cy, s)
put(U, 'term.22',
    title('Neurons that work together')
    + brainside(400, 310, 2, '#f4b6c6') + ''.join(glow(x, y, 26) for x, y in ((300, 260), (430, 230), (470, 340), (350, 360)))
    + ''.join(neuron(x, y, .8) for x, y in ((300, 260), (430, 230), (470, 340), (350, 360)))
    + thin(300, 260, 430, 230, '#f2a516', 6) + thin(430, 230, 470, 340, '#f2a516', 6) + thin(470, 340, 350, 360, '#f2a516', 6) + thin(350, 360, 300, 260, '#f2a516', 6))
def helix(cx, cy, L, amp=26, wl=70):
    pts1 = [(cx - L / 2 + i, cy + amp * math.sin(2 * math.pi * i / wl)) for i in range(0, L + 1, 4)]
    pts2 = [(x, 2 * cy - y) for x, y in pts1]
    b = ''.join(thin(x, y, x, 2 * cy - y, '#8f8f98', 3) for x, y in pts1[::4])
    pl = lambda p, c: f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
    return b + pl(pts1, '#4aa3df') + pl(pts2, '#e8593b')
put(U, 'term.23',
    title('A strand and a cell')
    + circ(200, 320, 130, '#cfe9c0') + circ(200, 320, 50, '#8a6bb0')
    + helix(600, 320, 300, 40, 100)
    + T(200, 500, 'cell', 't') + T(600, 440, 'DNA strand', 't'))
put(U, 'term.25',
    title('Deep inside the brain')
    + brainside(400, 290, 1.8, '#fbd3dd')
    + sc(path('M-25,-5 C-45,-35 5,-50 30,-25 C45,-5 20,20 0,15Z', '#e8593b'), 385, 275, 1.3)
    + T(400, 560, 'hippocampus: a small cluster', 't') + thin(430, 525, 405, 300, INK, 3))
put(U, 'term.29',
    title('Three ways to keep things')
    + rect(100, 190, 170, 220, '#fff', 8) + ''.join(thin(120, 225 + i * 32, 250, 225 + i * 32, '#8fa0d0', 3) for i in range(5)) + rect(100, 190, 28, 220, ORG, 8)
    + path('M400,150 C360,200 440,230 400,290 C360,340 440,360 405,420', 'none', 10, '#c9a35a')
    + ''.join(circ(400 + (i % 2) * 10 - 5, 190 + i * 55, 14, '#8a6a42') for i in range(4))
    + rect(540, 170, 130, 250, '#2a2f55', 20) + rect(552, 200, 106, 180, '#8fe0c8', 4) + circ(605, 400, 8, STEEL)
    + T(185, 470, 'notebook', 's') + T(405, 470, 'knotted cord', 's') + T(605, 470, 'phone', 's'))

U = 'sci.mind.thinking-without-brains.L5'
put(U, 'term.0',
    title('Any living thing can')
    + rect(200, 100, 400, 410, '#fff', 14) + ''.join(
        circ(250, 170 + i * 72, 18, c) + T(300, 180 + i * 72, w, 't', 'start') for i, (w, c) in enumerate((('sense', BLUE), ('weigh', ORG), ('choose', GREEN), ('act', RED), ('remember', PURP)))))
put(U, 'term.1',
    '<rect x="0" y="260" width="800" height="80" fill="#f4c28a"/>' + '<rect x="0" y="250" width="800" height="12" fill="#c9854a" stroke="#1f2440" stroke-width="3"/><rect x="0" y="338" width="800" height="12" fill="#c9854a" stroke="#1f2440" stroke-width="3"/>'
    + title('A key fits a lock') + rect(340, 245, 120, 22, CREAM, 0, 'style="stroke:none"')
    + path('M345,262 L345,300 Q400,320 455,300 L455,262Z', '#8a6bb0') + T(400, 290, 'lock', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + path('M400,120 L400,215 M400,160 L420,160 M400,190 L415,190', 'none', 8) + circ(400, 105, 32, YEL) + circ(400, 105, 12, CREAM)
    + path('M385,215 L415,215 L415,240 L385,240Z', YEL)
    + T(600, 130, 'chemical "key"', 't') + T(140, 450, 'cell skin', 't') + thin(190, 435, 230, 350, INK, 3))
put(U, 'term.2',
    title('A cell')
    + circ(400, 310, 190, '#d9f0fa').replace('class="o"', 'class="o" style="stroke-width:3"') + ''.join(circ(300 + (i * 97) % 200, 210 + (i * 131) % 200, 6, '#7bbfe0') for i in range(14))
    + T(660, 150, 'thin skin', 't') + thin(630, 160, 560, 220, INK, 3) + T(160, 520, 'watery inside', 't') + thin(250, 500, 330, 400, INK, 3))
bact = lambda: el(0, 0, 38, 16, '#e8a03b') + ''.join(path(f'M-38,{y} q-14,{dy} -26,{dy}', 'none', 3) for y, dy in ((-4, -8), (4, 8)))
put(U, 'term.3',
    title('Three kinds of life')
    + sc(bact(), 170, 330, 1.7) + sc(mush(0, 0, 1.3), 400, 330) + sc(path('M0,100 L0,0', 'none', 8, '#5fae4a') + el(-30, -10, 40, 20, '#7ab648', -30) + el(32, -40, 40, 20, '#7ab648', 30) + el(0, 100, 50, 14, '#a9794a'), 640, 300, 1.3)
    + T(160, 480, 'bacterium', 't') + T(400, 480, 'mushroom', 't') + T(640, 480, 'sprout', 't'))
put(U, 'term.4',
    title('Smaller than a full stop')
    + circ(500, 300, 110, INK) + T(500, 445, 'a full stop', 't')
    + f'<g transform="translate(150 300)">' + el(0, 0, 40, 16, '#e8a03b') + ''.join(path(f'M-40,{y} q-28,{dy} -52,{y*0+dy//2}', 'none', 3) for y, dy in ((-6, -16), (0, 16)))
    + ''.join(path(f'M40,{y} q30,{dy} 50,{dy}', 'none', 3) for y, dy in ((0, -16), (6, 16))) + '</g>'
    + T(150, 380, 'rod-shaped cell', 's') + T(400, 560, 'drawn far larger than real size', 's'))
put(U, 'term.5',
    title('Climbing towards sugar')
    + ''.join(f'<circle cx="{560+ (i*37)%190}" cy="{150+(i*53)%330}" r="{4+ (i%3)*2}" fill="#f6c744" opacity=".75"/>' for i in range(34)) + dcirc(660, 310, 140, YEL, 4)
    + '<path d="M90,500 C110,470 150,500 190,455 C210,430 175,400 215,375 C260,350 240,310 295,300 C340,290 330,250 380,255 C430,260 440,220 500,230 C540,238 560,300 600,300" fill="none" stroke="#1f2440" stroke-width="5" marker-end="url(#a)" stroke-linejoin="round"/>'
    + sc(el(0, 0, 24, 11, '#e8a03b'), 90, 500, 1.2) + T(110, 560, 'start', 's') + T(660, 510, 'sugar', 't'))
put(U, 'term.7',
    title('One part is switched on')
    + path('M40,400 C150,300 220,500 330,380 C420,290 480,460 580,360 C650,300 720,360 765,320', 'none', 14, '#bfa8e0')
    + '<path d="M330,380 C380,330 420,330 450,370 L455,420 C420,440 380,440 330,380Z" fill="none"/>'
    + f'<path d="M290,420 C310,400 320,385 330,380 C380,330 395,350 420,355" fill="none" stroke="{YEL}" stroke-width="22" stroke-linecap="round" opacity="0"/>'
    + glow(380, 340, 40) + path('M335,382 C360,355 385,340 420,345', 'none', 14, '#f6c744') + T(380, 270, 'one gene on', 't') + thin(380, 285, 380, 330) + T(400, 530, 'a long thread, a short lit part', 's'))
put(U, 'term.8',
    title('Chain, then folded tool')
    + path('M60,300 C100,260 140,340 180,300 C220,260 260,340 300,300', 'none', 16, '#e8a03b') + T(180, 400, 'long chain', 't') + arrow(330, 300, 410, 300)
    + path('M470,330 C460,230 560,220 570,290 C580,350 640,330 650,270 C655,220 720,230 725,300 C728,360 640,420 580,390 C520,375 480,400 470,330Z', 'none', 16, '#e8a03b')
    + T(595, 470, 'folds into a tool', 't'))
put(U, 'term.9',
    '<rect x="0" y="0" width="800" height="600" fill="#d9f0fa"/>' + path('M400,600 C380,500 420,420 400,330', 'none', 10, '#3f8a3c') + path('M470,600 C450,520 500,480 480,400', 'none', 10, '#5fae4a') + path('M330,600 C350,520 300,480 320,420', 'none', 10, '#5fae4a')
    + path('M400,330 C390,300 330,230 320,170 C360,150 440,150 480,170 C470,230 410,300 400,330Z', '#3d6fd6') + path('M322,172 C360,150 440,150 478,172 C440,190 360,190 322,172Z', '#7aa6f0')
    + ''.join(thin(330 + i * 20, 168 + (3 - abs(i - 3)) * 0, 330 + i * 20, 150, INK, 3) for i in range(8))
    + T(600, 220, 'Stentor', 't') + T(600, 255, 'one cell', 's') + T(180, 560, 'pond weed', 's'))
put(U, 'term.10',
    title('A cell that chases')
    + path('M130,320 C100,240 220,200 290,230 C370,230 440,270 520,285 C560,290 565,325 520,330 C450,335 400,350 360,380 C320,430 200,430 150,380 C110,360 130,320 130,320Z', '#f4e2c2') + circ(215, 320, 38, '#8a6bb0') + circ(630, 300, 22, '#e8a03b') + ''.join(path(f'M{652},{290+i*10} q22,{(i-1)*6} 38,{(i-1)*8}', 'none', 3) for i in range(3))
    + T(215, 460, 'big cell', 's') + T(640, 360, 'smaller cell', 's'))
put(U, 'term.12',
    title('A cell with a nucleus') + circ(400, 310, 190, '#f7e3b0') + circ(400, 310, 70, '#a77bc0')
    + T(660, 150, 'nucleus', 't') + thin(600, 165, 440, 270, INK, 3) + T(170, 520, 'cell', 't') + thin(230, 500, 290, 440, INK, 3))
def net_edge(a, b, w): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
nodes = [(150, 200), (330, 130), (520, 190), (680, 140), (230, 380), (430, 330), (620, 400), (380, 500), (110, 520)]
edges = [(0, 1, 12), (1, 2, 2), (2, 3, 12), (0, 4, 2), (1, 5, 12), (2, 5, 2), (2, 6, 12), (4, 5, 2), (5, 7, 12), (4, 8, 2), (5, 6, 2), (3, 6, 2), (4, 7, 12)]
put(U, 'term.13',
    ''.join(net_edge(nodes[a], nodes[b], w) for a, b, w in edges) + ''.join(circ(x, y, 24, YEL) for x, y in nodes)
    + rect(520, 500, 260, 80, '#fff', 10) + thin(540, 525, 610, 525, INK, 12) + T(630, 533, 'strong', 's', 'start') + thin(540, 560, 610, 560, INK, 2) + T(630, 568, 'weak', 's', 'start'))
def stem_bend(x, ang, y0=480):
    r = math.radians(ang); L = 190
    x1, y1 = x + L * math.sin(r), y0 - L * math.cos(r)
    return path(f'M{x},{y0} L{x1:.0f},{y1:.0f}', 'none', 10, '#5fae4a') + circ(round(x1), round(y1), 14, '#7ab648') + rect(x - 30, y0, 60, 14, '#a9794a', 4)
put(U, 'term.14',
    title('The same puff each time')
    + ''.join(stem_bend(110 + i * 145, a) for i, a in enumerate((60, 38, 22, 10, 3))) + ''.join(T(110 + i * 145 - 10, 540, str(i + 1), 't') for i in range(5))
    + ''.join(arrow(60 + i * 145, 230, 100 + i * 145, 260) .replace('y2="260"', 'y2="265"') for i in range(5)) + T(400, 110, 'less bend each time', 't'))
put(U, 'term.15',
    title('Avoiding its own trail')
    + rect(60, 330, 680, 140, '#a9794a', 30) + ''.join(el(60, 400, 30, 70, '#c9a070') for _ in (0,))
    + ''.join(circ(150 + i * 62, 400 + (i % 2) * 18 - 9, 9, '#f6c744') for i in range(7))
    + path('M640,360 C680,350 700,400 650,420 C610,430 590,380 640,360Z', '#f6c744') + curve('M640,340 C600,290 560,290 520,310').replace('stroke', 'stroke') + T(400, 250, 'its trail', 't') + thin(400, 262, 330, 385, INK, 3) + T(560, 280, 'turns away', 's'))
put(U, 'term.16',
    title('Ions pass through a gap')
    + rect(340, 80, 120, 200, '#e8a03b', 10) + rect(340, 330, 120, 200, '#e8a03b', 10)
    + ''.join(circ(120 + i * 70, 280 + (i % 3) * 30, 20, c) + T(120 + i * 70, 290 + (i % 3) * 30, s_, 's') for i, (c, s_) in enumerate(((RED, '+'), (BLUE, '−'), (RED, '+'))))
    + ''.join(circ(580 + i * 60, 300 + (i % 2) * 50, 20, c) + T(580 + i * 60, 310 + (i % 2) * 50, s_, 's') for i, (c, s_) in enumerate(((BLUE, '−'), (RED, '+'), (RED, '+'))))
    + arrow(300, 305, 520, 305) + T(400, 590, 'cell wall with a gap', 's'))
put(U, 'term.17',
    title('A signal rippling along')
    + ''.join(rect(40 + i * 92, 230, 84, 120, '#cfe9c0', 18) + circ(82 + i * 92, 290, 14, '#8a6bb0') for i in range(8))
    + ''.join(circ(82 + i * 92, 200, 8 + 2 * (i % 3), YEL) for i in (1, 4, 7))
    + ''.join(circ(110 + i * 92, 420 + (i % 2) * 18, 9, '#f6c744') for i in range(7))
    + arrow(80, 500, 700, 500) + T(400, 560, 'signal passes from cell to cell', 's'))
put(U, 'term.18',
    '<rect x="0" y="100" width="800" height="500" fill="#c9a070"/>' + title('A message down the root')
    + path('M360,60 L360,150', 'none', 22, '#5fae4a')
    + path('M330,120 L330,380 C330,440 370,490 400,520 C430,490 470,440 470,380 L470,120Z', '#f4e2c2')
    + ''.join(thin(335, y, 465, y, '#c9b080', 2) for y in range(160, 400, 40))
    + path('M400,490 L400,230', 'none', 8, RED, 'marker-end="url(#a)"')
    + dcirc(400, 250, 90, GREEN, 4) + T(620, 245, 'bending part', 't') + thin(545, 245, 500, 245, INK, 3)
    + T(620, 500, 'root tip', 't') + thin(545, 495, 430, 505, INK, 3) + T(190, 340, 'chemical', 's') + T(190, 365, 'message', 's') + thin(250, 340, 395, 340, INK, 2))
put(U, 'term.19',
    '<rect x="0" y="300" width="800" height="300" fill="#a9794a"/><rect x="0" y="0" width="800" height="300" fill="#d9f0fa"/>' + title('A seed knows which way is down')
    + g(el(0, 0, 50, 30, '#8a5a2b') + path('M-30,-5 Q0,-20 30,-5', 'none', 3), 400, 300, 1.6, 30)
    + arrow(400, 390, 400, 540) + T(520, 470, 'gravity', 't'))
cells = ''.join(rect(215 + c * 62, 140 + r * 66, 56, 60, '#fff6e0', 6) for r in range(5) for c in range(6))
grains = ''.join(circ(230 + c * 62 + j * 14, 190 + r * 66 + (j % 2) * 3, 6, '#3a2a1a') for r in range(1, 5) for c in range(1, 5) for j in range(3))
put(U, 'term.20',
    title('Grains settle in root cells')
    + path('M200,120 L200,380 C200,470 330,520 400,540 C470,520 600,470 600,380 L600,120Z', '#f4e2c2') + cells + grains
    + T(690, 300, 'dark grains', 't') + T(690, 332, 'sink down', 's') + thin(600, 310, 520, 310, INK, 3) + T(400, 580, 'root tip, cut open', 's'))
put(U, 'term.22',
    f'<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'Fungal threads spread')
    + ''.join(f'<path d="M{x0},{y0} C{x0+80},{y0-60} {x0+160},{y0+60} {x0+260},{y0+20}" fill="none" stroke="#fff6e0" stroke-width="{w}" stroke-linecap="round"/>'
              for x0, y0, w in ((60, 300, 6), (100, 200, 4), (90, 400, 4), (300, 180, 3), (300, 420, 3), (340, 300, 5), (480, 250, 3), (480, 360, 3), (200, 120, 2), (260, 480, 2)))
    + ''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#fff6e0" stroke-width="3" stroke-linecap="round"/>' for a, b, c, d in ((200, 280, 270, 200), (270, 200, 330, 240), (350, 320, 420, 420), (420, 420, 500, 380), (200, 380, 270, 450), (560, 240, 640, 200), (560, 240, 650, 300), (620, 380, 700, 330))), '#6b4a3a')
put(U, 'term.23',
    '<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'One thread, one branch')
    + '<path d="M60,360 C200,360 300,300 420,300 C520,300 600,280 740,280" fill="none" stroke="#fff6e0" stroke-width="7" stroke-linecap="round"/>'
    + '<path d="M420,300 C440,250 470,220 500,160" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round"/>'
    + TW(540, 140, 'branch', 'start') + TW(100, 420, 'thread', 'start'), '#6b4a3a')
put(U, 'term.24',
    '<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'Root wrapped in fungal threads')
    + path('M400,80 C380,200 440,300 400,420 C380,480 400,520 420,560', 'none', 40, '#f2c99a')
    + ''.join(f'<path d="M{400+((i*53)%60)-30},{100+i*28} C{300-(i*37)%80},{110+i*28-30} {250-(i*17)%60},{90+i*28} {180},{120+i*28+((i*19)%50)-25}" fill="none" stroke="#fff6e0" stroke-width="2.5"/>' for i in range(16))
    + ''.join(f'<path d="M{400},{120+i*28} C{500+(i*23)%90},{100+i*28-20} {560+(i*31)%80},{140+i*28} {640},{110+i*28+((i*41)%60)-30}" fill="none" stroke="#fff6e0" stroke-width="2.5"/>' for i in range(16))
    + TW(630, 560, 'fungal threads', 'end') + TW(190, 560, 'root', 'start'), '#6b4a3a')
put(U, 'term.25',
    '<rect width="800" height="600" fill="#bfe3f5"/>' + ground(520, '#7a5a3a')
    + sc(path('M-15,0 L-15,150 L15,150 L15,0Z', '#f3ead6') + path('M-140,0 C-140,-150 140,-150 140,0Z', '#e8a03b') + ''.join(thin(-130 + i * 22, 2, -130 + i * 22 + (0), 40, '#c97a2b', 3) for i in range(13)) + path('M-140,0 L140,0', 'none', 5), 400, 340, 1.3)
    + ''.join(f'<circle cx="{300+(i*47)%210}" cy="{410+(i*83)%100}" r="3.5" fill="#8a6a42" opacity=".8"/>' for i in range(28))
    + T(400, 570, 'Dust-fine spores drift from the gills', 's').replace('y="570"', 'y="585"').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:0"')
    + title('Spores falling'))
put(U, 'term.26',
    title('A nerve cell')
    + ''.join(path(f'M{190+int(60*math.cos(a))},{300+int(60*math.sin(a))} L{110+int(120*math.cos(a))},{300+int(130*math.sin(a))}', 'none', 8, '#bfa8e0') for a in [k * math.pi / 3 + math.pi / 2 + .5 for k in range(3)])
    + path('M240,300 L560,300', 'none', 14, '#bfa8e0') + circ(200, 300, 62, '#bfa8e0') + circ(200, 300, 24, '#8a6bb0')
    + ''.join(path(f'M560,300 L{700+dx},{300+dy}', 'none', 7, '#bfa8e0') for dx, dy in ((40, -110), (60, -40), (60, 40), (40, 110)))
    + ''.join(circ(700 + dx, 300 + dy, 10, '#bfa8e0') for dx, dy in ((40, -110), (60, -40), (60, 40), (40, 110)))
    + T(200, 430, 'body', 't') + T(400, 350, 'long tail', 't') + T(690, 500, 'branching ends', 't'))
branchpts = {}
tips = ((100, 230, 'bacteria'), (190, 200, 'fungi'), (300, 185, 'plants'), (500, 185, 'animals'), (710, 230, 'slime moulds'))
put(U, 'term.27',
    title('Thinking all through the tree of life')
    + path('M400,560 L400,400', 'none', 22, '#a9794a') + path('M400,430 C330,400 250,360 150,300', 'none', 14, '#a9794a') + path('M400,430 C470,400 550,360 650,300', 'none', 14, '#a9794a')
    + path('M400,400 L400,300', 'none', 12, '#a9794a') + path('M400,330 C350,290 330,250 300,185', 'none', 7, '#a9794a') + path('M400,330 C450,290 470,250 500,185', 'none', 7, '#a9794a')
    + path('M150,300 L100,230', 'none', 5, '#a9794a') + path('M650,300 L710,230', 'none', 5, '#a9794a') + path('M150,300 L190,200', 'none', 4, '#a9794a')
    + ''.join(circ(x, y, 15, YEL) + T(x, y - 28, w, 's') for x, y, w in tips) + T(400, 600 - 5, 'a yellow dot marks thinking', 's'))
put(U, 'term.29',
    title('Three ways to keep things')
    + rect(100, 190, 170, 220, '#fff', 8) + ''.join(thin(120, 225 + i * 32, 250, 225 + i * 32, '#8fa0d0', 3) for i in range(5)) + rect(100, 190, 28, 220, ORG, 8)
    + path('M400,150 C360,200 440,230 400,290 C360,340 440,360 405,420', 'none', 10, '#c9a35a')
    + ''.join(circ(400 + (i % 2) * 10 - 5, 190 + i * 55, 14, '#8a6a42') for i in range(4))
    + rect(540, 170, 130, 250, '#2a2f55', 20) + rect(552, 200, 106, 180, '#8fe0c8', 4) + circ(605, 400, 8, STEEL)
    + T(185, 470, 'notebook', 's') + T(405, 470, 'knotted cord', 's') + T(605, 470, 'phone', 's'))

U = 'sci.mind.thinking-without-brains.L5'
put(U, 'term.0',
    title('Any living thing can')
    + rect(200, 100, 400, 410, '#fff', 14) + ''.join(
        circ(250, 170 + i * 72, 18, c) + T(300, 180 + i * 72, w, 't', 'start') for i, (w, c) in enumerate((('sense', BLUE), ('weigh', ORG), ('choose', GREEN), ('act', RED), ('remember', PURP)))))
put(U, 'term.1',
    '<rect x="0" y="260" width="800" height="80" fill="#f4c28a"/>' + '<rect x="0" y="250" width="800" height="12" fill="#c9854a" stroke="#1f2440" stroke-width="3"/><rect x="0" y="338" width="800" height="12" fill="#c9854a" stroke="#1f2440" stroke-width="3"/>'
    + title('A key fits a lock') + rect(340, 245, 120, 22, CREAM, 0, 'style="stroke:none"')
    + path('M345,262 L345,300 Q400,320 455,300 L455,262Z', '#8a6bb0') + T(400, 290, 'lock', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + path('M400,120 L400,215 M400,160 L420,160 M400,190 L415,190', 'none', 8) + circ(400, 105, 32, YEL) + circ(400, 105, 12, CREAM)
    + path('M385,215 L415,215 L415,240 L385,240Z', YEL)
    + T(600, 130, 'chemical "key"', 't') + T(140, 450, 'cell skin', 't') + thin(190, 435, 230, 350, INK, 3))
put(U, 'term.2',
    title('A cell')
    + circ(400, 310, 190, '#d9f0fa').replace('class="o"', 'class="o" style="stroke-width:3"') + ''.join(circ(300 + (i * 97) % 200, 210 + (i * 131) % 200, 6, '#7bbfe0') for i in range(14))
    + T(660, 150, 'thin skin', 't') + thin(630, 160, 560, 220, INK, 3) + T(160, 520, 'watery inside', 't') + thin(250, 500, 330, 400, INK, 3))
bact = lambda: el(0, 0, 38, 16, '#e8a03b') + ''.join(path(f'M-38,{y} q-14,{dy} -26,{dy}', 'none', 3) for y, dy in ((-4, -8), (4, 8)))
put(U, 'term.3',
    title('Three kinds of life')
    + sc(bact(), 170, 330, 1.7) + sc(mush(0, 0, 1.3), 400, 330) + sc(path('M0,100 L0,0', 'none', 8, '#5fae4a') + el(-30, -10, 40, 20, '#7ab648', -30) + el(32, -40, 40, 20, '#7ab648', 30) + el(0, 100, 50, 14, '#a9794a'), 640, 300, 1.3)
    + T(160, 480, 'bacterium', 't') + T(400, 480, 'mushroom', 't') + T(640, 480, 'sprout', 't'))
put(U, 'term.4',
    title('Smaller than a full stop')
    + circ(500, 300, 110, INK) + T(500, 445, 'a full stop', 't')
    + f'<g transform="translate(150 300)">' + el(0, 0, 40, 16, '#e8a03b') + ''.join(path(f'M-40,{y} q-28,{dy} -52,{y*0+dy//2}', 'none', 3) for y, dy in ((-6, -16), (0, 16)))
    + ''.join(path(f'M40,{y} q30,{dy} 50,{dy}', 'none', 3) for y, dy in ((0, -16), (6, 16))) + '</g>'
    + T(150, 380, 'rod-shaped cell', 's') + T(400, 560, 'drawn far larger than real size', 's'))
put(U, 'term.5',
    title('Climbing towards sugar')
    + ''.join(f'<circle cx="{560+ (i*37)%190}" cy="{150+(i*53)%330}" r="{4+ (i%3)*2}" fill="#f6c744" opacity=".75"/>' for i in range(34)) + dcirc(660, 310, 140, YEL, 4)
    + '<path d="M90,500 C110,470 150,500 190,455 C210,430 175,400 215,375 C260,350 240,310 295,300 C340,290 330,250 380,255 C430,260 440,220 500,230 C540,238 560,300 600,300" fill="none" stroke="#1f2440" stroke-width="5" marker-end="url(#a)" stroke-linejoin="round"/>'
    + sc(el(0, 0, 24, 11, '#e8a03b'), 90, 500, 1.2) + T(110, 560, 'start', 's') + T(660, 510, 'sugar', 't'))
put(U, 'term.7',
    title('One part is switched on')
    + path('M40,400 C150,300 220,500 330,380 C420,290 480,460 580,360 C650,300 720,360 765,320', 'none', 14, '#bfa8e0')
    + '<path d="M330,380 C380,330 420,330 450,370 L455,420 C420,440 380,440 330,380Z" fill="none"/>'
    + f'<path d="M290,420 C310,400 320,385 330,380 C380,330 395,350 420,355" fill="none" stroke="{YEL}" stroke-width="22" stroke-linecap="round" opacity="0"/>'
    + glow(380, 340, 40) + path('M335,382 C360,355 385,340 420,345', 'none', 14, '#f6c744') + T(380, 270, 'one gene on', 't') + thin(380, 285, 380, 330) + T(400, 530, 'a long thread, a short lit part', 's'))
put(U, 'term.8',
    title('Chain, then folded tool')
    + path('M60,300 C100,260 140,340 180,300 C220,260 260,340 300,300', 'none', 16, '#e8a03b') + T(180, 400, 'long chain', 't') + arrow(330, 300, 410, 300)
    + path('M470,330 C460,230 560,220 570,290 C580,350 640,330 650,270 C655,220 720,230 725,300 C728,360 640,420 580,390 C520,375 480,400 470,330Z', 'none', 16, '#e8a03b')
    + T(595, 470, 'folds into a tool', 't'))
put(U, 'term.9',
    '<rect x="0" y="0" width="800" height="600" fill="#d9f0fa"/>' + path('M400,600 C380,500 420,420 400,330', 'none', 10, '#3f8a3c') + path('M470,600 C450,520 500,480 480,400', 'none', 10, '#5fae4a') + path('M330,600 C350,520 300,480 320,420', 'none', 10, '#5fae4a')
    + path('M400,330 C390,300 330,230 320,170 C360,150 440,150 480,170 C470,230 410,300 400,330Z', '#3d6fd6') + path('M322,172 C360,150 440,150 478,172 C440,190 360,190 322,172Z', '#7aa6f0')
    + ''.join(thin(330 + i * 20, 168 + (3 - abs(i - 3)) * 0, 330 + i * 20, 150, INK, 3) for i in range(8))
    + T(600, 220, 'Stentor', 't') + T(600, 255, 'one cell', 's') + T(180, 560, 'pond weed', 's'))
put(U, 'term.10',
    title('A cell that chases')
    + path('M130,320 C100,240 220,200 290,230 C370,230 440,270 520,285 C560,290 565,325 520,330 C450,335 400,350 360,380 C320,430 200,430 150,380 C110,360 130,320 130,320Z', '#f4e2c2') + circ(215, 320, 38, '#8a6bb0') + circ(630, 300, 22, '#e8a03b') + ''.join(path(f'M{652},{290+i*10} q22,{(i-1)*6} 38,{(i-1)*8}', 'none', 3) for i in range(3))
    + T(215, 460, 'big cell', 's') + T(640, 360, 'smaller cell', 's'))
put(U, 'term.12',
    title('A cell with a nucleus') + circ(400, 310, 190, '#f7e3b0') + circ(400, 310, 70, '#a77bc0')
    + T(660, 150, 'nucleus', 't') + thin(600, 165, 440, 270, INK, 3) + T(170, 520, 'cell', 't') + thin(230, 500, 290, 440, INK, 3))
def net_edge(a, b, w): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
nodes = [(150, 200), (330, 130), (520, 190), (680, 140), (230, 380), (430, 330), (620, 400), (380, 500), (110, 520)]
edges = [(0, 1, 12), (1, 2, 2), (2, 3, 12), (0, 4, 2), (1, 5, 12), (2, 5, 2), (2, 6, 12), (4, 5, 2), (5, 7, 12), (4, 8, 2), (5, 6, 2), (3, 6, 2), (4, 7, 12)]
put(U, 'term.13',
    ''.join(net_edge(nodes[a], nodes[b], w) for a, b, w in edges) + ''.join(circ(x, y, 24, YEL) for x, y in nodes)
    + rect(520, 500, 260, 80, '#fff', 10) + thin(540, 525, 610, 525, INK, 12) + T(630, 533, 'strong', 's', 'start') + thin(540, 560, 610, 560, INK, 2) + T(630, 568, 'weak', 's', 'start'))
def stem_bend(x, ang, y0=480):
    r = math.radians(ang); L = 190
    x1, y1 = x + L * math.sin(r), y0 - L * math.cos(r)
    return path(f'M{x},{y0} L{x1:.0f},{y1:.0f}', 'none', 10, '#5fae4a') + circ(round(x1), round(y1), 14, '#7ab648') + rect(x - 30, y0, 60, 14, '#a9794a', 4)
put(U, 'term.14',
    title('The same puff each time')
    + ''.join(stem_bend(110 + i * 145, a) for i, a in enumerate((60, 38, 22, 10, 3))) + ''.join(T(110 + i * 145 - 10, 540, str(i + 1), 't') for i in range(5))
    + ''.join(arrow(60 + i * 145, 230, 100 + i * 145, 260) .replace('y2="260"', 'y2="265"') for i in range(5)) + T(400, 110, 'less bend each time', 't'))
put(U, 'term.15',
    title('Avoiding its own trail')
    + rect(60, 330, 680, 140, '#a9794a', 30) + ''.join(el(60, 400, 30, 70, '#c9a070') for _ in (0,))
    + ''.join(circ(150 + i * 62, 400 + (i % 2) * 18 - 9, 9, '#f6c744') for i in range(7))
    + path('M640,360 C680,350 700,400 650,420 C610,430 590,380 640,360Z', '#f6c744') + curve('M640,340 C600,290 560,290 520,310').replace('stroke', 'stroke') + T(400, 250, 'its trail', 't') + thin(400, 262, 330, 385, INK, 3) + T(560, 280, 'turns away', 's'))
put(U, 'term.16',
    title('Ions pass through a gap')
    + rect(340, 80, 120, 200, '#e8a03b', 10) + rect(340, 330, 120, 200, '#e8a03b', 10)
    + ''.join(circ(120 + i * 70, 280 + (i % 3) * 30, 20, c) + T(120 + i * 70, 290 + (i % 3) * 30, s_, 's') for i, (c, s_) in enumerate(((RED, '+'), (BLUE, '−'), (RED, '+'))))
    + ''.join(circ(580 + i * 60, 300 + (i % 2) * 50, 20, c) + T(580 + i * 60, 310 + (i % 2) * 50, s_, 's') for i, (c, s_) in enumerate(((BLUE, '−'), (RED, '+'), (RED, '+'))))
    + arrow(300, 305, 520, 305) + T(400, 590, 'cell wall with a gap', 's'))
put(U, 'term.17',
    title('A signal rippling along')
    + ''.join(rect(40 + i * 92, 230, 84, 120, '#cfe9c0', 18) + circ(82 + i * 92, 290, 14, '#8a6bb0') for i in range(8))
    + ''.join(circ(82 + i * 92, 200, 8 + 2 * (i % 3), YEL) for i in (1, 4, 7))
    + ''.join(circ(110 + i * 92, 420 + (i % 2) * 18, 9, '#f6c744') for i in range(7))
    + arrow(80, 500, 700, 500) + T(400, 560, 'signal passes from cell to cell', 's'))
put(U, 'term.18',
    '<rect x="0" y="100" width="800" height="500" fill="#c9a070"/>' + title('A message down the root')
    + path('M360,60 L360,150', 'none', 22, '#5fae4a')
    + path('M330,120 L330,380 C330,440 370,490 400,520 C430,490 470,440 470,380 L470,120Z', '#f4e2c2')
    + ''.join(thin(335, y, 465, y, '#c9b080', 2) for y in range(160, 400, 40))
    + path('M400,490 L400,230', 'none', 8, RED, 'marker-end="url(#a)"')
    + dcirc(400, 250, 90, GREEN, 4) + T(620, 245, 'bending part', 't') + thin(545, 245, 500, 245, INK, 3)
    + T(620, 500, 'root tip', 't') + thin(545, 495, 430, 505, INK, 3) + T(190, 340, 'chemical', 's') + T(190, 365, 'message', 's') + thin(250, 340, 395, 340, INK, 2))
put(U, 'term.19',
    '<rect x="0" y="300" width="800" height="300" fill="#a9794a"/><rect x="0" y="0" width="800" height="300" fill="#d9f0fa"/>' + title('A seed knows which way is down')
    + g(el(0, 0, 50, 30, '#8a5a2b') + path('M-30,-5 Q0,-20 30,-5', 'none', 3), 400, 300, 1.6, 30)
    + arrow(400, 390, 400, 540) + T(520, 470, 'gravity', 't'))
cells = ''.join(rect(215 + c * 62, 140 + r * 66, 56, 60, '#fff6e0', 6) for r in range(5) for c in range(6))
grains = ''.join(circ(230 + c * 62 + j * 14, 190 + r * 66 + (j % 2) * 3, 6, '#3a2a1a') for r in range(1, 5) for c in range(1, 5) for j in range(3))
put(U, 'term.20',
    title('Grains settle in root cells')
    + path('M200,120 L200,380 C200,470 330,520 400,540 C470,520 600,470 600,380 L600,120Z', '#f4e2c2') + cells + grains
    + T(690, 300, 'dark grains', 't') + T(690, 332, 'sink down', 's') + thin(600, 310, 520, 310, INK, 3) + T(400, 580, 'root tip, cut open', 's'))
put(U, 'term.22',
    f'<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'Fungal threads spread')
    + ''.join(f'<path d="M{x0},{y0} C{x0+80},{y0-60} {x0+160},{y0+60} {x0+260},{y0+20}" fill="none" stroke="#fff6e0" stroke-width="{w}" stroke-linecap="round"/>'
              for x0, y0, w in ((60, 300, 6), (100, 200, 4), (90, 400, 4), (300, 180, 3), (300, 420, 3), (340, 300, 5), (480, 250, 3), (480, 360, 3), (200, 120, 2), (260, 480, 2)))
    + ''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#fff6e0" stroke-width="3" stroke-linecap="round"/>' for a, b, c, d in ((200, 280, 270, 200), (270, 200, 330, 240), (350, 320, 420, 420), (420, 420, 500, 380), (200, 380, 270, 450), (560, 240, 640, 200), (560, 240, 650, 300), (620, 380, 700, 330))), '#6b4a3a')
put(U, 'term.23',
    '<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'One thread, one branch')
    + '<path d="M60,360 C200,360 300,300 420,300 C520,300 600,280 740,280" fill="none" stroke="#fff6e0" stroke-width="7" stroke-linecap="round"/>'
    + '<path d="M420,300 C440,250 470,220 500,160" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round"/>'
    + TW(540, 140, 'branch', 'start') + TW(100, 420, 'thread', 'start'), '#6b4a3a')
put(U, 'term.24',
    '<rect width="800" height="600" fill="#6b4a3a"/>' + TW(400, 52, 'Root wrapped in fungal threads')
    + path('M400,80 C380,200 440,300 400,420 C380,480 400,520 420,560', 'none', 40, '#f2c99a')
    + ''.join(f'<path d="M{400+((i*53)%60)-30},{100+i*28} C{300-(i*37)%80},{110+i*28-30} {250-(i*17)%60},{90+i*28} {180},{120+i*28+((i*19)%50)-25}" fill="none" stroke="#fff6e0" stroke-width="2.5"/>' for i in range(16))
    + ''.join(f'<path d="M{400},{120+i*28} C{500+(i*23)%90},{100+i*28-20} {560+(i*31)%80},{140+i*28} {640},{110+i*28+((i*41)%60)-30}" fill="none" stroke="#fff6e0" stroke-width="2.5"/>' for i in range(16))
    + TW(630, 560, 'fungal threads', 'end') + TW(190, 560, 'root', 'start'), '#6b4a3a')
put(U, 'term.25',
    '<rect width="800" height="600" fill="#bfe3f5"/>' + ground(520, '#7a5a3a')
    + sc(path('M-15,0 L-15,150 L15,150 L15,0Z', '#f3ead6') + path('M-140,0 C-140,-150 140,-150 140,0Z', '#e8a03b') + ''.join(thin(-130 + i * 22, 2, -130 + i * 22 + (0), 40, '#c97a2b', 3) for i in range(13)) + path('M-140,0 L140,0', 'none', 5), 400, 340, 1.3)
    + ''.join(f'<circle cx="{300+(i*47)%210}" cy="{410+(i*83)%100}" r="3.5" fill="#8a6a42" opacity=".8"/>' for i in range(28))
    + T(400, 570, 'Dust-fine spores drift from the gills', 's').replace('y="570"', 'y="585"').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:0"')
    + title('Spores falling'))
put(U, 'term.26',
    title('A nerve cell')
    + ''.join(path(f'M{190+int(60*math.cos(a))},{300+int(60*math.sin(a))} L{110+int(120*math.cos(a))},{300+int(130*math.sin(a))}', 'none', 8, '#bfa8e0') for a in [k * math.pi / 3 + math.pi / 2 + .5 for k in range(3)])
    + path('M240,300 L560,300', 'none', 14, '#bfa8e0') + circ(200, 300, 62, '#bfa8e0') + circ(200, 300, 24, '#8a6bb0')
    + ''.join(path(f'M560,300 L{700+dx},{300+dy}', 'none', 7, '#bfa8e0') for dx, dy in ((40, -110), (60, -40), (60, 40), (40, 110)))
    + ''.join(circ(700 + dx, 300 + dy, 10, '#bfa8e0') for dx, dy in ((40, -110), (60, -40), (60, 40), (40, 110)))
    + T(200, 430, 'body', 't') + T(400, 350, 'long tail', 't') + T(690, 500, 'branching ends', 't'))
branchpts = {}
put(U, 'term.27',
    title('Thinking, all through the tree of life')
    + path('M400,560 L400,400', 'none', 22, '#a9794a') + path('M400,430 C330,400 250,360 150,300', 'none', 14, '#a9794a') + path('M400,430 C470,400 550,360 650,300', 'none', 14, '#a9794a')
    + path('M400,400 L400,300', 'none', 12, '#a9794a') + path('M400,330 C350,290 330,250 300,190', 'none', 7, '#a9794a') + path('M400,330 C450,290 470,250 500,190', 'none', 7, '#a9794a')
    + path('M150,300 L100,230', 'none', 5, '#a9794a') + path('M650,300 L710,230', 'none', 5, '#a9794a') + path('M150,300 L190,210', 'none', 4, '#a9794a')
    + ''.join(circ(x, y, 17, YEL) + T(x, y + 8, '✦', 's').replace('class="s"', 'class="s" style="stroke:none"') for x, y in ((100, 230), (190, 210), (300, 190), (500, 190), (710, 230), (400, 270)))
    + T(100, 190, 'bacteria', 's') + T(190, 168, 'fungi', 's') + T(300, 148, 'plants', 's') + T(500, 148, 'animals', 's') + T(710, 190, 'slime moulds', 's') + T(400, 228, 'thin branch', 's').replace('y="228"', 'y="230"').replace('x="400"', 'x="400"') .replace('thin branch', ''))
put(U, 'term.29',
    title('Sorting into piles')
    + ''.join(rect(95 + k * 235, 280 + (i % 2) * 6 - i * 28, 150, 100, c, 10) for k, c in enumerate((BLUE, GREEN, ORG)) for i in range(3))
    + ''.join(T(170 + k * 235, 345 - 56 + 8, w, 't') for k, w in enumerate(('sense', 'decide', 'act')))
    + ''.join(rect(95 + k * 235, 450, 150, 56, '#fff', 8) + T(170 + k * 235, 488, w, 's') for k, w in enumerate(('pile 1', 'pile 2', 'pile 3'))))
put(U, 'term.31',
    title('A jab, then memory cells')
    + g(rect(-100, -22, 150, 44, '#e6f0f5', 6) + rect(50, -6, 70, 12, STEEL, 2) + rect(120, -2, 80, 4, STEEL, 1) + rect(-130, -32, 30, 64, BLUE, 6) + rect(-130, -8, -60, 16, STEEL, 2) + rect(-100, -12, 100, 24, '#8fd0a8', 2), 260, 200, 1.1, 0)
    + ''.join(circ(110 + i * 105, 400, 40, '#cfe9c0') + circ(110 + i * 105, 400, 15, '#8a6bb0') for i in range(6))
    + T(400, 505, 'memory cells wait, ready', 't') + T(400, 560, 'to meet the germ again', 's'))

# ======================= sci.motion.momentum.L5 =======================
U = 'sci.motion.momentum.L5'
def moon(x, y, r=40): return circ(x, y, r, '#f4efe0') + circ(x - 12, y - 8, 7, '#ddd6c0') + circ(x + 14, y + 12, 9, '#ddd6c0')
def toycar(cx, cy, col, flip=1):
    return sc(path('M-60,0 L-60,-24 L-35,-28 L-20,-50 L28,-50 L45,-28 L62,-24 L62,0Z', col) + circ(-32, 2, 15, '#444') + circ(36, 2, 15, '#444') + path('M-12,-30 L-2,-45 L20,-45 L20,-30Z', SKY), cx, cy, flip) if flip == 1 else f'<g transform="translate({cx} {cy}) scale(-1 1)">' + path('M-60,0 L-60,-24 L-35,-28 L-20,-50 L28,-50 L45,-28 L62,-24 L62,0Z', col) + circ(-32, 2, 15, '#444') + circ(36, 2, 15, '#444') + path('M-12,-30 L-2,-45 L20,-45 L20,-30Z', SKY) + '</g>'
put(U, 'term.0',
    title('Same total, moved around')
    + rect(70, 200, 240, 200, '#fff', 10) + rect(490, 200, 240, 200, '#fff', 10)
    + ''.join(circ(120 + (i % 4) * 45, 260 + (i // 4) * 45, 18, '#f6c744') for i in range(7)) + T(190, 440, "shop's till", 't') + T(610, 440, 'credit book', 't')
    + rect(520, 220, 180, 160, '#f2c99a', 6) + ''.join(thin(535, 250 + i * 28, 685, 250 + i * 28, '#a9794a', 3) for i in range(5)) + arrow(330, 300, 470, 300) + arrow(470, 330, 330, 330)
    + T(400, 530, 'the total stays the same', 's'))
put(U, 'term.1',
    title('Every rupee in and out')
    + rect(150, 100, 500, 400, '#e8a03b', 10) + rect(175, 125, 450, 350, '#fff', 4) + thin(400, 125, 400, 475, INK, 4) + thin(175, 175, 625, 175, INK, 4)
    + T(287, 160, 'came in', 's') + T(512, 160, 'went out', 's')
    + ''.join(thin(195, 215 + i * 50, 380, 215 + i * 50, '#8fa0d0', 3) + thin(420, 215 + i * 50, 605, 215 + i * 50, '#d08f8f', 3) for i in range(6))
    + ''.join(T(360, 207 + i * 50, '₹', 's', 'end') for i in range(5)) + ''.join(T(585, 207 + i * 50, '₹', 's', 'end') for i in range(5)))
put(U, 'term.2',
    title('Which account is closed?')
    + rect(60, 300, 300, 24, '#a9794a', 4) + rect(80, 324, 20, 150, '#a9794a', 2) + rect(320, 324, 20, 150, '#a9794a', 2) + circ(150, 280, 18, BLUE) + arrow(175, 280, 250, 280)
    + f'<rect x="40" y="215" width="340" height="270" rx="16" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="10 8"/>'
    + T(210, 530, 'marble + table: closed', 's') + circ(590, 350, 18, BLUE) + arrow(615, 350, 700, 350) + dcirc(590, 350, 60, RED, 5) + T(590, 530, 'marble alone: not closed', 's'))
put(U, 'term.3',
    title('Energy moves between pockets')
    + rect(90, 200, 220, 240, '#fff', 14) + rect(490, 200, 220, 240, '#fff', 14)
    + rect(90, 300, 220, 140, '#f28c28', 14) + rect(490, 360, 220, 80, '#f28c28', 14) + T(200, 250, 'spring', 's') + T(200, 275, 'pocket', 's') + T(600, 250, 'movement', 's') + T(600, 275, 'pocket', 's')
    + curve('M320,320 C380,260 420,260 480,320') + T(400, 400, 'let go', 's')
    + path('M130,150 l20,-18 l20,18 l20,-18 l20,18 l20,-18 l20,18 l20,-18', 'none', 5) + circ(620, 140, 22, BLUE) + arrow(650, 140, 720, 140))
put(U, 'term.8',
    title('A collision')
    + rect(60, 220, 680, 220, '#e8c98a', 14) + circ(250, 330, 48, '#fff6e0') + circ(250, 330, 28, '#e8593b') + circ(540, 330, 48, '#2a2a3a') + circ(540, 330, 28, '#555')
    + arrow(80, 330, 190, 330) + path('M360,330 l12,-30 l12,30 l30,12 l-30,12 l-12,30 l-12,-30 l-30,-12Z', YEL).replace('M360', 'M395') + T(400, 500, 'two coins meet: a collision', 's'))
put(U, 'term.9',
    title('Before and after: same total')
    + T(100, 130, 'before', 't', 'start') + rect(150, 170, 120, 70, BLUE, 8) + circ(175, 250, 15, '#444') + circ(245, 250, 15, '#444') + arrow(280, 205, 400, 205) + rect(500, 170, 120, 70, GREY, 8) + circ(525, 250, 15, '#444') + circ(595, 250, 15, '#444') + T(340, 295, '3 units', 's')
    + T(100, 380, 'after', 't', 'start') + rect(150, 420, 120, 70, BLUE, 8) + circ(175, 500, 15, '#444') + circ(245, 500, 15, '#444') + arrow(280, 455, 330, 455) + rect(500, 420, 120, 70, GREY, 8) + circ(525, 500, 15, '#444') + circ(595, 500, 15, '#444') + arrow(630, 455, 730, 455)
    + T(305, 545, '1', 's') + T(680, 545, '2', 's') + T(400, 575, '1 + 2 = 3', 't'))
put(U, 'term.11',
    title('About one joule')
    + rect(120, 460, 240, 24, '#a9794a', 4) + rect(140, 484, 20, 80, '#a9794a', 2) + rect(320, 484, 20, 80, '#a9794a', 2)
    + circ(240, 435, 28, RED) + path('M240,408 q5,-14 16,-16', 'none', 4, '#5a9a3a') + dashed([(240, 400), (240, 150)], '#8f8f98') + arrow(240, 400, 240, 160)
    + circ(240, 120, 28, RED) + thin(320, 120, 400, 120, INK, 3) + T(540, 100, 'about 1 joule', 't') + T(540, 135, 'to lift an apple', 's') + T(540, 165, '(100 g) up 1 metre', 's') + thin(130, 120, 190, 120, INK, 3))
put(U, 'term.12',
    title('One count for all energy')
    + path('M90,300 L90,370 C90,400 250,400 250,370 L250,300Z', '#fff') + ''.join(circ(125 + i * 32, 290, 20, c) for i, c in enumerate((RED, '#f6c744', GREEN, ORG))) + T(170, 440, 'food', 't')
    + path('M330,300 C360,260 400,340 430,300 C460,260 490,340 510,300', 'none', 14, '#e8a03b') + T(420, 440, 'stretched band', 't')
    + car(655, 380, 1) + arrow(580, 330, 570, 330).replace('x2="570"', 'x2="545"') + T(660, 440, 'rolling car', 't')
    + rect(250, 500, 300, 60, '#fff', 12) + T(400, 540, 'all counted in joules', 's'))
put(U, 'term.15',
    title('Almost a perfect bounce')
    + rect(250, 480, 300, 40, STEEL, 6) + circ(300, 130, 26, GREY) + dashed([(300, 160), (300, 440)], INK) + dashed([(350, 440), (400, 150)], INK) + circ(400, 140, 26, '#d4d6dc') + arrow(300, 190, 300, 430).replace('class="o"', 'class="o" style="stroke-width:3"')
    + circ(325, 455, 26, GREY) + T(180, 130, 'dropped', 's') + T(520, 130, 'comes back up', 's') + T(400, 565, 'a steel ball on a steel plate', 's'))
put(U, 'term.21',
    '<rect x="0" y="0" width="800" height="600" fill="#d9f0fa"/>' + title('Marine Drive tide')
    + rect(60, 100, 40, 460, '#c9c0b0', 0) + rect(60, 100, 40, 460, '#c9c0b0', 0)
    + '<rect x="100" y="400" width="640" height="200" fill="#4aa3df" opacity=".9"/>' + '<path d="M100,400 q50,-18 100,0 t100,0 t100,0 t100,0 t100,0 t100,0" fill="none" stroke="#1f2440" stroke-width="4"/>'
    + dashed([(100, 220), (740, 220)], BLUE, 4) + '<rect x="100" y="220" width="640" height="380" fill="#4aa3df" opacity=".35"/>'
    + T(430, 200, 'high tide', 't') + T(430, 380, 'low tide', 't') + thin(670, 220, 670, 400, INK, 3) + T(690, 320, 'far apart', 's', 'start') .replace('x="690"', 'x="610"'))
put(U, 'term.22',
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + stars(30) + '<circle cx="400" cy="300" r="190" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 7"/>'
    + circ(400, 300, 60, BLUE) + path('M370,280 q20,-20 40,-5 q10,25 -15,35 q-20,10 -25,-30Z', GREEN).replace('M370,280', 'M380,280') + moon(400 + 190 * .7, 300 - 190 * .7, 26)
    + TW(400, 545, 'The Moon circles the Earth in about a month', 'middle') + TW(400, 95, 'one trip round', 'middle'), NIGHT)
put(U, 'term.24',
    title('Growth lines in a coral fossil')
    + path('M250,150 C200,300 260,430 400,470 C540,430 600,300 550,150Z', '#d9c9a3')
    + ''.join(path(f'M{262-i*0+ i*12},{170+i*0} C{235+i*14},{300} {280+i*14},{400-i*6} 400,{450-i*14} C{520-i*14},{400-i*6} {565-i*14},{300} {538-i*12},{170}', 'none', 2.5, '#9a8458') for i in range(1, 7))
    + T(670, 280, 'one line', 't') + T(670, 312, 'for each day', 't') + thin(590, 290, 500, 300, INK, 3) + T(400, 540, 'rock keeps the record', 's'))
put(U, 'term.30',
    title('A tiny dot passes a thick wall')
    + rect(330, 110, 140, 400, '#8f8f98', 6) + ''.join(thin(335, 150 + i * 70, 465, 150 + i * 70, '#6f6f78', 3) for i in range(5))
    + circ(150, 310, 18, BLUE) + arrow(190, 310, 300, 310) + dashed([(470, 310), (570, 310)], BLUE, 4) + circ(650, 310, 18, BLUE) + arrow(595, 310, 620, 310)
    + T(400, 560, 'rare, but real: it can appear on the far side', 's') + T(150, 360, 'dot', 's') + T(400, 100, 'thick wall', 's').replace('y="100"', 'y="95"'))
put(U, 'term.32',
    title('Atoms in a drop')
    + path('M200,150 C260,230 290,280 290,320 A90,90 0 0 1 110,320 C110,280 140,230 200,150Z', '#bfe3f5')
    + ''.join(circ(200 + dx, 335 + dy, 3.5, '#1f2440') for dx in range(-60, 61, 14) for dy in range(-30, 61, 14) if dx * dx + (dy - 15) ** 2 < 70 ** 2 + 400)
    + path('M400,520 Q570,380 740,520Z', '#ecd49a') + ''.join(circ(480 + (i * 61) % 180, 505 - (i * 17) % 10 - (60 - abs(((i * 61) % 180) - 90) * .6) // 2, 6, '#c9a35a') for i in range(12))
    + T(200, 520, 'one drop', 't') + T(570, 570, 'a beach of sand', 't') + T(400, 100, 'more atoms in the drop than', 's') + T(400, 128, 'grains of sand on a beach', 's'))
put(U, 'term.33',
    '<rect width="800" height="600" fill="#2a2f45"/><polygon points="800,40 800,320 120,210" fill="#fff2b0" opacity=".55"/>'
    + ''.join(f'<circle cx="{200+(i*97)%560}" cy="{150+((i*61)%160)+ (i*97%560)//12}" r="{1.5+(i%3)}" fill="#fff"/>' for i in range(60))
    + TW(400, 440, 'Dust grains float in the sunbeam', 'middle') + TW(400, 475, 'each one is a tiny particle', 'middle'), '#2a2f45')
put(U, 'term.34',
    '<rect width="800" height="600" fill="#12163a"/>' + stars(90, 3)
    + '<ellipse cx="400" cy="250" rx="520" ry="70" transform="rotate(-32 400 250)" fill="#c7cdee" opacity=".35"/><ellipse cx="400" cy="250" rx="440" ry="30" transform="rotate(-32 400 250)" fill="#e8eaff" opacity=".35"/>'
    + '<path d="M0,520 L0,470 L60,430 L120,480 L200,440 L280,490 L360,460 L440,500 L540,450 L640,490 L720,445 L800,480 L800,600 L0,600Z" fill="#0a0c22"/>'
    + TW(400, 580, 'The Milky Way: a pale band across the dark sky', 'middle'), '#12163a')
sunball = lambda x, y, r: circ(x, y, r, '#ffd84a')
put(U, 'term.35',
    title('Everything is in the universe')
    + '<circle cx="400" cy="320" r="250" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="10 8"/>'
    + circ(220, 340, 30, BLUE) + circ(220, 340, 10, GREEN) + T(220, 400, 'Earth', 's') + sunball(400, 330, 40) + T(400, 400, 'Sun', 's')
    + ''.join(el(x, y, 42, 16, '#bfa8e0', r) + el(x, y, 14, 6, '#fff6e0', r) for x, y, r in ((560, 250, -20), (580, 400, 25), (480, 480, -5))) + T(570, 330, 'far galaxies', 's') .replace('y="330"', 'y="350"'))
put(U, 'term.37',
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + TW(400, 52, 'A lunar eclipse', 'middle') + stars(24, 5)
    + sunball(110, 320, 60) + circ(380, 320, 40, BLUE) + '<polygon points="380,282 700,300 700,340 380,358" fill="#0a0c22" opacity=".8"/>'
    + circ(640, 320, 28, '#8a3a2b') + TW(110, 420, 'Sun', 'middle') + TW(380, 400, 'Earth', 'middle') + TW(640, 400, 'Moon', 'middle') + TW(520, 280, "Earth's shadow", 'middle'), NIGHT)
def cradle():
    b = rect(150, 100, 500, 24, '#a9794a', 6) + rect(150, 100, 24, 400, '#a9794a', 6) + rect(626, 100, 24, 400, '#a9794a', 6)
    for i in range(5):
        x = 290 + i * 55
        if i == 0:
            b += thin(x, 124, x - 90, 270, INK, 3) + circ(x - 90, 300, 26, STEEL)
        elif i == 4:
            b += thin(x, 124, x + 90, 270, INK, 3) + circ(x + 90, 300, 26, STEEL)
        else:
            b += thin(x, 124, x, 400, INK, 3) + circ(x, 424, 26, STEEL)
    return b
put(U, 'term.38',
    title('One in, one out') + cradle().replace('x2="290"', 'x2="290"')
    + '<path d="M200,300 L200,300" />' + T(400, 570, 'the motion passes along the row', 's'))
put(U, 'term.39',
    title('Counting seconds') + rect(300, 100, 200, 420, '#a9794a', 10) + circ(400, 220, 70, '#fff') + thin(400, 220, 400, 170, INK, 5) + thin(400, 220, 440, 235, INK, 4)
    + ''.join(thin(*[round(v) for v in (400 + 58 * math.sin(math.radians(a)), 220 - 58 * math.cos(math.radians(a)), 400 + 66 * math.sin(math.radians(a)), 220 - 66 * math.cos(math.radians(a)))], INK, 3) for a in range(0, 360, 30))
    + thin(400, 290, 400, 380, INK, 4) + circ(400, 400, 28, '#f6c744') + rect(330, 450, 140, 50, '#8a5a2b', 6)
    + T(620, 200, '1 second', 't') + T(620, 300, 'but what is a', 's') + T(620, 330, 'second made of?', 's') + thin(560, 210, 480, 220, INK, 3))
put(U, 'story.3',
    ground(430, '#a9794a') + title('Old book, new book')
    + rect(120, 270, 260, 160, '#a3342b', 6) + rect(120, 270, 28, 160, '#7e2620', 4) + rect(190, 310, 150, 40, '#e9d9b0', 4) + T(265, 340, 'old', 's')
    + rect(430, 280, 250, 150, '#2f5fa8', 6) + rect(430, 280, 28, 150, '#244a83', 4) + rect(500, 320, 150, 40, '#e9d9b0', 4) + T(575, 350, 'new', 's')
    + T(400, 500, 'wooden counter', 's'))

# ======================= sci.motion.newtons-laws.L5 =======================
U = 'sci.motion.newtons-laws.L5'
put(U, 'term.3',
    title('Push back, floor pushes forward')
    + ground(430) + path('M240,430 L240,340 C240,310 270,300 310,300 L420,320 C470,330 520,350 540,380 L540,430Z', '#e8593b') + rect(240, 420, 300, 14, '#444', 4)
    + '<path d="M300,455 L170,455" fill="none" stroke="#4aa3df" stroke-width="7" marker-end="url(#a)"/>' + '<path d="M300,500 L430,500" fill="none" stroke="#e8593b" stroke-width="7" marker-end="url(#a)"/>'
    + T(180, 490, 'shoe pushes floor back', 's', 'start').replace('x="180" y="490"', 'x="40" y="560"') + T(760, 560, 'floor pushes shoe forward', 's', 'end'))
put(U, 'term.16',
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + stars(40, 2)
    + path('M250,230 L550,230 L580,300 L550,370 L250,370 L220,300Z', '#d4d6dc') + rect(300, 250, 200, 100, '#4aa3df', 10)
    + ''.join(f'<polygon class="o" points="{x-8},{y} {x+8},{y} {x},{y+dy}" fill="#f28c28"/>' for x, y, dy in ((300, 225, -45), (500, 225, -45), (300, 375, 45), (500, 375, 45)))
    + path('M580,270 L650,270 L650,330 L580,330', '#8f8f98') + TW(400, 565, 'Small jets turn and steer in space', 'middle') + TW(400, 52, 'A spacecraft', 'middle'), NIGHT)
def rocket(cx, cy, s=1, flame=True):
    b = path('M0,-130 C40,-90 40,-40 30,40 L-30,40 C-40,-40 -40,-90 0,-130Z', '#fff') + circ(0, -60, 15, SKY) + path('M-30,10 L-60,60 L-30,40Z', RED) + path('M30,10 L60,60 L30,40Z', RED) + path('M0,-130 C15,-115 25,-100 30,-85 L-30,-85 C-25,-100 -15,-115 0,-130Z', RED)
    if flame: b += path('M-22,40 L0,130 L22,40Z', '#f6c744')
    return sc(b, cx, cy, s)
put(U, 'term.18',
    f'<rect width="800" height="600" fill="#0a0c22"/>' + stars(60, 9)
    + '<ellipse cx="400" cy="900" rx="700" ry="420" fill="#4aa3df" opacity=".35"/><ellipse cx="400" cy="900" rx="660" ry="390" fill="#3a8a52"/><ellipse cx="400" cy="900" rx="660" ry="390" fill="none" stroke="#bfe3f5" stroke-width="12" opacity=".8"/>'
    + rocket(400, 300, .55, False) + TW(400, 565, 'Above the air, near the edge of the Earth', 'middle'), '#0a0c22')
put(U, 'term.19',
    '<defs><linearGradient id="ev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4a9a"/><stop offset=".6" stop-color="#f28c28"/><stop offset="1" stop-color="#f6c744"/></linearGradient></defs>'
    + '<rect width="800" height="600" fill="url(#ev)"/>' + ground(520, '#3f3a3a')
    + '<ellipse cx="400" cy="520" rx="200" ry="50" fill="#f4e2c2"/><ellipse cx="340" cy="490" rx="90" ry="60" fill="#f4e2c2"/><ellipse cx="470" cy="480" rx="90" ry="70" fill="#f9ead0"/>'
    + rocket(400, 300, .9) + TW(400, 52, 'Lift-off at dusk', 'middle'), '#f28c28')
put(U, 'term.20',
    title('Around the Earth')
    + circ(400, 310, 200, BLUE) + path('M300,220 q40,-40 90,-20 q20,50 -30,70 q-60,10 -60,-50Z', GREEN) + path('M450,330 q60,-30 90,20 q-10,60 -70,60 q-40,-30 -20,-80Z', GREEN)
    + '<path d="M200,310 L600,310" stroke="#e8593b" stroke-width="5" stroke-dasharray="3 0"/>'
    + ''.join(arrow(250 + i * 70, 310, 290 + i * 70, 310).replace('class="o"', 'class="o" style="stroke:#fff;stroke-width:5"') for i in (0, 3)).replace('url(#a)', 'url(#a)')
    + T(400, 560, 'the equator, a line round the middle', 's') + T(680, 300, 'equator', 's', 'start'))
put(U, 'term.22',
    title('Bus and road')
    + ground(430, '#8f8f98') + rect(120, 300, 360, 120, '#f6c744', 14) + ''.join(rect(140 + i * 70, 320, 54, 44, SKY, 4) for i in range(5)) + circ(190, 430, 28, '#444') + circ(410, 430, 28, '#444') + arrow(500, 340, 640, 340)
    + rect(655, 200, 18, 230, '#6f6f78', 4) + circ(664, 190, 30, '#fff') + T(664, 200, 'STOP', 's').replace('class="s"', 'class="s" style="font-size:12px"') + T(664, 480, 'road observer', 's').replace('x="664"', 'x="650"')
    + T(300, 540, 'the bus moves, as seen from the road', 's'))
put(U, 'term.27',
    title('Energy inside')
    + glow(400, 320, 110, '#ffe27a') + circ(400, 320, 100, '#fff') .replace('fill="#fff"', 'fill="#d4d6dc"') + circ(400, 320, 50, '#ffe27a') + glow(400, 320, 50, '#f6c744', 2) + circ(400, 320, 28, '#fff2a8')
    + T(400, 520, 'a ball glows from inside', 't'))
put(U, 'term.29',
    title('Two clocks, tiny difference')
    + ground(480, '#7ab648') + circ(200, 420, 70, '#fff') + thin(200, 420, 200, 375, INK, 5) + thin(200, 420, 235, 435, INK, 4) + T(200, 540, 'on the ground', 's')
    + f'<circle cx="560" cy="330" r="190" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="8 7"/>'.replace('r="190"', 'r="0"')
    + rect(500, 170, 160, 80, STEEL, 8) + rect(440, 190, 50, 40, BLUE, 4) + rect(670, 190, 50, 40, BLUE, 4) + circ(580, 300, 50, '#fff') + thin(580, 300, 580, 265, INK, 5) + thin(580, 300, 605, 312, INK, 4) + T(580, 120, 'on a satellite', 's').replace('y="120"', 'y="150"'))
put(U, 'term.31',
    title('Smaller than we can see')
    + circ(300, 320, 22, RED) + circ(280, 310, 14, BLUE).replace('class="o"', 'class="o" style="stroke-width:3"') + circ(320, 332, 14, BLUE)
    + '<ellipse cx="300" cy="320" rx="110" ry="45" transform="rotate(30 300 320)" fill="none" stroke="#1f2440" stroke-width="3"/><ellipse cx="300" cy="320" rx="110" ry="45" transform="rotate(-30 300 320)" fill="none" stroke="#1f2440" stroke-width="3"/>'
    + ''.join(circ(*pt, 9, YEL) for pt in ((392, 352), (208, 288), (392, 290), (208, 350)))
    + T(600, 380, '?', 't').replace('class="t"', 'class="t" style="font-size:200px"') + T(300, 520, 'what is inside?', 't'))
put(U, 'term.32',
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + stars(40, 4) + TW(400, 52, 'A galaxy and its faint ring', 'middle') + '<circle cx="400" cy="310" r="220" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="2 14" stroke-linecap="round"/>'
    + ''.join(f'<circle cx="{400+int(230*math.cos(a))}" cy="{310+int(230*math.sin(a))}" r="4" fill="#bfa8e0"/>' for a in [k * math.pi / 14 for k in range(28)])
    + '<ellipse cx="400" cy="310" rx="150" ry="45" fill="#f4e2a0" opacity=".9" transform="rotate(-20 400 310)"/><ellipse cx="400" cy="310" rx="90" ry="26" fill="#fff6c0" transform="rotate(-20 400 310)"/>'
    + TW(400, 565, 'faint dots far out, beyond the bright part', 'middle'), NIGHT)
def charge(x, y, s_, f): return circ(x, y, 32, f) + T(x, y + 10, s_, 't').replace('class="t"', 'class="t" style="stroke:none;fill:#fff"')
put(U, 'term.34',
    title('Lines between two charges')
    + ''.join(path(f'M{250+34},{300+dy*.15} C{330},{300+dy} {470},{300+dy} {516},{300+dy*.15}', 'none', 3) for dy in (-150, -100, -50, 50, 100, 150)) + path('M284,300 L516,300', 'none', 3)
    + charge(250, 300, '+', RED) + charge(550, 300, '−', BLUE) + T(250, 380, 'positive', 's') + T(550, 380, 'negative', 's'))
# ======================= sci.motion.speed.L5 =======================
U = 'sci.motion.speed.L5'
put(U, 'term.52',
    title('Steps or a smooth ramp')
    + ground(500, '#c9b17a') + path('M80,500 L80,440 L150,440 L150,380 L220,380 L220,320 L290,320 L290,260 L360,260 L360,500Z', '#c9ced8') + T(220, 560, 'tiny steps', 't')
    + path('M440,500 L720,260 L720,500Z', '#c9ced8') + T(580, 560, 'smooth ramp', 't')
    + T(220, 200, 'jumps between levels', 's') + T(580, 200, 'every height in between', 's'))
put(U, 'term.53',
    title('Longer legs, over many generations')
    + ground(470, '#d9c28a') + ''.join(sc(path(f'M-70,-10 C-50,-45 30,-45 70,-10 L80,0 L70,-4 C50,-2 20,-2 -20,-4 L-50,0Z', '#f2c35a') + circ(-70, -20, 14, '#f2c35a') + ''.join(thin(x, -5, x + dx, L, INK, 8) for x, dx, L in ((-40, -8, 40 + k * 18), (-20, 6, 40 + k * 18), (40, -6, 40 + k * 18), (60, 8, 40 + k * 18))) + ''.join(circ(-50 + 25 * j + 20 * (j // 2), -22, 3, INK) for j in range(4)), 150 + k * 250, 330 - k * 6, 1.1) for k in range(3))
    + arrow(260, 540, 540, 540) + T(150, 520, 'long ago', 's') + T(650, 520, 'now', 's'))
# ======================= sci.motion.spinning.L5 =======================
U = 'sci.motion.spinning.L5'
put(U, 'summary',
    '<rect x="0" y="0" width="800" height="600" fill="#fff6e0"/>' + title('Balance: weight times distance')
    + rect(360, 70, 80, 120, '#a9794a', 8) + circ(400, 110, 12, STEEL) + path('M400,140 L400,190', 'none', 6) + path('M400,190 L400,230', 'none', 5)
    + poly([(400, 230), (130, 330), (670, 330)], 'none').replace('class="o"', 'class="o" stroke="#4aa3df"') + thin(130, 330, 670, 330, '#4aa3df', 8)
    + thin(130, 330, 130, 360, INK, 4) + circ(130, 385, 28, RED) + thin(560, 330, 560, 360, INK, 4) + thin(600, 330, 600, 360, INK, 4) + circ(560, 385, 22, GREEN) + circ(600, 385, 22, GREEN)
    + rect(130, 460, 540, 30, '#f6c744', 4) + ''.join(thin(130 + i * 27, 460, 130 + i * 27, 475 if i % 2 else 482, INK, 2) for i in range(21))
    + T(130, 540, 'one peg, far out', 's') + T(580, 540, 'two pegs, close in', 's') + T(400, 590, 'ruler', 's').replace('y="590"', 'y="445"'))
put(U, 'term.43',
    title('A dot circling a nucleus')
    + circ(400, 320, 26, RED) + '<ellipse cx="400" cy="320" rx="190" ry="120" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>' + circ(590, 320, 14, BLUE) + T(400, 480, 'an electron: a tiny dot circling', 's'))
put(U, 'term.44',
    title('A small wave packet')
    + '<polyline points="' + ' '.join(f'{x},{320 - 120 * math.exp(-((x - 400) / 90) ** 2) * math.cos((x - 400) / 11):.0f}' for x in range(60, 741, 4)) + '" fill="none" stroke="#4aa3df" stroke-width="5" stroke-linecap="round"/>'
    + thin(60, 320, 740, 320, '#8f8f98', 2) + T(400, 500, 'a short bundle of waves', 's'))
put(U, 'term.45',
    title('Is it a particle?') + circ(300, 320, 38, BLUE) + T(570, 400, '?', 't').replace('class="t"', 'class="t" style="font-size:220px"') + T(300, 410, 'a tiny particle', 's'))
put(U, 'term.46',
    title('A falling ball')
    + '<rect x="0" y="0" width="800" height="600" fill="#d9f0fa"/>' + ground(500, '#7ab648') + ''.join(circ(400, 90 + i * 100, 26, RED).replace('class="o"', f'class="o" opacity="{.25+ i*.25}"') for i in range(4)) + arrow(520, 120, 520, 420) + T(610, 280, 'faster', 't') + T(400, 560, 'falling', 't'))
put(U, 'term.47',
    title('A ball that spins') + circ(400, 320, 100, '#f6c744') + '<path d="M300,320 A100,40 0 0 0 500,320" fill="none" stroke="#1f2440" stroke-width="3"/>' + '<ellipse cx="400" cy="320" rx="150" ry="150" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="8 7"/>' + circ(550, 320, 14, BLUE) + T(400, 530, 'a dot circling the ball', 's'))
put(U, 'term.48',
    title('Top on rough and smooth')
    + rect(60, 450, 300, 26, '#a9794a', 4) + ''.join(thin(70 + i * 22, 450, 76 + i * 22, 442, '#6b4a3a', 3) for i in range(13)) + rect(440, 450, 300, 26, '#d4d6dc', 4)
    + ''.join(sc(path('M-50,-60 L50,-60 L0,40Z', c) + rect(-6, -105, 12, 45, '#a9794a', 3), x, 410, 1) for x, c in ((210, RED), (590, BLUE)))
    + T(210, 520, 'rough floor: slows quickly', 's') + T(590, 520, 'smooth plate: spins on', 's'))
put(U, 'term.50',
    title('A coral in rock')
    + path('M60,160 L740,160 L740,520 L60,520Z', '#b9a98a') + ''.join(path(f'M{80+i*95},{170+(i%3)*10} q30,60 {10*(i%2)},{120 + (i % 4) * 20}', 'none', 2, '#a09070') for i in range(7))
    + path('M280,420 C240,320 300,250 360,260 C390,200 470,210 480,270 C540,260 560,340 520,420 C470,460 330,470 280,420Z', '#e8a0a0') + ''.join(path(f'M{330+i*34},430 L{340+i*28},{290 + (i%2)*20}', 'none', 3, '#b86666') for i in range(5)) + T(400, 580, 'rock holds the coral', 's'))
put(U, 'term.52',
    title('Smaller still: an atom') + circ(300, 320, 20, RED) + '<ellipse cx="300" cy="320" rx="120" ry="48" fill="none" stroke="#1f2440" stroke-width="3" transform="rotate(35 300 320)"/>' + circ(380, 380, 9, BLUE) + circ(225, 270, 9, BLUE) + T(570, 410, '?', 't').replace('class="t"', 'class="t" style="font-size:220px"') + T(300, 480, 'atom', 't'))
put(U, 'term.53',
    '<rect width="800" height="600" fill="#2a1a1a"/>' + rect(60, 460, 680, 60, '#a9794a', 6) + path('M80,470 L50,60 L150,60 L130,470Z', '#a3342b') + path('M720,470 L750,60 L650,60 L670,470Z', '#a3342b')
    + '<ellipse cx="400" cy="330" rx="240" ry="120" fill="#fff2b0" opacity=".3"/>' + circ(400, 330, 70, BLUE) + path('M370,310 q25,-25 50,-5 q10,30 -25,40 q-30,-5 -25,-35Z', GREEN) + TW(400, 565, 'The planet on its stage', 'middle') + TW(400, 52, 'Space is the stage', 'middle'), '#2a1a1a')
put('sci.motion.swings-and-pendulums.L5', 'term.53',
    title('A speck of dust') + circ(400, 300, 100, '#d9d3c0') + ''.join(circ(400 + dx, 300 + dy, 3.5, INK) for dx in range(-80, 81, 22) for dy in range(-80, 81, 22) if dx * dx + dy * dy < 80 ** 2)
    + T(400, 470, 'a huge crowd of tiny dots inside', 's'))
put('sci.nothing-and-forever.infinity.L5', 'term.11',
    title('Aleph-zero')
    + '<text x="330" y="430" text-anchor="middle" style="font:700 300px serif;fill:#1f2440">ℵ</text><text x="470" y="470" text-anchor="start" style="font:700 120px serif;fill:#e8593b">0</text>'
    + T(400, 560, 'a Hebrew letter with a small zero', 's'))

# ======================= sci.planet-earth.* =======================
U = 'sci.planet-earth.landforms.L5'
def peaks(x0, ws, hs, snow=True):
    b = ''
    for x, w, h in zip(x0, ws, hs):
        b += poly([(x - w, 0), (x, -h), (x + w, 0)], '#8f8f98')
        if snow: b += poly([(x - w * .3, -h * .7), (x, -h), (x + w * .3, -h * .7), (x + w * .12, -h * .6), (x, -h * .72), (x - w * .15, -h * .62)], '#fff')
    return b
put(U, 'term.0',
    title('Three landforms')
    + '<rect x="30" y="100" width="230" height="380" fill="#bfe3f5" stroke="#1f2440" stroke-width="3"/>' + sc(peaks((80, 135, 195), (50, 60, 45), (200, 280, 170)), 30, 400) + rect(30, 400, 230, 80, '#7ab648', 0) + T(145, 530, 'mountains', 't') + T(145, 560, 'Himalaya', 's')
    + '<rect x="285" y="100" width="230" height="380" fill="#fbe4a8" stroke="#1f2440" stroke-width="3"/>' + sun(450, 160, 28) + path('M285,400 C340,330 390,330 430,400 C460,360 490,340 515,380 L515,480 L285,480Z', '#e8c070') + path('M285,440 C330,400 380,400 420,440 C460,410 490,410 515,430 L515,480 L285,480Z', '#d9ac55') + T(400, 530, 'desert', 't') + T(400, 560, 'Thar', 's')
    + '<rect x="540" y="100" width="230" height="380" fill="#bfe3f5" stroke="#1f2440" stroke-width="3"/>' + '<rect x="540" y="300" width="230" height="180" fill="#2fa0c8" stroke="#1f2440" stroke-width="3"/>'
    + '<ellipse cx="655" cy="390" rx="85" ry="36" fill="#f4e2a0" stroke="#1f2440" stroke-width="4"/><ellipse cx="655" cy="390" rx="52" ry="20" fill="#5dd0d0" stroke="#1f2440" stroke-width="3"/>' + T(655, 530, 'coral atoll', 't') + T(655, 560, 'Lakshadweep', 's'))
put(U, 'term.16',
    '<rect x="0" y="0" width="800" height="600" fill="#d9f0fa"/>' + title('Rivers fed by melting snow')
    + sc(peaks((100, 300, 520), (150, 190, 160), (190, 260, 170)), 100, 330) + rect(-10, 330, 820, 270, '#7ab648', 0)
    + '<path d="M330,200 C300,280 360,330 340,400 C330,470 420,510 400,600" fill="none" stroke="#4aa3df" stroke-width="22" stroke-linecap="round"/><path d="M520,260 C540,330 470,380 470,430 C470,500 440,540 420,600" fill="none" stroke="#4aa3df" stroke-width="16" stroke-linecap="round"/>'
    + T(230, 190, 'snow', 't') + T(650, 460, 'rivers flow down', 't'))
put('sci.planet-earth.maps-and-directions.L5', 'term.19',
    title('Counting steps with beads')
    + '<path d="M120,150 C60,300 140,400 260,430" fill="none" stroke="#1f2440" stroke-width="4"/>' + ''.join(circ(*pt, 18, ['#a3342b', '#8a5a2b'][i % 2]) for i, pt in enumerate(((118, 160), (96, 200), (84, 250), (90, 300), (112, 345), (150, 385), (200, 415), (255, 432))))
    + rect(420, 180, 280, 250, '#fff', 10) + rect(420, 180, 28, 250, ORG, 8) + ''.join(thin(470, 225 + i * 35, 680, 225 + i * 35, '#8fa0d0', 3) for i in range(6)) + path('M470,205 q20,-20 40,0 t40,0', 'none', 4, RED)
    + T(180, 500, 'string of beads', 't') + T(560, 500, 'notebook', 't'))
U = 'sci.planet-earth.soil-and-crops.L5'
SOIL = '#6b4a3a'
def hill_bg(): return '<rect width="800" height="600" fill="#d9f0fa"/>'
put(U, 'term.27',
    title('Dark soil with rotted leaf')
    + rect(100, 100, 600, 400, '#4a3326', 8) + ''.join(f'<ellipse cx="{150+(i*113)%500}" cy="{140+(i*79)%320}" rx="{22+(i%3)*8}" ry="9" transform="rotate({(i*47)%180} {150+(i*113)%500} {140+(i*79)%320})" fill="#8a7a3a" stroke="#1f2440" stroke-width="2"/>' for i in range(14))
    + ''.join(circ(130 + (i * 71) % 540, 120 + (i * 37) % 360, 4, '#2a1d14') for i in range(40)) + T(400, 560, 'soil with bits of leaf, rotting into it', 's'))
put(U, 'term.28',
    hill_bg() + title('Sowing without ploughing') + ground(420, SOIL) + rect(0, 410, 800, 14, '#8a6a42', 0)
    + ''.join(thin(40 + i * 48, 410, 40 + i * 48 + (i % 3) * 3 - 3, 350 - (i % 4) * 8, '#c9a35a', 5) for i in range(16))
    + sc(rect(260, 190, 240, 100, '#3f8a3c', 10) + rect(300, 150, 80, 40, '#5fae4a', 6) + circ(310, 305, 34, '#444') + circ(450, 305, 34, '#444') + path('M380,290 L380,336', 'none', 8, STEEL) + path('M375,336 L385,336 L380,366Z', STEEL), 0, 80)
    + ''.join(circ(380, 440 + i * 20, 5, '#f6c744') for i in range(2))
    + arrow(540, 330, 650, 330) + T(400, 520, 'a slot for the seed;', 's') + T(400, 550, 'old stubble stays on top', 's'))
put(U, 'term.45',
    hill_bg() + title('A tank, its bund, and the field below')
    + rect(-5, 250, 355, 80, '#4aa3df', 0)
    + path('M-5,330 L330,330 L360,210 L420,210 L470,400 L805,400 L805,605 L-5,605Z', '#8a6a42')
    + rect(520, 380, 240, 22, '#7ab648', 4) + ''.join(path(f'M{540+i*26},380 q4,-14 0,-20', 'none', 4, '#3f8a3c') for i in range(8))
    + T(150, 310, 'tank (water)', 's') + T(390, 175, 'bund', 's') + thin(390, 185, 390, 205, INK, 3) + T(640, 450, 'field below', 's'))
put(U, 'term.57',
    hill_bg() + title('Rain carries soil away')
    + path('M0,500 L0,260 L800,480 L800,500Z', '#7ab648') + path('M0,260 L800,480 L800,500 L0,500Z', 'none') + path('M0,300 L800,500 L800,600 L0,600Z', '#8a6a42')
    + ''.join(f'<path d="M{80+i*140},{265+i*30} q40,18 80,34 q30,14 55,22" fill="none" stroke="#a9794a" stroke-width="14" stroke-linecap="round" opacity=".9"/>' for i in range(5))
    + T(400, 150, 'brown water along the slope:', 's') + T(400, 178, 'topsoil goes with it', 's'))
put(U, 'term.61',
    f'<rect width="800" height="600" fill="#7ab648"/>'
    + '<path d="M140,0 C120,200 180,360 360,460 C420,500 450,560 460,600 L560,600 C540,540 520,470 440,400 C300,300 260,160 260,0Z" fill="#a9794a" stroke="#1f2440" stroke-width="3"/>'
    + '<path d="M700,0 C700,160 640,280 560,380 C500,460 470,540 460,600 L560,600 C580,540 620,470 660,400 C730,300 760,150 760,0Z" fill="#bfe3f5" stroke="#1f2440" stroke-width="3"/>'
    + T(180, 150, 'muddy', 't').replace('x="180"', 'x="200"') + T(730, 150, 'clear', 't').replace('x="730"', 'x="730"') + T(510, 590, 'they meet', 's').replace('x="510"', 'x="400"') + title('Muddy river, clear stream'))
put(U, 'term.63',
    hill_bg() + title('Steps of green fields')
    + path('M0,600 L0,420 L100,420 L100,360 L220,360 L220,300 L340,300 L340,240 L460,240 L460,180 L580,180 L580,140 L800,140 L800,600Z', '#8a6a42')
    + ''.join(rect(a, y, w, 22, '#7ab648', 4) for a, y, w in ((0, 398, 100), (100, 338, 120), (220, 278, 120), (340, 218, 120), (460, 158, 120), (580, 118, 220)))
    + ''.join(path(f'M{x},{y} q4,-14 0,-18 M{x+8},{y} q6,-12 2,-16', 'none', 3, '#3f8a3c') for x, y in ((40, 395), (160, 335), (280, 275), (400, 215), (520, 155)))
    + T(600, 420, 'a hillside cut into steps', 's'))
put(U, 'term.72',
    hill_bg() + title('Air feeds leaves and soil')
    + ground(380, SOIL) + path('M400,380 L400,190', 'none', 12, '#5fae4a') + el(340, 250, 60, 24, '#7ab648', -20) + el(465, 220, 60, 24, '#7ab648', 20) + el(350, 320, 50, 20, '#7ab648', -10)
    + path('M400,385 C380,430 350,470 330,520 M400,385 C410,440 430,490 450,530 M400,385 C360,420 290,450 250,470', 'none', 6, '#c9a070')
    + ''.join(arrow(x, y, x2, y2).replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:5"') for x, y, x2, y2 in ((140, 150, 300, 230), (140, 300, 290, 320), (660, 150, 520, 215), (200, 430, 260, 450), (610, 450, 520, 470)))
    + T(150, 120, 'air', 't') + T(640, 120, 'air', 't') + T(150, 570, 'air in the soil too', 's'))
put(U, 'term.73',
    hill_bg() + title('A dam holds a lake')
    + '<rect x="0" y="260" width="500" height="340" fill="#4aa3df"/>' + path('M0,200 L0,260 L430,260 L430,200Z', '#6aa8d8').replace('M0,200 L0,260 L430,260 L430,200Z', 'M0,260 L430,260')
    + poly([(430, 200), (520, 200), (570, 600), (390, 600)], '#b0b0b8') + ''.join(thin(402 + i * 4, 260 + i * 70, 548 - i * 4, 260 + i * 70, '#8f8f98', 3) for i in range(5))
    + ground(560, '#7ab648')
    + T(200, 360, 'lake', 't') + T(640, 260, 'concrete dam', 't') + thin(580, 270, 505, 300, INK, 3))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

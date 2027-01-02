"""Pictures of sci.body.immune-system.L3: python3 rw_immune_l3.py <out folder>"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, line, poly, wrap
from l45_h4 import dashed, path, rect
from l5_two_strands import TEAL, big

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
RED, GREEN, BLUE, WOOD, PINK, SKIN, PAPER = '#d8402f', '#7ab648', '#5b93d6', '#e2b268', '#f3b0a4', '#b9794d', '#fffdf5'
LAYER, FLESH, YEL = '#e3b184', '#f4b7a8', '#f6c744'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def t(x, y, s, n=26, col=INK, a='middle'): return ''.join(big(x, y + i * n * 1.2, l, n, col, a) for i, l in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d, r: (round(x2 - r * math.cos(a + d), 1), round(y2 - r * math.sin(a + d), 1))
    p, e = [q(.45, 24), q(-.45, 24)], q(0, 18)
    return f'<line x1="{x1}" y1="{y1}" x2="{e[0]}" y2="{e[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {p[0][0]},{p[0][1]} {p[1][0]},{p[1][1]}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>'
def limb(pts, w, col):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return ''.join(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{v}" stroke-linecap="round" stroke-linejoin="round"/>' for c, v in ((INK, w + 7), (col, w)))
def kid(x, fy, h, col, la=(-.22, -.36), ra=(.22, -.36), legs=((-.07, 0), (.07, 0)), skin=SKIN, hair='#2a2036', long=False, trousers='#4a5a8a', smile=True):
    Y = lambda f: fy + f * h; hw = h * .07
    b = ''.join(limb([(x + s * .06 * h, Y(-.36)), (x + lx * h, Y(ly) - hw / 2)], hw, trousers) for s, (lx, ly) in zip((-1, 1), legs))
    if long: b += f'<rect class="o" x="{x-.13*h:.1f}" y="{Y(-.95):.1f}" width="{.26*h:.1f}" height="{.3*h:.1f}" rx="{.1*h:.1f}" fill="{hair}"/>'
    b += ''.join(limb([(x + s * .11 * h, Y(-.66)), (x + ax * h, Y(ay))], hw * .85, skin) for s, (ax, ay) in zip((-1, 1), (la, ra)))
    b += rect(round(x - .12 * h, 1), round(Y(-.71), 1), round(.24 * h, 1), round(.38 * h, 1), col, .06 * h)
    r = .125 * h; b += circ(x, round(Y(-.84), 1), round(r, 1), skin) + f'<path class="o" d="M{x-r:.1f},{Y(-.85):.1f} A{r:.1f},{r:.1f} 0 0 1 {x+r:.1f},{Y(-.85):.1f} Q{x:.1f},{Y(-.93):.1f} {x-r:.1f},{Y(-.85):.1f}Z" fill="{hair}"/>'
    b += dot(x - .045 * h, Y(-.83), 3.5) + dot(x + .045 * h, Y(-.83), 3.5)
    m = 1 if smile else -1
    return b + f'<path d="M{x-.04*h:.1f},{Y(-.785):.1f} q{.04*h:.1f},{m*.03*h:.1f} {.08*h:.1f},0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
def bac(x, y, rot=0, s=1, f='#8a63c9'): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-30, -13, 60, 26, f, 13) + dot(-12, -3, 3, '#fff') + dot(8, 4, 3, '#fff') + '</g>'
def virus(x, y, r=12, f=RED): return ''.join(f'<line x1="{x}" y1="{y}" x2="{x+1.6*r*math.cos(a):.1f}" y2="{y+1.6*r*math.sin(a):.1f}" stroke="{INK}" stroke-width="2.5"/>' + dot(round(x + 1.6 * r * math.cos(a), 1), round(y + 1.6 * r * math.sin(a), 1), 3) for a in [i * math.pi / 4 for i in range(8)]) + circ(x, y, r, f)
def wbc(x, y, r=34): return circ(x, y, r, '#f4efff') + ''.join(circ(x + a * r, y + b * r, round(r * .27, 1), '#a884dd') for a, b in ((-.28, -.18), (.24, -.24), (0, .26)))
def rbc(x, y, r=26, rot=0): return el(x, y, r, r * .68, '#e2523f', rot) + f'<ellipse cx="{x}" cy="{y}" rx="{r*.42}" ry="{r*.24}" fill="#b83325" transform="rotate({rot} {x} {y})"/>'
def bricks(x0, x1, y, rows=3, h=30, w=78, gap=None):
    b = ''
    for r in range(rows):
        x = x0 - (w / 2 if r % 2 else 0)
        while x < x1:
            a, e = max(x, x0), min(x + w, x1)
            if gap:
                if a < gap[1] and e > gap[0]:
                    if a < gap[0] - 12: b += rect(a, y + r * h, gap[0] - a, h, LAYER, 6)
                    if e > gap[1] + 12: b += rect(gap[1], y + r * h, e - gap[1], h, LAYER, 6)
                    x += w; continue
            if e - a > 12: b += rect(a, y + r * h, e - a, h, LAYER, 6)
            x += w
    return b
def table(y=420): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def tag(x, y, s, w=54): return rect(x - w / 2, y - 24, w, 44, PAPER, 6) + t(x, y + 10, s, 30)
def apple(x, y, r=70, cut=None, soil=False, soilcut=False):
    b = path(f'M{x},{y-r*.72} C{x+r*.5},{y-r*1.2} {x+r*1.25},{y-r*.7} {x+r},{y+r*.1} C{x+r*.85},{y+r*.9} {x+r*.4},{y+r*1.1} {x},{y+r*.92} C{x-r*.4},{y+r*1.1} {x-r*.85},{y+r*.9} {x-r},{y+r*.1} C{x-r*1.25},{y-r*.7} {x-r*.5},{y-r*1.2} {x},{y-r*.72}Z', '#e0503c')
    b += line([(x, y - r * .72), (x + r * .1, y - r * 1.2)], 6) + el(x + r * .36, y - r * 1.16, r * .26, r * .11, '#5fae4a', -20)
    if cut: b += el(x + r * .1, y + r * .05, r * .36, r * .1, '#6b4426' if soilcut else '#fbe9b8')
    if soil:
        random.seed(3); b += ''.join(dot(round(x + random.uniform(-.6, .6) * r, 1), round(y + random.uniform(-.35, .6) * r, 1), 5, '#5a3a22') for _ in range(22))
    return b
def bag(x, y, body): return body + f'<path class="o" d="M{x-18},{y-130} L{x-26},{y-104} Q{x-88},{y-70} {x-84},{y+86} Q{x},{y+106} {x+84},{y+86} Q{x+88},{y-70} {x+26},{y-104} L{x+18},{y-130}Z" fill="#dff0fa" fill-opacity=".45"/>' + line([(x - 27, y - 106), (x + 27, y - 106)], 9, f'stroke="{YEL}"')
def panels(n=3, top=90, h=400, f=PAPER):
    w = (760 - (n - 1) * 20) / n; return ''.join(rect(20 + i * (w + 20), top, w, h, f, 14) for i in range(n))
def vessel(y, h, gaps=()):
    b = f'<rect x="0" y="{y}" width="800" height="{h}" fill="#f9d3cb"/>' + line([(0, y), (800, y)], 7)
    xs = [0] + [v for g in gaps for v in g] + [800]
    return b + ''.join(line([(xs[i], y + h), (xs[i + 1], y + h)], 7) for i in range(0, len(xs), 2))
def boxes():
    return ''.join(rect(x, 170, 236, 250, PAPER, 14) + t(x + 118, 220, s, 32, TEAL) + ''.join(line([(x + 26, y), (x + 210, y)], 3, 'stroke="#c9bfa8"') for y in (280, 330, 380)) for x, s in ((20, 'I think…'), (282, 'I saw…'), (544, 'because…')))

# ---------------- cards
save('expl.0', t(400, 48, 'All three are drawn to the same scale', 28),
     '<path class="o" d="M-10,300 Q400,190 810,330 L810,620 L-10,620Z" fill="#f2c9a6"/>', t(400, 440, 'the edge of one of your own skin cells', 28), t(400, 482, '(the whole cell would be wider than this picture)', 24),
     '<g transform="translate(250 165) rotate(-8)">' + rect(-55, -25, 110, 50, '#8a63c9', 25) + '</g>', t(250, 112, 'one bacterium', 28), dot(560, 190, 4, RED), lead(560, 130, 560, 180), t(560, 112, 'one virus (the red dot)', 28), t(400, 560, 'You need a microscope to see even the skin cell.', 25))
save('expl.1', panels(), t(136, 140, 'keep germs out', 27), t(400, 140, 'eat germs inside', 26), t(662, 140, 'remember them', 27),
     bricks(36, 236, 330, 3, 30, 66), bac(90, 290, 15), virus(170, 270), bac(200, 305, -20, .7), t(136, 222, 'germs', 24), t(136, 458, 'skin', 26),
     wbc(355, 320, 56), path('M398,285 Q450,262 468,300', w=16, col='#cdbfee'), path('M398,357 Q450,384 468,346', w=16, col='#cdbfee'), bac(455, 322, 80, .85), t(400, 430, 'white blood cell|and a germ', 24),
     wbc(662, 360, 56), rect(600, 190, 124, 82, '#fff', 30), dot(655, 288, 7, '#fff'), circ(652, 285, 8, '#fff'), virus(662, 231, 16), t(662, 455, 'a white blood cell', 24), t(400, 545, 'Together this is called the immune system.', 28))
save('expl.2.0', t(400, 48, 'Skin from the side, very much bigger', 28), f'<rect x="0" y="250" width="800" height="370" fill="{FLESH}"/>', bricks(0, 800, 160, 4, 30, 92, (350, 450)), path('M350,160 L350,280 Q400,380 450,280 L450,160', '#fff6e0'), line([(350, 280), (350, 160)]), line([(450, 280), (450, 160)]),
     bac(150, 138, 8), virus(260, 130), bac(620, 138, -8), virus(710, 130), bac(400, 190, 70), virus(385, 270), bac(412, 320, 50, .8), arr(400, 80, 400, 140), t(150, 102, 'stay outside', 25), t(655, 102, 'stay outside', 25), t(480, 102, 'get in', 25, RED), t(160, 330, 'dead cells,|packed tightly', 26), t(620, 340, 'the cut is|a hole', 26), lead(540, 335, 462, 290), lead(160, 302, 160, 275), t(400, 520, 'living part of the skin', 27))
face = circ(400, 290, 190, SKIN) + '<path class="o" d="M212,262 A190,190 0 0 1 588,262 Q400,150 212,262Z" fill="#2a2036"/>'
for sx in (330, 470): face += el(sx, 280, 38, 22, '#fff') + dot(sx, 280, 13) + path(f'M{sx-36},{284} Q{sx},{312} {sx+36},{284}', w=7, col='#6db8e8')
face += path('M400,290 Q376,350 384,362 Q400,372 416,362 Q424,350 400,290', '#a96b42') + dot(391, 362, 6) + dot(409, 362, 6) + path('M350,408 Q400,440 450,408', w=5)
save('expl.3', face, t(85, 250, 'tears on|the eyes', 29), arr(150, 268, 284, 290), t(700, 360, 'hairs and|mucus in|the nose', 29), arr(620, 372, 428, 362), t(400, 545, 'Eyes, nose and mouth must stay open, so they are kept wet.', 26))
cil = ''.join(path(f'M{x},400 q4,-22 {18},-40', w=4, col='#8a5a3a') for x in range(20, 800, 22))
save('expl.3.0', t(400, 48, 'The wall inside the nose, very much bigger', 28), '<path d="M0,290 Q200,270 400,292 T800,286 L800,362 L0,362Z" fill="#cfe7a8" stroke="#1f2440" stroke-width="4"/>', cil, ''.join(rect(x, 400, 76, 100, PINK, 6) + dot(x + 38, 460, 13, '#a4503f') for x in range(2, 800, 79)),
     ''.join(dot(x, y, 9, '#6b4a3a') for x, y in ((130, 318), (330, 330), (560, 316))), bac(230, 330, 20, .7), virus(460, 330, 10), arr(90, 120, 130, 280, '#6b4a3a'), t(170, 110, 'dust and germs in the air', 25, INK, 'start'), t(660, 268, 'sticky mucus', 27), arr(530, 215, 740, 215, TEAL), t(510, 224, 'towards the throat', 27, TEAL, 'end'), lead(100, 530, 62, 388), t(190, 553, 'cilia, the tiny hairs', 27), t(580, 553, 'cells of the nose wall', 27))
save('expl.4', t(400, 46, 'The way your food goes', 30), path('M150,110 Q290,60 330,170 L366,232 L336,246 L342,290 Q338,330 282,326 L290,560 L110,560 L120,330 Q90,180 150,110Z', SKIN), path('M200,250 L336,246 L342,278 L215,290Z', '#8c2f3c'), line([(200, 268), (200, 455)], 24, 'stroke="#f0a89a"'), path('M200,455 Q150,470 160,520 Q190,552 250,530 Q276,490 240,462 Q215,452 200,455Z', '#f0a89a'), path('M166,498 Q210,488 262,500 Q262,530 220,540 Q170,540 166,498Z', '#c8e06a'),
     dot(290, 200, 7), arr(510, 200, 350, 258), t(520, 195, 'saliva takes germs|down with it', 28, INK, 'start'), arr(510, 360, 222, 360), t(520, 355, 'food pipe', 28, INK, 'start'), arr(510, 480, 272, 502), t(520, 470, 'stomach acid kills|many germs', 28, INK, 'start'))
def coat(x, y, cut=False):
    b = f'<rect x="{x-75}" y="{y-45}" width="150" height="90" rx="45" fill="#dff0fa" stroke="#8a63c9" stroke-width="13"' + (' stroke-dasharray="330 46"' if cut else '') + '/>'
    return b + ''.join(dot(x + a, y + c, 6, '#6db8e8') for a, c in ((-40, 0), (-14, 14), (14, -12), (42, 8), (-10, -18)))
def lys(x, y): return f'<path class="o" d="M{x},{y} L{x+34},{y-20} A40,40 0 1 0 {x+34},{y+20}Z" fill="{YEL}"/>'
save('expl.4.0', panels(), coat(136, 250), coat(400, 250), lys(372, 176), f'<rect x="385" y="196" width="42" height="18" fill="{PAPER}"/>', t(136, 400, 'The coat holds the|bacterium together.', 24), t(400, 400, 'Lysozyme cuts|the coat.', 24), t(662, 400, 'Water pushes|through, and the|bacterium bursts.', 24), lead(160, 160, 148, 198), t(160, 148, 'coat', 25), t(440, 128, 'lysozyme', 24), lead(420, 136, 400, 156),
     path('M592,270 Q590,215 640,205', w=13, col='#8a63c9'), path('M690,300 Q738,290 735,235', w=13, col='#8a63c9'), ''.join(dot(x, y, 6, '#6db8e8') for x, y in ((655, 250), (640, 300), (700, 205), (670, 178), (610, 330), (720, 330), (690, 265))), arr(668, 235, 682, 188, '#6db8e8', 4), t(136, 335, '(blue dots: water)', 23), t(400, 545, 'What the chemical in tears and saliva does to some bacteria', 25))
random.seed(5)
save('expl.5', vessel(110, 190, [(350, 430)]), ''.join(rbc(x, y, 27, random.randint(-40, 40)) for x, y in ((60, 160), (130, 235), (190, 150), (265, 225), (320, 155), (500, 165), (560, 245), (630, 160), (700, 235), (760, 155), (470, 245))),
     path('M355,262 Q390,230 425,262 Q418,300 412,310 Q440,350 390,366 Q342,350 368,310 Q362,300 355,262Z', '#f4efff'), circ(384, 270, 11, '#a884dd'), circ(397, 300, 10, '#a884dd'), circ(388, 335, 11, '#a884dd'), bac(330, 500, 20), bac(420, 520, -15), bac(480, 480, 60, .8), arr(390, 385, 388, 460), t(130, 60, 'red blood cells', 28), lead(130, 70, 130, 210), t(560, 60, 'wall of the blood vessel', 28), lead(560, 70, 560, 106), t(600, 350, 'a white blood cell|squeezes out', 28), lead(478, 350, 430, 340), t(180, 515, 'germs at|the cut', 28))
random.seed(4)
save('expl.5.0', t(400, 50, 'A drop of blood under a microscope', 30), '<clipPath id="c"><circle cx="400" cy="320" r="235"/></clipPath><g clip-path="url(#c)"><rect width="800" height="600" fill="#fbf1ea"/>', ''.join(f'<circle cx="{190+c*62+(rw%2)*31+random.uniform(-7,7):.0f}" cy="{110+rw*58+random.uniform(-7,7):.0f}" r="25" fill="#e8a79c" stroke="#b9695c" stroke-width="2"/>' for rw in range(8) for c in range(8) if not (rw in (3, 4) and c in (3, 4))), '<circle cx="421" cy="313" r="46" fill="#e9dcf3" stroke="#8a6bb0" stroke-width="3"/><path d="M398,292 q20,-16 30,4 q20,2 18,20 q-4,22 -22,14 q-22,10 -28,-8 q-8,-18 2,-30Z" fill="#6a3fa0"/></g>', f'<circle cx="400" cy="320" r="235" fill="none" stroke="{INK}" stroke-width="6"/>', t(85, 210, 'red blood|cells', 27), lead(130, 255, 215, 300), t(715, 210, 'white|blood cell', 27), lead(660, 250, 470, 305))
save('expl.5.1', path('M40,250 Q20,150 110,160 Q180,170 210,220 L520,220 L520,360 L210,360 Q180,410 110,420 Q20,430 40,330 Q60,290 40,250Z', '#f6ead0'), el(520, 290, 34, 70, '#f6ead0'), el(520, 290, 23, 48, '#d4574a'), ''.join(rbc(x, y, 18) for x, y in ((590, 250), (620, 330), (680, 220), (700, 350), (750, 280))), wbc(655, 280, 23), t(230, 100, 'bone', 30), lead(230, 112, 230, 216), t(520, 100, 'soft marrow inside', 30), lead(520, 112, 520, 250), t(640, 440, 'new blood cells', 30), lead(640, 412, 650, 312), t(400, 540, 'The cells are drawn much too big, so that you can see them.', 25))
save('expl.6', panels(), t(136, 145, '1 touch', 30), t(400, 145, '2 wrap around', 30), t(662, 145, '3 break down', 30), wbc(105, 290, 60), bac(192, 290, 85),
     path('M330,290 Q330,220 400,222 Q478,222 478,255 Q476,270 440,268 Q420,290 440,314 Q478,312 478,330 Q470,362 400,360 Q330,360 330,290Z', '#f4efff'), circ(366, 275, 15, '#a884dd'), circ(372, 308, 15, '#a884dd'), bac(458, 291, 90, .75),
     circ(662, 290, 78, '#f4efff'), circ(625, 260, 16, '#a884dd'), circ(622, 300, 16, '#a884dd'), circ(645, 335, 15, '#a884dd'), circ(688, 285, 36, '#ffe9a8'), ''.join(rect(x, y, 16, 11, '#8a63c9', 4) for x, y in ((668, 268), (692, 276), (676, 294), (698, 300))), t(192, 400, 'germ', 26), t(105, 400, 'cell', 26), t(400, 400, 'The soft body flows|around the germ.', 24), t(662, 400, 'Strong chemicals|break the germ|into pieces.', 24), t(400, 545, 'How a phagocyte, a white blood cell, eats a germ', 28))
random.seed(8); dots = ''
for _ in range(150):
    r = 430 * random.random() ** 1.5 + 20; a = random.uniform(.15, 2.99); x, y = 620 - r * abs(math.cos(a)) * 1.2, 190 + r * math.sin(a) * .8
    if x > 30 and y < 385: dots += dot(round(x, 1), round(y, 1), 5, '#e08a2c')
save('expl.6.0', f'<rect x="0" y="130" width="800" height="400" fill="{FLESH}"/>', bricks(0, 800, 110, 2, 30, 92, (590, 690)), f'<rect x="592" y="106" width="96" height="66" fill="#fff6e0"/>', dots, bac(620, 170, 20, .8), bac(665, 185, -40, .8), wbc(110, 420, 32), wbc(240, 340, 32), wbc(380, 265, 32), arr(145, 395, 200, 362), arr(276, 318, 338, 288), arr(418, 244, 540, 205), t(640, 78, 'the cut', 30), t(150, 78, 'skin', 30), t(180, 510, 'white blood cells', 28), t(590, 450, 'many dots near the cut,|few far away', 28))
def half(x, h, n, out):
    y = 290 - h / 2; b = f'<rect x="{x}" y="{y}" width="350" height="{h}" fill="#f9d3cb"/>' + line([(x, y), (x + 350, y)], 7)
    return b + (line([(x, y + h), (x + 90, y + h)], 7) + line([(x + 140, y + h), (x + 215, y + h)], 7) + line([(x + 265, y + h), (x + 350, y + h)], 7) if out else line([(x, y + h), (x + 350, y + h)], 7)) + n
save('expl.8.0', rect(15, 90, 370, 400, PAPER, 12), rect(415, 90, 370, 400, PAPER, 12), t(200, 135, 'before', 30), t(600, 135, 'after the scrape', 30), half(25, 64, ''.join(rbc(x, 290, 20) for x in (70, 180, 320)), False), half(425, 140, ''.join(rbc(x, y, 20, r) for x, y, r in ((455, 250, 10), (500, 310, -20), (545, 250, 30), (600, 305, 0), (640, 245, 20), (700, 300, -30), (745, 250, 10), (455, 330, 0))) + wbc(665, 352, 20), True),
     wbc(590, 430, 20), ''.join(f'<path d="M{x},{y} q-9,14 0,20 q9,-6 0,-20" fill="#6db8e8" stroke="{INK}" stroke-width="2"/>' for x, y in ((530, 375), (545, 405), (518, 412), (655, 395), (675, 415))), t(200, 400, 'narrow vessel,|no gaps', 27), t(640, 470, 'water', 24), t(520, 470, 'white cell', 24), lead(545, 452, 568, 438), t(400, 548, 'The vessel gets wider, and gaps open in its wall.', 28))
def scrape(x, k):
    b = f'<rect x="{x}" y="285" width="246" height="130" fill="{FLESH}"/>' + bricks(x + 2, x + 244, 225, 2, 30, 62, (x + 78, x + 168))
    b += f'<rect x="{x+81}" y="222" width="84" height="66" fill="{PAPER}"/>'
    if k == 0: b += f'<rect x="{x+80}" y="240" width="86" height="60" fill="#d8402f"/>' + ''.join(line([(x + 78 + i * 16, 238), (x + 100 + i * 13, 300)], 3, 'stroke="#fff3d0"') + line([(x + 168 - i * 16, 238), (x + 146 - i * 13, 300)], 3, 'stroke="#fff3d0"') for i in range(5)) + ''.join(rbc(x + a, 270, 9) for a in (95, 122, 150))
    if k == 1: b += path(f'M{x+66},{236} Q{x+123},{190} {x+180},{236} L{x+166},{292} L{x+80},{292}Z', '#7a3b24')
    if k == 2: b += rect(x + 80, 255, 86, 30, '#f0c6a8', 6) + f'<g transform="rotate(-18 {x+123} 205)">' + path(f'M{x+72},{214} Q{x+123},{176} {x+176},{214}Z', '#7a3b24') + '</g>'
    return b
save('expl.9', panels(), *[scrape(20 + i * 260 + (i * 0), i) for i in range(3)], t(143, 140, 'a net of threads', 26), t(403, 140, 'the scab', 26), t(660, 140, 'new skin', 26), t(143, 455, 'holds the blood', 25), t(403, 455, 'dry, hard blood', 25), t(660, 455, 'the scab falls off', 25), t(400, 545, 'Skin from the side: how a scrape closes', 28))
def scale(x, want, body):
    Y = lambda v: 400 - (v - 36.5) * 100
    b = rect(x - 22, 180, 44, 230, '#fff', 22) + f'<rect x="{x-14}" y="{Y(body)}" width="28" height="{402-Y(body)}" rx="10" fill="{RED}"/>'
    return b + ''.join(lead(x + 22, Y(v), x + 34, Y(v)) + t(x + 62, Y(v) + 8, s, 24) for v, s in ((37, '37'), (38.5, '38.5'))) + arr(x - 96, Y(want), x - 26, Y(want), TEAL)
save('expl.10', panels(top=70, h=430), t(136, 112, 'fever starts', 27), t(400, 112, 'in the fever', 27), t(662, 112, 'fever ends', 27), scale(140, 38.5, 37), scale(404, 38.5, 38.5), scale(666, 37, 38.5), t(136, 445, '37 is too cold:|you shiver', 25), t(400, 445, 'just right|for now', 25), t(662, 445, '38.5 is too hot:|you sweat', 25), arr(60, 545, 130, 545, TEAL), t(140, 554, 'what the brain wants', 25, INK, 'start'), f'<rect x="470" y="532" width="60" height="24" rx="10" fill="{RED}"/>', t(545, 554, 'what the body is (°C)', 25, INK, 'start'))
def liz(x, y, s=1, f='#a9b65a'): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-60,0 Q-120,10 -150,-20 Q-120,-14 -60,-18Z', f) + ''.join(limb([(a, 0), (a + 14 * m, 26)], 9, f) for a, m in ((-40, -1), (38, 1))) + el(0, -6, 66, 22, f) + el(76, -16, 30, 17, f) + dot(86, -21, 4) + '</g>'
save('expl.12', rect(20, 130, 370, 260, '#d6e9f6', 12), rect(410, 130, 370, 260, '#ffe0b0', 12), t(205, 110, 'kept cool', 30), t(595, 110, 'kept warm', 30), *[liz(x, y, .75) for x, y in ((150, 210), (270, 280), (150, 350), (540, 210), (660, 280), (540, 350))], t(205, 440, 'many more of these|sick lizards died', 27), t(595, 440, 'more of these sick|lizards lived', 27), t(400, 555, 'All the lizards had the same harmful bacteria.', 26))
knee = path('M60,120 Q250,70 330,210 Q380,300 330,420 Q300,520 300,600 L90,600 Q100,480 150,390 Q190,300 60,290Z', SKIN)
hand = rect(560, 330, 190, 200, SKIN, 44) + ''.join(limb([(588 + i * 45, 350), (588 + i * 45, y)], 36, SKIN) for i, y in enumerate((235, 205, 215, 250))) + limb([(575, 460), (520, 380)], 34, SKIN) + f'<rect x="566" y="330" width="178" height="60" fill="{SKIN}"/>'
save('hook', knee, el(290, 240, 78, 64, '#e58a7c'), ''.join(line([(250 + i * 14, 215 + i % 3 * 6), (268 + i * 14, 262 - i % 2 * 12)], 5, 'stroke="#a3281c"') for i in range(6)), t(200, 50, 'a scraped knee: pink,|warm and puffy', 28), hand, bac(630, 430, 20, .7, GREEN), virus(690, 460, 9), bac(600, 490, -30, .7), virus(640, 300, 9), bac(700, 400, 60, .6), t(645, 110, 'germs on a hand,|drawn much too big', 28), t(645, 580, 'not pink, not puffy', 27))

leafp = path('M90,150 Q200,40 310,150 Q200,260 90,150Z', '#6fb255') + line([(90, 150), (310, 150)], 3) + ''.join(el(x, y, 13, 6, '#fff') for x, y in ((150, 120), (200, 105), (250, 120), (160, 180), (220, 185)))
tree = rect(545, 40, 110, 190, '#8a5a36', 4) + path('M600,80 q-22,44 0,62 q22,-18 0,-62Z', '#f2a72c') + path('M630,140 q-16,34 0,48 q16,-14 0,-48Z', '#f2a72c')
cutv = bac(150, 420, -15, 2.3, GREEN) + virus(290, 375, 30, '#e0688f') + path('M240,345 L275,425', w=7, col=RED)
save('expl.14', *[rect(x, y, 375, 275, PAPER, 14) for x in (15, 410) for y in (15, 310)], leafp, tree, cutv, rect(490, 455, 210, 42, '#a9a29a', 16), liz(600, 425, .95), circ(740, 360, 26, YEL), t(202, 272, 'a leaf shuts its pores', 26), t(597, 272, 'gum closes a cut', 26), t(202, 565, 'a bacterium cuts a virus', 26), t(597, 565, 'a sick lizard gets warm', 26))

# ---------------- experiments
XS = (110, 303, 497, 690)
do4 = ('whole skin,|soil on it', 'cut,|no soil', 'cut,|soil in it', 'cut, soil,|then washed')
save('setup.e1.0', table(380), *[apple(x, 290) + tag(x, 420, n) + t(x, 485, s, 25) for x, n, s in zip(XS, 'ABCD', do4)], t(400, 70, 'What will happen to each apple', 32), t(400, 125, 'Which will go bad first? Which last?', 28))
knife = f'<g transform="translate(560 262) rotate(-35)">' + path('M0,0 L150,-16 L150,18 Q60,24 0,0Z', '#cfd8e3') + rect(150, -16, 130, 34, '#4a3a33', 10) + '</g>'
save('setup.e1.1', table(430), apple(160, 360, 90), tag(160, 500, 'A'), t(160, 190, 'A: no cut', 30), apple(520, 340, 120), el(532, 346, 44, 9, '#fbe9b8'), knife, lead(488, 376, 576, 376), lead(488, 368, 488, 384), lead(576, 368, 576, 384), t(532, 412, '2 centimetres', 25, '#fff'), t(540, 130, 'one cut in B, C and D', 30), t(520, 545, 'B, C and D', 28))
tap = path('M730,90 L730,130 L640,130 Q615,130 615,158 L615,172 L650,172 L650,160 L770,160 L770,90Z', '#cfd8e3') + line([(632, 178), (632, 330)], 12, 'stroke="#6db8e8"')
save('setup.e1.2', table(430), apple(130, 360, 78, soil=True), apple(390, 360, 78, True, soilcut=True), tap, apple(632, 370, 78, True), *[tag(x, 500, n) for x, n in ((130, 'A'), (390, 'C'), (632, 'D'))], t(130, 180, 'soil rubbed|on the skin', 27), t(390, 180, 'soil rubbed|into the cut', 27), t(480, 60, 'soil rubbed into the cut,|then 10 seconds of water', 27, INK, 'middle'), t(400, 575, 'B gets no soil.', 27))
save('setup.e1.3', table(450), *[bag(x, 360, apple(x, 370, 58, n != 'A', n == 'A', n == 'C')) + tag(x, 500, n) for x, n in zip(XS, 'ABCD')], t(400, 70, 'Look on day 2, day 3 and day 5', 32), t(400, 125, 'The bags stay closed', 28))
save('setup.e1.4', table(430), *[rect(x - 78, 230, 156, 210, '#fff6e0', 12, 'stroke-dasharray="12 10"') + t(x, 355, '?', 70) for x in XS], arr(60, 170, 740, 170), t(110, 130, 'freshest', 30), t(690, 130, 'worst', 30), t(400, 60, 'Day 7: put the four bags in order', 32), *[tag(x, 510, n) for x, n in zip(XS, 'ABCD')])
for k in ('setup.e1.5', 'setup.e2.4', 'setup.e3.4'): save(k, t(400, 100, {'1': 'What did your apples show?', '2': 'What did your numbers show?', '3': 'What did your two cards show?'}[k[7]], 34), boxes(), t(400, 500, 'Write one sentence in each box, or say it.', 28))
def thermo(x, y, rot, s=1, scr=''): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-150, -12, 70, 24, '#b9c3cf', 12) + path('M-92,-14 L-40,-34 L150,-34 Q184,0 150,34 L-40,34 L-92,14Z', '#f3f7fb') + rect(-20, -22, 100, 44, '#cfe3c0', 6) + circ(122, 0, 14, TEAL) + (t(30, 11, scr, 30) if scr else '') + '</g>'
save('setup.e2.0', thermo(410, 300, 0, 1.9), t(160, 150, 'tip: this part|feels the heat', 30), lead(160, 205, 170, 270), t(465, 150, 'screen: shows|the number', 30), lead(465, 205, 465, 255), t(660, 440, 'button', 30), lead(648, 410, 642, 332), t(400, 540, '°C or °F? Look on your screen.', 30))
save('setup.e2.1', rect(260, 270, 280, 400, '#e89a3c', 50), circ(400, 160, 108, SKIN), '<path class="o" d="M292,150 A108,108 0 0 1 508,150 Q400,95 292,150Z" fill="#2a2036"/>', dot(365, 168, 6), dot(435, 168, 6), path('M368,205 Q400,226 432,205', w=5), limb([(298, 320), (250, 450), (290, 585)], 52, SKIN), thermo(407, 391, 160, .8), limb([(505, 320), (556, 450), (510, 585)], 52, SKIN), t(690, 210, 'tip in the|armpit, against|the skin', 28), lead(640, 275, 540, 335), t(120, 440, 'arm down|and still', 28), t(690, 520, 'Wait for|the beep', 28))
save('flow.e2', thermo(410, 250, 0, 1.7, '?'), *[circ(x, 430, 42, f) + t(x, 510, l, 26) for x, f, l in ((110, '#ffd98a', 'morning'), (303, '#f28c5a', 'after running'), (497, YEL, 'afternoon'), (690, '#8a90c9', 'evening'))], t(400, 90, 'Is your temperature the same all day?', 32))
ry = (150, 210, 280, 350, 420, 490)
save('setup.e2.2', rect(30, 150, 740, 340, PAPER, 4), *[line([(30, y), (770, y)], 3) for y in ry[1:5]], line([(210, 150), (210, 490)], 3), line([(560, 150), (560, 490)], 3), t(120, 190, 'Time', 28), t(385, 190, 'What I had been doing', 28), t(665, 190, 'Temperature', 28), t(120, 255, '7 am', 27), t(385, 255, 'just woke up', 27), t(665, 255, '36.4', 27), t(385, 325, 'running', 27), t(385, 395, 'sitting (afternoon)', 27), t(385, 465, 'sitting (evening)', 27), t(400, 90, 'The first row is only an example', 30), t(400, 550, 'Write your own four numbers.', 28))
save('setup.e2.3', rect(150, 90, 590, 380, PAPER, 4), *[line([(150, y), (740, y)], 2, 'stroke="#c9bfa8"') for y in (170, 260, 350)], line([(150, 90), (150, 470), (740, 470)], 5), *[t(138, y + 9, s, 26, INK, 'end') for y, s in ((440, '36'), (350, '36.5'), (260, '37'), (170, '37.5'))], *[t(x, 508, s, 25) + line([(x, 462), (x, 478)], 4) for x, s in ((220, 'morning'), (370, 'after run'), (530, 'afternoon'), (680, 'evening'))], t(445, 50, 'Your temperature through the day', 30), t(445, 560, 'One dot above each time, then join the dots.', 27), t(40, 60, '°C', 28, INK, 'start'))
def card(x, y, lab, st): return rect(x, y, 330, 210, '#fff', 4) + f'<rect x="{x+35}" y="{y+75}" width="260" height="56" fill="{"#f3e2a0" if st else "#dff0fa"}" stroke="{INK}" stroke-width="3"/>' + (rect(x + 20, y + 68, 30, 70, '#fbfbf0', 3) + rect(x + 280, y + 68, 30, 70, '#fbfbf0', 3) if st else '') + line([(x + 90, y + 20), (x + 90, y + 190)], 3) + line([(x + 240, y + 20), (x + 240, y + 190)], 3) + t(x + 165, y + 48, '4 cm', 26) + t(x + 165, y + 250, lab, 28)
save('flow.e3', t(400, 70, 'Which one will keep more dust?', 32), card(50, 190, 'sticky side up', True), card(420, 190, 'smooth side up', False))
save('setup.e3.0', t(400, 70, 'Your guess for tomorrow?', 32), card(50, 190, 'like a nose with mucus', True), card(420, 190, 'like a nose without', False), t(215, 480, '(sticky side up)', 26), t(585, 480, '(smooth side up)', 26), t(400, 560, '?', 60))
save('setup.e3.1', f'<rect x="120" y="10" width="560" height="190" fill="#bfe2f5" stroke="{INK}" stroke-width="5"/>', path('M120,10 L40,40 L40,230 L120,200Z', '#fff'), path('M680,10 L760,40 L760,230 L680,200Z', '#fff'), table(230), card(50, 260, 'card 1: sticky side up', True), card(420, 260, 'card 2: smooth side up', False), t(400, 120, 'open window', 30))
save('setup.e3.2', rect(60, 120, 680, 380, '#fff', 4), f'<rect x="130" y="250" width="540" height="120" fill="#f0ecd2" stroke="{INK}" stroke-width="3"/>', line([(270, 150), (270, 470)], 4), line([(530, 150), (530, 470)], 4), t(400, 185, 'count only here', 27), t(165, 185, 'not here', 25), t(635, 185, 'not here', 25), f'<circle cx="400" cy="310" r="98" fill="#dff0fa" fill-opacity=".5" stroke="{INK}" stroke-width="9"/>', limb([(472, 382), (600, 520)], 22, '#4a3a33'), ''.join(dot(x, y, 6, '#6b4a3a') for x, y in ((350, 290), (395, 335), (440, 282))), t(400, 75, 'Tap the card, then count between the lines. Twice.', 28), t(240, 560, 'The dots are specks of dust.', 26))
save('setup.e3.3', rect(190, 90, 480, 370, PAPER, 4), *[line([(190, y), (670, y)], 2, 'stroke="#c9bfa8"') for y in range(127, 460, 37)], line([(190, 90), (190, 460), (670, 460)], 5), t(310, 505, 'sticky card', 28), t(550, 505, 'smooth card', 28), rect(260, 210, 100, 250, '#fff6e0', 2, 'stroke-dasharray="12 10"'), rect(500, 210, 100, 250, '#fff6e0', 2, 'stroke-dasharray="12 10"'), t(310, 350, '?', 60), t(550, 350, '?', 60), t(95, 240, 'number|of|specks', 27), t(400, 50, 'How tall is each of your bars?', 32), t(400, 565, 'One square is 2 specks.', 27))

# ---------------- games
def cardx(x, y, s, f, w=150, h=96, n=23): k = s.count('|'); return rect(x - w / 2, y - h / 2, w, h, f, 10) + t(x, y + 8 - k * n * .6, s, n)
save('flow.g1', t(200, 60, 'germ cards', 32), t(600, 60, 'defence cards', 32), *[cardx(200, y, a, '#f6c3b6', 300, 110, 27) + cardx(600, y, b, '#bfe2f5', 300, 110, 27) + lead(355, y, 445, y) + '' for y, a, b in ((160, 'dust blows|into your eyes', 'TEARS'), (300, 'a sneeze|near you', 'MUCUS and|NOSE HAIRS'), (440, 'dog’s paw|on your arm', 'SKIN'))], t(400, 555, 'The defence has to fit the germ.', 30))
def board(x, y, w=250, h=130): return ''.join(rect(x, y + i * h, w, h, f, 4) + t(x + w / 2, y + i * h + 32, s, 25) for i, (s, f) in enumerate((('OUTSIDE', '#bfe2f5'), ('THE WALLS', '#f3cf7a'), ('INSIDE', PINK))))
save('setup.g1.1', board(20, 100, 250, 140), cardx(145, 190, 'unwashed|guava', '#f6c3b6', 180, 80, 25), t(540, 60, 'all 12 defence cards, face up', 28), *[rect(296 + i % 4 * 123, 100 + i // 4 * 140, 115, 124, '#bfe2f5', 8) + t(353 + i % 4 * 123, 172 + i // 4 * 140, s, 23) for i, s in enumerate(('skin', 'tears', 'mucus', 'sneeze', 'saliva', 'acid', 'white|cell', 'inflam-|mation', 'fever', 'wash it', 'soap', 'friendly|microbes'))], t(540, 560, 'Which one fits?', 30))
save('setup.g1.3', kid(150, 470, 320, GREEN), kid(650, 470, 320, BLUE, long=True), t(150, 520, 'was the Germ', 28), t(650, 520, 'is the Germ now', 28), cardx(400, 140, 'pile of|germ cards', '#f6c3b6', 180, 90, 27), arr(290, 225, 505, 225), t(400, 285, 'The new Germ puts their|defence cards under the pile.', 24), t(400, 375, 'The old Germ takes|3 defence cards.', 24), t(400, 60, 'After 4 cards (8 for two players), swap', 30))
save('setup.g1.4', rect(50, 120, 400, 350, PAPER, 8), t(250, 170, 'Score sheet', 32, TEAL), t(80, 250, 'Player 1:  points', 28, INK, 'start'), t(80, 320, 'Player 2:  points', 28, INK, 'start'), line([(330, 255), (420, 255)], 3), line([(330, 325), (420, 325)], 3), t(250, 420, 'Add up and compare', 27), *[f'<g transform="rotate({r} 620 300)">' + rect(560, 220, 120, 165, f, 8) + '</g>' for r, f in ((-24, '#f6c3b6'), (-8, '#bfe2f5'), (8, '#f6c3b6'), (24, '#bfe2f5'))], t(620, 460, 'the used cards', 28), t(400, 60, 'Count the points', 34))
room = f'<rect class="o" x="-10" y="400" width="820" height="220" fill="#e6d3ad"/>'
cush = el(110, 490, 78, 36, '#e0503c') + t(135, 560, 'cushion = the body', 25)
towel = path('M640,500 L790,500 L790,536 L640,536Z', BLUE) + t(715, 572, 'flat towel', 25)
WALL = dict(la=(-.34, -.6), ra=(.34, -.6))
save('setup.g2.0', room, cush, towel, kid(235, 510, 300, YEL, **WALL), kid(590, 510, 300, GREEN), arr(300, 540, 540, 540), arr(540, 540, 300, 540), t(420, 585, '4 big steps', 26), t(235, 180, 'skin wall', 30), t(590, 180, 'germ', 30), t(400, 60, 'Where you stand', 32))
RUN = dict(la=(-.26, -.5), ra=(.24, -.62), legs=((-.2, -.02), (.16, -.1)))
save('setup.g2.1', room, cush, kid(300, 500, 290, YEL, **WALL), kid(620, 500, 290, GREEN, **RUN), path('M600,545 Q400,600 210,520', w=7, col=RED), arr(214, 522, 188, 508), arr(300, 130, 190, 130, TEAL), arr(300, 130, 410, 130, TEAL), t(300, 105, 'the wall only moves sideways', 27), t(620, 180, 'the germ runs', 28), t(400, 50, 'Round 1', 34))
save('setup.g2.2', room, cush, kid(270, 500, 290, YEL, **WALL), kid(600, 490, 290, GREEN, la=(-.28, -.56), ra=(.28, -.56), legs=((-.05, 0), (.2, -.16))), path('M590,530 Q560,496 530,530 Q500,496 470,530', w=6, col=RED), t(600, 125, 'the germ hops|on one leg', 28), t(270, 180, 'skin wall', 28), t(400, 50, 'Round 2: FEVER!', 34, RED))
save('setup.g2.3', room, cush, towel, kid(480, 500, 290, GREEN, **RUN), kid(635, 500, 290, '#fff', long=True, la=(-.2, -.5)), arr(400, 500, 205, 500), t(480, 170, 'germ', 30), t(635, 130, 'white|blood cell', 28), t(400, 50, 'Round 3: side by side at the start', 32))
save('setup.g2.4', rect(120, 110, 560, 370, PAPER, 6), t(400, 165, 'Points', 32, TEAL), t(500, 225, 'Germ', 28), t(615, 225, 'Body', 28), *[t(150, y, s, 28, INK, 'start') + line([(460, y + 4), (540, y + 4)], 3) + line([(575, y + 4), (655, y + 4)], 3) for y, s in ((290, 'Round 1: wall'), (360, 'Round 2: fever'), (430, 'Round 3: white cell'))], t(400, 60, 'Count each round', 34), t(400, 550, 'Each round has 3 points to share out.', 28))
save('setup.a5.1', f'<rect class="o" x="-10" y="300" width="820" height="320" fill="#d9c59c"/>', '<path d="M20,360 L250,360 L230,560 L0,560Z" fill="#9fb2cf"/>', '<path d="M560,360 L780,360 L800,560 L580,560Z" fill="#ffe38a"/>', rect(620, 430, 130, 60, RED, 10), t(120, 470, 'cool shade', 28), t(690, 535, 'warm rock', 28), limb([(350, 440), (350, 510)], 22, SKIN), limb([(450, 440), (450, 510)], 22, SKIN), rect(320, 385, 160, 70, '#e89a3c', 34), circ(400, 360, 44, SKIN), '<path class="o" d="M356,352 A44,44 0 0 1 444,352 Q400,326 356,352Z" fill="#2a2036"/>', dot(385, 366, 4), dot(415, 366, 4), arr(300, 430, 245, 430), arr(500, 430, 560, 430), t(400, 265, '?', 80), t(400, 80, 'You are a sick lizard.|Which way do you crawl?', 32))
save('setup.a6.1', rect(40, 110, 720, 390, '#fff', 4), f'<rect x="60" y="270" width="680" height="200" fill="{FLESH}"/>', bricks(60, 740, 200, 3, 26, 80, (350, 450)), f'<rect x="353" y="268" width="94" height="40" fill="#fff"/>', line([(60, 400), (740, 400)], 5, f'stroke="{RED}"'), line([(60, 450), (740, 450)], 5, f'stroke="{RED}"'), *[circ(x, y, 9, GREEN) for x, y in ((380, 225), (415, 250), (395, 290))], *[circ(x, 545, 19, '#fff') for x in range(70, 340, 48)], t(365, 554, '6 cotton balls. Where do they start?', 25, INK, 'start'), t(200, 175, 'skin', 27), t(520, 165, 'germs in the scrape', 27), lead(480, 175, 424, 240), t(200, 435, 'blood vessel', 27), t(400, 65, 'Put in the germs, then the white blood cells', 31))
save('setup.p1.2', rect(40, 110, 720, 390, '#f1dcae', 8), rect(690, 110, 70, 390, '#c9975a', 4), path('M686,290 L764,268 L764,352 L686,332Z', '#fff6e0'), path('M90,430 Q260,220 420,360 T650,320', w=44, col=RED), *[circ(x, y, 19, '#fff') for x, y in ((130, 380), (235, 318), (350, 320), (470, 385))], *[circ(x, y, 13, GREEN) for x, y in ((668, 300), (728, 312), (665, 345))], t(290, 180, 'red paper road, with cotton balls', 27), t(565, 235, 'paper-ball germs', 26), lead(640, 245, 664, 284), t(610, 445, 'a hole in|the wall', 25), lead(665, 420, 700, 352), t(400, 65, 'The inside of the castle', 32))
save('setup.p1.3', rect(90, 180, 220, 400, '#c9975a', 4), ''.join(rect(90 + i * 84, 140, 52, 44, '#c9975a', 3) for i in range(3)), rect(188, 230, 24, 270, '#2a2036', 10), f'<path class="o" d="M150,420 L180,420 L180,402 L236,402 L236,420 L268,420 L209,368Z" fill="{YEL}"/>', t(330, 260, 'fever', 30, RED, 'start'), t(330, 490, '37, normal', 30, INK, 'start'), arr(300, 430, 300, 290), kid(610, 560, 330, '#e89a3c', la=(-.4, -.62)), t(400, 70, 'The arrow is the part of the brain|that sets your heat', 30), t(610, 200, 'Show your castle|to somebody', 27))
save('setup.c1.2', rect(60, 110, 330, 400, PAPER, 6), t(225, 160, 'My sneeze stopper', 28, TEAL), t(225, 350, '?', 110), t(225, 480, 'draw your idea', 27), rect(450, 130, 130, 110, BLUE, 6), t(515, 280, 'cloth', 27), rect(630, 130, 110, 110, '#fff', 4), t(685, 280, 'tissue', 27), circ(515, 380, 50, '#f3e2a0'), circ(515, 380, 22, '#fff6e0'), t(515, 470, 'tape', 27), *[line([(x, 430), (x + 60, 330)], 5) for x in (630, 680)], t(690, 470, 'strings', 27), t(400, 60, 'Can the person still breathe and see?', 30), t(400, 565, 'Test it with 3 sprays from the same line.', 27))

# ---------------- story
larva = '<path class="o" d="M240,150 Q400,40 560,150 Q640,260 590,400 Q560,500 500,470 Q470,420 440,470 Q400,540 360,470 Q330,420 300,470 Q240,500 210,400 Q160,260 240,150Z" fill="#dcecf2"/>'
rnd = '<circle cx="400" cy="300" r="290" fill="#8fa9b8" stroke="#1f2440" stroke-width="8"/>'
cell = lambda x, y: circ(round(x, 1), round(y, 1), 10, '#fdfaf0')
save('story.2', rnd, larva, el(400, 260, 62, 90, '#eab9a0'), *[cell(x, y) for x, y in ((270, 200), (300, 330), (250, 380), (500, 190), (540, 290), (510, 400), (400, 420), (330, 150), (470, 130), (320, 420), (560, 360), (480, 330))])
random.seed(2)
save('story.4', rnd, larva, el(310, 270, 46, 80, '#eab9a0'), *[cell(480 + math.cos(a) * r * .8, 300 + math.sin(a) * r * 1.05) for a, r in [(random.uniform(0, 6.28), random.uniform(28, 92)) for _ in range(75)]], path('M468,250 L494,250 L484,372Z', '#5a3a2a'), cell(260, 400), cell(380, 130))
PALE = '#f2cdb0'
save('story.5', '<rect width="800" height="600" fill="#f3e3c6"/>', rect(0, 380, 250, 130, '#3f4f7a', 20), limb([(240, 445), (350, 430)], 90, PALE), rect(300, 340, 190, 180, PALE, 50), *[limb([(440, y), (x, y + 6)], 36, PALE) for y, x in ((395, 560), (440, 560), (485, 530))], limb([(440, 352), (610, 300)], 42, PALE), '<path d="M520,328 Q560,278 625,272 Q652,290 636,318 Q580,350 530,352Z" fill="#e0503c" stroke="#1f2440" stroke-width="4"/>', line([(590, 304), (632, 262)], 9, 'stroke="#7a5230"'), rect(610, 420, 200, 130, '#7a3f52', 20), limb([(620, 480), (520, 540), (400, 548)], 52, PALE), t(300, 250, 'Sasha’s finger with the splinter', 28), t(690, 400, 'Olga’s hand', 28))
save('flow.g2', room, cush, towel, kid(250, 510, 300, YEL, **WALL), kid(560, 500, 300, GREEN, **RUN), t(250, 180, 'skin wall', 30), t(560, 180, 'germ', 30), t(400, 70, 'Can the germ touch the cushion?', 32))

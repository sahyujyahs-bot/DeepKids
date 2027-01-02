"""Code-drawn pictures for sci.animals.vertebrate-groups.L4 (how the five groups sense the same place).
python3 app/build/drawings_py/rw_vertebrate_groups_l4.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, curve, INK
from l45_h4 import rect, path, dashed, thin, ground, sc, pol, tube, sun
from l5_two_strands import big, TEAL
SKIN, HAIR, WATER, MUD, RED, GOLD, CREAM, HEAT, GRASS, NIGHT, PINK = '#b9784c', '#33261f', '#8cc8ea', '#b99a63', '#d9412b', '#f6c744', '#fffaf0', '#f28c28', '#8cbf5a', '#2c3357', '#f29ab2'
P = {}
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def n(x, y, s, size=25, col=INK, a='middle'): return big(x, y, s, size, col, a)
def w(x, y, s, size=25): return n(x, y, s, size, '#ffffff')
def waves(x, y, k=3, r=18, step=16, d0=-45, d1=45, col='#2f6db3', wd=5):  # arcs around (x, y): sound or a ripple; 0 degrees is to the right
    b = ''
    for i in range(k):
        q = r + i * step; a, c = math.radians(d0), math.radians(d1)
        b += f'<path d="M{x + q * math.cos(a):.0f},{y + q * math.sin(a):.0f} A{q},{q} 0 0 1 {x + q * math.cos(c):.0f},{y + q * math.sin(c):.0f}" fill="none" stroke="{col}" stroke-width="{wd}" stroke-linecap="round"/>'
    return b
def rings(x, y, k=3, r=22, step=22, col='#2f6db3', sq=.35): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r + i * step}" ry="{(r + i * step) * sq:.0f}" fill="none" stroke="{col}" stroke-width="4"/>' for i in range(k))
def flip(b): return f'<g transform="scale(-1 1)">{b}</g>'
# --- animals, each about 200 wide around (0, 0), looking right
def rohu(ll=True, eye=True, f='#b8c4d2'):
    b = poly([(-78, 0), (-128, -42), (-116, 0), (-128, 42)], '#d98a6a') + path('M-20,-46 L16,-78 L38,-44Z', '#d98a6a') + path('M-96,0 C-60,-58 50,-62 104,0 C50,54 -60,46 -96,0Z', f) + path('M30,40 L8,68 L50,42Z', '#d98a6a') + path('M-36,36 L-58,58 L-18,40Z', '#d98a6a') + path('M60,-34 Q46,0 60,34', w=3)
    if eye: b += circ(80, -10, 8, '#fff') + dot(81, -10, 4)
    if ll: b += ''.join(dot(-80 + i * 13, 2 + 3 * math.sin(i / 2), 4, RED) for i in range(11))
    return b
def frog():
    return path('M-66,40 C-100,20 -84,-22 -44,-8 L-40,40Z', '#5f9c3a') + path('M-56,44 C-64,-22 -8,-56 44,-50 C86,-44 92,-12 70,2 C52,18 30,22 22,44Z', '#7ab648') + path('M22,20 L30,56 L54,56', w=9, col='#4f8530') + path('M-50,42 L-84,56 L-30,56', w=9, col='#4f8530') + circ(44, -54, 15, '#7ab648') + circ(46, -56, 9, GOLD) + dot(48, -56, 4.5) + circ(16, -28, 13, '#c9a05a') + path('M88,-14 Q66,-2 44,-10', w=3)
def snake(body='#b58a4e'):
    return tube('M-110,40 C-70,-20 -40,90 0,40 C30,0 50,40 70,10', 30, body) + path('M52,-2 C70,-34 118,-30 128,-6 C124,18 78,28 58,18Z', body) + dot(92, -12, 5) + ''.join(dot(88 + i * 9, 6 - i * 2, 2.8, '#3a2617') for i in range(4)) + path('M128,-4 L146,-6 L156,-14 M146,-6 L156,2', w=3, col=RED)
def owl():
    return path('M-46,70 C-62,-10 -40,-40 0,-40 C40,-40 62,-10 46,70Z', '#d9a860') + el(0, 24, 26, 42, '#fff6e6') + path('M0,-66 C-22,-92 -56,-76 -50,-40 C-46,-16 -20,-4 0,2 C20,-4 46,-16 50,-40 C56,-76 22,-92 0,-66Z', '#fff6e6') + dot(-20, -44, 9) + dot(20, -44, 9) + poly([(-6, -34), (6, -34), (0, -14)], '#e0b080') + line([(-14, 70), (-14, 82)]) + line([(14, 70), (14, 82)])
def pigeon():
    return poly([(-60, 10), (-120, 20), (-114, 42), (-50, 34)], '#6d7890') + el(-10, 14, 62, 40, '#9aa6bd', -8) + path('M30,-4 C26,-40 40,-62 62,-60 C84,-58 84,-34 68,-22 L50,12Z', '#7f8ca6') + poly([(80, -46), (100, -40), (79, -34)], '#e8c9a0') + circ(64, -44, 6, HEAT) + dot(64, -44, 2.5) + path('M-44,6 Q-10,40 30,10', '#7c88a0') + line([(-8, 54), (-8, 80)], 4, f'stroke="{RED}"') + line([(12, 52), (12, 80)], 4, f'stroke="{RED}"')
def dog(f='#c98d52'):
    return path('M-70,-10 Q-112,-30 -104,-58', w=14) + path('M-70,-10 Q-112,-30 -104,-58', w=7, col=f) + ''.join(rect(x, 20, 15, 58, f, 5) for x in (-66, -44, 24, 46)) + rect(-76, -24, 146, 58, f, 26) + path('M48,-16 L62,-66 C78,-82 104,-74 108,-56 L134,-46 C138,-32 128,-26 104,-26 L82,8Z', f) + path('M66,-66 C52,-56 52,-30 64,-22 C76,-34 80,-52 78,-68Z', '#8f5d2f') + dot(98, -54, 5) + dot(132, -42, 7)
def rat(f='#8a7360'): return path('M-52,10 C-80,20 -84,-6 -104,6', w=4) + el(-14, 4, 42, 24, f) + path('M14,-12 C34,-20 56,2 62,10 C48,22 26,22 12,16Z', f) + circ(20, -14, 10, PINK) + dot(40, 0, 3.5) + dot(62, 10, 4) + line([(-24, 26), (-24, 34)]) + line([(10, 24), (10, 34)])
def bat(f='#5a4a5e'): return path('M0,-6 C-30,-50 -80,-56 -124,-26 C-104,-18 -98,-4 -98,10 C-80,-4 -64,0 -56,16 C-40,2 -22,6 -12,20 Z', f) + path('M0,-6 C30,-50 80,-56 124,-26 C104,-18 98,-4 98,10 C80,-4 64,0 56,16 C40,2 22,6 12,20 Z', f) + el(0, 6, 16, 28, '#7a6678') + poly([(-14, -22), (-12, -50), (-2, -28)], '#7a6678') + poly([(14, -22), (12, -50), (2, -28)], '#7a6678') + circ(0, -18, 15, '#7a6678') + dot(-5, -20, 3) + dot(5, -20, 3)
def moth(): return el(-16, -8, 18, 12, '#e6d3a3', 25) + el(16, -8, 18, 12, '#e6d3a3', -25) + el(0, 0, 5, 16, '#8a6d3b')
def insect(): return el(-7, -9, 12, 6, '#dfeaf2', 30) + el(8, -9, 12, 6, '#dfeaf2', -30) + el(0, 0, 11, 7, '#333')
# --- people
def head(hair='short', eyes='open', f=SKIN):  # face from the front, radius 40
    b = ''
    if hair == 'bun': b += circ(0, -50, 16, HAIR)
    b += circ(-40, 4, 9, f) + circ(40, 4, 9, f) + circ(0, 0, 40, f) + path('M-41,-4 C-40,-54 40,-54 41,-4 C24,-26 -14,-28 -41,-4Z', HAIR)
    if eyes == 'open': b += dot(-14, 2, 4.5) + dot(14, 2, 4.5)
    elif eyes == 'shut': b += path('M-21,2 Q-14,9 -7,2 M7,2 Q14,9 21,2', w=3)
    elif eyes == 'scarf': b += rect(-41, -8, 82, 18, RED, 4)
    return b + path('M-12,20 Q0,29 12,20', w=3)
def child(x, y, s=1, shirt=HEAT, hair='bun', eyes='open', arms=True):  # from the waist up, neck at (0, 40)
    b = (path('M-32,62 Q-62,90 -50,140', w=24) + path('M-32,62 Q-62,90 -50,140', w=16, col=SKIN) + path('M32,62 Q62,90 50,140', w=24) + path('M32,62 Q62,90 50,140', w=16, col=SKIN)) if arms else ''
    return sc(b + rect(-9, 34, 18, 18, SKIN, 3) + path('M-38,150 L-38,66 Q-36,48 0,48 Q36,48 38,66 L38,150Z', shirt) + head(hair, eyes), x, y, s)
def profile(f=SKIN):  # head from the side, looking right
    return rect(-34, 60, 50, 60, f, 6) + path('M-62,0 C-66,-66 46,-76 54,-14 L70,16 L54,24 L54,44 Q50,70 10,70 L-34,66 Q-60,50 -62,0Z', f) + path('M-70,26 C-92,-70 30,-104 56,-26 C30,-40 6,-36 -4,-14 L-26,-14 L-30,20 Q-44,50 -62,48Z', HAIR) + circ(-88, -10, 22, HAIR) + path('M26,-4 Q34,3 42,-4', w=4) + path('M34,46 L54,46', w=4) + el(-14, 10, 13, 20, f) + path('M-18,4 Q-8,8 -14,18', w=3)
def clock(x, y, r=40): return sc(circ(-.5 * r, -r * 1.0, r * .28, GOLD) + circ(.5 * r, -r * 1.0, r * .28, GOLD) + circ(0, 0, r, '#fff') + line([(0, -r * .6), (0, 0), (r * .42, r * .2)], 5), x, y)
def pencil(x, y, s=1, rot=-35): return g(rect(-60, -9, 100, 18, GOLD, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f0d2a0') + rect(-74, -9, 16, 18, PINK, 3), x, y, s, rot)
def scissors(x, y, s=1): return g(line([(-10, 12), (70, -32)], 9) + line([(-10, -12), (70, 32)], 9) + circ(-26, -20, 18, 'none') + circ(-26, 20, 18, 'none'), x, y, s)
def bars(key, title, labels, unit, guess=None):  # an empty chart for the child's own numbers
    x0, x1, y0 = 130, 740, 470
    b = n(400, 54, title, 30) + rect(40, 78, 730, 490, '#ffffff', 10) + line([(x0, 110), (x0, y0), (x1, y0)], 5) + g(n(0, 0, unit, 25), 88, 290, 1, -90)
    k = len(labels); st = (x1 - x0) / k
    for i, l in enumerate(labels):
        cx = x0 + st * (i + .5); bw = min(90, st * .6)
        b += f'<rect x="{cx - bw / 2}" y="170" width="{bw}" height="{y0 - 172}" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="9 8"/>'
        for j, t in enumerate(l.split('|')): b += n(cx, y0 + 34 + j * 28, t, 24)
    if guess: b += dashed([(x0, 320), (x1, 320)], RED, 5) + n(x1 - 4, 308, guess, 24, RED, 'end')
    P[key] = b + pencil(700, 130, .7)

# ---------- cards
b = n(400, 42, 'Each signal has receptors of its own', 30)
rows = [('light', 'eye'), ('sound', 'ear'), ('smell', 'nose'), ('heat', 'skin'), ('moving water', "fish's side")]
b += n(140, 84, 'signal', 25, TEAL) + n(405, 84, 'where the receptors are', 25, TEAL) + n(690, 84, 'brain', 25, TEAL)
for i, (s, o) in enumerate(rows):
    y = 142 + i * 92
    b += rect(30, y - 42, 740, 84, '#fff' if i % 2 else '#fdeccb', 8) + n(195, y + 9, s) + arrow(290, y, 332, y) + n(470, y + 9, o) + arrow(570, y, 630, y)
    b += [sun(80, y, 15), waves(56, y, 3, 8, 12), ''.join(dot(70 + a, y + c, 6, '#7ab648') for a, c in ((0, 0), (16, -14), (22, 8), (-10, 14))), ''.join(path(f'M{66 + k * 16},{y + 22} q-10,-12 0,-22 q10,-12 0,-22', w=4, col=RED) for k in range(3)), ''.join(path(f'M52,{y - 12 + k * 12} q12,-10 24,0 q12,10 24,0', w=4, col='#2f6db3') for k in range(3))][i]
    b += sc([circ(0, 0, 20, '#fff') + circ(0, 0, 10, '#6b4a2e'), path('M-10,20 C-26,-20 20,-34 18,-2 C16,12 4,8 2,24Z', SKIN), path('M0,-24 L16,14 Q0,26 -14,14Z', SKIN), rect(-18, -14, 36, 28, SKIN, 6), rohu(eye=True)][i], 372 if i < 4 else 380, y, [1, 1, 1, 1, .24][i]) if i < 4 else sc(rohu(), 376, y, .2)
    b += path(f'M{660},{y + 4} C654,{y - 30} 690,{y - 34} 700,{y - 24} C730,{y - 26} 734,{y + 14} 712,{y + 20} C694,{y + 30} 664,{y + 26} 660,{y + 4}Z', PINK) + path(f'M676,{y} q12,-12 22,0 q10,10 20,-2', w=3)
P['expl.0'] = b
def receptor():
    return sun(90, 150, 38) + n(90, 240, 'light') + ''.join(arrow(140, 160 + k * 26, 228, 200 + k * 26) for k in range(3)) + path('M240,190 C240,150 330,150 340,210 C350,270 320,300 290,300 C250,300 240,250 240,190Z', '#cfa6e8') + circ(296, 232, 20, '#7d4fa3') + n(290, 136, 'receptor (a cell)') + tube('M340,236 C430,236 430,380 560,380', 8, GOLD) + n(370, 420, 'nerve') + line([(376, 394), (452, 330)], 4) + arrow(470, 250, 540, 320) + n(570, 250, 'message') + path('M570,390 C560,310 640,290 670,310 C740,310 750,400 704,418 C670,450 580,440 570,390Z', PINK) + path('M600,370 q24,-26 46,0 q24,24 50,-4 M610,402 q30,16 60,0', w=4) + n(655, 480, 'brain') + n(400, 560, 'not to scale: a receptor is far too small to see', 24)
P['expl.0.0'] = P['term.1'] = receptor()
G = [('fish', 'rohu, catla, magur', rohu(False), .62), ('amphibians', 'bullfrog, common toad', frog(), .72), ('reptiles', 'python, mugger, gecko', snake(), .55), ('birds', 'barn owl, crow, pigeon', owl(), .5), ('mammals', 'dog, elephant, bat, you', dog(), .56)]
b = ''
for i, (a, ex, an, s) in enumerate(G):
    y = 68 + i * 116
    b += rect(24, y - 52, 752, 104, '#fff' if i % 2 else '#e6f1e4', 10) + sc(an, 130, y + 2, s) + n(240, y + 9, a, 29, TEAL, 'start') + n(440, y + 9, ex, 25, INK, 'start')
P['expl.1'] = b
b = child(210, 130, 1.9, '#9cc7e8', 'short') + line([(210, 214), (210, 410)], 13, f'stroke="{RED}"') + ''.join(thin(202, 222 + i * 14, 218, 222 + i * 14, '#fff', 3) for i in range(14)) + n(210, 470, 'you') + sc(rohu(False), 580, 250, 1.35) + line([(478, 252), (540, 242), (650, 244)], 11, f'stroke="{RED}"') + n(580, 400, 'a fish') + n(400, 550, 'red: the backbone, a row of small bones', 27, RED)
P['expl.1.0'] = b
def latfish():
    return bg('#a9d3e6') + n(400, 50, 'the other fish pushes the water', 27) + sc(flip(rohu(False)), 560, 160, .9) + ''.join(path(f'M{330 + i * 60},{250 + (i % 2) * 8} q16,26 -4,54', w=5, col='#2f6db3') + poly([(318 + i * 60, 300 + (i % 2) * 8), (334 + i * 60, 308 + (i % 2) * 8), (318 + i * 60, 320 + (i % 2) * 8)], '#2f6db3') for i in range(5)) + sc(rohu(), 380, 410, 1.5) + n(612, 312, 'moving water', 25, '#1f4f86', 'start') + line([(300, 540), (330, 418)], 4) + n(300, 572, 'lateral line: a row of tiny sensors (red)', 26, RED)
P['expl.2.0'] = P['term.3'] = latfish()
def sensor(x, bend):
    t = 40 if bend else 0
    return ''.join(path(f'M{x - 24 + i * 16},330 Q{x - 24 + i * 16},260 {x - 24 + i * 16 + t},200', w=6) for i in range(4)) + rect(x - 120, 330, 240, 70, '#c9d3de', 6) + ''.join(el(x - 24 + i * 16, 356, 7, 18, '#cfa6e8') for i in range(4)) + tube(f'M{x},376 L{x},470', 7, GOLD)
b = bg('#d3ebf5') + sensor(200, 0) + sensor(590, 1) + n(200, 90, 'still water') + n(200, 124, 'hairs stand straight') + n(590, 90, 'moving water') + n(590, 124, 'hairs bend') + arrow(440, 200, 540, 200) + arrow(440, 240, 540, 240) + n(200, 510, 'no message') + n(590, 510, 'message to the brain') + line([(400, 60), (400, 530)], 3) + n(400, 575, 'purple: receptor cells under the hairs', 25, '#7d4fa3')
P['expl.2.1'] = b
b = rect(16, 20, 376, 560, '#c8b184', 12) + rect(408, 20, 376, 560, '#8fc6e0', 12)
b += path('M90,300 C130,240 290,240 350,280 L376,250 L376,350 L350,320 C290,350 130,350 90,300Z', '#6e6254') + dot(124, 288, 6) + ''.join(path(d, w=6, col='#3d342b') for d in ('M96,306 C60,320 50,360 60,392', 'M104,314 C86,340 86,372 100,400', 'M94,294 C60,286 44,300 32,326')) + rect(18, 410, 372, 168, MUD, 8) + n(204, 90, 'magur') + n(204, 124, 'tastes the mud') + line([(150, 440), (66, 386)], 4) + n(204, 470, 'barbels with') + n(204, 500, 'taste receptors')
b += path('M440,230 C500,170 650,170 720,220 L770,180 L758,232 L772,270 L716,246 C640,280 500,280 440,230Z', '#8493a3') + poly([(570, 186), (600, 130), (630, 188)], '#8493a3') + dot(482, 218, 6) + ''.join(dot(450 + i * 9, 236 + (i % 2) * 7, 2.5) for i in range(6)) + rect(410, 420, 372, 158, '#e8d5a0', 8) + sc(rohu(False), 560, 470, .7) + path('M412,440 Q560,420 780,446 L780,470 Q560,446 412,470Z', '#e8d5a0') + ''.join(f'<ellipse cx="560" cy="440" rx="{70 + k * 26}" ry="{44 + k * 26}" fill="none" stroke="#c9a400" stroke-width="4" stroke-dasharray="10 8"/>' for k in range(3)) + n(596, 90, 'shark') + n(596, 556, 'fish under the sand', 25) + n(596, 322, 'weak electricity', 25)
P['expl.3'] = b
def path4():
    return waves(60, 300, 4, 20, 22) + n(110, 190, 'sound') + path('M210,120 C420,40 760,120 760,300 C760,460 460,520 210,480Z', '#9cc96e') + n(480, 70, "inside the frog's head") + rect(200, 230, 16, 140, '#c9a05a', 6) + n(300, 432, 'eardrum') + line([(270, 408), (214, 350)], 4) + tube('M218,300 L400,300', 9, '#fff') + n(310, 274, 'thin bone') + path('M400,300 C400,250 470,240 490,280 C510,320 470,350 440,336 C420,330 424,306 444,306', '#e6d0f0') + n(470, 390, 'inner ear') + tube('M500,296 C560,290 570,300 606,300', 7, GOLD) + path('M606,300 C600,256 680,250 700,280 C724,320 680,348 640,336 C616,330 606,320 606,300Z', PINK) + n(660, 390, 'brain') + n(400, 560, 'not to scale', 24)
P['expl.4.0'] = path4()
b = bg('#dff0f7') + f'<rect y="300" width="800" height="300" fill="{MUD}"/>' + line([(0, 300), (800, 300)]) + f'<g opacity=".45">{path("M150,300 C150,460 420,500 470,300Z", "#5f9c3a")}</g>' + path('M180,302 C190,250 260,236 330,240 C400,238 450,262 470,302Z', '#7ab648') + circ(380, 232, 34, '#7ab648') + circ(386, 230, 21, GOLD) + dot(392, 230, 10) + circ(250, 244, 26, '#7ab648') + circ(254, 242, 16, GOLD) + dot(258, 242, 8) + sc(insect(), 660, 190, 1.8) + dashed([(600, 196), (420, 226)]) + n(660, 150, 'fly') + n(310, 170, 'eyes above the water') + n(310, 350, 'body hidden', 26) + n(310, 382, 'under the water', 26)
P['expl.5'] = b
tad = el(-10, 0, 58, 40, '#5b5140') + path('M40,-14 C90,-40 130,-20 180,0 C130,24 90,40 40,14Z', '#8d7e62') + dot(-44, -10, 6) + ''.join(dot(-28 + i * 16, 4, 4, RED) for i in range(10))
b = rect(16, 20, 376, 560, '#a9d3e6', 12) + rect(408, 20, 376, 560, '#e8dcb5', 12) + sc(tad, 150, 290, 1.1) + n(204, 90, 'tadpole, in water', 27) + n(204, 430, 'lateral line (red)', 26, RED) + sc(frog(), 590, 300, 1.6) + n(596, 90, 'frog, on land', 27) + n(596, 470, 'no lateral line', 26)
P['expl.5.0'] = b
b = path('M0,90 L420,90 L420,190 C330,200 300,240 300,300 C300,360 330,400 420,410 L420,520 L0,520Z', '#c49a5e') + line([(318, 232), (318, 368)], 10, f'stroke="{RED}"') + n(180, 200, 'thin skin full') + n(180, 232, 'of receptors') + line([(250, 246), (310, 280)], 4) + tube('M312,320 C220,330 190,420 60,430', 8, GOLD) + n(150, 480, 'to the brain') + n(200, 140, "snake's lip", 27) + n(540, 160, 'one heat pit', 27) + line([(500, 176), (396, 250)], 4) + ''.join(path(f'M590,{270 + k * 32} q-22,-16 -44,0 q-22,16 -44,0 q-22,-16 -44,0 q-22,16 -44,0 q-20,-12 -38,0', w=5, col=HEAT) for k in range(3)) + sc(flip(rat(HEAT)), 690, 300, 1.1) + n(690, 390, 'warm rat') + n(540, 440, 'infrared', 27, '#b85a00') + n(400, 570, 'the pit is drawn much bigger than it is', 24)
P['expl.6.0'] = b
b = path('M20,120 C160,60 400,70 520,180 C540,210 520,224 480,226 L300,236 C240,240 230,262 300,270 L470,276 C500,290 470,330 400,340 C240,370 100,350 20,330Z', '#a88a55') + circ(360, 138, 16, GOLD) + line([(360, 128), (360, 148)], 5) + line([(250, 254), (540, 254)], 9, f'stroke="{RED}"') + line([(540, 254), (600, 228)], 7, f'stroke="{RED}"') + line([(540, 254), (600, 280)], 7, f'stroke="{RED}"') + circ(330, 212, 11, GOLD) + n(190, 130, 'scent spots') + line([(220, 142), (318, 204)], 4) + ''.join(dot(x, y, 6, TEAL) for x, y in ((620, 210), (650, 240), (632, 290), (690, 220), (680, 276), (720, 250))) + n(650, 180, 'bits of scent', 25, TEAL) + n(600, 330, 'forked tongue', 25, RED) + curve('M450,250 Q400,212 350,212') + line([(20, 390), (780, 390)], 3)
b += n(130, 430, 'from above') + path('M240,520 C320,470 420,480 480,500 L480,520 C420,540 320,550 240,520Z', '#a88a55') + line([(480, 510), (540, 510), (600, 470)], 6, f'stroke="{RED}"') + line([(540, 510), (600, 548)], 6, f'stroke="{RED}"') + ''.join(dot(600 + i * 14, 470 - (i % 3) * 7, 5, TEAL) for i in range(12)) + n(686, 430, 'trail', 25, TEAL) + n(696, 580, 'no scent here', 24)
P['expl.7'] = b
def owlface(arrows=True, ears=False):
    b = path('M400,150 C330,50 170,110 190,270 C206,400 320,450 400,480 C480,450 594,400 610,270 C630,110 470,50 400,150Z', '#fff6e6' if not ears else '#f3dcc0') + circ(320, 270, 34, '#2b2018') + circ(480, 270, 34, '#2b2018') + poly([(380, 300), (420, 300), (400, 370)], '#e0b080')
    return b
b = bg('#d9a860') + owlface() + ''.join(curve(d).replace('class="o n"', f'class="o n" style="stroke:{TEAL};stroke-width:3.5"') for d in ('M60,80 Q190,120 262,236', 'M40,290 Q150,290 256,278', 'M90,520 Q220,440 266,304', 'M740,80 Q610,120 538,236', 'M760,290 Q650,290 544,278', 'M710,520 Q580,440 534,304')) + ''.join(el(x, 274, 9, 20, '#b08a5a') for x in (272, 528)) + n(120, 60, 'sound') + n(680, 60, 'sound') + n(400, 540, 'The flat face gathers the sound.', 27) + n(400, 576, 'The ears are hidden beside the eyes.', 25)
P['expl.9'] = b
def topowl(): return el(-46, 26, 20, 56, '#b98a48', 12) + el(46, 26, 20, 56, '#b98a48', -12) + el(0, 26, 42, 58, '#d9a860') + circ(0, -40, 36, '#fff6e6') + poly([(-7, -74), (7, -74), (0, -92)], '#e0b080') + dot(-38, -40, 8, RED) + dot(38, -40, 8, RED)
b = bg('#e9ecf5') + sc(topowl(), 520, 330, 1.5) + sc(rat(), 110, 200, 1) + n(110, 150, 'rat rustles') + ''.join(waves(150, 210, 1, 60 + k * 50, 1, -14, 52) for k in range(5)) + line([(470, 110), (462, 254)], 4) + n(460, 60, 'left ear: gets it first,', 25, RED) + n(460, 92, 'and a bit louder', 25, RED) + line([(670, 220), (588, 264)], 4) + n(680, 176, 'right ear:', 25) + n(680, 206, 'a bit later', 25) + n(400, 560, 'an owl from above', 27)
P['expl.9.0'] = b
b = bg('#dfc79d') + owlface(ears=True) + el(262, 210, 13, 32, RED) + el(538, 310, 13, 32, RED) + dashed([(110, 210), (246, 210)]) + dashed([(554, 310), (690, 310)]) + n(110, 180, 'this ear') + n(110, 246, 'is higher') + n(690, 280, 'this ear') + n(690, 346, 'is lower') + n(400, 545, 'face without feathers (simplified)', 26)
P['expl.9.1'] = b
def fox():
    return path('M-60,160 C-80,60 -40,30 0,30 C50,30 80,70 70,160Z', '#dd7a35') + path('M-20,160 C-20,90 30,90 34,160Z', '#fff') + poly([(-52, -30), (-44, -120), (2, -52)], '#dd7a35') + poly([(-42, -44), (-38, -96), (-12, -56)], PINK) + poly([(10, -52), (62, -116), (62, -26)], '#dd7a35') + poly([(24, -52), (54, -92), (54, -36)], PINK) + path('M-52,-36 C-30,-66 40,-66 60,-34 C66,-6 60,10 110,28 C90,54 30,56 0,46 C-40,40 -60,0 -52,-36Z', '#dd7a35') + path('M30,20 C60,10 80,20 110,28 C90,54 40,56 20,44Z', '#fff') + dot(36, -10, 6) + dot(108, 27, 9)
b = bg('#eef3dd') + ground(470, GRASS) + sc(fox(), 220, 320, 1.15) + sc(flip(rat()), 640, 470, .9) + ''.join(line([(560 + i * 22, 520), (552 + i * 22 + (i % 3) * 9, 440 + (i % 2) * 20)], 5, 'stroke="#4f8530"') for i in range(9)) + ''.join(waves(580, 440, 1, 60 + k * 44, 1, 190, 222) for k in range(5)) + n(410, 110, 'ear flaps open towards the sound') + line([(330, 126), (286, 200)], 4) + n(650, 380, 'mouse rustles') + n(400, 575, '')
P['expl.10'] = b
def flap(): return path('M0,-90 C50,-70 60,40 20,90 C-10,60 -14,-40 0,-90Z', '#dd7a35') + path('M4,-64 C32,-44 38,30 20,64 C4,40 0,-20 4,-64Z', PINK)
b = line([(400, 30), (400, 520)], 3)
for x, ok in ((200, 1), (600, 0)):
    b += waves(x - 190, 260, 4, 30, 24) + sc(flip(flap()) if ok else flap(), x + 40, 260, 1.4) + n(x, 70, 'open side to the sound' if ok else 'open side away', 26) + (''.join(arrow(x - 70, 220 + k * 40, x + 4, 220 + k * 40) for k in range(3)) if ok else path(f'M{x - 70},210 Q{x - 20},130 {x + 10},110', w=4) + path(f'M{x - 70},320 Q{x - 20},400 {x + 20},420', w=4)) + n(x, 490, 'a lot goes in' if ok else 'little goes in', 26)
P['expl.10.0'] = b + n(400, 565, 'an ear flap from the side', 25)
b = waves(20, 250, 3, 14, 18) + n(66, 160, 'sound') + path('M120,110 C190,60 220,160 206,220 L330,226 L330,276 L206,280 C200,360 150,430 120,390 C170,320 160,180 120,110Z', SKIN) + n(160, 470, 'ear flap') + rect(330, 206, 13, 92, GOLD, 5) + n(330, 350, 'eardrum') + line([(336, 326), (336, 302)], 4) + path('M344,250 L384,214 L398,236Z', '#fff') + path('M396,222 L436,222 L440,262 L424,262Z', '#fff') + path('M438,258 L476,232 L476,280Z', '#fff') + n(430, 150, 'three tiny bones') + line([(430, 162), (416, 212)], 4) + path('M478,256 C480,190 590,190 600,260 C604,320 530,340 516,296 C508,268 550,258 554,284', '#e6d0f0') + n(560, 380, 'inner ear') + tube('M600,250 C660,240 680,250 740,220', 8, GOLD) + n(690, 196, 'to the brain') + n(400, 560, 'not to scale', 24)
P['expl.10.1'] = b
def echo():
    return bg(NIGHT) + sc(bat('#8a7790'), 170, 220, 1.1) + sc(moth(), 650, 330, 1.7) + waves(200, 226, 5, 60, 40, 0, 32, '#ffffff') + waves(630, 326, 4, 50, 36, 185, 222, GOLD) + w(440, 150, 'her call goes out', 27) + n(420, 470, 'the echo comes back', 27, GOLD) + w(650, 410, 'moth') + w(170, 120, 'bat')
P['expl.12'] = P['term.12'] = echo()
b = rect(50, 250, 200, 80, '#c9d3de', 0) + rect(250, 250, 300, 80, '#cfe8b8', 0) + rect(550, 250, 200, 80, '#e6d0f0', 0) + n(150, 300, 'too low') + n(400, 300, 'people can hear') + n(650, 300, 'too high') + arrow(60, 380, 740, 380) + n(90, 416, 'very low', 24, INK, 'start') + n(740, 416, 'very high', 24, INK, 'end')
ele = path('M-70,70 L-70,0 C-70,-50 30,-56 40,-10 L40,70 L18,70 L18,30 L-46,30 L-46,70Z', '#9aa0aa') + circ(56, -18, 32, '#9aa0aa') + path('M78,-10 C100,10 84,50 96,66', w=18) + path('M78,-10 C100,10 84,50 96,66', w=11, col='#9aa0aa') + el(38, -14, 18, 28, '#868c96') + dot(68, -24, 4)
b += sc(ele, 140, 150, .95) + child(400, 110, .8, '#9cc7e8', 'short') + sc(bat(), 650, 160, .8) + n(150, 480, 'elephants also call') + n(150, 510, 'down here') + n(650, 480, 'bats call') + n(650, 510, 'up here') + n(400, 50, 'from the lowest sounds to the highest', 27)
P['expl.12.0'] = b
def wedge(cx, cy, r, half, f): # centred on straight ahead (up)
    x0, y0 = pol(cx, cy, r, -half); x1, y1 = pol(cx, cy, r, half)
    return f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if half > 90 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{f}" stroke="{INK}" stroke-width="3"/>'
def topbird(f, side): return el(0, 52, 24, 44, f) + circ(0, 0, 22, f) + poly([(-5, -20), (5, -20), (0, -36)], GOLD) + (dot(-20, -4, 5) + dot(20, -4, 5) if side else dot(-9, -14, 5) + dot(9, -14, 5))
def topme(): return el(0, 24, 52, 20, '#9cc7e8') + circ(0, 0, 24, HAIR) + poly([(-6, -22), (6, -22), (0, -32)], SKIN) + dot(-11, -19, 4, '#fff') + dot(11, -19, 4, '#fff')
def views():
    b = ''
    for x, a, o, t, d in ((140, 170, 12, 'pigeon', '340'), (400, 100, 60, 'person', '200'), (660, 55, 35, 'barn owl', '110')):
        b += wedge(x, 250, 122, a, '#bfe0f0') + wedge(x, 250, 122, o, '#4f9a5b') + sc([topbird('#8b97ad', 1), topme(), topbird('#d9a860', 0)][['pigeon', 'person', 'barn owl'].index(t)], x, 250, .85) + n(x, 420, t, 27) + n(x, 454, f'{d} degrees', 26, TEAL)
    return b + n(400, 60, 'How far round each of them can see, from above', 27) + rect(60, 496, 26, 26, '#bfe0f0', 3) + n(98, 518, 'seen with one eye', 25, INK, 'start') + rect(420, 496, 26, 26, '#4f9a5b', 3) + n(458, 518, 'seen with both eyes', 25, INK, 'start') + n(400, 575, 'the top of the page is straight ahead', 24)
P['expl.13'] = P['term.10'] = views()
b = sc(el(0, 40, 130, 46, '#9cc7e8') + circ(0, 0, 66, HAIR) + poly([(-14, -62), (14, -62), (0, -84)], SKIN), 250, 450) + circ(222, 392, 12, '#fff') + circ(278, 392, 12, '#fff') + dot(222, 388, 6) + dot(278, 388, 6) + dashed([(222, 380), (250, 190)], RED, 4) + dashed([(278, 380), (250, 190)], '#2f6db3', 4) + rect(236, 130, 28, 64, SKIN, 14) + n(250, 110, 'finger') + n(120, 340, 'left eye', 25, RED) + n(386, 340, 'right eye', 25, '#2f6db3') + n(250, 560, 'you, from above')
for y, x, t, c in ((90, 660, 'left eye sees', RED), (330, 590, 'right eye sees', '#2f6db3')):
    b += n(625, y - 20, t, 25, c) + rect(500, y, 250, 170, '#e9f3fa') + rect(604, y + 20, 42, 148, '#cfae7a', 0) + rect(x - 12, y + 50, 24, 118, SKIN, 12)
P['expl.13.0'] = b + n(625, 545, 'the finger seems to jump', 25)
def lawn(gr, ba): return gr, ba
b = ''
for x, t, sky, gr, dk, ba in ((20, 'most people see', '#bfe3f5', '#5fa83f', '#3f7d28', '#dd2f22'), (410, 'a dog sees (roughly)', '#c6d8ee', '#b9a95a', '#94863f', '#8a7a3a')):
    b += rect(x, 80, 370, 400, sky, 10) + f'<rect x="{x + 2}" y="260" width="366" height="218" fill="{gr}"/>' + ''.join(line([(x + 20 + i * 24, 300 + (i * 53) % 150), (x + 26 + i * 24, 274 + (i * 53) % 150)], 5, f'stroke="{dk}"') for i in range(15)) + circ(x + 190, 380, 44, ba) + n(x + 185, 56, t, 27)
P['expl.14'] = b + n(400, 540, 'the same red ball in the same green grass', 27)
def cones():
    b = ''
    for i, (t, an, s, cs) in enumerate((('dog', dog(), .6, ['#4a6fd0', '#d8b93a']), ('most people', head('bun'), .95, ['#4a6fd0', '#4fa845', '#d9412b']), ('pigeon', pigeon(), .62, ['#8b55c4', '#4a6fd0', '#4fa845', '#d9412b']))):
        y = 120 + i * 175
        b += rect(24, y - 78, 752, 158, '#fff' if i % 2 else '#e9eef6', 10) + sc(an, 120, y - 6 if i != 2 else y, s) + n(300, y + 9, t, 26) + ''.join(path(f'M{440 + k * 64},{y + 34} L{440 + k * 64},{y - 20} L{458 + k * 64},{y - 56} L{476 + k * 64},{y - 20} L{476 + k * 64},{y + 34}Z', c) for k, c in enumerate(cs)) + n(735, y + 9, str(len(cs)), 34, TEAL)
    return b + n(400, 580, 'each colour stands for one kind of cone', 25)
P['expl.14.0'] = P['term.9'] = cones()
cs = ['#d9412b', '#f28c28', '#f6d744', '#4fa845', '#3f7fd0', '#5b46b8', '#8b3fb0']
b = n(400, 60, 'light from red to violet, and then ultraviolet', 27) + ''.join(f'<rect x="{60 + i * 75}" y="220" width="76" height="110" fill="{c}"/>' for i, c in enumerate(cs)) + f'<rect x="585" y="220" width="160" height="110" fill="#e9e6ef"/>' + rect(60, 220, 685, 110, 'none', 0) + line([(585, 220), (585, 330)]) + n(665, 268, 'ultra-') + n(665, 298, 'violet') + n(100, 360, 'red') + n(544, 360, 'violet') + line([(64, 150), (64, 130), (581, 130), (581, 150)], 5) + n(322, 116, 'people see this part', 26) + line([(64, 410), (64, 430), (741, 430), (741, 410)], 5, f'stroke="{TEAL}"') + n(400, 470, 'many birds see all of this', 26, TEAL)
P['expl.15'] = b
def sparrow(m=False): return poly([(-50, 10), (-104, 30), (-98, 46), (-44, 34)], '#8a6a48') + el(-6, 10, 56, 36, '#b08d63', -8) + circ(48, -24, 27, '#b08d63') + poly([(72, -32), (94, -24), (72, -16)], '#6b5a48') + dot(56, -30, 5) + path('M-40,2 Q-8,36 28,6', '#8a6a48') + line([(-6, 44), (-6, 70)]) + line([(12, 44), (12, 70)]) + ((el(20, 22, 20, 15, '#ff4fc0') + el(40, -44, 16, 8, '#ff4fc0', -12)) if m else '')
b = ''
for y, t, m in ((150, 'what we see', 0), (430, 'what another bird may see', 1)):
    b += rect(24, y - 125, 752, 264, '#fff' if m else '#e9eef6', 10) + n(400, y - 88, t, 27) + sc(sparrow(), 220, y - 4, 1.15) + sc(sparrow(m), 560, y - 4, 1.15) + n(200, y + 112, 'female') + n(550, y + 112, 'male')
P['expl.15.0'] = b + n(400, 591, 'pink stands for ultraviolet', 24, '#c02a8a')
b = rect(14, 60, 250, 480, '#a9d3e6', 10) + rect(276, 60, 250, 480, NIGHT, 10) + rect(538, 60, 250, 480, '#dff0f7', 10) + n(139, 110, 'electricity') + w(401, 110, 'heat') + n(663, 110, 'magnetic field')
b += sc(path('M-100,0 C-50,-44 60,-44 90,-4 L130,-36 L122,6 L130,40 L88,14 C50,36 -50,34 -100,0Z', '#8493a3') + poly([(-10, -34), (12, -74), (30, -32)], '#8493a3') + dot(-70, -8, 5), 150, 230, .8) + rect(16, 420, 246, 118, '#e8d5a0', 8) + sc(rohu(False), 140, 430, .5) + ''.join(f'<ellipse cx="140" cy="426" rx="{60 + k * 22}" ry="{34 + k * 20}" fill="none" stroke="#b08f00" stroke-width="4" stroke-dasharray="9 7"/>' for k in range(3)) + n(139, 300, 'shark') + n(139, 520, 'hidden fish')
b += sc(snake(), 380, 230, .85) + sc(flip(rat(HEAT)), 430, 400, .8) + ''.join(path(f'M{400 + k * 22},350 q-10,-14 0,-28 q10,-14 0,-28', w=4, col=HEAT) for k in range(3)) + w(401, 166, 'python') + w(401, 480, 'warm rat')
b += circ(663, 380, 62, '#7fb069') + ''.join(path(f'M663,318 C{663 + s * q},{318 - q * .7} {663 + s * q},{442 + q * .7} 663,442', w=4, col='#4a6fd0') for s in (-1, 1) for q in (110, 150)) + sc(pigeon(), 660, 226, .6) + n(663, 166, 'bird') + n(663, 520, 'the Earth')
P['expl.16'] = b
def cage(x, rot, lab):
    b = circ(x, 290, 130, '#fffaf0') + ''.join(thin(*pol(x, 290, 118, d), *pol(x, 290, 130, d)) for d in range(0, 360, 15)) + g(topbird('#b0764a', 1), x, 290, 1.1, rot)
    return b + g(line([(0, -46), (0, -84)], 8, f'stroke="{TEAL}"') + poly([(-13, -82), (13, -82), (0, -110)], TEAL), x, 290, 1, rot)
b = n(200, 60, "the Earth's own field", 26) + n(600, 60, 'coils turn the field', 26) + cage(200, 0, '') + cage(600, 90, '') + g(line([(0, 30), (0, -30)], 8, f'stroke="{RED}"') + poly([(-12, -26), (12, -26), (0, -50)], RED), 200, 120, .8) + g(line([(0, 30), (0, -30)], 8, f'stroke="{RED}"') + poly([(-12, -26), (12, -26), (0, -50)], RED), 600, 120, .8, 90) + line([(445, 170), (445, 410)], 14, 'stroke="#c07a30"') + line([(755, 170), (755, 410)], 14, 'stroke="#c07a30"') + n(600, 458, 'brown: coils of wire', 24, '#8a5520') + n(200, 458, 'robin in a cage', 24) + line([(400, 80), (400, 480)], 3) + n(400, 520, 'red arrow: where the magnetic field points', 25, RED) + n(400, 560, 'green arrow: where the robin hops', 25, TEAL)
P['expl.16.0'] = b
def susu(f='#97a3ae'):  # a Ganges river dolphin, looking left: long thin beak with teeth, round forehead, low ridge, broad flippers, flat tail flukes
    b = path('M196,22 C226,-8 262,-26 300,-22 C286,-4 268,8 254,18 C276,24 292,38 300,56 C262,60 224,46 194,34Z', f) + path('M6,62 C0,96 -14,124 -40,138 L-4,142 L26,134 L54,118 C66,96 64,74 58,58Z', '#7e8a96')
    b += path('M-92,20 C-90,-26 -66,-50 -34,-46 C-10,-60 20,-64 50,-62 L84,-76 L112,-54 C150,-40 180,-8 204,20 L200,36 C150,64 70,82 10,74 C-36,70 -70,60 -92,36Z', f) + path('M-66,54 C-30,70 40,76 96,62 C60,48 -20,40 -66,54Z', '#c3ccd3', 0)
    b += path('M-88,18 C-140,14 -200,8 -236,2 L-240,10 C-200,24 -140,40 -84,42Z', f) + path('M-236,7 C-190,22 -130,30 -78,32', w=3) + ''.join(thin(-228 + k * 11, 9 + k * 1.6, -226 + k * 11, 2 + k * 1.4, '#ffffff', 3) + thin(-224 + k * 11, 11 + k * 1.6, -222 + k * 11, 18 + k * 2, '#ffffff', 3) for k in range(11))
    return b + dot(-62, 14, 3.5) + path('M-40,-44 C-20,-30 -18,0 -30,30', w=2.5, col='#7e8a96') + path('M-20,-50 q6,-8 14,-4', w=4)
b = rect(16, 20, 768, 262, '#2b3440', 12) + rect(16, 297, 768, 290, '#b3966a', 12) + sc(rohu(True, False, '#f3cfc8'), 300, 160, 1.15) + w(300, 62, 'cave fish: no eyes', 27) + w(610, 140, 'many sensors on') + w(610, 172, 'her lateral line') + w(610, 240, 'dark cave', 24)
b += sc(susu(), 480, 430, .9) + sc(flip(rohu(False)), 90, 445, .5) + waves(262, 420, 3, 20, 20, 150, 210, '#fff') + waves(140, 462, 3, 18, 18, -30, 30, '#2c3357', 4) + n(540, 342, 'susu: the Ganga river dolphin', 27) + n(232, 365, 'clicks', 25, '#ffffff') + n(190, 540, 'echoes from the fish', 25, '#2c3357') + n(620, 570, 'muddy water', 24)
P['expl.17'] = b
def pond(x, y, W, H, sky, wat, land):
    return f'<svg x="{x}" y="{y}" width="{W}" height="{H}" viewBox="0 0 380 250" preserveAspectRatio="none"><rect width="380" height="250" fill="{sky}"/><rect y="110" width="380" height="140" fill="{land}"/><ellipse cx="200" cy="190" rx="165" ry="52" fill="{wat}" stroke="{INK}" stroke-width="3"/></svg>' + rect(x, y, W, H, 'none', 4)
b = ''
b += pond(10, 50, 385, 240, '#f3b98a', '#9c8a5e', '#7fa65a') + sc(rect(-8, -10, 16, 60, '#7a5230', 2) + circ(0, -30, 34, '#4f8a3a'), 60, 130) + sc(insect(), 220, 220, .8) + sc(rat(), 320, 150, .5) + n(202, 38, 'you see', 26)
b += pond(405, 50, 385, 240, '#8fa9b8', '#9fc3d6', '#8fa9b8') + rings(600, 222, 4, 24, 30, '#ffffff') + sc(rohu(), 600, 262, .01) + n(597, 38, 'a rohu feels moving water', 26)
b += pond(10, 340, 385, 240, '#232b55', '#1b2145', '#2b3468') + sc(rat(HEAT), 320, 440, .6) + f'<ellipse cx="312" cy="442" rx="62" ry="36" fill="{HEAT}" opacity=".35"/>' + n(202, 328, 'a python senses warmth', 26)
b += pond(405, 340, 385, 240, '#14182c', '#14182c', '#14182c') + waves(700, 450, 5, 20, 24, 150, 250, GOLD) + sc(rat('#3a3f5c'), 716, 452, .5) + n(597, 328, 'an owl hears a rustle', 26)
P['expl.18'] = b
b = bg('#dff0d8') + line([(210, 600), (250, 330), (300, 120)], 16, 'stroke="#4f8530"') + sc(''.join(line([(0, 0), (sx * 60, yy), (sx * 84, yy + 26)], 6) for sx in (-1, 1) for yy in (-44, -14, 14, 42)) + el(0, 8, 40, 52, '#8a4b2e') + el(0, -48, 17, 15, '#5d3220'), 262, 270, 1.1) + n(140, 130, 'tick') + n(140, 160, '(much bigger', 24) + n(140, 188, 'than she is)', 24)
for i, (a, t) in enumerate((('1', 'smell of sweat'), ('2', 'warmth of a body'), ('3', 'skin with hair'))):
    y = 140 + i * 150
    b += rect(440, y - 52, 340, 104, '#fff', 10) + circ(486, y, 26, GOLD) + n(486, y + 10, a, 29) + n(530, y + 9, t, 27, INK, 'start')
P['expl.19'] = b + n(610, 60, 'what she reacts to', 27)
b = rect(16, 16, 768, 180, '#a9d3e6', 10) + rect(16, 208, 768, 180, '#b9d9c9', 10) + rect(16, 400, 768, 184, '#a9d3e6', 10) + sc(rohu(False), 180, 108, .95) + n(400, 92, 'rohu: fins to push', 26, INK, 'start') + n(400, 126, 'and to steer', 26, INK, 'start')
b += path('M40,290 L230,282 C260,262 330,262 350,300 C330,336 260,336 230,314 L40,306Z', '#7c8a5a') + el(44, 298, 16, 16, '#7c8a5a') + dot(262, 282, 5) + dot(262, 316, 5) + ''.join(thin(70 + i * 20, 288 - i * .3, 74 + i * 20, 280 - i * .3, '#fff', 4) + thin(70 + i * 20, 308, 74 + i * 20, 316, '#fff', 4) for i in range(8)) + n(400, 292, 'gharial: long narrow snout', 26, INK, 'start') + n(400, 326, 'for catching fish', 26, INK, 'start')
b += el(160, 480, 90, 56, '#8a7a45') + el(160, 480, 52, 32, '#a5945a') + circ(270, 470, 20, '#8fa35a') + dot(276, 464, 4) + path('M216,520 L262,560 L232,572 L200,540Z', '#8fa35a') + path('M320,530 L352,470 L372,520 L384,474 L390,540 Q356,566 320,530Z', '#8fa35a') + n(420, 486, 'turtle: skin between the', 26, INK, 'start') + n(420, 520, 'toes, so feet are paddles', 26, INK, 'start')
P['expl.20'] = b

# ---------- opening, summary, roots, words
def scene():
    return bg('#f5b98c') + sun(650, 120, 40) + f'<rect y="230" width="800" height="370" fill="#8aa85a"/>' + el(330, 440, 300, 120, '#a58f5f') + rect(50, 110, 34, 200, '#7a5230', 4) + line([(70, 210), (230, 190)], 16, 'stroke="#7a5230"') + circ(60, 80, 78, '#4f8a3a') + circ(130, 60, 56, '#4f8a3a') + sc(owl(), 180, 124, .72) + sc(rohu(False), 300, 470, .9) + f'<ellipse cx="330" cy="490" rx="250" ry="62" fill="#a58f5f" opacity=".45"/>' + sc(frog(), 130, 360, .62) + sc(snake(), 420, 300, .75) + child(680, 290, .95, '#3f8fc4', 'bun') + rect(650, 430, 60, 90, '#33507a', 8) + sc(flip(dog()), 575, 500, .72)
P['hook'] = scene()
b = ''
for i, (a, an, s, nm) in enumerate((('fish', rohu(False), .9, 'rohu'), ('amphibian', frog(), 1.1, 'bullfrog'), ('reptile', snake(), .85, 'python'), ('bird', owl(), .9, 'barn owl'), ('mammal', dog(), .9, 'dog'))):
    x = 140 + (i % 3) * 260 if i < 3 else 270 + (i - 3) * 260; y = 150 if i < 3 else 440
    b += rect(x - 122, y - 120, 244, 250, '#e6f1e4', 12) + sc(an, x, y - 20, s) + n(x, y + 82, nm, 27) + n(x, y + 114, a, 25, TEAL)
P['summary'] = b
b = ''
for i, (an, s, sx, c, t) in enumerate(((rohu(False), .5, 100, '#a9d3e6', 'moving water'), (frog(), .6, 100, '#bcd9a4', "another frog's call"), (snake(), .5, 90, NIGHT, 'a warm rat'), (pigeon(), .52, 100, '#fbe7c8', 'ultraviolet on a flower'), (dog(), .5, 100, '#dcd5ea', 'a trail of smells'))):
    y = 62 + i * 119
    b += rect(10, y - 54, 780, 110, c, 6) + sc(an, sx, y, s) + n(480, y + 9, t, 26, '#fff' if i == 2 else INK)
    b += [rings(260, y, 3, 20, 18), waves(300, y, 4, 12, 14, 130, 230), sc(rat(HEAT), 270, y, .6), ''.join(el(*pol(270, y, 24, k * 72), 15, 11, '#f6d744', k * 72 - 90) for k in range(5)) + ''.join(line([pol(270, y, 14, k * 72), pol(270, y, 34, k * 72)], 4, 'stroke="#ff4fc0"') for k in range(5)) + circ(270, y, 9, '#8a5a20'), ''.join(dot(210 + k * 20, y + 20 * math.sin(k), 6, '#7d4fa3') for k in range(7))][i]
P['roots.0'] = b
b = sc(head('bun'), 400, 300, 3.4) + sc(path('M-6,0 L-10,16 Q0,22 10,16 L6,0', SKIN), 400, 318, 2)
b = b.replace('M-12,20 Q0,29 12,20', 'M-14,22 Q0,38 14,22 Q0,24 -14,22Z')
for x, y, t, tx, ty, a in ((110, 200, 'eyes: light', 340, 300, 'start'), (690, 210, 'ears: sound', 538, 300, 'end'), (110, 380, 'nose: smell', 386, 344, 'start'), (690, 400, 'tongue: taste', 430, 390, 'end'), (400, 560, 'skin: touch, warmth and cold', 340, 410, 'middle')):
    P['term.0'] = ''
    b += line([(x + (90 if a == 'start' else -96 if a == 'end' else -40), y - (8 if a != 'middle' else 26)), (tx, ty)], 4) + n(x, y, t, 26)
P['term.0'] = b
b = n(400, 54, 'a cat from above, before she jumps', 27) + f'<path d="M368,430 L170,130 L600,130Z" fill="#9cc7e8" opacity=".7"/><path d="M432,430 L200,130 L630,130Z" fill="#f6d27a" opacity=".6"/>' + rect(120, 92, 560, 38, '#b07a4a', 4) + n(400, 120, 'wall', 25) + poly([(350, 440), (346, 400), (380, 420)], '#8a7360') + poly([(450, 440), (454, 400), (420, 420)], '#8a7360') + circ(400, 460, 54, '#8a7360') + el(400, 560, 60, 60, '#8a7360') + circ(376, 426, 10, GOLD) + circ(424, 426, 10, GOLD) + n(400, 250, 'seen with') + n(400, 280, 'both eyes') + n(150, 300, 'left eye only', 24) + n(660, 300, 'right eye only', 24) + line([(190, 276), (214, 180)], 4) + line([(620, 276), (590, 180)], 4)
b = b.replace('M368,430 L170,130 L600,130Z', 'M376,426 L170,130 L560,130Z').replace('M432,430 L200,130 L630,130Z', 'M424,426 L240,130 L630,130Z')
P['term.11'] = b

# ---------- things needed
def tray(items): # (label, drawing)
    k = len(items); c = 3; r = (k + 2) // 3; b = bg('#ecd9b0'); H = 560 / r
    for i, (t, dr) in enumerate(items):
        x = 140 + (i % c) * 260; y = 20 + H * (i // c) + H / 2 - 24
        b += rect(x - 122, y - H / 2 + 32, 244, H - 20, '#fffaf0', 10) + sc(dr, x, y + 2) + ''.join(n(x, y + H / 2 - 44 + j * 27 + (14 if '|' not in t else 0), q, 24) for j, q in enumerate(t.split('|')))
    return b
scarf = path('M-70,-20 Q0,20 70,-24 L74,14 Q0,56 -66,18Z', RED) + line([(-50, 2), (-44, 24)], 3)
sheet = rect(-46, -58, 92, 110, '#fff', 3)
P['flow.a1'] = tray([('plain paper', sheet), ('scissors', scissors(-20, 0, 1.1)), ('pencil', pencil(0, 0, 1)), ('big sheet of paper', rect(-96, -62, 192, 120, '#fff', 3)), ('coloured pencils', ''.join(g(rect(-50, -7, 84, 14, c, 2) + poly([(34, -7), (54, 0), (34, 7)], '#f0d2a0'), 0, -42 + k * 26, 1) for k, c in enumerate((RED, '#3f7fd0', '#4fa845', HEAT))))])
P['flow.a3'] = tray([('string, 3 metres', ''.join(circ(0, 0, r, '#e0c48a') for r in (50, 36, 22, 8))), ('vanilla, cardamom|or coffee', rect(-24, -40, 48, 74, '#6b3f22', 6) + rect(-14, -60, 28, 22, '#333', 3) + rect(-24, -18, 48, 30, '#fff', 0)), ('scarf', scarf), ('old towel', rect(-80, -40, 160, 78, TEAL, 8) + line([(-80, 20), (80, 20)], 5, 'stroke="#ffffff"')), ('paper and pencil', sheet + pencil(36, 10, .8))])
cone = poly([(-60, -40), (-60, 44), (60, 8), (60, -6)], '#d9b071') + el(-60, 2, 14, 43, '#b98d4e')
P['flow.c1'] = tray([('thick card', rect(-70, -50, 140, 96, '#c99a5c', 3)), ('sticky tape', circ(0, 0, 46, '#f3e6a8') + circ(0, 0, 22, '#fffaf0')), ('scissors', scissors(-20, 0, 1.1)), ('ticking clock', clock(0, 8, 44)), ('tape measure', circ(-10, 0, 44, GOLD) + rect(30, 26, 76, 18, '#fff', 2) + ''.join(thin(40 + k * 12, 28, 40 + k * 12, 38) for k in range(6))), ('scarf', scarf)])

# ---------- steps
P7 = [(12, 0), (1, 30), (2, 60), (3, 90), (4, 120), (5, 150), (6, 180)]
def half(deg):
    b = bg('#efe0bd') + rect(330, 6, 140, 26, '#9a9a8a', 2) + rect(388, 14, 26, 26, GOLD, 2) + n(520, 34, 'note', 24, INK, 'start') + dashed([(400, 44), (400, 250)]) + sc(topme(), 400, 320, 1.5)
    for k, d in P7:
        x, y = pol(400, 320, 200, d); b += circ(x, y, 24, '#fff') + n(x, y + 9, str(k), 25)
        if deg and d: tx, ty = pol(400, 320, 265, d); b += n(tx + (16 if d < 180 else 0), ty + 9 if d < 180 else y + 62, f'{d}', 26, RED) + thin(*pol(400, 320, 50, d), *pol(400, 320, 172, d), '#b0a080', 3)
        elif deg: b += n(350, 130, '0', 26, RED)
    return b + (n(170, 300, 'red: degrees', 26, RED) if deg else '')
P['setup.e1.4'] = half(1)
b = half(0) + ''.join([rect(372, 556, 56, 36, RED, 4), n(330, 582, 'card', 25, INK, 'end'), path('M436,560 q14,-8 14,-20 M436,590 q20,0 26,-8', w=4)]) + n(150, 300, 'The card comes', 25) + n(150, 332, 'round this way.', 25) + n(150, 364, 'When do you see it?', 25) + path('M470,570 C620,560 700,430 690,330', w=5, col=RED) + poly([(678, 336), (702, 336), (690, 312)], RED)
P['flow.e1'] = b
b = child(160, 250, 1.3, HEAT) + n(160, 140, 'my guess', 27) + rect(330, 60, 440, 220, '#fff', 10) + n(550, 108, 'I will see the card at') + n(550, 142, 'clock number') + rect(500, 170, 100, 74, '#fdeccb', 8) + n(550, 220, '?', 38, TEAL) + rect(330, 310, 440, 230, '#fff', 10) + n(550, 356, 'I will touch the pen') + n(450, 400, 'two eyes') + n(650, 400, 'one eye') + rect(400, 420, 100, 74, '#fdeccb', 8) + n(450, 470, '?', 38, TEAL) + rect(600, 420, 100, 74, '#fdeccb', 8) + n(650, 470, '?', 38, TEAL) + n(550, 526, 'times out of 6')
P['setup.e1.0'] = b
b = n(400, 50, 'write in your own numbers', 30)
for x0, x1, unit, ls in ((90, 470, 'degrees', ('both|eyes', 'left eye|covered', 'right eye|covered')), (580, 780, 'touches out of 6', ('two|eyes', 'one|eye'))):
    b += rect(x0 - 72, 74, x1 - x0 + 84, 490, '#fff', 10) + line([(x0, 110), (x0, 470), (x1, 470)], 5) + g(n(0, 0, unit, 25), x0 - 24, 290, 1, -90)
    for i, l in enumerate(ls):
        cx = x0 + (x1 - x0) / len(ls) * (i + .5); b += f'<rect x="{cx - 32}" y="170" width="64" height="298" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="9 8"/>' + ''.join(n(cx, 504 + j * 28, t, 24) for j, t in enumerate(l.split('|')))
P['setup.e1.7'] = b
def basin(dist=None):
    b = rect(30, 110, 740, 400, '#c9ced8', 90) + rect(56, 136, 688, 348, WATER, 70)
    def hand(x, m): return sc((flip if m else lambda z: z)(''.join(rect(-30 + i * 15, -70 + abs(i - 1.6) * 8, 15, 70, SKIN, 7) for i in range(4)) + rect(-31, -16, 62, 76, SKIN, 18) + rect(26, -18, 15, 52, SKIN, 7) + rect(-20, 50, 40, 220, SKIN, 8)), x, 330)
    b += hand(360, 0) + hand(440, 1)
    if dist:
        k = 12; x0 = 472; x = x0 + dist * k  # 12 px is 1 cm; the basin is 60 cm long only on the far side of the strip, so not to scale
        b += rect(x0, 210, 20 * k, 36, '#fffaf0', 2) + ''.join(thin(x0 + c * k, 210, x0 + c * k, 226, INK, 4) + n(x0 + c * k - (12 if c == 20 else 0), 200, f'{c}', 24) for c in (5, 10, 20)) + rings(x, 300, 2, 30, 20, '#2f6db3', .6) + ''.join(rect(x - 30 + i * 15, 250, 15, 54, SKIN, 7) for i in range(4))
        b += n(400, 50, f'quick dip of four fingers, {dist} centimetres away', 27) + n(400, 88, 'heads means left, tails means right', 25, TEAL)
    return b
for i, c in ((2, 5), (3, 10), (4, 20)): P[f'setup.e2.{i}'] = basin(c) + n(190, 575, 'the basin from above', 24) + n(640, 575, 'ruler in centimetres', 24)
b = basin() + rings(150, 300, 3, 20, 20, '#2f6db3', .6) + rings(650, 300, 3, 20, 20, '#2f6db3', .6) + n(150, 390, 'left?', 30) + n(650, 390, 'right?', 30) + n(400, 60, 'Which side did the ripple come from?', 28)
P['setup.e2.0'] = b
P['flow.e2'] = basin() + sc(insect(), 620, 290, 1.5) + rings(620, 300, 3, 34, 24, '#2f6db3', .6) + n(400, 60, 'Can your hands feel a ripple, as a fish can?', 28)
bars('setup.e2.5', 'write in your own numbers', ['5 cm', '10 cm', '20 cm'], 'right answers out of 10', 'guessing: 5')
def cup(x, y, s, fwd):  # a hand at the ear, palm open to the front or to the back
    hand = tube('M-14,76 L-22,190', 26, '#a5673e') + path('M-26,84 C-40,40 -36,-20 -22,-52 Q-8,-62 4,-50 C-8,-20 -10,30 6,70 Q-6,92 -26,84Z', '#a5673e') + path('M-28,10 L-12,8 M-30,-14 L-10,-14 M-24,-34 L-6,-34', w=3)
    return sc(profile() + (g(hand, -32, 0) if fwd else g(flip(hand), 10, 0)), x, y, s)
b = n(400, 50, 'Which one hears the clock from farthest away?', 27)
for i, t in enumerate(('bare ears', 'palms forwards', 'palms backwards', 'paper cone')):
    x = 210 + (i % 2) * 380; y = 190 + (i // 2) * 265
    b += rect(x - 180, y - 115, 360, 250, '#fff', 10) + (sc(profile(), x - 20, y - 34, .8) if i in (0, 3) else cup(x - 20, y - 34, .8, i == 1)) + (sc(poly([(-10, -6), (-10, 8), (90, 40), (90, -40)], '#d9b071'), x - 30, y - 26, .85) if i == 3 else '') + rect(x - 110, y + 92, 220, 38, '#fff', 6) + n(x, y + 120, t, 25)
P['setup.e3.0'] = b
for i, f in ((3, 1), (4, 0)): P[f'setup.e3.{i}'] = cup(260, 260, 1.9, f) + clock(690, 260, 44) + waves(640, 260, 4, 20, 26, 150, 210) + n(690, 370, 'clock') + n(520, 560, 'palm faces the clock' if f else 'palm faces backwards', 28)
bars('setup.e3.6', 'write in your own numbers', ['bare|ears', 'palms|forwards', 'palms|backwards', 'cone'], 'centimetres away')
P['flow.e3'] = sc(fox(), 200, 320, 1.3) + sc(profile(), 590, 320, 1.3) + n(200, 575, 'a fox') + n(600, 575, 'you') + n(400, 60, 'Can you make your ear flaps bigger?', 28) + waves(380, 250, 3, 20, 20, 150, 210) + waves(400, 250, 3, 20, 20, -30, 30) + clock(390, 420, 34)
def picture(): return rect(-90, -66, 180, 132, '#fff', 3) + el(0, 20, 74, 34, WATER) + rings(6, 20, 3, 12, 14)
P['setup.a1.3'] = child(230, 210, 1.5, HEAT) + sc(picture(), 230, 440, 1.3) + child(590, 210, 1.5, '#9c6bb0', 'bun') + n(590, 110, '?', 60, TEAL) + n(400, 50, 'Which animal is this?', 28)
def tumbler(x, y, t=True): return rect(x - 60, y - 90, 120, 180, '#fffaf0', 6) + el(x, y - 90, 60, 15, WATER) + line([(x + 30, y - 72), (x + 30, y + 86)], 3)
b = ground(400, '#e2b56c') + tumbler(220, 320) + tumbler(500, 320) + ''.join(path(f'M{196 + k * 24},210 q-10,-16 0,-30 q10,-16 0,-30', w=4, col='#9aa3b5') for k in range(3)) + n(220, 450, 'warm water,') + n(220, 480, 'about 45 degrees') + n(500, 450, 'water at room') + n(500, 480, 'temperature') + rect(600, 520, 170, 34, GOLD, 2) + ''.join(thin(612 + k * 14, 520, 612 + k * 14, 534) for k in range(12)) + n(685, 508, 'ruler', 24) + n(360, 60, 'both wrapped in plain paper', 28) + line([(320, 74), (262, 240)], 4) + line([(400, 74), (460, 240)], 4) + n(310, 560, 'a grown-up makes the warm water', 25, RED)
P['setup.a2.0'] = b
bars('setup.a2.3', 'write in your own numbers', ['palm', 'back of|hand', 'fingertip', 'cheek'], 'centimetres away')
b = ground(330, '#c9ced8') + rect(120, 360, 420, 170, '#eef1f5', 40) + tube('M330,90 L330,60 L420,60 L420,150', 16, '#9aa3b5') + g(tumbler(0, 0), 300, 330, .8, -115) + path('M210,360 q-20,60 0,110', w=16, col=WATER) + rect(610, 250, 120, 90, TEAL, 8) + n(670, 390, 'cloth') + g(tumbler(0, 0), 670, 190, .6) + n(330, 575, 'pour the water into the sink', 26)
P['setup.a2.4'] = b
bars('setup.a3.3', 'write in your own numbers', ['both nostrils', 'one nostril'], 'dabs you got past')
b = bg('#efe0bd') + path('M70,250 L90,400 Q220,440 350,400 L370,250Z', '#c9ced8') + el(220, 250, 150, 40, WATER) + path('M110,250 L160,262 L190,240 L240,264 L280,242 L330,254', w=7, col='#a5783e') + n(220, 490, 'wash the string') + path('M470,360 Q540,310 640,350 L660,410 Q560,440 480,410Z', TEAL) + n(570, 490, 'wipe the floor') + arrow(500, 320, 620, 300) + tube('M640,80 L640,60 L720,60 L720,110', 14, '#9aa3b5') + ''.join(dot(720, 136 + k * 22, 6, '#2f6db3') for k in range(3)) + rect(680, 200, 80, 30, SKIN, 14) + n(660, 270, 'wash your hands')
P['setup.a3.4'] = b
b = n(400, 54, 'count your points', 30)
for x, k, c in ((200, 0, HEAT), (600, 1, '#3f8fc4')):
    b += child(x, 170, 1.15, c, 'bun' if k else 'short') + n(x, 400, 'my points', 25) + rect(x - 70, 416, 140, 80, '#fff', 8)
P['setup.g1.3'] = b + ground(516, '#e2b56c') + ''.join(rect(350 + k * 3, 440 - k * 4, 90, 70, '#fff', 4) for k in range(6)) + n(400, 575, '24 cards played', 25)
P['setup.g2.3'] = child(210, 200, 1.5, PINK) + child(590, 200, 1.5, '#4fa845', 'short') + sc(scarf, 400, 330, 1) + g(rect(-70, -11, 140, 22, '#fff', 8), 400, 410, 1, -15) + arrow(330, 260, 470, 260) + n(400, 60, 'Now somebody else is the owl', 28) + n(400, 480, 'scarf and rolled newspaper', 25)
b = ground(440, '#efc98a') + child(170, 200, 1.2, TEAL, 'short', 'shut') + rect(110, 380, 120, 24, '#8a5a30', 4) + rect(124, 404, 14, 80, '#8a5a30', 2) + rect(202, 404, 14, 80, '#8a5a30', 2) + child(640, 190, 1.2, '#9c6bb0') + clock(560, 290, 32) + waves(520, 280, 3, 16, 20, 150, 210) + rect(600, 372, 80, 110, '#33507a', 8) + line([(170, 520), (600, 520)], 5) + ''.join(thin(170 + k * 28.7, 510, 170 + k * 28.7, 530, INK, 4) for k in range(16)) + n(385, 565, '3 metres, a mark every 20 centimetres', 26) + n(170, 110, 'eyes closed, bare ears', 25)
P['setup.c1.1'] = b
bars('setup.c1.4', 'write in your own numbers', ['own|ears', 'first|design', 'change|1', 'change|2'], 'centimetres away')

# ---- redrawn in January: empty places for the child's own work
WD = '#ecd2a0'
b = bg(WD) + rect(20, 70, 760, 350, '#fffaf0', 6) + ''.join(line([(20 + 152 * k, 70), (20 + 152 * k, 420)], 4) for k in range(1, 5)) + line([(20, 128), (780, 128)], 4) + ''.join(n(96 + 152 * k, 108, t, 24) for k, t in enumerate(('fish', 'amphibians', 'reptiles', 'birds', 'mammals'))) + n(400, 46, 'Which group is best known for this sense?', 29)
def slip(x, y, t, r=0): return g(rect(-82, -26, 164, 52, '#fff3c4', 4) + n(-60, 9, t, 26) + line([(-34, -6), (66, -6)], 3, 'stroke="#9aa3b5"') + line([(-34, 10), (46, 10)], 3, 'stroke="#9aa3b5"'), x, y, 1, r)
b += ''.join(slip(x, y, t, r) for x, y, t, r in ((120, 480, '5', -6), (300, 472, '12', 5), (210, 548, '8', 3), (500, 480, '3', -4), (680, 474, '14', 6), (590, 550, '1', -3), (400, 548, '10', -5)))
P['setup.a1.1'] = b
b = bg(WD) + n(400, 54, 'The pond, as one animal might sense it', 31) + rect(110, 84, 580, 400, '#ffffff', 6) + n(400, 300, '?', 110, '#c3c9d6')
for k, c in enumerate((HEAT, GOLD, '#3f8fc4', '#4fa845', '#5b46b8')): b += g(rect(-52, -9, 88, 18, c, 2) + poly([(36, -9), (58, 0), (36, 9)], c), 190 + k * 105, 522, 1, (-8, 5, -4, 7, -6)[k])
P['setup.a1.2'] = b + n(400, 580, 'Which animal will you choose?', 29)
b = ground(330, WD) + child(400, 130, 1.25, TEAL, 'short') + rect(70, 330, 660, 200, '#ffffff', 6)
for k in range(3): x = 180 + k * 220; b += f'<rect x="{x - 90}" y="350" width="180" height="130" rx="8" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="11 8"/>' + n(x, 440, '?', 66, RED) + n(x, 514, f'idea {k + 1}', 27)
P['setup.c1.0'] = b + pencil(660, 290, 1.1, -25) + clock(110, 260, 40) + n(110, 190, 'clock') + n(660, 245, 'pencil') + n(400, 42, 'Which ears would hear a clock from far away?', 29) + n(400, 578, 'Draw two or three ideas.', 29)
b = n(400, 54, 'How does a bird use her eyes and ears?', 31)
win = rect(-64, -74, 128, 148, '#8a5a30', 4) + rect(-52, -62, 48, 58, '#cfe8f5', 2) + rect(4, -62, 48, 58, '#cfe8f5', 2) + rect(-52, 4, 48, 58, '#cfe8f5', 2) + rect(4, 4, 48, 58, '#cfe8f5', 2) + rect(-76, 74, 152, 14, '#a9743f', 2)
nb = rect(-56, -72, 112, 144, '#3f8fc4', 6) + rect(-42, -62, 90, 124, '#fff', 3) + ''.join(line([(-32, -40 + 22 * k), (38, -40 + 22 * k)], 3, 'stroke="#b9c4d6"') for k in range(5))
gr = ''.join(el(-50 + (k * 31) % 104, -14 + (k * 17) % 40, 8, 4.5, ('#f6ecd0', '#c9a95a')[k % 2], (k * 47) % 180).replace('class="o"', f'stroke="{INK}" stroke-width="1.6"') for k in range(26))
spn = rect(-8, -10, 16, 120, '#cfd5df', 7) + el(0, -44, 27, 40, '#cfd5df') + el(0, -43, 17, 28, '#e8ecf2')
for k, (t, a) in enumerate((('window', win), ('notebook', nb), ('pencil', pencil(0, 0, 1.15)), ('a few grains', gr), ('steel plate', el(0, 0, 92, 62, '#cfd5df') + el(0, 0, 66, 42, '#e8ecf2')), ('spoon', g(spn, 0, 0, 1, 55)))):
    x = 145 + (k % 3) * 255; y = 180 + (k // 3) * 245; b += sc(a, x, y) + n(x, y + 122, t, 28)
P['flow.p1'] = b
b = bg('#dff0f7') + rect(-10, 410, 820, 200, '#d8b98a', 0) + line([(0, 410), (800, 410)], 4) + line([(237, 380), (237, 420), (217, 428)], 7, f'stroke="#c8553d"') + line([(237, 420), (259, 428)], 7, f'stroke="#c8553d"') + line([(269, 380), (269, 420), (251, 430)], 7, f'stroke="#c8553d"') + line([(269, 420), (293, 428)], 7, f'stroke="#c8553d"') + sc(pigeon(), 250, 292, 1.6)
ex, ey = 250 + 64 * 1.6, 292 - 44 * 1.6
b += child(590, 390, 1, HEAT) + dashed([(560, 378), (ex + 12, ey + 10)], RED, 5) + line([(300, 84), (ex - 3, ey - 12)], 3) + n(250, 68, 'which eye is towards you?', 29)
P['setup.p1.1'] = b + n(590, 578, 'you, at a distance', 27) + n(250, 480, 'the pigeon', 27)
def holder(x, y):  # a helper, both hands on the clock
    t = tube('M-40,92 Q-96,120 -116,88', 26, '#9c6bb0') + tube('M36,92 Q10,150 -96,106', 26, '#9c6bb0')
    return sc(rect(-10, 34, 20, 20, SKIN, 3) + path('M-46,190 L-46,70 Q-40,48 0,48 Q40,48 46,70 L46,190Z', '#9c6bb0') + head('short') + clock(-122, 62, 34) + t + circ(-112, 92, 13, SKIN) + circ(-94, 104, 13, SKIN), x, y)
con = poly([(0, -9), (0, 9), (150, 62), (150, -62)], '#d9b071') + el(150, 0, 15, 62, '#b98d4c')
b = ground(470, WD) + path('M104,480 C100,380 130,350 220,345 C300,350 330,390 330,480Z', HEAT) + sc(profile(), 220, 220, 1.3) + g(con, 208, 226, 1.1, 4) + tube('M276,440 Q340,400 288,272', 30, HEAT) + circ(284, 262, 20, SKIN) + sc(holder(0, 0), 660, 220, 1.35) + waves(460, 300, 3, 18, 20, 150, 210)
P['setup.e3.5'] = b + n(185, 525, 'small end at the ear,', 27) + n(185, 560, 'never in it', 27) + n(620, 525, 'your helper holds', 27) + n(620, 560, 'the clock', 27) + n(400, 54, 'Wide end towards the clock', 31)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, v in P.items(): open(os.path.join(out, k + '.svg'), 'w').write(wrap(v))
    print(len(P), 'pictures')

"""Code-drawn diagrams for Science units: brain and nerves L5, brains and computers L5, sense of self L5,
thinking and memory L5, momentum L5, physics of sport L5.
python3 app/build/drawings_py/l45_h118.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, STEEL, BROWN, PURP = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#c9ced8', '#a9794a', '#9b7fd1'
U1, U2, U3, U4, U5, U6 = ('sci.mind.brain-and-nerves.L5', 'sci.mind.brains-and-computers.L5', 'sci.mind.sense-of-self.L5',
                          'sci.mind.thinking-and-memory.L5', 'sci.motion.momentum.L5', 'sci.motion.physics-of-sport.L5')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def barrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 6 + w * 1.6
    px, py = x2 - math.cos(a) * h * .8, y2 - math.sin(a) * h * .8
    return (f'<line x1="{x1}" y1="{y1}" x2="{px:.0f}" y2="{py:.0f}" stroke="{INK}" stroke-width="{w+4}" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{px:.0f}" y2="{py:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon class="o" points="{x2},{y2} {x2-math.cos(a)*h+math.sin(a)*h*.6:.0f},{y2-math.sin(a)*h-math.cos(a)*h*.6:.0f} {x2-math.cos(a)*h-math.sin(a)*h*.6:.0f},{y2-math.sin(a)*h+math.cos(a)*h*.6:.0f}" fill="{col}"/>')

# ---------- neurons and brains ----------
DEND = ('M-28,-14 C-60,-40 -80,-50 -115,-62', 'M-72,-43 C-80,-68 -90,-80 -100,-92', 'M-33,0 C-70,2 -100,12 -135,10',
        'M-92,6 C-100,30 -112,42 -122,56', 'M-27,16 C-50,40 -70,60 -105,78')
AXON = 'M34,0 C100,0 140,12 200,0 S300,-12 340,0'
def neuron(soma='#f4b6c6', dend='#e39ab0', axon='#e39ab0', tips=True):
    b = ''.join(tube(d, 7, dend) for d in DEND) + tube(AXON, 8, axon)
    if tips: b += ''.join(tube(d, 6, axon) + circ(x, y, 9, axon) for d, x, y in (('M340,0 L372,-28', 372, -28), ('M340,0 L378,0', 378, 0), ('M340,0 L372,28', 372, 28)))
    return b + circ(0, 0, 34, soma) + circ(-4, -2, 11, '#c46f8a')
def brain_side(lobes=None, cb='#e39ab0', stem='#f6a43a', cortex=False, cerebrum='#f4b6c6', strip=False):
    cer = 'M-150,10 C-170,-60 -110,-110 -30,-110 C50,-120 140,-90 150,-20 C155,20 120,40 80,45 L-60,50 C-110,55 -145,45 -150,10Z'
    b = '<defs><clipPath id="cl"><path d="' + cer + '"/></clipPath></defs>'
    b += f'<path class="o" d="M-15,40 L-20,150 Q5,165 30,150 L25,45Z" fill="{stem}"/>' + el(85, 62, 58, 32, cb)
    b += ''.join(f'<path d="M{40+i*8},{34+i*9} Q85,{44+i*9} {135-i*8},{34+i*9}" fill="none" stroke="#b9677f" stroke-width="3"/>' for i in range(3))
    b += f'<path d="{cer}" fill="{cerebrum}"/>'
    if lobes:
        zones = [('M-170,-130 L-35,-130 L-45,80 L-170,80Z', lobes[0]), ('M-35,-130 L70,-130 L50,10 L-45,10Z', lobes[1]),
                 ('M70,-130 L170,-130 L170,80 L45,80 L50,10Z', lobes[2]), ('M-45,10 L50,10 L45,80 L-45,80Z', lobes[3])]
        b += '<g clip-path="url(#cl)">' + ''.join(f'<path d="{d}" fill="{c}"/>' for d, c in zones) + '</g>'
    if strip: b += '<g clip-path="url(#cl)"><path d="M-10,-130 L40,-130 L20,30 L-30,30Z" fill="#8a6fb8"/></g>'
    for d in ('M-120,-30 Q-80,-85 -30,-45 Q15,-90 75,-45', 'M-135,12 Q-95,-20 -55,15 Q-15,-15 30,20 Q75,-5 115,25', 'M-100,48 Q-60,28 -20,48'):
        b += f'<path d="{d}" fill="none" stroke="#b9677f" stroke-width="4" stroke-linecap="round"/>'
    b += f'<path class="o n" d="{cer}"/>'
    if cortex: b += f'<path d="M-143,10 C-160,-55 -105,-100 -30,-100 C50,-110 130,-84 142,-20" fill="none" stroke="#8a6fb8" stroke-width="12" stroke-linecap="round" opacity=".85"/>'
    return b

# ---------- brain and nerves ----------
put(U1, 'term.1', title('The skull guards the brain') + sc(
    path('M-170,10 C-190,-130 -90,-190 0,-190 C100,-190 190,-130 170,0 C165,50 130,70 110,80 L100,140 L-90,140 L-100,80 C-150,60 -168,40 -170,10Z', '#f1ead8', 4)
    + path('M-130,5 C-145,-100 -70,-150 0,-150 C80,-150 150,-100 130,0 C120,35 95,50 80,55 L-60,55 C-100,50 -125,35 -130,5Z', '#f4b6c6', 3)
    + ''.join(f'<path d="{d}" fill="none" stroke="#b9677f" stroke-width="4" stroke-linecap="round"/>' for d in ('M-95,-40 Q-60,-100 -20,-60 Q20,-110 70,-50', 'M-100,10 Q-60,-20 -20,15 Q20,-15 60,10'))
    + circ(-60, 98, 22, '#fff') + circ(60, 98, 22, '#fff') + poly([(-12, 105), (12, 105), (0, 125)], '#fff'), 400, 290, 1.2)
    + T(400, 548, 'skull', 't'))
NEU = lambda **k: sc(neuron(**k), 230, 310, 1.2)
put(U1, 'term.6', title('A neuron') + NEU() + T(120, 168, 'branches', 's') + T(230, 385, 'cell body', 's') + T(520, 268, 'long fibre', 's'))
put(U1, 'term.7', title('The cell body') + NEU(soma=YEL) + T(230, 385, 'cell body', 's'))
put(U1, 'term.8', title('Branches take signals in') + NEU(dend=ORG) + T(120, 168, 'short branches', 's'))
put(U1, 'term.9', title('The long fibre carries it on') + NEU(axon=BLUE) + T(520, 268, 'long fibre', 's'))

def lobes_brain(title_s, lobes=None, label=None, **k):
    return title(title_s) + sc(brain_side(lobes, **k), 400, 290, 1.5) + (label or '')
put(U1, 'term.17', lobes_brain('The big top part: cerebrum', label=T(400, 580, 'cerebrum', 't'), cerebrum='#f6a43a'))
put(U1, 'term.18', lobes_brain('The wrinkled outer layer: cortex', cortex=True, label=T(400, 580, 'cortex', 't')))
put(U1, 'term.19', lobes_brain('Four lobes, four colours', lobes=(BLUE, GREEN, YEL, PURP)))
put(U1, 'term.20', lobes_brain('The small part at the back', cb=ORG, label=T(560, 450, 'cerebellum', 't')))
put(U1, 'term.21', lobes_brain('The stalk: brain stem', stem=RED, label=T(400, 585, 'brain stem', 't')))
put(U1, 'expl.7', lobes_brain('Three parts of a brain', cerebrum='#f4b6c6', cb=GREEN, stem=BLUE)
    + T(400, 105, 'cerebrum', 't') + T(580, 450, 'cerebellum', 't') + T(400, 585, 'brain stem', 't'))

def synapse(x, y, s=1, gap_dots=(), left_dots=(), sockets=False):
    b = path('M-360,-90 L-70,-90 Q-20,-90 -20,0 Q-20,90 -70,90 L-360,90Z', '#e39ab0', 4)
    b += path('M70,-130 Q20,-130 20,0 Q20,130 70,130 L360,130 L360,-130Z', '#f4b6c6', 4)
    b += ''.join(circ(dx, dy, 9, YEL) for dx, dy in left_dots) + ''.join(circ(dx, dy, 9, YEL) for dx, dy in gap_dots)
    if sockets: b += ''.join(f'<path d="M14,{dy-12} Q30,{dy} 14,{dy+12}" fill="none" stroke="{INK}" stroke-width="4"/>' for dy in (-60, -20, 20, 60))
    return sc(b, x, y, s)
WEB_PTS = ((150, 180), (300, 140), (470, 190), (640, 150), (220, 340), (390, 330), (560, 350), (700, 320), (160, 500), (330, 480), (500, 510), (650, 480))
WEB_LINES = ((0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 5), (3, 7), (2, 6), (4, 5), (5, 6), (6, 7), (4, 8), (4, 9), (5, 9), (5, 10), (6, 10), (6, 11), (7, 11), (9, 10), (10, 11), (8, 9))
WEB_LINES = tuple((*WEB_PTS[a], *WEB_PTS[b]) for a, b in WEB_LINES)
GAPD = ((-4, -30), (0, 10), (-6, 45), (5, -5))
LEFTD = ((-110, -30), (-70, 20), (-150, 30), (-60, -45), (-120, 55))
put(U1, 'term.13', title('A tiny gap between neurons') + synapse(400, 310, 1.0) + T(400, 135, 'gap', 't') + barrow(400, 150, 400, 215, INK, 4))
put(U1, 'term.14', title('Dots drift across the gap') + synapse(400, 310, 1.0, GAPD, LEFTD) + barrow(330, 440, 450, 440, INK, 5))
put(U1, 'expl.5', title('Packets cross, fit the sockets') + synapse(400, 310, 1.0, GAPD, LEFTD, True) + T(200, 450, 'packets', 's') + T(580, 500, 'sockets', 's'))
put(U1, 'term.22', title('The backbone holds the cord') + tube('M400,85 L400,565', 20, '#f6d57a')
    + ''.join(el(400 + sg * 52, 125 + k * 78, 42, 30, '#f1ead8') for k in range(6) for sg in (-1, 1))
    + T(200, 300, 'backbone', 's') + T(600, 300, 'spinal cord', 's'))
put(U1, 'term.35', title('A web of cells') + ''.join(thin(x1, y1, x2, y2, '#c46f8a', 4) for x1, y1, x2, y2 in WEB_LINES) + ''.join(circ(x, y, 22, '#f4b6c6') for x, y in WEB_PTS))


# ---------- brains and computers ----------
put(U2, 'term.0', title('A neuron is like a tree') + NEU() + T(120, 168, 'signals in', 's') + T(520, 268, 'one long fibre', 's'))
put(U2, 'term.1', title('A pulse runs along a fibre') + tube('M60,400 L740,400', 14, '#e39ab0')
    + wl([(60, 250), (250, 250), (280, 160), (310, 300), (340, 250), (440, 250)], RED, 6) + barrow(470, 250, 700, 250, INK, 5) + T(400, 480, 'fibre', 's'))
put(U2, 'term.2', title('Two neurons almost touch') + synapse(400, 310, 1.0, (), ()) + T(400, 135, 'gap', 't') + barrow(400, 150, 400, 215, INK, 4))
put(U2, 'term.3', title('Two clues go into a box') + T(150, 150, 'softness', 't') + T(150, 450, 'smell', 't') + barrow(150, 175, 330, 265, INK, 6) + barrow(150, 425, 330, 335, INK, 6)
    + rect(340, 240, 160, 120, '#bfe3f5', 14) + T(420, 312, 'box', 't') + barrow(500, 300, 680, 300, GREEN, 8) + T(680, 270, 'guess', 't'))
def beans(x, y, n): return ''.join(el(x - 30 + k * 36, y - 6 + (k % 2) * 8, 13, 9, '#8a5a3a', 20 * (k % 3 - 1)) for k in range(n))
def saucer(x, y, n): return el(x, y, 90, 26, '#e8e0d0') + el(x, y - 4, 66, 16, '#f7f2e8') + beans(x, y - 8, n)
put(U2, 'term.4', title('Counting beans') + saucer(220, 330, 2) + saucer(580, 330, 1) + T(220, 420, 'two beans', 's') + T(580, 420, 'one bean', 's'))
put(U2, 'term.5', title('One bar passes the line') + thin(100, 500, 700, 500, INK, 4) + thin(100, 100, 100, 500, INK, 4)
    + ''.join(rect(130 + k * 100, 500 - h, 70, h, c, 3) for k, (h, c) in enumerate(((150, BLUE), (210, BLUE), (180, BLUE), (330, ORG), (120, BLUE), (200, BLUE))))
    + '<line x1="100" y1="290" x2="720" y2="290" stroke="#e8593b" stroke-width="5" stroke-dasharray="14 9"/>' + T(745, 296, '6', 't'))
put(U2, 'term.6', title('Add the inputs, then decide') + circ(400, 300, 90, '#bfe3f5') + T(400, 310, 'sum', 't') + barrow(120, 180, 315, 255, INK, 6) + barrow(120, 420, 315, 345, INK, 6) + barrow(490, 300, 700, 300, GREEN, 8)
    + T(120, 160, 'in', 's') + T(120, 455, 'in', 's') + T(700, 270, 'out', 's'))
put(U2, 'term.7', title('Beans and mango, one card') + saucer(200, 320, 2) + saucer(200, 460, 1) + rect(430, 150, 270, 330, '#fff', 16)
    + sc(el(0, 0, 44, 56, '#f6a43a', 20) + el(-10, -14, 16, 26, '#d8e86a', 20) + el(36, -58, 24, 10, '#5fae4a', -20), 565, 290, 1.5) + T(565, 440, 'mango', 't'))
def layer_net(cols, x0, dx, ys_fn, r=22):
    pts = [[(x0 + i * dx, y) for y in ys_fn(n)] for i, n in enumerate(cols)]
    b = ''.join(thin(*p, *q, '#8f8f98', 3) for i in range(len(pts) - 1) for p in pts[i] for q in pts[i + 1])
    return b + ''.join(circ(x, y, r, c) for i, col in enumerate(pts) for x, y in col for c in [(BLUE, YEL, GREEN, PINK)[min(i, 3)]])
rows = lambda n: [300 + (k - (n - 1) / 2) * 90 for k in range(n)]
put(U2, 'term.9', title('Layers of circles') + layer_net((4, 4, 4), 200, 200, rows))
put(U2, 'term.10', title('Three columns of circles') + layer_net((3, 4, 2), 200, 200, rows) + T(200, 540, 'in', 's') + T(600, 540, 'out', 's'))
def panda(x, y, s=1):
    return sc(circ(-70, -70, 30, INK) + circ(70, -70, 30, INK) + circ(0, 0, 90, '#fff') + el(-35, -8, 22, 30, INK, 20) + el(35, -8, 22, 30, INK, -20)
              + circ(-32, -12, 6, '#fff') + circ(32, -12, 6, '#fff') + el(0, 28, 14, 9, INK) + path('M-18,50 Q0,66 18,50', 'none', 4), x, y, s)
put(U2, 'term.13', title('Same picture, two labels') + rect(60, 120, 300, 320, '#fff', 12) + panda(210, 280, 1.3) + rect(440, 120, 300, 320, '#fff', 12) + panda(590, 280, 1.3)
    + T(210, 500, 'panda', 't') + T(590, 500, 'gibbon', 't') + T(400, 290, '=', 't').replace('class="t"', 'class="t" style="font-size:60px"'))
put(U2, 'term.14', title('A pile of labelled photos') + ''.join(
    f'<g transform="translate({x} {y}) rotate({r}) scale(.85)">' + rect(-110, -75, 220, 150, '#fff', 8) + el(0, -10, 40, 30, c) + T(0, 55, lab, 's') + '</g>' for x, y, r, c, lab in
    ((170, 250, -6, '#f6a43a', 'cat'), (400, 240, 5, '#a9794a', 'dog'), (630, 255, -4, '#7ab648', 'tree'), (280, 430, 4, '#4aa3df', 'boat'), (520, 430, -5, '#e8593b', 'cup'))))
put(U2, 'term.15', title('Guess the hidden word') + T(260, 320, 'The cat sat on the', 't') + rect(500, 270, 130, 70, '#bfe3f5', 10) + T(565, 322, '?', 't'))
put(U2, 'term.17', title('A strip across the top') + sc(brain_side(strip=True), 400, 290, 1.5))
put(U2, 'term.18', title('A chat on a phone') + rect(260, 70, 280, 470, '#2a2f45', 36) + rect(282, 120, 236, 370, '#fff', 8)
    + rect(295, 140, 150, 60, BLUE, 16) + T(370, 178, 'hello', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + rect(355, 230, 150, 60, '#e8e0d0', 16) + T(430, 268, 'hi!', 's')
    + rect(295, 320, 190, 60, BLUE, 16) + T(390, 358, 'tell me more', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + rect(300, 420, 200, 40, '#f1ead8', 20))
put(U2, 'expl.0', title('One neuron, like a tree') + NEU() + T(120, 168, 'signals in', 's') + T(230, 385, 'cell body', 's') + T(520, 268, 'spike out', 's')
    + rect(600, 440, 120, 90, '#e8e0d0', 12) + circ(660, 485, 22, RED) + T(660, 565, 'doorbell', 's'))
put(U2, 'expl.1', title('More dots after use') + synapse(200, 280, .5, GAPD[:2], LEFTD[:2]) + synapse(600, 280, .5, GAPD, LEFTD + ((-150, -45), (-100, 60), (-40, 55))) + T(200, 440, 'a few dots', 't') + T(600, 440, 'stronger after use', 't')
    + barrow(335, 280, 465, 280, INK, 5))
put(U2, 'expl.6', title('One neuron, or a stack of rows?') + sc(neuron(), 90, 300, .6) + T(400, 320, '= ?', 't').replace('class="t"', 'class="t" style="font-size:60px"')
    + ''.join(circ(480 + c * 36, 160 + r * 46, 14, BLUE) for r in range(8) for c in range(6)))
put(U2, 'expl.9', title('Faint speckles change the answer') + rect(30, 170, 220, 220, '#fff', 10) + panda(140, 280, .95) + T(140, 430, 'panda', 't') + T(300, 290, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"')
    + rect(340, 190, 140, 140, '#e8e0d0', 6) + ''.join(circ(355 + (k * 37) % 110, 205 + (k * 53) % 110, 4, GREY) for k in range(26)) + T(410, 380, 'speckles', 's')
    + T(520, 290, '=', 't').replace('class="t"', 'class="t" style="font-size:60px"') + rect(550, 170, 220, 220, '#fff', 10) + panda(660, 280, .95) + T(660, 430, 'gibbon', 't'))
def card(x, y, w, h, a, b): return rect(x, y, w, h, '#fff', 8) + T(x + w / 2, y + h / 2 + 8, f'{a} | {b}', 's')
put(U2, 'setup.e1.0', title('Twelve cards: two numbers each') + ''.join(card(70 + c * 170, 120 + r * 140, 140, 100, a, b) for (c, r), (a, b) in zip(((c, r) for r in range(3) for c in range(4)),
    ((7, 3), (2, 8), (9, 4), (3, 2), (8, 7), (1, 5), (6, 6), (4, 1), (9, 8), (2, 3), (7, 9), (5, 2)))) + T(400, 570, 'softness | smell', 's'))
def zib(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + circ(0, 0, 40, '#f6d57a') + dot(-12, -6, 5) + dot(12, -6, 5)
            + path('M36,10 Q60,40 40,60 Q30,80 56,90', 'none', 5) + '</g>')
put(U2, 'setup.e2.0', title('A zib on one card') + rect(200, 110, 400, 400, '#fff', 14) + zib(340, 260, 2.2))
def other(x, y, k):
    return (rect(x - 30, y - 30, 60, 60, '#bfe3f5', 6), poly([(x - 35, y + 30), (x + 35, y + 30), (x, y - 35)], '#f4a6b8'), circ(x, y, 32, '#c9e5a0'))[k % 3]
cells = [(110 + c * 145, 150 + r * 140) for r in range(3) for c in range(4)]
ZIBS = {1: (.55, 0), 4: (.65, 30), 6: (.45, 0), 11: (.6, 200)}
put(U2, 'setup.e2.1', title('Find the zibs in the sheet') + ''.join(
    (zib(x, y, *ZIBS[k]) + f'<circle cx="{x}" cy="{y}" r="62" fill="none" stroke="#e8593b" stroke-width="5"/>') if k in ZIBS else other(x, y, k) for k, (x, y) in enumerate(cells)))

# ---------- sense of self ----------
put(U3, 'term.0', title('Three selves, one inside another') + circ(400, 330, 240, '#f4d9a8') + circ(400, 380, 160, '#bfe3f5') + circ(400, 430, 80, '#f4b6c6')
    + T(400, 135, 'story', 't') + T(400, 255, 'doer', 't') + T(400, 440, 'body', 't'))
put(U3, 'term.4', title('Signals in, signals out') + sc(brain_side(), 400, 290, 1.1) + barrow(60, 230, 230, 260, BLUE, 8) + barrow(570, 260, 740, 230, GREEN, 8) + T(130, 200, 'in', 't') + T(680, 200, 'out', 't'))
def sprout(x, y, n):
    b = path(f'M{x-40},{y+50} L{x+40},{y+50} L{x+30},{y+80} L{x-30},{y+80}Z', '#a9794a', 3)
    if n >= 1: b += circ(x, y + 40, 8, '#6b4a3a')
    if n >= 2: b += tube(f'M{x},{y+50} L{x},{y+10}', 6, GREEN)
    if n >= 3: b += tube(f'M{x},{y+50} L{x},{y-30}', 6, GREEN) + el(x - 22, y - 10, 20, 9, GREEN, -30) + el(x + 22, y - 10, 20, 9, GREEN, 30)
    if n >= 4: b += tube(f'M{x},{y+50} L{x},{y-70}', 6, GREEN) + el(x - 26, y - 40, 24, 10, GREEN, -30) + el(x + 26, y - 40, 24, 10, GREEN, 30) + circ(x, y - 80, 18, '#e8593b')
    return b
put(U3, 'term.16', title('Moments joined into a story') + thin(60, 470, 740, 470, INK, 5) + ''.join(rect(40 + k * 150, 170, 130, 230, '#fff', 10) + sprout(105 + k * 150, 290, k + 1) + thin(105 + k * 150, 400, 105 + k * 150, 470, INK, 3) + circ(105 + k * 150, 470, 10, RED) for k in range(5)))
def wordlist(x, y, words, tick):
    b = rect(x, y, 260, 300, '#fff', 12) + ''.join(T(x + 30, y + 65 + k * 70, w, 't', 'start') for k, w in enumerate(words))
    return b + path(f'M{x+190},{y+250} L{x+215},{y+280} L{x+250},{y+215}', 'none', tick, GREEN)
put(U3, 'term.18', title('Two lists, one tick bigger') + wordlist(100, 130, ('kind', 'brave', 'quick'), 8) + wordlist(440, 130, ('kind', 'brave', 'quick'), 20)
    + T(230, 500, 'small tick', 's') + T(570, 500, 'big tick', 's'))
def frame(x, y, k):
    ic = (circ(65, 75, 26, YEL), poly([(65, 40), (100, 110), (30, 110)], GREEN), rect(35, 55, 60, 50, '#e8593b', 4), circ(65, 75, 28, BLUE))[k]
    return f'<g transform="translate({x} {y})">' + rect(0, 0, 130, 150, '#fff', 10) + ic + '</g>'
put(U3, 'term.22', title('Picture, picture, picture') + ''.join(frame(40 + k * 190, 210, k) + (barrow(176 + k * 190, 285, 224 + k * 190, 285, INK, 5) if k < 3 else '') for k in range(4)))
def pile(x, y, n):
    return ''.join(rect(x - 80, y - k * 22, 160, 30, ('#bfe3f5', '#f4b6c6')[k % 2], 4) for k in range(n))
put(U3, 'term.24', title('Two equal piles') + pile(230, 430, 5) + pile(570, 430, 5) + T(230, 520, '5', 't') + T(570, 520, '5', 't') + T(400, 380, '=', 't').replace('class="t"', 'class="t" style="font-size:60px"'))
RING = tuple((round(400 + 190 * math.cos(math.radians(a))), round(310 + 190 * math.sin(math.radians(a)))) for a in range(-90, 270, 60))
def between(p, q, f): return round(p[0] + (q[0] - p[0]) * f), round(p[1] + (q[1] - p[1]) * f)
RING_ARROWS = ''.join(barrow(*between(RING[k], RING[(k + 1) % 6], .3), *between(RING[k], RING[(k + 1) % 6], .7), INK, 5) for k in range(6))
put(U3, 'term.28', title('A loop with no start') + ''.join(circ(*pt, 28, c) for pt, c in zip(RING, (BLUE, YEL, GREEN, PINK, ORG, PURP))) + RING_ARROWS)
put(U3, 'term.29', title('A ball falls to the ground') + ground(480, '#7ab648') + circ(400, 140, 36, ORG) + barrow(400, 200, 400, 440, RED, 10) + T(520, 330, 'falls', 't'))
put(U3, 'setup.e1.0', title('24 slips, 12 with a star') + rect(30, 130, 740, 340, '#c9a06a', 10) + ''.join(
    rect(48 + c * 59, 160 + r * 140, 50, 100, '#fff' if (c + r) % 2 else '#f6d57a', 4) + (T(73 + c * 59, 223 + r * 140, '★', 's') if (c + r) % 2 == 0 else '') for r in range(2) for c in range(12)) + T(400, 520, 'star = marked on the back', 's'))

# ---------- thinking and memory ----------
put(U4, 'term.0', title('A drop makes ripples') + rect(0, 330, 800, 270, '#7cc4ee', 0) + ''.join(f'<ellipse cx="400" cy="440" rx="{40 + k * 85}" ry="{12 + k * 22}" fill="none" stroke="#fff" stroke-width="5" opacity="{1 - k * .22:.2f}"/>' for k in range(4))
    + sc(path('M0,-30 C18,-5 24,6 24,16 A24,24 0 0 1 -24,16 C-24,6 -18,-5 0,-30Z', '#4aa3df', 4), 400, 200, 1.5))
put(U4, 'term.2', title('A cupboard of small boxes') + rect(200, 100, 400, 440, '#c9a06a', 10) + ''.join(
    rect(225 + c * 125, 125 + r * 135, 105, 115, '#f1e2c4', 4) + rect(245 + c * 125, 175 + r * 135, 65, 50, ('#bfe3f5', '#f4b6c6', '#c9e5a0')[(r + c) % 3], 3) for r in range(3) for c in range(3)))
put(U4, 'term.5', title('A tray of four things') + path('M120,362 L680,362 L640,470 L160,470Z', '#c9ced8', 4) + ''.join(
    f for f in (circ(230, 330, 38, YEL), rect(320, 295, 70, 70, RED, 6), poly([(470, 365), (550, 365), (510, 290)], GREEN), circ(610, 330, 38, BLUE))))
put(U4, 'term.6', title('Ten digits, two groups') + rect(60, 200, 320, 160, '#fff', 14) + T(220, 300, '4 7 1 9 2', 't').replace('class="t"', 'class="t" style="font-size:44px"')
    + rect(420, 200, 320, 160, '#fff', 14) + T(580, 300, '8 3 6 0 5', 't').replace('class="t"', 'class="t" style="font-size:44px"') + T(400, 440, 'two boxes of five', 's'))
put(U4, 'term.10', title('A seahorse-shaped part') + sc(brain_side(), 400, 290, 1.5) + sc(tube('M-40,-10 C0,-35 40,-5 20,25 C10,40 -15,35 -8,20', 12, ORG) + circ(-44, -12, 10, ORG), 400, 290, 1.5) + T(400, 580, 'hippocampus', 't'))
put(U4, 'term.11', title('We forget fast, then slowly') + thin(100, 480, 720, 480, INK, 5) + thin(100, 480, 100, 110, INK, 5)
    + wl([(100 + i, 480 - 340 * (math.exp(-i / 90) * .85 + .15 * math.exp(-i / 400))) for i in range(0, 601, 8)], RED, 7) + T(410, 530, 'time', 't') + T(60, 300, 'kept', 't', 'middle').replace('<text', '<text transform="rotate(-90 60 300)"'))
put(U4, 'term.12', title('A short note, a long scroll') + rect(100, 230, 120, 140, '#fff', 4) + ''.join(thin(120, 265 + k * 30, 200, 265 + k * 30, GREY, 4) for k in range(3))
    + rect(300, 250, 400, 100, '#f1e2c4', 12) + ''.join(thin(330, 275 + k * 25, 670, 275 + k * 25, GREY, 4) for k in range(3)) + circ(300, 300, 28, '#c9a06a') + circ(700, 300, 28, '#c9a06a'))
put(U4, 'term.18', title('A target and its arrows') + ''.join(circ(400, 320, r, c) for r, c in ((200, '#fff'), (150, BLUE), (100, '#fff'), (50, RED))) + ''.join(
    thin(x, y, x + 60, y - 70, BROWN, 6) + poly([(x - 4, y - 4), (x - 18, y + 8), (x + 8, y + 18)], INK) for x, y in ((420, 330), (360, 260), (350, 380))))
put(U4, 'term.20', title('A neuron') + NEU() + T(120, 168, 'branches', 's') + T(230, 385, 'cell body', 's') + T(520, 268, 'long tail', 's'))
put(U4, 'term.21', title('Two neurons, a small gap') + synapse(400, 310, 1.0) + T(400, 135, 'gap', 't') + barrow(400, 150, 400, 215, INK, 4))
put(U4, 'term.26', title('Three days, three short bars') + rect(150, 100, 500, 420, '#fff', 14) + rect(150, 100, 500, 70, RED, 14) + ''.join(
    rect(165 + c * 95, 190 + r * 80, 85, 70, '#f1ead8', 4) for r in range(4) for c in range(5)) + ''.join(rect(180 + c * 95, 240 + r * 80, 55, 14, GREEN, 3) for r, c in ((0, 0), (0, 2), (1, 1))))
put(U4, 'term.32', title('A palm leaf manuscript') + ''.join(
    rect(120, 150 + k * 110, 560, 80, '#e8d9a0', 14) + ''.join(wl([(160 + i, 190 + k * 110 + 6 * math.sin(i / 7 + j)) for i in range(0, 481, 10)], '#8a6a3a', 3) for j in (0,)) + circ(200 if k == 99 else 150, 190 + k * 110, 9, '#fff6e0') for k in range(3))
    + tube('M150,120 L150,490', 5, '#c46f8a'))
put(U4, 'term.33', title('A lamp lights a small scene') + circ(400, 320, 230, '#ffe9a8') + circ(400, 320, 140, '#fff3c4') + rect(310, 150, 180, 120, '#fff', 8) + circ(360, 195, 20, YEL) + poly([(400, 250), (450, 190), (490, 250)], GREEN)
    + path('M290,420 Q400,520 510,420 Z', '#c9724a', 4) + path('M400,400 C375,370 395,350 400,330 C405,350 425,370 400,400Z', ORG, 3))
put(U4, 'term.34', title('A seed with a faint root') + ground(330, '#a9794a') + el(400, 365, 30, 20, '#8a5a3a') + '<path d="M400,385 Q380,430 420,460 Q440,500 400,540" fill="none" stroke="#8f8f98" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>')

def cup(x, y, digits): return path(f'M{x-55},{y} L{x+55},{y} L{x+42},{y+80} L{x-42},{y+80}Z', '#fff', 4) + T(x, y + 50, digits, 's')
put(U4, 'expl.1', title('A tray holds about four groups') + path('M60,330 L600,330 L570,470 L90,470Z', '#c9ced8', 4) + ''.join(cup(130 + k * 125, 360, d) for k, d in enumerate(('4 7 1', '9 2 6', '3 8 0', '5 1 7')))
    + cup(690, 230, '2 9 4') + barrow(690, 330, 700, 440, RED, 6) + T(660, 190, 'falls off', 's'))
def calendar(x, y, marks):
    return rect(x, y, 300, 220, '#fff', 10) + rect(x, y, 300, 40, RED, 10) + ''.join(
        rect(x + 12 + c * 56, y + 52 + r * 56, 48, 48, YEL if (r, c) in marks else '#f1ead8', 4)
        + ''.join(thin(x + 20 + c * 56 + 10 * j, y + 62 + r * 56, x + 20 + c * 56 + 10 * j, y + 92 + r * 56, INK, 3) for j in range(marks.get((r, c), 0))) for r in range(3) for c in range(5))
put(U4, 'expl.13', title('One day or four days?') + calendar(40, 90, {(1, 1): 4}) + T(190, 350, 'all in one day', 's')
    + calendar(460, 90, {(0, 0): 1, (0, 2): 1, (1, 0): 1, (1, 3): 1}) + T(610, 350, 'spread over four days', 's') + thin(100, 520, 700, 520, INK, 4)
    + rect(220, 450, 80, 70, BLUE, 3) + rect(480, 380, 80, 140, GREEN, 3) + T(260, 555, 'lasts', 's') + T(520, 555, 'lasts longer', 's'))
put(U4, 'setup.e1.3', title('Tick the words you heard') + rect(180, 90, 440, 460, '#fff', 14) + ''.join(
    T(230, 160 + k * 50, w, 't', 'start') + (path(f'M520,{145 + k * 50} L540,{170 + k * 50} L575,{125 + k * 50}', 'none', 7, GREEN) if k in (0, 2, 3, 6) else '') for k, w in enumerate(('bed', 'rest', 'tired', 'dream', 'night', 'nap', 'snore', 'yawn'))))

# ---------- momentum ----------
def op(body, o): return f'<g opacity="{o}">{body}</g>'
def car(x, y, col=RED, w=120, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)">' + rect(-w / 2, -44, w, 28, col, 8) + rect(-w / 4, -70, w / 2, 28, col, 8) + rect(-w / 6, -64, w / 3, 18, '#bfe3f5', 3)
            + circ(-w / 3, -12, 15, INK) + circ(w / 3, -12, 15, INK) + circ(-w / 3, -12, 5, STEEL) + circ(w / 3, -12, 5, STEEL) + '</g>')
def trolley(x, y, col=BLUE, w=130, label=''):
    return rect(x - w / 2, y - 42, w, 22, col, 5) + circ(x - w / 3, y - 14, 14, INK) + circ(x + w / 3, y - 14, 14, INK) + (T(x, y - 26, label, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') if label else '')
put(U5, 'summary', title('Two cars, one stretched band') + ground(430, '#d8d0bf') + car(230, 420, RED, 130) + car(570, 420, BLUE, 130, -1)
    + tube('M300,380 L500,380', 8, ORG) + ''.join(thin(x, 450, x, 490, '#fff', 6) for x in (230, 570)) + thin(385, 455, 415, 485, '#fff', 6) + thin(415, 455, 385, 485, '#fff', 6)
    + T(230, 535, 'start', 's') + T(570, 535, 'start', 's') + T(400, 535, 'met', 's'))
def bucket(x, y, full):
    return path(f'M{x-70},{y} L{x+70},{y} L{x+55},{y+120} L{x-55},{y+120}Z', STEEL, 4) + (path(f'M{x-66},{y+16} L{x+66},{y+16} L{x+54},{y+116} L{x-54},{y+116}Z', '#7cc4ee', 0) if full else '') + path(f'M{x-70},{y} Q{x},{y-110} {x+70},{y}', 'none', 4)
put(U5, 'term.4', title('A full bucket is harder to move') + bucket(230, 240, True) + bucket(570, 240, False) + T(230, 420, 'full: more mass', 't') + T(570, 420, 'empty: less mass', 't')
    + barrow(120, 510, 340, 510, INK, 6) + barrow(460, 510, 680, 510, INK, 6) + T(400, 570, 'the same push on each', 's'))
put(U5, 'term.5', title('Same speed, opposite ways') + ground(400, '#d8d0bf') + trolley(220, 390, BLUE) + trolley(580, 390, RED) + barrow(160, 300, 290, 300, GREEN, 8) + barrow(640, 300, 510, 300, ORG, 8)
    + T(225, 270, '2 m/s', 's') + T(575, 270, '2 m/s', 's'))
put(U5, 'term.6', title('Momentum = mass x speed') + ground(380, '#d8d0bf') + trolley(300, 370, BLUE, 180, '2 kg') + barrow(400, 280, 560, 280, GREEN, 10) + T(480, 250, '3 m/s', 't')
    + T(400, 480, '2 x 3 = 6', 't') + T(400, 525, 'kg m/s', 's'))
put(U5, 'term.7', title('Plus 6 and minus 6 make 0') + thin(80, 320, 720, 320, INK, 5) + ''.join(thin(400 + k * 50, 305, 400 + k * 50, 335, INK, 4) + T(400 + k * 50, 365, ('' if k == 0 else f'{k * 2:+d}').replace('-', '\u2212'), 's') for k in range(-6, 7, 3))
    + T(400, 365, '0', 's') + barrow(400, 240, 700, 240, GREEN, 8) + barrow(400, 240, 100, 240, ORG, 8) + T(550, 200, '+6', 't') + T(250, 200, '\u22126', 't') + T(400, 470, 'together: 0', 't'))
put(U5, 'term.10', title('Movement energy') + ground(380, '#d8d0bf') + trolley(300, 370, BLUE, 180, '2 kg') + barrow(400, 280, 560, 280, GREEN, 10) + T(480, 250, '3 m/s', 't')
    + T(400, 480, '\u00bd x 2 x 3 x 3 = 9 J', 't'))
put(U5, 'term.14', title('Sticky clay does not bounce') + ground(470, '#d8d0bf') + circ(400, 160, 38, '#c9724a') + barrow(400, 215, 400, 330, INK, 6) + el(400, 450, 62, 22, '#c9724a') + T(400, 545, 'bounce number: 0', 't'))
put(U5, 'term.20', title('A top with a string wound on') + path('M360,230 L440,230 L420,430 L400,500 L380,430Z', '#c9a06a', 4) + el(400, 230, 70, 20, '#a9794a') + thin(400, 210, 400, 130, INK, 12) + ''.join(wl([(372 + 6 * (k % 2), 270 + k * 28), (428 - 6 * (k % 2), 270 + k * 28)], RED, 6) for k in range(6)) + tube('M430,350 Q520,400 580,520', 5, RED))
put(U5, 'term.23', title('Light goes to the Moon and back') + circ(130, 300, 90, BLUE) + el(100, 280, 40, 30, GREEN, 20) + circ(670, 300, 45, '#d8d8de') + circ(655, 285, 9, '#b4b4bc') + circ(685, 315, 7, '#b4b4bc')
    + barrow(240, 280, 600, 280, YEL, 6) + barrow(600, 325, 240, 325, ORG, 6) + T(130, 430, 'Earth', 't') + T(670, 400, 'Moon', 't') + T(420, 240, 'light out', 's') + T(420, 365, 'light back', 's'))
put(U5, 'term.25', title('A pendulum swings between two marks') + thin(250, 100, 550, 100, INK, 8) + circ(400, 100, 8, INK) + ''.join(
    op(thin(400, 100, 400 + 350 * math.sin(math.radians(a)), 100 + 350 * math.cos(math.radians(a)), INK, 4) + circ(400 + 350 * math.sin(math.radians(a)), 100 + 350 * math.cos(math.radians(a)), 36, ORG), o) for a, o in ((-35, 1), (0, .3), (35, 1)))
    + thin(400 + 350 * math.sin(math.radians(-35)), 520, 400 + 350 * math.sin(math.radians(-35)), 560, RED, 6) + thin(400 + 350 * math.sin(math.radians(35)), 520, 400 + 350 * math.sin(math.radians(35)), 560, RED, 6) + T(400, 580, 'two marks', 's'))
put(U5, 'term.31', title('The smallest atom: hydrogen') + circ(400, 300, 70, '#bfe3f5') + T(400, 322, 'H', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 440, 'one ball, labelled H', 's'))
put(U5, 'expl.2', title('Rolling towards each other') + ground(400, '#d8d0bf') + trolley(210, 390, BLUE, 150, 'same') + trolley(590, 390, RED, 150, 'same') + barrow(210, 300, 330, 300, GREEN, 10) + barrow(590, 300, 470, 300, ORG, 10)
    + T(270, 260, '+6', 't') + T(530, 260, '\u22126', 't') + T(400, 160, 'total 0', 't') + thin(400, 175, 400, 230, INK, 4))
def panel(x, bounce):
    b = rect(x + 290, 200, 40, 230, '#a9794a', 4) + circ(x + 258, 320, 32, RED) + barrow(x + 40, 250, x + 170, 250, GREEN, 8) + T(x + 105, 225, 'before', 's')
    if bounce: b += barrow(x + 170, 395, x + 40, 395, ORG, 8) + T(x + 105, 430, 'after', 's')
    else: b += T(x + 105, 375, 'after: stops', 's')
    return b + barrow(x + 290, 500, x + 290 - (260 if bounce else 130), 500, RED, 8) + T(x + 290 - (130 if bounce else 65), 545, 'change', 's')
put(U5, 'expl.11', title('Sticks, or bounces back') + panel(10, False) + panel(410, True) + T(180, 130, 'sticks', 't') + T(580, 130, 'bounces back', 't') + thin(400, 100, 400, 570, GREY, 3))
put(U5, 'expl.12', title('A glancing hit: a right angle') + thin(120, 300, 360, 300, GREY, 5).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="10 8"') + op(circ(120, 300, 30, BLUE), .35)
    + thin(381, 321, 580, 122, BLUE, 6) + thin(381, 321, 580, 520, RED, 6) + circ(360, 300, 30, BLUE) + circ(402, 342, 30, RED)
    + '<polyline points="409,293 437,321 409,349" fill="none" stroke="#1f2440" stroke-width="4"/>' + T(490, 330, '90\u00b0', 't') + T(120, 370, 'moving', 's') + T(440, 430, 'at rest', 's'))
put(U5, 'expl.16', title('Twice the speed, four times the dent') + rect(60, 450, 680, 110, '#f6efdc', 4) + ''.join(
    f'<path d="M{x-w},450 A{w},{d} 0 0 0 {x+w},450Z" fill="#fff6e0" stroke="{INK}" stroke-width="4"/>' for x, w, d in ((230, 35, 25), (570, 55, 100)))
    + circ(230, 360, 24, BLUE) + circ(570, 130, 24, BLUE) + barrow(230, 395, 230, 440, INK, 4) + barrow(570, 165, 570, 435, INK, 4) + T(330, 370, 'low drop', 's') + T(670, 250, 'high drop', 's')
    + T(230, 585, 'speed 1: dent 1', 's') + T(570, 585, 'speed 2: dent 4', 's'))
put(U5, 'setup.e1.2', title('Mark where the fronts touch') + ground(380, '#d8d0bf') + car(335, 372, RED, 130) + car(465, 372, BLUE, 130, -1)
    + ''.join(thin(x, 395, x, 440, '#fff', 6) for x in (110, 690)) + thin(400, 335, 400, 395, ORG, 5) + barrow(112, 470, 398, 470, INK, 4) + barrow(688, 470, 402, 470, INK, 4) + T(250, 455, 'measure', 's') + T(550, 455, 'measure', 's')
    + rect(100, 500, 600, 40, '#f6d57a', 4) + ''.join(thin(110 + k * 20, 500, 110 + k * 20, 520 if k % 5 else 530, INK, 3) for k in range(30)))

def coin_top(x, y, r=34, f='#f2c14e'): return circ(x, y, r, f) + circ(x, y, r * .62, '#f6d57a')
put(U5, 'setup.e1.3', title('Coins make a car heavier') + ground(400, '#d8d0bf') + car(200, 397, RED, 130) + T(200, 460, 'plain car', 's')
    + rect(480, 400, 200, 22, '#e8e0d0', 5) + rect(470, 422, 220, 60, STEEL, 8) + rect(540, 432, 80, 38, '#fff', 4) + T(580, 460, '2x', 's') + car(580, 397, BLUE, 130)
    + ''.join(rect(550 + k * 4, 318 - k * 9, 60, 9, '#f2c14e', 3) for k in range(4)) + T(580, 530, 'car with coins on a scale', 's'))
def coin_top(x, y, r=34, f='#f2c14e'): return circ(x, y, r, f) + circ(x, y, r * .62, '#f6d57a')
put(U5, 'setup.e1.3', title('Coins make a car heavier') + ground(400, '#d8d0bf') + car(200, 390, RED, 130) + T(200, 460, 'plain car', 's')
    + rect(470, 420, 220, 25, STEEL, 5) + rect(500, 395, 160, 28, '#e8e0d0', 5) + T(580, 415, 'about 2x', 's') + car(580, 385, BLUE, 130) + ''.join(rect(550 + k * 6, 322 - k * 9, 60, 9, '#f2c14e', 3) for k in range(4)) + T(580, 490, 'car with coins on the scale', 's'))
put(U5, 'setup.e2.0', title('Flick a coin at the side of another') + rect(100, 90, 600, 440, '#fff', 4) + ''.join(rect(x, y, 70, 22, '#f6d57a', 2, f'transform="rotate({r} {x+35} {y+11})"') for x, y, r in ((85, 100, -35), (645, 100, 35), (85, 495, 35), (645, 495, -35)))
    + circ(430, 310, 5, INK) + coin_top(430, 310) + coin_top(200, 410, 34, '#e0a64a') + barrow(250, 385, 375, 330, RED, 7) + T(430, 395, 'at rest', 's') + T(200, 470, 'flicked', 's'))
put(U5, 'setup.e2.1', title('Lines from the hit point to the stops') + path('M300,170 A130,130 0 0 1 300,430Z', '#bfe3f5', 3) + ''.join(
    thin(300 + 130 * math.sin(math.radians(a)), 300 - 130 * math.cos(math.radians(a)), 300 + (112 if a % 30 else 102) * math.sin(math.radians(a)), 300 - (112 if a % 30 else 102) * math.cos(math.radians(a)), INK, 3) for a in range(0, 181, 10))
    + thin(300, 300, 600, 90, RED, 6) + thin(300, 300, 600, 510, BLUE, 6) + circ(600, 90, 10, RED) + circ(600, 510, 10, BLUE) + circ(300, 300, 8, INK) + T(150, 300, 'protractor', 's') + T(430, 305, 'angle', 't'))


# ---------- physics of sport ----------
def ball(x, y, r=22, f=RED): return circ(x, y, r, f) + f'<path d="M{x-r*.7:.0f},{y-r*.5:.0f} Q{x},{y-r*.1:.0f} {x+r*.7:.0f},{y-r*.5:.0f}" fill="none" stroke="#fff" stroke-width="3"/>'
def parab(x0, y0, x1, h, n=40): return [(x0 + (x1 - x0) * k / n, y0 - 4 * h * (k / n) * (1 - k / n)) for k in range(n + 1)]
def dotted(pts, col=INK, w=4): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="3 10" stroke-linecap="round"/>'
def paperball(x, y, r=22): return circ(x, y, r, '#fff') + f'<polyline points="{x-r*.6:.0f},{y-r*.2:.0f} {x},{y-r*.5:.0f} {x+r*.5:.0f},{y+r*.1:.0f} {x-r*.2:.0f},{y+r*.5:.0f}" fill="none" stroke="{GREY}" stroke-width="3"/>'
def protractor(cx, cy, r, f='#bfe3f5'):
    return (f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}Z" fill="{f}" stroke="{INK}" stroke-width="4"/>'
            + ''.join(thin(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)), cx + (r - (14 if a % 30 == 0 else 8)) * math.cos(math.radians(a)), cy - (r - (14 if a % 30 == 0 else 8)) * math.sin(math.radians(a)), INK, 2) for a in range(0, 181, 10)))
put(U6, 'intro', title('Three throws, three marks') + ground(380, '#d8d0bf') + thin(80, 380, 80, 560, RED, 8) + T(80, 595, 'line', 's')
    + ''.join(thin(x, 395, x, 430, '#fff', 6) + paperball(x, 358) for x in (250, 420, 600))
    + rect(180, 470, 120, 100, '#fff', 6) + ''.join(thin(195, 500 + k * 22, 285, 500 + k * 22, GREY, 3) for k in range(3)) + protractor(620, 560, 80))
put(U6, 'term.0', title('A falling ball speeds up') + ground(540, '#7ab648') + ''.join(op(ball(400, y, 26, ORG), o) for y, o in ((90, .25), (110, .35), (150, .45), (215, .6), (310, .8))) + ball(400, 470, 26, ORG) + barrow(560, 120, 560, 500, INK, 8) + T(660, 320, 'faster and faster', 's'))
def pan(x, y, item): return thin(x, y - 110, x - 70, y, INK, 3) + thin(x, y - 110, x + 70, y, INK, 3) + path(f'M{x-80},{y} L{x+80},{y} Q{x},{y+30} {x-80},{y}Z', STEEL, 4) + item
SHUTTLE = poly([(0, 20), (30, -30), (-30, -30)], '#fff') + ''.join(thin(k * 10, -28, k * 10 * .35, 14, GREY, 2) for k in range(-2, 3)) + circ(0, 24, 14, '#e8e0d0')
put(U6, 'term.1', title('Which side goes down?') + path('M395,230 L405,230 L430,540 L370,540Z', '#8f8f98', 4) + thin(150, 270, 650, 200, INK, 12) + circ(400, 235, 14, YEL)
    + pan(150, 380, ball(150, 355, 34)) + pan(650, 310, sc(SHUTTLE, 650, 285, 1.2)) + T(150, 470, 'cricket ball', 's') + T(650, 400, 'shuttlecock', 's'))
put(U6, 'term.2', title('Range: how far it lands') + ground(450, '#7ab648') + wl(parab(150, 440, 650, 230), INK, 5).replace('stroke-width="5"', 'stroke-width="5" stroke-dasharray="3 10"') + ball(150, 428, 22) + ball(650, 428, 22)
    + thin(150, 500, 150, 560, INK, 4) + thin(650, 500, 650, 560, INK, 4) + barrow(155, 530, 645, 530, INK, 4) + barrow(645, 530, 155, 530, INK, 4) + T(400, 520, 'range = 6 m', 't').replace('y="520"', 'y="505"'))
put(U6, 'term.3', title('A book opened half way: 45 degrees') + rect(160, 420, 420, 30, '#4aa3df', 5) + '<g transform="rotate(-45 160 420)">' + rect(160, 390, 420, 30, '#f6a43a', 5) + '</g>'
    + '<line x1="160" y1="420" x2="160" y2="130" stroke="#8f8f98" stroke-width="4" stroke-dasharray="10 8"/>' + f'<path d="M260,420 A100,100 0 0 0 231,349" fill="none" stroke="{INK}" stroke-width="5"/>' + T(290, 385, '45\u00b0', 't') + T(120, 190, 'square corner', 's'))
put(U6, 'term.4', title('Flat throw, high lob') + ground(480, '#7ab648') + wl(parab(120, 470, 560, 70), BLUE, 6) + wl(parab(120, 470, 330, 250), RED, 6) + circ(120, 470, 9, INK)
    + T(330, 195, 'high lob: large angle', 's') + T(560, 375, 'flat throw: small angle', 's'))
put(U6, 'term.5', title('A protractor measures a corner') + poly([(130, 500), (530, 500), (130, 100)], '#c9e5a0') + protractor(530, 500, 160, 'rgba(191,227,245,.7)') + '<rect x="130" y="470" width="30" height="30" fill="none" stroke="#1f2440" stroke-width="4"/>'
    + f'<path d="M440,500 A90,90 0 0 1 466,436" fill="none" stroke="{RED}" stroke-width="6"/>' + T(400, 470, '45\u00b0', 't') + T(300, 560, 'set square', 's'))

def skewed(x0, y0, L, h, p, n=40): return [(x0 + L * (k / n) ** p, y0 - 4 * h * (k / n) * (1 - k / n)) for k in range(n + 1)]
put(U6, 'term.7', title('The air slows paper more') + ground(500, '#7ab648') + wl(parab(100, 490, 700, 200), '#8f8f98', 5) + wl(skewed(100, 490, 330, 190, 1.35), BLUE, 6)
    + circ(700, 478, 20, '#8f8f98') + paperball(430, 478) + T(700, 540, 'stone', 's') + T(430, 540, 'paper ball', 's'))
put(U6, 'term.8', title('A hose jet makes a curve') + ground(500, '#7ab648') + rect(70, 350, 130, 40, '#4aa3df', 10) + rect(200, 360, 50, 20, STEEL, 4) + ''.join(
    circ(p[0], p[1], 9, '#7cc4ee') for p in parab(250, 360, 640, 120, 12)[:-1]) + wl(parab(250, 360, 640, 120), '#7cc4ee', 5))
SEAM = 'M400,155 C455,230 455,370 400,445'
put(U6, 'term.12', title('Seam upright, ball swings') + circ(400, 300, 150, RED) + f'<path d="{SEAM}" fill="none" stroke="#fff6e0" stroke-width="5"/>' + ''.join(
    thin(400 + 42 * math.sin(math.pi * k / 10) ** .6 * .9 - 10, 175 + k * 27, 400 + 42 * math.sin(math.pi * k / 10) ** .6 * .9 + 12, 175 + k * 27, '#fff6e0', 4) for k in range(1, 10))
    + barrow(100, 540, 700, 540, INK, 6) + T(400, 590, 'travelling this way', 's'))

def drop(x, y, s=1): return sc(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', BLUE, 3), x, y, s)
def cloud(x, y, s=1, f='#b9bec9'): return sc(el(0, 0, 90, 38, f) + el(-45, -20, 48, 36, f) + el(30, -34, 56, 42, f), x, y, s)
put(U6, 'term.19', title('A grey sky over the ground') + cloud(220, 190, 1.1) + cloud(520, 170, 1.2) + cloud(690, 250, .8) + ground(480, '#7ab648') + ''.join(
    drop(80 + (k * 97) % 660, 300 + (k * 53) % 150, .7) for k in range(14)) + ''.join(rect(360 + k * 40, 380, 12, 100, '#f1e2c4', 2) for k in range(3)) + rect(358, 374, 60, 8, '#f1e2c4', 2) + rect(398, 374, 60, 8, '#f1e2c4', 2))
put(U6, 'term.20', title('Air flows past a held ball') + path('M60,200 L740,200 L740,420 L60,420Z', '#e8f0f5', 4) + rect(40, 180, 40, 260, STEEL, 8) + rect(720, 180, 40, 260, STEEL, 8)
    + thin(400, 300, 400, 420, INK, 8) + ball(400, 290, 40) + ''.join(barrow(110, y, 290, y, BLUE, 6) + barrow(510, y, 690, y, BLUE, 6) for y in (240, 340, 395)) + T(400, 480, 'wind tunnel', 't'))
put(U6, 'term.26', title('The radius of a curved track') + '<path d="M100,520 A300,300 0 0 1 700,520 L600,520 A200,200 0 0 0 200,520Z" fill="#c9724a" stroke="#1f2440" stroke-width="4"/>'
    + '<path d="M150,520 A250,250 0 0 1 650,520" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 10"/>' + circ(400, 520, 10, INK) + thin(400, 520, 612, 344, INK, 5) + T(550, 470, 'radius', 's') + T(400, 570, 'centre', 's'))
def ebars(x, y, mv, ht): return rect(x, y - mv, 30, mv, GREEN, 3) + rect(x + 44, y - ht, 30, ht, BLUE, 3)
put(U6, 'term.27', title('Up and down trades energy') + thin(200, 90, 200, 530, GREY, 4) + ball(200, 500, 24) + ball(200, 320, 24) + ball(200, 140, 24)
    + ebars(300, 520, 90, 8) + ebars(300, 340, 50, 50) + ebars(300, 160, 8, 90) + T(640, 335, 'movement', 's') + rect(500, 315, 20, 20, GREEN, 3) + T(640, 385, 'height', 's') + rect(500, 365, 20, 20, BLUE, 3))

put(U6, 'term.28', title('Lift beats weight, the kite rises') + poly([(400, 150), (480, 260), (400, 380), (320, 260)], '#e8593b') + thin(400, 150, 400, 380, INK, 3) + thin(320, 260, 480, 260, INK, 3)
    + tube('M400,380 Q380,430 420,470 Q450,500 400,540', 4, INK) + barrow(560, 300, 560, 130, GREEN, 10) + barrow(560, 300, 560, 380, RED, 10) + T(640, 200, 'lift', 't') + T(650, 360, 'weight', 't'))
def moment(t):
    x, y = 100 + 600 * t, 510 - 880 * t * (1 - t); up = 90 * (1 - 2 * t)
    return ball(x, y, 14) + barrow(x, y, x + 60, y, GREEN, 5) + (barrow(x, y, x, y - up, ORG, 5) if abs(up) > 1 else '')
put(U6, 'expl.1', title('Two speeds hidden in one throw') + ground(540, '#7ab648') + dotted(parab(100, 510, 700, 220)) + ''.join(moment(t) for t in (0, .25, .5, .75, .98))
    + T(60, 440, '14', 't') + T(165, 495, '14', 't') + T(400, 150, 'forward: always the same', 's') + T(400, 185, 'up and down: shrinks, stops, grows', 's'))

put(U6, 'expl.4', title('Shuttlecock and cricket ball') + ground(520, '#7ab648') + wl(skewed(100, 510, 330, 210, 1.5), '#e8593b', 6) + wl(parab(100, 510, 700, 190), BLUE, 6)
    + sc(SHUTTLE, 100, 480, 1) + ball(700, 496, 18) + T(300, 190, 'shuttlecock: falls steeply', 's') + T(560, 330, 'cricket ball: flatter fall', 's'))
def gilli(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})">' + path('M-40,0 L-28,-9 L28,-9 L40,0 L28,9 L-28,9Z', '#c9a06a', 3) + '</g>'
put(U6, 'expl.5', title('A gilli spins as it flies') + ground(520, '#c9b17a') + dotted(parab(100, 470, 600, 280)) + ''.join(gilli(*pt, 60 * k) for k, pt in enumerate(parab(100, 470, 600, 280, 5)))
    + path('M610,497 L750,497 L750,513 L610,513Z', '#c9a06a', 3) + T(680, 570, 'danda', 's') + T(340, 120, 'gilli: six moments', 's'))
put(U6, 'expl.7', title('Swing, drift or turn') + rect(270, 80, 260, 480, '#7ab648', 10) + rect(335, 100, 130, 440, '#e8d9a0', 3) + wl([(400, 520), (440, 420), (450, 300), (420, 120)], BLUE, 6) + wl([(400, 520), (370, 420), (350, 300), (370, 120)], ORG, 6)
    + wl([(400, 520), (400, 340), (400, 330), (450, 240), (470, 120)], RED, 6) + circ(400, 330, 8, INK)
    + ''.join(circ(x, y, 9, c) + T(x + 18, y + 7, lab, 's', 'start') for x, y, c, lab in ((560, 150, BLUE, 'swing'), (560, 200, ORG, 'drift'), (560, 250, RED, 'turn at the bounce')))
    + T(150, 530, 'bowler', 's') + T(150, 120, 'batter', 's'))
put(U6, 'setup.e1.0', title('Tape a throwing line') + rect(60, 150, 680, 300, '#f1ead8', 6) + rect(60, 150, 680, 12, '#c9ced8', 2) + rect(60, 438, 680, 12, '#c9ced8', 2) + rect(130, 150, 22, 300, '#f2c14e', 4)
    + barrow(160, 300, 700, 300, INK, 5) + barrow(700, 300, 160, 300, INK, 5) + T(430, 280, 'clear: about 10 m', 't') + T(141, 490, 'tape line', 's'))
put(U6, 'setup.e1.3', title('Mark each landing, then measure') + rect(60, 190, 680, 280, '#f1ead8', 6) + rect(130, 190, 22, 280, '#f2c14e', 4) + ''.join(
    paperball(x, y, 22) + rect(x - 3, y + 30, 6, 30, '#f2c14e', 2) for x, y in ((290, 260), (360, 380), (430, 300), (500, 420), (580, 340)))
    + rect(152, 520, 560, 34, '#f6d57a', 4) + ''.join(thin(160 + k * 20, 520, 160 + k * 20, 535 if k % 5 else 548, INK, 3) for k in range(28)) + T(141, 180, 'line', 's'))
put(U6, 'setup.e2.2', title('Write the lift and the grip number') + rect(100, 120, 600, 380, '#fff', 8) + rect(100, 120, 600, 60, '#bfe3f5', 8) + T(180, 160, 'surface', 's') + T(450, 160, 'lift', 's') + T(610, 160, 'grip number', 's')
    + ''.join(T(130, 240 + k * 100, name, 't', 'start') + thin(380, 255 + k * 100, 520, 255 + k * 100, INK, 3) + thin(550, 255 + k * 100, 670, 255 + k * 100, INK, 3) for k, name in enumerate(('smooth', 'rough', 'flour'))))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

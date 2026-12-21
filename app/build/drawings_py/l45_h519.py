"""Code-drawn diagrams and kit pictures for Science L4: germs, helpful microbes, microbes everywhere, parasites, viruses,
brain and nerves, brain habits, sense of self, describing motion, momentum, Newton's laws, speed.
python3 app/build/drawings_py/l45_h519.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
import l45_h160 as kitmod

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PURP, PAPER = '#a98bd6', '#fffdf6'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, col=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}' + (f';stroke:{col}' if col else '') + '"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def bgr(y0, f): return f'<rect x="0" y="{y0}" width="800" height="{600-y0}" fill="{f}"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=36): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def dna(x0, x1, y, amp=24, n=40, gold=None, c1='#4aa3df', c2='#e8593b'):
    """a twisting ladder: two strands crossing, rungs between; gold=(a,b) fractions coloured gold"""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    b = ''
    for i, x in enumerate(xs):
        if i % 2 == 0:
            yy = amp * math.sin(i * math.pi / 5)
            b += thin(x, y + yy, x, y - yy, '#9aa0ab', 4)
    def strand(sg, col):
        pts = ' '.join(f'{x:.0f},{y + sg * amp * math.sin(i * math.pi / 5):.0f}' for i, x in enumerate(xs))
        return f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
    b += strand(1, c1) + strand(-1, c2)
    if gold:
        a, z = int(gold[0] * n), int(gold[1] * n)
        for sg in (1, -1):
            pts = ' '.join(f'{xs[i]:.0f},{y + sg * amp * math.sin(i * math.pi / 5):.0f}' for i in range(a, z + 1))
            b += f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="#f6c744" stroke-width="7" stroke-linejoin="round"/>'
    return b

# ---------- kit flat-lays (reuse the kit layout of l45_h160) ----------
def _sheet(f=PAPER, lines=True, rot=0, w=84, h=112):
    b = rect(-w / 2, -h / 2, w, h, f, 3)
    if lines: b += ''.join(thin(-w / 2 + 12, y, w / 2 - 12, y, '#8fb8d8', 2) for y in range(int(-h / 2 + 22), int(h / 2 - 8), 16))
    return g(b, 0, 0, 1, rot)
def _grid():
    b = rect(-44, -58, 88, 116, PAPER, 3)
    b += ''.join(thin(-44 + k * 11, -58, -44 + k * 11, 58, '#9ad0ee', 1.5) for k in range(1, 8)) + ''.join(thin(-44, -58 + k * 11.6, 44, -58 + k * 11.6, '#9ad0ee', 1.5) for k in range(1, 10))
    return b
def _stack(n=3):
    return ''.join(g(rect(-40, -54, 80, 108, PAPER, 3) + thin(-26, -26, 26, -26, '#8fb8d8', 2) + thin(-26, -10, 26, -10, '#8fb8d8', 2), 12 * (k - 1), 8 * (k - 1), 1, 7 * (k - 1)) for k in range(n))
def _pens(cols=(RED, BLUE, GREEN, YEL)):
    return ''.join(g(rect(-8, -62, 16, 100, c, 4) + poly([(-8, 38), (8, 38), (0, 58)], '#f2d6a8') + poly([(-3, 50), (3, 50), (0, 58)], INK), (k - 1.5) * 24, 0, 1, (k - 1.5) * 6) for k, c in enumerate(cols))
def _cards():
    return g(rect(-60, -38, 110, 70, '#fff3b8', 6) + thin(-48, -18, 30, -18, INK, 3) + thin(-48, -2, 30, -2, '#8f8f98', 3) + thin(-48, 14, 0, 14, '#8f8f98', 3), -6, -6, 1, -8) + g(rect(-56, -34, 110, 70, '#d6eefa', 6) + circ(-30, -8, 12, '#fff') + thin(-8, -14, 38, -14, INK, 3) + thin(-8, 2, 38, 2, '#8f8f98', 3), 12, 12, 1, 6)
def _key(): return g(circ(-40, 0, 22, '#d9b23a') + circ(-40, 0, 9, CREAM) + rect(-20, -6, 80, 12, '#d9b23a', 3) + rect(40, 6, 8, 16, '#d9b23a', 1) + rect(26, 6, 8, 12, '#d9b23a', 1), 0, 0, 1, -20)
def _chappal(): return path('M-26,-62 Q-36,-20 -30,40 Q-22,66 0,66 Q24,66 30,40 Q36,-20 26,-62 Q0,-76 -26,-62 Z', '#4aa3df') + path('M-14,-18 Q0,-52 14,-18 Q0,-6 -14,-18 Z', '#f6c744')
def _glove(): return path('M-40,60 L-40,10 Q-52,-10 -40,-18 Q-30,-22 -26,-6 L-26,-40 Q-22,-52 -14,-40 L-12,-6 L-10,-50 Q-4,-60 2,-50 L4,-6 L10,-44 Q16,-52 22,-42 L22,-4 L30,-20 Q40,-24 38,-10 L36,20 Q34,60 10,60 Z', '#e8b4a0')
def _brush(): return g(rect(-70, -5, 100, 10, '#c8935a', 4) + path('M30,-8 L44,-10 Q74,-6 76,0 Q74,6 44,10 L30,8 Z', '#e8593b') + rect(24, -9, 10, 18, STEEL, 2), 0, 0, 1, -20)
def _calc(): return rect(-40, -58, 80, 116, '#4a4f5e', 8) + rect(-32, -50, 64, 24, '#cdeec0', 3) + ''.join(rect(-30 + c * 22, -16 + r * 22, 16, 16, '#e7eaf0', 3) for r in range(4) for c in range(3))
def _toycar(): return rect(-52, -4, 104, 30, RED, 8) + path('M-30,-4 Q-24,-30 -8,-30 L16,-30 Q30,-30 36,-4 Z', '#ffb3a3') + circ(-30, 28, 15, INK) + circ(30, 28, 15, INK) + circ(-30, 28, 6, STEEL) + circ(30, 28, 6, STEEL)
def _ball(): return circ(0, 0, 44, '#e8593b') + path('M-44,0 Q0,-20 44,0', 'none') + path('M-38,-22 Q0,10 38,-22', 'none')
def _stool(): return rect(-44, -30, 88, 18, '#d9a86e', 6) + thin(-34, -12, -44, 50, INK, 7) + thin(34, -12, 44, 50, INK, 7) + thin(-40, 24, 40, 24, INK, 4)
def _carpet(): return el(0, 0, 62, 30, '#c9503a') + el(0, 0, 40, 18, '#e8785a') + el(0, 0, 18, 7, '#f6c744')
def _peg(): return g(rect(-8, -50, 16, 100, '#d9a86e', 5) + thin(0, -50, 0, 6, INK, 3) + thin(-8, 6, 8, 6, INK, 4), 0, 0, 1, 20)
def _star(): return rect(-48, -58, 96, 116, PAPER, 3) + poly([(0, -42), (11, -14), (42, -14), (17, 4), (27, 34), (0, 16), (-27, 34), (-17, 4), (-42, -14), (-11, -14)], '#fff3b8')
def _slip(): return g(rect(-50, -24, 100, 48, '#f6e6b8', 3) + thin(-38, -8, 38, -8, '#8f8f98', 3) + thin(-38, 6, 18, 6, '#8f8f98', 3), 0, 0, 1, -6)
def _script(): return rect(-48, -58, 96, 116, PAPER, 3) + ''.join(f'<path d="M-34,{y} q8,-14 16,0 t16,0 t16,0 t16,0" fill="none" stroke="{INK}" stroke-width="2.5"/>' for y in (-30, -6, 18, 42))
def _scraps(): return ''.join(g(rect(-14, -14, 28, 28, PAPER, 2), x, y, 1, r) for x, y, r in ((-34, -14, 12), (6, 16, -20), (32, -20, 30), (-10, -34, 40)))
kitmod.D.update({'paper': _sheet, 'squared': _grid, 'sheets': _stack, 'pens': _pens, 'cards': _cards, 'key': _key, 'chappal': lambda: g(_chappal(), -24, 0, .8) + g(_chappal(), 28, 0, .8),
                 'glove': _glove, 'brush': _brush, 'calc': _calc, 'toycar': _toycar, 'ball': _ball, 'stool': _stool, 'carpet': _carpet, 'peg': _peg, 'star': _star, 'slip': _slip,
                 'script': _script, 'scraps': _scraps, 'balloons': lambda: g(kitmod.D['balloon'](), -36, 0, .7) + g(kitmod.D['balloon'](), 36, 4, .7) + g(kitmod.D['balloon'](), 0, -14, .7),
                 'coins': lambda: g(kitmod.D['coin']() + g(kitmod.D['coin'](), 22, 16, 1), -6, -4, .6), 'lens2': lambda: ''})
def kit(uid, key, specs): out[f'{uid}__{key}'] = kitmod.kit(specs)
G, MB, PA, VI = 'sci.microorganisms.germs.L4', 'sci.microorganisms.microbes-everywhere.L4', 'sci.microorganisms.parasites.L4', 'sci.microorganisms.viruses.L4'
BN, BH, SS, DM, MO, NL, SP = 'sci.mind.brain-and-nerves.L4', 'sci.mind.brain-habits.L4', 'sci.mind.sense-of-self.L4', 'sci.motion.describing-motion.L4', 'sci.motion.momentum.L4', 'sci.motion.newtons-laws.L4', 'sci.motion.speed.L4'
kit(G, 'flow.p1', ('paper:chart paper', 'pens', 'notebook', 'cards:health cards'))
kit(MB, 'flow.e1', ('squared:squared paper', 'pencil:pencil', 'pencil', 'calc:calculator'))
kit(VI, 'flow.a2', ('sheets:sheets', 'pencil'))
kit(VI, 'flow.a3', ('slip:paper slips', 'paper:sheet', 'pencil'))
kit(BN, 'flow.p1', ('star:star paper', 'mirror', 'books:book', 'pencil', 'phone:timer'))
kit(BH, 'flow.e1', ('sheets:3 sheets', 'pens:4 colours', 'phone:stopwatch', 'ruler', 'script:other script', 'pencil'))
kit(SS, 'flow.e1', ('sheets:sheets', 'pencil', 'ruler', 'tape:paper tape', 'phone:or clock'))
kit(SS, 'flow.a3', ('glove:glove', 'brush:2 brushes', 'books:book'))
kit(SS, 'flow.p1', ('notebook', 'pencil', 'pens:coloured pencils'))
kit(DM, 'flow.e2', ('scraps:paper scraps', 'tape:tape', 'ruler', 'phone:stopwatch', 'paper', 'pencil'))
kit(DM, 'flow.a3', ('key:key', 'string:thread', 'pencil'))
kit(DM, 'flow.a4', ('carpet:rolled carpet', 'chappal:chappals', 'stool:stool'))
kit(MO, 'flow.e2', ('balloons:balloons', 'straw', 'string:thread', 'chair:chairs', 'tape', 'peg:peg', 'coins:coins', 'ruler'))
kit(MO, 'flow.a2', ('ball:soft ball',))
kit(SP, 'flow.a1', ('chappal:chappals', 'ball:toy ball'))
kit(SP, 'flow.a2', ('chappal:chappals',))
kit(SP, 'flow.ch1', ('toycar:toy car', 'ruler', 'tape', 'phone:stopwatch', 'key:key + thread', 'paper', 'pencil'))

# ---------- shared small drawings ----------
def bacterium_rod(x, y, rot=0, s=1, f='#7ab648'):
    return g(el(0, 0, 34, 14, f) + dot(-10, -2, 3, '#3f7a2a') + dot(8, 3, 3, '#3f7a2a'), x, y, s, rot)
def lens(cx, cy, r, inner):
    cid = f'c{cx}{cy}{r}'
    return (f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r - 3}"/></clipPath></defs>'
            + circ(cx, cy, r, '#fffdf6') + f'<g clip-path="url(#{cid})">{inner}</g>' + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" class="o" style="stroke-width:6"/>')
def pot(x, y, w=150, h=110, f=STEEL): return path(f'M{x-w/2},{y} L{x+w/2},{y} L{x+w/2-10},{y+h} L{x-w/2+10},{y+h} Z', f) + el(x, y, w / 2, 14, '#e7eaf0') + rect(x - w / 2 - 22, y + 14, 22, 10, f, 4) + rect(x + w / 2, y + 14, 22, 10, f, 4)
def bowl(x, y, w=120, f='#fffdf6', fill='#fbf3e0'):
    return path(f'M{x-w/2},{y} Q{x-w/2+8},{y+w*.5} {x},{y+w*.5} Q{x+w/2-8},{y+w*.5} {x+w/2},{y} Z', f) + el(x, y, w / 2, 12, fill)
def cloud(x, y, s=1): return g(''.join(circ(dx, dy, r, '#ffffff') for dx, dy, r in ((-30, 4, 20), (0, -8, 28), (32, 4, 22), (6, 10, 22))), x, y, s)

# ---------- microbes everywhere ----------
body = T(400, 50, 'Cutting one millimetre into a thousand', 't')
body += rect(70, 170, 660, 60, '#ffe9a8', 2)
body += ''.join(thin(70 + k * 11, 170, 70 + k * 11, 200 if k % 5 else 215, INK, 1.5) for k in range(0, 61))
body += thin(70, 170, 70, 245, INK, 5) + thin(730, 170, 730, 245, INK, 5) + T(70, 275, '0', 's') + T(730, 275, '1 mm', 's')
body += rect(398, 170, 11, 60, RED, 1) + thin(403, 232, 330, 340) + thin(403, 232, 560, 340)
body += lens(445, 430, 120, rect(300, 330, 300, 200, '#ffd2c8', 0) + bacterium_rod(445, 430, 15, 1.6)) + T(445, 580, '1 micrometre', 't') + T(300, 330, 'one thin slice', 's', 'end')
put(MB, 'term.4', body)

def pebble_scene():
    b = bgr(300, '#9ad0ee') + ground(480, '#c9b17a')
    b += el(240, 420, 150, 70, '#a3a8b4') + path('M105,405 Q150,340 240,345 Q330,340 375,405 Q300,385 240,390 Q170,385 105,405 Z', '#6fbf4a')
    b += ''.join(thin(40 + 80 * k, 330 + 8 * (k % 2), 70 + 80 * k, 330 + 8 * (k % 2), '#ffffff', 3) for k in range(9))
    return b
inner = bgr(0, '#d8f0c0').replace('width="800" height="600"', 'width="800" height="600"') + ''.join(bacterium_rod(560 + dx, 220 + dy, r, 1, '#4a9a3a') for dx, dy, r in ((-70, -50, 20), (-20, -60, -10), (30, -40, 30), (-60, 0, -25), (0, -10, 5), (50, 10, -20), (-40, 50, 15), (20, 60, -5), (70, 50, 25), (-80, 70, 10)))
put(MB, 'term.10', pebble_scene() + lens(570, 230, 150, inner) + thin(300, 350, 440, 300) + T(570, 420, 'biofilm', 't') + T(240, 540, 'a stone in a stream', 's'))

hs = bgr(330, '#c9b17a') + path('M60,360 Q140,300 240,330 L560,330 Q680,300 750,380 L750,600 L60,600 Z', '#8d8a92') + el(400, 400, 230, 60, '#5fc0d6') + el(400, 395, 190, 40, '#8fe0ee')
hs += cloud(330, 280, 1.4) + cloud(430, 220, 1.7) + cloud(520, 290, 1.2)
cell = el(0, 0, 70, 34, '#e8a0b4') + path('M-40,0 q10,-14 20,0 t20,0 t20,0', 'none', 4)
put(MB, 'term.12', hs + lens(640, 160, 100, rect(540, 60, 200, 200, '#f6e0ea', 0) + g(cell, 640, 160, 1.0)) + T(640, 292, 'archaea', 't') + T(300, 570, 'a hot spring pool', 's') + '')

mars = bgr(300, '#4a5a4a') + rect(0, 440, 800, 160, '#6b4a3a', 0) + ''.join(el(x, 440, 40, 12, '#3a2a22') for x in (60, 240, 410, 620))
mars += ''.join(path(f'M{x},440 Q{x+6},{360-h} {x+(k%3-1)*14},{330-h}', 'none', 5, '#3f7a2a') for k, (x, h) in enumerate(((60, 20), (90, 60), (130, 10), (560, 40), (600, 10), (650, 50), (700, 20))))
mars += ''.join(circ(x, y, r, '#cfe8f2') for x, y, r in ((300, 410, 10), (320, 360, 14), (360, 300, 18), (280, 340, 8), (420, 330, 10)))
mars += path('M376,260 Q392,236 376,214 Q360,236 376,260 Z', ORG) + path('M376,254 Q384,240 376,228 Q368,240 376,254 Z', YEL)
mars += lens(620, 160, 100, rect(520, 60, 200, 200, '#e4cdb4', 0) + ''.join(bacterium_rod(620 + dx, 160 + dy, r, .9, '#a98bd6') for dx, dy, r in ((-40, -30, 20), (20, -40, -20), (40, 20, 40), (-30, 30, -10), (0, 0, 70))))
put(MB, 'term.13', mars + T(376, 200, 'methane', 's') + T(620, 292, 'rod-shaped cells in mud', 's') + T(180, 575, 'a marsh', 't'), '#cfe3ee')

def amoeba(x, y, s=1): return g(path('M-60,0 Q-70,-40 -30,-46 Q0,-70 30,-40 Q74,-34 60,0 Q80,30 40,44 Q10,66 -20,46 Q-66,44 -60,0 Z', '#c8e6a8') + circ(-4, -2, 16, '#8fb86a') + dot(-4, -2, 5, '#4a7a2a') + path('M-60,0 Q-90,-10 -84,-30', 'none', 4), x, y, s)
def euglena(x, y, s=1): return g(el(0, 0, 56, 24, '#6fbf4a', -10) + path('M54,-14 Q90,-40 80,-70 Q70,-90 100,-100', 'none', 4) + dot(-30, -6, 4, '#2a6a2a') + dot(-10, 6, 4, '#2a6a2a') + dot(14, -4, 4, '#2a6a2a') + circ(-44, -2, 7, RED), x, y, s)
def diatom(x, y, s=1, boat=False):
    b = ''
    if boat: b += el(0, 0, 70, 24, '#d6f0f5') + thin(-60, 0, 60, 0, INK, 2) + ''.join(thin(k, -18, k, 18, INK, 2) for k in range(-50, 60, 14))
    else: b += circ(0, 0, 58, '#d6f0f5') + circ(0, 0, 44, 'none') + ''.join(thin(0, 0, math.cos(a) * 56, math.sin(a) * 56, INK, 2) for a in [k * math.pi / 12 for k in range(24)]) + circ(0, 0, 12, '#d6f0f5')
    return g(b, x, y, s)
put(MB, 'term.20', bgr(150, '#d9f1f7') + amoeba(150, 300, 1.2) + euglena(400, 330, 1.2) + diatom(660, 300, 1.2) + ''.join(T(x, 470, 'protist', 't') for x in (150, 400, 660)) + T(150, 520, 'flowing body', 's') + T(400, 520, 'whip tail', 's') + T(660, 520, 'glassy shell', 's') + title('Three kinds of single cells'))
put(MB, 'term.23', bgr(0, '#e6f4fa') + diatom(280, 300, 3.2) + circ(630, 330, 120, '#cfeaf5') + diatom(590, 290, .55) + diatom(670, 350, .45, True) + diatom(610, 380, .4) + diatom(560, 360, .35, True) + diatom(680, 280, .3) + T(630, 480, 'a drop of seawater', 's') + T(280, 530, 'a diatom, drawn large', 's'))
put(MB, 'term.30', bgr(260, '#b8dcec') + rect(-20, 420, 840, 200, '#7a5a3a', 0) + path('M-20,330 Q200,310 400,330 Q600,350 820,320 L820,420 L-20,420 Z', '#b6dff0') + path('M20,360 Q200,340 380,360 Q520,376 640,356 L640,376 Q500,396 380,380 Q200,366 20,380 Z', '#38a89a')
    + ''.join(circ(x, y, r, '#eaf8ff') for x, y, r in ((200, 330, 8), (260, 300, 11), (330, 320, 7), (440, 340, 9))) + lens(600, 150, 110, rect(490, 40, 220, 220, '#d8f0ea', 0) + ''.join(circ(480 + 24 * k, 120 + (k % 2) * 6, 12, '#38a89a') for k in range(10)) + ''.join(circ(486 + 24 * k, 180 + (k % 2) * 6, 12, '#38a89a') for k in range(10))) + thin(420, 340, 520, 230)
    + T(600, 290, 'cyanobacteria', 't') + T(250, 460, 'blue-green film', 's') + T(250, 570, 'a still pond edge', 's'))

def protein(x, y, s=1, f='#c78be0'): return g(path('M-40,0 Q-46,-34 -14,-40 Q10,-60 34,-34 Q58,-16 40,14 Q36,44 6,38 Q-20,52 -34,26 Q-48,20 -40,0 Z', f) + path('M-14,-6 Q6,-18 22,0 Q8,18 -14,6', 'none', 4), x, y, s)
dn = dna(60, 740, 300, 40, 50, (0.42, 0.58))
put(MB, 'term.34', title('A gene is one short stretch of DNA') + dn + T(400, 400, 'gene', 't') + thin(400, 380, 400, 345, INK, 4) + curve('M400 255 Q420 200 470 180') + protein(540, 150, 1.0) + T(540, 235, 'protein', 's') + T(130, 400, 'DNA', 't'))

layers = ''.join(rect(260, 60 + 84 * k, 200, 84, c, 0) for k, c in enumerate(('#8fd0f0', '#5fb0e0', '#3a88c8', '#2a64a8', '#1f4684')))
dial_ = circ(110, 220, 70, '#fffdf6') + ''.join(thin(110 + 52 * math.cos(math.radians(a)), 220 + 52 * math.sin(math.radians(a)), 110 + 62 * math.cos(math.radians(a)), 220 + 62 * math.sin(math.radians(a)), INK, 3) for a in range(150, 400, 25)) + thin(110, 220, 150, 168, RED, 6) + dot(110, 220, 7)
floor = rect(0, 480, 800, 120, '#6b5a4a', 0) + el(400, 480, 420, 20, '#8a7664')
cellz = lens(610, 270, 120, rect(490, 150, 240, 240, '#1f4684', 0) + el(610, 270, 40, 20, '#f2c0d0') + dot(600, 268, 4) + dot(620, 274, 4)
             + ''.join(arrow(610 + 100 * math.cos(math.radians(a)), 270 + 100 * math.sin(math.radians(a)), 610 + 56 * math.cos(math.radians(a)), 270 + 56 * math.sin(math.radians(a))) for a in range(0, 360, 45)))
put(MB, 'term.45', bgr(0, '#e6f4fa') + layers + floor + dial_ + T(110, 320, 'depth gauge', 's') + thin(460, 480, 520, 350) + cellz + T(610, 420, 'one tiny cell,', 's') + T(610, 446, 'pressed from all sides', 's') + T(360, 560, 'heavy water above', 's').replace('class="s"', 'class="s" fill="#fff"'))

pat = '<defs><pattern id="ch" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M0,7 L7,0 L14,7 L7,14 Z" fill="none" stroke="#1f2440" stroke-width="1.6"/></pattern></defs>'
beetle = path('M-120,10 Q-120,-90 0,-96 Q120,-90 120,10 Q120,80 0,84 Q-120,80 -120,10 Z', '#a9794a') + path('M-120,10 Q-120,-90 0,-96 Q120,-90 120,10 Q120,80 0,84 Q-120,80 -120,10 Z', 'url(#ch)') + thin(0, -96, 0, 84, INK, 4)
mush = rect(-14, 10, 28, 90, '#f0e6cc', 8) + path('M-130,16 Q-130,-90 0,-92 Q130,-90 130,16 Z', '#f6ecd0') + path('M-130,16 Q-130,-90 0,-92 Q130,-90 130,16 Z', 'url(#ch)')
put(MB, 'term.19', pat + title('The same fine pattern in two living things') + g(beetle, 220, 270) + g(mush, 590, 270) + T(220, 400, 'beetle shell', 's') + T(590, 400, 'mushroom wall', 's')
    + path('M110,430 L110,455 L700,455 L700,430', 'none', 4) + thin(405, 455, 405, 480, INK, 4) + T(405, 530, 'chitin', 't') + T(405, 565, 'a tough material in both', 's'))

def cellrow():
    b = ''
    items = [('round', lambda: circ(0, 0, 30, '#e8a0b4') + dot(-8, -6, 3) + dot(8, 6, 3)),
             ('rod', lambda: el(0, 0, 44, 18, '#7ab648') + dot(-12, 0, 3) + dot(12, 0, 3)),
             ('spiral', lambda: path('M-48,0 q12,-26 24,0 t24,0 t24,0 t24,0', 'none', 10, '#a98bd6')),
             ('whip', lambda: el(0, 0, 34, 20, '#6fbf4a') + path('M30,-6 Q62,-30 54,-56', 'none', 4)),
             ('shell', lambda: circ(0, 0, 32, '#d6f0f5') + ''.join(thin(0, 0, math.cos(a) * 30, math.sin(a) * 30, INK, 1.5) for a in [k * math.pi / 8 for k in range(16)])),
             ('amoeba', lambda: path('M-34,0 Q-40,-22 -16,-26 Q4,-40 22,-22 Q44,-16 34,2 Q40,24 14,26 Q-6,36 -20,22 Q-42,20 -34,0 Z', '#c8e6a8'))]
    for i, (nm, fn) in enumerate(items):
        x = 90 + i * 124
        b += g(fn(), x, 250, 1.0) + rect(x - 48, 330, 96, 34, '#fff3b8', 6) + T(x, 354, nm, 's') + thin(x, 285 if nm != 'whip' else 275, x, 330, INK, 2)
    return b
put(MB, 'term.36', title('Six kinds of cell, each with a name tag') + cellrow() + path('M60,590 Q110,470 220,470 Q330,470 380,590 Z', '#7a5230') + ''.join(dot(110 + 28 * k, 520 + (k % 3) * 18, 4, '#4a3018') for k in range(8)) + T(560, 545, 'a handful of soil holds all of them', 's'))

soil = path('M150,330 Q150,470 300,480 Q450,470 450,330 Z', '#8a6a48') + el(300, 330, 150, 34, '#7a5a38') + ''.join(dot(180 + (k * 37) % 240, 330 + (k * 23) % 20 - 10, 4, '#e8e0a0') for k in range(30))
spoon = g(rect(0, -5, 110, 10, STEEL, 4) + el(-24, 0, 30, 18, STEEL) + ''.join(dot(-30 + 9 * k, -4 + (k % 2) * 7, 3.5, '#e8e0a0') for k in range(5)), 360, 260, 1, 30)
sq = rect(530, 110, 200, 200, '#ffffff', 4) + ''.join(thin(530 + 40 * k, 110, 530 + 40 * k, 310, '#9ad0ee', 2) + thin(530, 110 + 40 * k, 730, 110 + 40 * k, '#9ad0ee', 2) for k in range(1, 5)) + ''.join(dot(550 + (k * 53) % 170, 130 + (k * 71) % 170, 6, '#7a5a38') for k in range(12))
put(MB, 'term.43', title('Counting cells in a handful of soil') + soil + spoon + arrow(430, 250, 520, 220) + sq + T(630, 345, 'counted in one small square', 's') + T(630, 400, 'then multiply up:', 's') + T(630, 450, 'about ... ?', 't') + T(630, 495, 'estimate', 't') + T(300, 530, 'soil full of tiny cells', 's'))

virus = lambda x, y, s=1: g(circ(0, 0, 22, '#e8593b') + ''.join(thin(math.cos(a) * 22, math.sin(a) * 22, math.cos(a) * 34, math.sin(a) * 34, INK, 3) + dot(math.cos(a) * 36, math.sin(a) * 36, 4, INK) for a in [k * math.pi / 5 for k in range(10)]), x, y, s)
em = rect(300, 120, 100, 250, '#7a8294', 10) + rect(330, 80, 40, 44, '#555a6b', 6) + rect(280, 370, 140, 36, '#555a6b', 6) + thin(350, 124, 350, 370, '#9ad0ee', 8) + ''.join(rect(296, 160 + 50 * k, 108, 12, '#555a6b', 3) for k in range(4)) + rect(250, 406, 260, 24, '#b08a5a', 4)
screen = rect(460, 230, 230, 170, '#2a2f45', 14) + rect(472, 242, 206, 146, '#0f1a2a', 8) + virus(575, 315, 2.0) + thin(410, 330, 460, 330, INK, 5)
put(MB, 'term.26', bgr(430, '#e9ddc4') + em + screen + T(575, 455, 'a virus on the screen', 's') + T(350, 60, 'electron beam', 's') + arrow(350, 66, 350, 100) + T(190, 300, 'electron', 's') + T(190, 326, 'microscope', 's'))

dish = el(400, 380, 280, 100, '#d6eefa') + el(400, 350, 260, 86, '#f4e08c') + ''.join(circ(*c, 14, f) for c, f in (((280, 340), '#e8593b'), ((470, 330), '#4aa3df'), ((380, 380), '#7ab648'), ((520, 380), '#a98bd6')))
pins = ''.join(thin(x, y, x, y - 60, INK, 3) + rect(x - 60, y - 96, 120, 36, '#fff3b8', 6) + T(x, y - 70, 'one cell', 's') for x, y in ((280, 340), (470, 330), (380, 380)))
put(MB, 'story.2', title('A colony grows from one invisible cell') + dish + pins + el(700, 520, 70, 22, '#d6eefa') + T(700, 570, 'lid', 's') + T(400, 520, 'jelly dish', 's'))


# ---------- parasites ----------
def copepod():
    b = ''.join(thin(-10, y, -86, y - 30 * sg, INK, 3) for sg, y in ((1, -8), (-1, 8)))
    b += ''.join(thin(-14, 0, -90, k * 24, INK, 3) for k in (-2, 2))
    b += el(0, 0, 70, 34, '#e8c8a0') + el(-60, 0, 34, 26, '#d8b080') + ''.join(thin(-30 + 22 * k, -30, -30 + 22 * k, 30, '#a98a60', 2) for k in range(5))
    b += path('M66,0 L110,-12 L110,12 Z', '#d8b080') + el(130, -34, 24, 12, '#6a8fb0', -25) + el(130, 34, 24, 12, '#6a8fb0', 25) + thin(110, -8, 126, -26, INK, 2) + thin(110, 8, 126, 26, INK, 2)
    b += dot(-76, -8, 5) + thin(-90, -24, -140, -54, INK, 4) + thin(-90, 24, -140, 54, INK, 4)
    return b
worm = path('M-30,10 Q-34,-30 0,-30 Q36,-30 36,2 Q36,30 8,30 Q-14,30 -14,8 Q-14,-10 4,-10 Q18,-10 18,4', 'none', 12, '#fff') + path('M-30,10 Q-34,-30 0,-30 Q36,-30 36,2 Q36,30 8,30 Q-14,30 -14,8 Q-14,-10 4,-10 Q18,-10 18,4', 'none', 7, '#d4577a')
put(PA, 'term.5', bgr(0, '#d9f1f7') + g(copepod(), 280, 360, 1.25) + rect(470, 70, 250, 190, '#ffffff', 16) + g(worm, 595, 165, 1.4) + thin(300, 345, 480, 235, INK, 3) + T(595, 300, 'young stage', 't') + T(595, 330, 'inside her body', 's') + T(300, 535, 'a copepod: a tiny water creature', 's') + T(300, 568, 'with egg sacs', 's'))

fluke = path('M-110,0 Q-70,-50 10,-46 Q90,-40 120,0 Q90,40 10,46 Q-70,50 -110,0 Z', '#d89a7a') + circ(-86, 0, 16, '#b0603e') + circ(-86, 0, 7, '#6a3a22') + circ(-30, 0, 11, '#b0603e') + path('M10,-20 Q50,-10 80,-14', 'none', 3) + path('M10,20 Q50,10 80,14', 'none', 3)
snail = path('M-60,40 Q-70,-10 -20,-30 Q40,-46 60,10 Q66,40 30,40 Z', '#e8d0a0') + path('M-14,-4 Q10,-24 34,2 Q30,26 8,18 Q-2,6 10,2', 'none', 4) + path('M-60,40 Q-86,40 -100,34 Q-84,16 -60,22 Z', '#c0a878') + thin(-100, 34, -112, 8, INK, 4) + dot(-112, 6, 5)
plant = ''.join(path(f'M{x},470 Q{x+10},{400-h} {x+20},{360-h}', 'none', 6, '#3f7a2a') + el(x + 24, 360 - h, 28, 12, '#5fae4a', -20) for x, h in ((640, 20), (680, 50), (720, 0)))
put(PA, 'term.10', bgr(200, '#b8dcec') + ground(470) + plant + g(snail, 540, 430, .9) + g(fluke, 230, 340, 1.3) + T(230, 230, 'liver fluke', 't') + T(230, 262, 'flat, with a sucker at the front', 's') + T(540, 530, 'pond snail', 't'))

mite = ''.join(thin(sx * 40, 10, sx * 98, 60 + k * 14 - 30, INK, 6) + thin(sx * 98, 30 + k * 14, sx * 108, 70 + k * 14, INK, 6) for sx in (-1, 1) for k in range(4)) + el(0, 0, 80, 68, '#d9a46a') + el(0, 56, 36, 24, '#c58a54') + circ(-22, 56, 5, INK) + circ(22, 56, 5, INK) + ''.join(thin(-50 + 20 * k, -40 + (k % 2) * 8, -40 + 20 * k, -10, '#a8743a', 3) for k in range(5))
put(PA, 'term.11', title('A mite: eight legs, soft body') + g(mite, 340, 310, 1.6) + dot(690, 400, 3.5) + thin(690, 450, 690, 410, INK, 3) + T(690, 480, 'real size', 't') + T(690, 512, '(a dot like this)', 's') + T(340, 560, 'drawn very large', 's'))

def icon_foot(): return path('M-24,-50 Q-30,0 -26,40 Q-24,64 0,64 Q22,64 24,40 Q32,-6 24,-34 Q10,-60 -24,-50 Z', '#e8b896') + ''.join(circ(x, y, 6, '#e8b896') for x, y in ((-18, -58), (-6, -62), (6, -62), (18, -56)))
def icon_well(): return rect(-44, -10, 88, 56, '#b8a58a', 6) + el(0, -10, 44, 14, '#6ab0d8') + thin(-44, 14, 44, 14, INK, 2) + thin(-22, -10, -22, -46, INK, 4) + thin(22, -10, 22, -46, INK, 4) + thin(-22, -46, 22, -46, INK, 4)
def icon_specks(): return circ(0, 4, 48, '#d6eefa') + ''.join(dot(x, y, 5, '#f4f0e0') + circ(x, y, 5, 'none') for x, y in ((-18, -10), (10, -18), (20, 8), (-8, 14), (-26, 20), (4, 28)))
def icon_mouth(): return path('M-44,0 Q-20,-28 0,-12 Q20,-28 44,0 Q20,34 0,34 Q-20,34 -44,0 Z', '#e8593b') + thin(-44, 0, 44, 0, INK, 3)
pts = ((400, 150, icon_foot, 'foot'), (640, 300, icon_well, 'well'), (400, 450, icon_specks, 'white specks'), (160, 300, icon_mouth, 'mouth'))
cyc = ground(0, '#e0c28a').replace('class="o"', 'class="o" stroke="none"')
for (x, y, fn, nm) in pts: cyc += g(fn(), x, y, 1.2) + T(x, y + (112 if y < 300 else 106) if nm != 'foot' else y + 112, nm, 's')
cyc += curve('M455 130 Q620 130 650 232') + curve('M700 320 Q700 465 520 470') + curve('M300 470 Q235 480 218 335') + curve('M150 255 Q190 150 320 140')
put(PA, 'story.4', cyc + T(400, 322, 'the circle', 't') + T(400, 352, 'of arrows', 't'))

# ---------- helpful microbes ----------
HM = 'sci.microorganisms.helpful-microbes.L4'
packet = rect(-60, -80, 120, 160, '#f28c28', 6) + rect(-46, -30, 92, 70, PAPER, 4) + T(0, 6, 'yeast', 's') + ''.join(dot(-12 + 8 * k, -52 + (k % 2) * 8, 4, '#e8c98a') for k in range(4))
granules = ''.join(el(x, y, 8, 5, '#e0b868', r) for x, y, r in ((-30, 0, 20), (-8, 10, -30), (14, -6, 40), (34, 8, 0), (-16, -14, 10), (6, 18, 60)))
glass = path('M-60,-100 L60,-100 L48,90 L-48,90 Z', '#d6eefa') + path('M-57,-50 L57,-50 L48,90 L-48,90 Z', '#f6e6b0') + ''.join(circ(x, y, r, '#fffbe8') for x, y, r in ((-20, -66, 9), (14, -74, 12), (-6, -56, 6), (30, -60, 7), (-30, -30, 8), (10, -20, 10), (24, 10, 8), (-14, 20, 9), (0, 50, 7), (-26, 56, 6))) + el(0, -100, 60, 10, '#eef9ff')
sp = g(rect(-4, -4, 110, 8, STEEL, 3) + el(-14, 0, 20, 12, STEEL), 60, -80, 1, -60)
put(HM, 'term.9', rect(30, 70, 340, 440, '#f6efe0', 20) + rect(430, 70, 340, 440, '#e6f4fa', 20) + g(packet, 200, 260, 1.2) + g(granules, 200, 430, 1.0) + T(200, 105, 'dormant', 't') + T(200, 495, 'dry and waiting', 's') + g(glass, 580, 300, 1.4) + g(sp, 580, 300, 1.4) + T(600, 105, 'awake', 't') + T(600, 495, 'warm water and sugar', 's') + title('')[0:0])

batter_flat = pot(400, 300, 200, 150) + el(400, 312, 92, 10, '#fbf3e0') + rect(60, 420, 680, 40, '#b8b8c4', 0)
put(HM, 'story.2', bgr(0, '#dbe7f2') + rect(0, 440, 800, 160, '#b8b8c4', 0) + thin(0, 440, 800, 440, INK, 4)
    + pot(400, 290, 220, 150) + el(400, 302, 100, 11, '#fbf3e0') + T(400, 540, 'flat, smooth batter on a cold counter', 's') + T(400, 580, 'nothing has changed since last night', 's') + title('Cold kitchen, still batter'))
steam = ''.join(path(f'M{x},{y} q-14,-22 0,-44 q14,-22 0,-44', 'none', 4, '#d6e4ee') for x, y in ((470, 360), (520, 360), (570, 360)))
idli = ''.join(g(el(0, 0, 40, 26, '#fffdf2') + path('M-24,-6 Q0,-24 24,-6', 'none', 2), x, y) for x, y in ((520, 440), (600, 440), (560, 410)))
put(HM, 'story.4', bgr(0, '#fdf1dc') + rect(0, 470, 800, 130, '#c8935a', 0) + pot(220, 270, 220, 170) + path('M110,270 Q110,196 220,184 Q330,196 330,270 Z', '#fbf3e0') + ''.join(circ(x, y, r, '#fff') for x, y, r in ((170, 226, 8), (210, 214, 10), (250, 224, 7), (280, 244, 9), (190, 248, 7), (230, 244, 6))) + T(220, 500, 'batter risen to the top', 's') + T(220, 535, 'full of tiny bubbles', 's')
    + el(560, 470, 130, 28, STEEL) + idli.replace('440', '452') + steam + T(560, 545, 'hot idli', 't') + title('A warm night, and it rose'))

spoon_curd = g(rect(-6, -6, 120, 12, STEEL, 4) + el(-24, 0, 34, 22, STEEL) + el(-24, -5, 28, 13, '#fff8e8') + circ(-24, 30, 6, '#fff8e8'), 0, 0, 1, 0)
big = bowl(170, 330, 220, '#fffdf6', '#fbf3e0')
earlier = ''.join(g(bowl(0, 0, 100 - 12 * k, '#e8d8c0', '#f3ead8'), 380 + 95 * k, 420 + 6 * k) for k in range(3))
firstpot = path('M630,400 Q600,440 630,500 Q700,530 770,500 Q790,440 760,400 Z', '#c4673a') + el(695, 400, 66, 12, '#e0a070')
mag = lens(520, 150, 100, rect(420, 50, 200, 200, '#fff8e8', 0) + ''.join(bacterium_rod(520 + dx, 150 + dy, r, .9, '#7ab648') for dx, dy, r in ((-36, -24, 20), (26, -42, -30), (42, 18, 50), (-18, 36, -10), (0, -4, 80))))
put(HM, 'roots.0', bgr(0, '#fdf1dc') + g(spoon_curd, 90, 200, 1.2) + big + dashed([(300, 380), (400, 420), (560, 440), (640, 450)], '#9a8a6a', 4)
    + earlier + firstpot + T(170, 400, 'today', 's') + T(430, 540, 'earlier bowls, earlier kitchens', 's') + T(695, 575, 'the first pot', 's') + mag + T(520, 280, 'curd bacteria, drawn large', 's'))

# ---------- viruses ----------
def spike_virus(x, y, s=1, f='#e8593b'):
    return g(circ(0, 0, 40, f) + ''.join(thin(math.cos(a) * 40, math.sin(a) * 40, math.cos(a) * 58, math.sin(a) * 58, INK, 4) + dot(math.cos(a) * 62, math.sin(a) * 62, 6, INK) for a in [k * math.pi / 6 for k in range(12)]) + path('M-20,-4 q10,-14 20,0 t20,0', 'none', 4), x, y, s)
page = rect(60, 100, 300, 400, PAPER, 6) + ''.join(thin(90, 250 + 36 * k, 330, 250 + 36 * k, '#8fb8d8', 3) + circ(100, 238 + 36 * k, 5, '#e8593b') for k in range(1, 7)) + g(dna(120, 300, 160, 20, 20), 0, 0, 1) + T(210, 230, 'steps', 's')
kad = path('M470,360 Q470,470 600,480 Q730,470 730,360 Z', '#6a6f7e') + el(600, 360, 130, 24, '#4a4f5e') + rect(430, 345, 40, 14, '#4a4f5e', 6) + rect(730, 345, 40, 14, '#4a4f5e', 6) + rect(470, 490, 260, 40, '#4a4f5e', 8) + path('M560,250 Q560,330 600,350', 'none', 8, '#c9ced8') + el(560, 240, 24, 14, '#c9ced8') + ''.join(path(f'M{x},330 q-12,-20 0,-40 q12,-20 0,-40', 'none', 4, '#d6e4ee') for x in (620, 660, 700))
put(VI, 'term.6', bgr(0, '#fdf1dc') + page + kad + T(210, 548, 'the recipe: instructions', 's') + T(600, 565, 'the kadai: where it is made', 's') + arrow(370, 300, 450, 380))

dnaL = dna(380, 760, 430, 34, 40)
put(VI, 'term.43', title('A retrovirus writes its instructions into DNA') + spike_virus(140, 220, 1.5) + dna(380, 760, 430, 34, 40, (0.2, 0.4))
    + path('M200,220 Q290,200 350,300 Q400,360 480,420', 'none', 14, INK) + path('M200,220 Q290,200 350,300 Q400,360 480,420', 'none', 8, '#f6c744')
    + T(140, 330, 'retrovirus', 't') + T(570, 520, 'DNA', 't') + T(360, 150, 'a thin strip of its', 's') + T(360, 176, 'instructions, glowing', 's') + T(640, 350, 'a new stretch goes in', 's'))

# ---------- brain and nerves ----------
tooth = path('M-60,-80 Q-80,-20 -40,10 Q-40,70 -24,100 Q-12,70 0,40 Q12,70 24,100 Q40,70 40,10 Q80,-20 60,-80 Q30,-100 0,-80 Q-30,-100 -60,-80 Z', '#fffdf6') + path('M0,-30 Q0,30 0,60', 'none', 8, '#f2c14e') 
nerve = path('M0,60 Q10,140 60,160 Q110,176 150,140', 'none', 10, '#f2c14e')
tray = rect(40, 340, 330, 200, '#e8f0f6', 10) + rect(60, 360, 290, 160, '#ffffff', 6)
syr = g(rect(-70, -10, 100, 20, '#e7eaf0', 4) + rect(30, -4, 50, 8, STEEL, 2) + rect(-86, -16, 8, 32, STEEL, 2) + rect(-70, -4, 50, 8, '#f6c744', 0), 130, 410, 1, -8)
mir = g(rect(-60, -3, 70, 6, STEEL, 3) + circ(24, 0, 20, '#d6eefa'), 120, 470, 1, 8)
tl = g(rect(-60, -4, 110, 8, STEEL, 3) + path('M50,-4 Q70,-4 70,-16', 'none', 6, STEEL), 270, 420, 1, 12)
cot = ''.join(circ(250 + 18 * k, 500, 14, '#fffdf6') for k in range(3))
put(BN, 'term.38', title('A dentist tray, and a tooth with its nerve') + tray + syr + mir + tl + cot + T(205, 575, 'syringe, mirror, steel tool, cotton', 's') + g(tooth, 570, 200, 1.0) + g(nerve, 570, 200, 1.0) + T(700, 190, 'tooth', 's') + T(640, 400, 'nerve running up', 's') + T(640, 428, 'towards the jaw', 's'))

hd = path('M-90,40 Q-96,-80 0,-100 Q96,-80 90,40 Q90,80 40,90 L-40,90 Q-90,80 -90,40 Z', '#f1d5b8')
cap = path('M-96,10 Q-100,-84 0,-106 Q100,-84 96,10 Q0,-30 -96,10 Z', '#4aa3df') + ''.join(circ(x, y, 10, '#fffdf6') for x, y in ((-70, -10), (-40, -50), (0, -70), (40, -50), (70, -10), (0, -30), (-30, -12), (30, -12)))
wires = ''.join(path(f'M{x},{y} Q{x*0.5+200},{y-60} 330,120', 'none', 3) for x, y in ((-70, -10), (0, -70), (70, -10)))
scr = rect(470, 130, 260, 200, '#2a2f45', 14) + rect(484, 144, 232, 172, '#0f1a2a', 8) + ''.join(f'<polyline fill="none" stroke="{c}" stroke-width="3" points="' + ' '.join(f'{490 + 7 * i},{y0 + 10 * math.sin(i * f + ph)}' for i in range(32)) + '"/>' for y0, f, ph, c in ((175, .9, 0, '#7be0a0'), (215, 1.4, 1, '#9ad0ee'), (255, .6, 2, '#f6c744'), (295, 1.9, 3, '#f4a6b8')))
put(BN, 'term.39', bgr(0, '#e9f3fa') + g(hd + cap, 190, 340, 1.5) + path('M120,300 Q300,60 470,200', 'none', 4) + path('M190,262 Q330,90 470,230', 'none', 4) + path('M260,300 Q360,130 470,260', 'none', 4) + scr + T(600, 380, 'EEG', 't') + T(600, 412, 'wavy lines from the brain', 's') + T(190, 560, 'a cap of small discs on the head', 's'))

track = rect(60, 420, 680, 50, '#c9702a', 4) + ''.join(thin(60 + 68 * k, 420, 60 + 68 * k, 470, '#fff', 3) for k in range(1, 10)) + T(60, 500, '0', 's') + T(740, 500, '100 m', 's')
fibre = path('M60,200 Q400,150 740,200', 'none', 14, INK) + path('M60,200 Q400,150 740,200', 'none', 8, '#f2c14e') 
put(BN, 'term.45', title('A nerve signal: about 100 metres each second') + fibre + circ(400, 176, 18, '#e8593b') + arrow(440, 176, 540, 188) + T(400, 130, 'pulse', 's') + T(400, 262, 'a long nerve fibre', 's') + track + T(400, 560, 'a 100 metre track', 's') + T(400, 345, 'about 100 m each second', 't'))

slime = g(path('M-120,30 Q-110,-30 -40,-24 Q10,-44 70,-20 Q130,-10 120,30 Q60,50 0,40 Q-70,50 -120,30 Z', '#f6d84a') + ''.join(thin(-90 + 30 * k, 10, -60 + 30 * k, -14, '#d9a82a', 3) for k in range(6)), 0, 0)
octo = path('M-50,10 Q-60,-50 0,-56 Q60,-50 50,10 Q60,50 30,60 Q40,40 20,34 Q10,60 0,50 Q-10,60 -20,34 Q-40,40 -30,60 Q-60,50 -50,10 Z', '#d0623c') + circ(-16, -10, 9, '#fff') + circ(16, -10, 9, '#fff') + dot(-16, -10, 4) + dot(16, -10, 4)
banyan = rect(-14, -10, 28, 90, '#8b5a2b', 4) + ''.join(thin(x, -10, x, 90, '#8b5a2b', 6) for x in (-70, -40, 40, 70)) + ''.join(thin(x, -50, x, 40, '#8b5a2b', 5) for x in (-70, -40, 40, 70)) + circ(0, -60, 70, '#4f9a3a') + circ(-60, -30, 44, '#4f9a3a') + circ(60, -30, 44, '#4f9a3a')
put(BN, 'term.52', bgr(0, '#bfe3f5') + sun(400, 70, 30) + ground(380, '#c9b17a') + el(400, 410, 130, 40, '#9ad0ee') + rect(60, 360, 240, 36, '#8b6a4a', 12) + g(slime, 180, 345, .9) + g(octo, 400, 400, 1.0) + g(banyan, 640, 340, 1.1) + T(180, 450, 'slime mould', 't') + T(400, 500, 'octopus', 't') + T(640, 450, 'banyan tree', 't') + T(400, 570, 'three living beings, each finds its way', 's'))

# ---------- sense of self ----------
def lipid(x, y, up=True):
    d = 1 if up else -1
    return circ(x, y, 14, '#f6c744') + thin(x - 5, y + 14 * d, x - 5, y + 40 * d, INK, 3) + thin(x + 5, y + 14 * d, x + 5, y + 40 * d, INK, 3)
put(SS, 'term.4', bgr(0, '#e6f4fa') + title('A cell membrane, cut open') + ''.join(lipid(120 + 40 * k, 230) + lipid(120 + 40 * k, 310, False) for k in range(16) if k not in (7, 8, 9, 10)) + path('M330,160 Q300,260 330,360 L490,360 Q520,260 490,160 Z', '#a98bd6') + el(410, 260, 26, 78, '#e6f4fa') + T(410, 120, 'protein with a channel', 's') + T(150, 440, 'membrane: two rows of fatty heads and tails', 's', 'start') + T(150, 480, 'the channel works like a door', 's', 'start'))

mito = el(0, 0, 80, 50, '#f2a070') + el(0, 0, 66, 36, '#fbd0b0') + ''.join(path(f'M{x},-34 Q{x+10},-10 {x},0 Q{x-10},10 {x},34', 'none', 4) for x in (-40, -14, 14, 40)) + path('M-8,-6 a8,8 0 1 0 16,0 a8,8 0 1 0 -16,0', 'none', 3)
cellbig = el(300, 280, 250, 200, '#e6f4d4') + circ(210, 230, 40, '#c8a0d8') + dot(210, 230, 10, '#7a4a9a')
put(SS, 'term.19', bgr(0, '#fdf1dc') + cellbig + g(mito, 330, 310, 1.2) + T(330, 410, 'mitochondrion', 's') + bacterium_rod(660, 280, 20, 1.4) + arrow(520, 290, 590, 285) + T(660, 340, 'a free bacterium', 's') + T(300, 520, 'a cell with a small bean-shaped part inside', 's') + T(300, 560, 'with its own small loop of DNA', 's'))

def ant_small(x, y, s=1, rot=0):
    return g(el(18, 0, 12, 8, '#6b4a3a') + el(0, 0, 8, 6, '#6b4a3a') + el(-15, 0, 8, 7, '#6b4a3a') + thin(-4, 0, -4, 12, INK, 2) + thin(2, 0, 6, 12, INK, 2) + thin(-4, 0, -6, -12, INK, 2) + thin(2, 0, 6, -12, INK, 2), x, y, s, rot)
segs = ((160, 300, 80, 62), (310, 300, 85, 56), (520, 300, 150, 105))
legs = ''.join(thin(x, 300 + sg * 50, x + d, 300 + sg * 125, '#d8c4a0', 8) for x, d in ((270, -30), (310, 0), (350, 30)) for sg in (-1, 1)) + ''.join(thin(100, 270 + 60 * k, 50, 240 + 120 * k, '#d8c4a0', 8) for k in (0, 1))
inside = ''.join(ant_small(x, y, 1.0, r) for x, y, r in ((130, 290, 10), (170, 320, -20), (150, 270, 30), (290, 300, 0), (330, 310, 15), (310, 275, -10), (440, 280, 20), (500, 330, 0), (560, 270, 35), (600, 320, -15), (480, 380, 10), (540, 360, 25), (620, 380, 0), (470, 240, -20), (650, 290, 5)))
put(SS, 'term.32', bgr(0, '#fdf1dc') + title('A colony, seen as one body') + legs + ''.join(el(x, y, rx, ry, '#f3e4cc') for x, y, rx, ry in segs) + inside + T(400, 500, 'colony as one', 't') + T(400, 545, 'many ants, each alive, working together like one body', 's'))

# ---------- shared motion pieces ----------
def cart(x, y, s=1, f=RED):
    return g(rect(-50, -22, 100, 30, f, 6) + circ(-30, 14, 12, INK) + circ(30, 14, 12, INK) + circ(-30, 14, 4, STEEL) + circ(30, 14, 4, STEEL), x, y, s)
def bus(x, y, s=1, f='#f6c744', side=True):
    b = rect(-110, -50, 220, 90, f, 14) + ''.join(rect(-92 + 46 * k, -36, 36, 30, '#bfe3f5', 4) for k in range(4)) + circ(-62, 42, 17, INK) + circ(62, 42, 17, INK) + circ(-62, 42, 6, STEEL) + circ(62, 42, 6, STEEL)
    return g(b, x, y, s)
def bus_top(x, y, s=1, rot=0, f='#f6c744'):
    return g(rect(-60, -26, 120, 52, f, 12) + rect(30, -20, 24, 40, '#bfe3f5', 4) + ''.join(rect(-50 + 26 * k, -20, 20, 40, '#fff3b8', 3) for k in range(3)), x, y, s, rot)
def road(y, h=90): return rect(-10, y, 820, h, '#6a6f7e', 0) + ''.join(thin(20 + 90 * k, y + h / 2, 70 + 90 * k, y + h / 2, '#fff', 4) for k in range(9))
def water_bottle(x, y, full=True, s=1):
    b = rect(-18, -70, 36, 16, '#3a5a8c', 4) + path('M-22,-54 L22,-54 L34,-30 L34,60 L-34,60 L-34,-30 Z', '#d6eefa')
    if full: b += path('M-34,-40 L34,-40 L34,60 L-34,60 Z', '#7cc4ee')
    return g(b, x, y, s)
def earth(x, y, r): return circ(x, y, r, '#4aa3df') + path(f'M{x-r*.6},{y-r*.3} Q{x-r*.2},{y-r*.8} {x+r*.2},{y-r*.4} Q{x+r*.1},{y+r*.1} {x-r*.4},{y+r*.2} Z', '#7ab648') + path(f'M{x+r*.3},{y+r*.2} Q{x+r*.8},{y+r*.1} {x+r*.6},{y+r*.6} Q{x+r*.3},{y+r*.7} {x+r*.3},{y+r*.2} Z', '#7ab648')
def moon(x, y, r): return circ(x, y, r, '#cfcfd6') + circ(x - r * .3, y - r * .2, r * .18, '#a8a8b2') + circ(x + r * .35, y + r * .3, r * .22, '#a8a8b2')
def eminus(x, y, r=14): return circ(x, y, r, '#4aa3df') + T(x, y + 7, '-', 's').replace('class="s"', 'class="s" style="stroke-width:0"')
def pplus(x, y, r=16): return circ(x, y, r, '#e8593b') + T(x, y + 7, '+', 's').replace('class="s"', 'class="s" style="stroke-width:0"')

# ---------- describing motion ----------
room = rect(100, 100, 600, 400, '#f2e2c0', 4) + rect(94, 250, 14, 100, '#8b5a2b', 2) + circ(101, 300, 14, RED) + circ(560, 380, 24, '#4aa3df') + dashed([(112, 300), (540, 378)], INK, 4)
put(DM, 'term.2', bgr(0, '#e6f4fa') + room + T(130, 230, 'door', 's', 'start') + T(130, 392, 'reference point', 's', 'start') + T(340, 310, '2 metres', 't') + T(560, 430, 'ball', 's') + title('A room, seen from above'))
feet = ''.join(g(path('M-8,-14 Q-10,4 -6,14 Q0,18 6,14 Q10,0 6,-14 Q0,-18 -8,-14 Z', '#a9794a', 3), 70 + 198 * k, 335 + (16 if k % 2 else -16), 1.6) for k in range(0, 4))
put(DM, 'term.9', bgr(260, '#e0c28a') + title('Steps of about 1.5 metres') + rect(60, 400, 680, 26, '#f6e9a8', 3) + ''.join(thin(70 + 132 * k, 400, 70 + 132 * k, 426, INK, 3) + T(70 + 132 * k, 462, str(k), 's') for k in range(6)) + feet + T(400, 520, 'metres along the tape', 's') + T(400, 575, 'about 1.5 m each second', 't'))
def cycle(x, y, s=1):
    b = circ(-60, 30, 38, 'none') + circ(70, 30, 38, 'none') + circ(-60, 30, 5, INK) + circ(70, 30, 5, INK) + line([(-60, 30), (-10, -30), (50, -30), (70, 30)], 5) + line([(-60, 30), (10, 30), (-10, -30)], 5) + line([(10, 30), (50, -30)], 5) + line([(40, -30), (50, -52), (70, -52)], 5) + line([(-14, -42), (-4, -42)], 7)
    return g(b, x, y, s)
cols = ''
for k in range(4):
    x = 120 + k * 190
    cols += cycle(x, 300, .65) + T(x, 470, f'{k} s', 't') + T(x, 510, f'{2 * k} m/s', 's')
    if k: cols += arrow(x - 50, 190, x - 50 + 30 * k + 10, 190)
put(DM, 'expl.8', bgr(0, '#e6f4fa') + title('Speed grows by the same amount each second') + ground(380, '#c9b17a') + cols + T(400, 570, 'each arrow is a bit longer than the one before', 's'))

# train on bridge at night
train = ''.join(rect(40 + 170 * k, 270, 160, 70, '#4a5a8c', 8) + ''.join(rect(54 + 170 * k + 48 * j, 284, 34, 26, '#ffe68a', 3) for j in range(3)) for k in range(4)) + ''.join(thin(200 + 170 * k, 305, 210 + 170 * k, 305, INK, 6) for k in range(3))
bridge = rect(0, 345, 800, 14, '#555a6b', 0) + ''.join(thin(40 * k, 345, 40 * k + 40, 410, '#555a6b', 5) + thin(40 * k + 40, 345, 40 * k + 80, 410, '#555a6b', 5) for k in range(0, 20, 2)) + rect(0, 408, 800, 10, '#555a6b', 0) + ''.join(thin(100 + 200 * k, 360, 100 + 200 * k, 440, '#555a6b', 12) for k in range(4))
river = rect(0, 440, 800, 160, '#1f3a6a', 0) + ''.join(thin(300 + 40 * k, 470 + 20 * (k % 3), 340 + 40 * k, 470 + 20 * (k % 3), '#f2eec8', 3) for k in range(-4, 8)) + circ(640, 500, 20, '#f2eec8')
stars_ = ''.join(dot(x, y, 3, '#fff') for x, y in ((60, 40), (150, 110), (260, 60), (420, 30), (520, 120), (650, 50), (740, 140), (350, 150)))
put(DM, 'story.3', bgr(0, '#1b2444') + stars_ + circ(680, 90, 38, '#f2eec8') + circ(662, 80, 38, '#1b2444') + river + bridge + train + T(400, 575, 'a night train on a long river bridge', 's').replace('class="s"', 'class="s" fill="#fff6e0"'))

# ---------- momentum ----------
cb = rect(130, 60, 540, 480, '#e8c98a', 14) + rect(160, 90, 480, 420, '#f6e4b0', 6) + ''.join(circ(x, y, 22, c) for x, y, c in ((600, 120, '#555a6b'), (200, 120, '#555a6b'), (600, 480, '#555a6b'), (200, 480, '#555a6b')))
coins_ = ''.join(circ(x, y, 17, c) for x, y, c in ((470, 300, '#fffdf6'), (500, 270, '#2a2f45'), (500, 330, '#2a2f45'), (530, 300, '#fffdf6'), (530, 240, '#fffdf6'), (530, 360, '#2a2f45'), (560, 300, '#2a2f45'))) 
put(MO, 'term.11', bgr(0, '#fdf1dc') + cb + coins_ + circ(330, 300, 22, '#e8593b') + circ(330, 300, 12, 'none') + arrow(200, 300, 300, 300) + '<polygon points="418,286 432,270 432,286 448,276 440,300 452,310 436,312 436,328 424,314 410,322 414,304 400,298" fill="#f6c744" class="o" style="stroke-width:3"/>' + T(330, 360, 'striker', 's') + T(520, 420, 'coins in a cluster', 's'))

put(MO, 'term.26', bgr(0, '#fdf1dc') + title('A speck, and what it is made of') + el(130, 300, 70, 36, '#e8b896') + circ(150, 266, 5, '#4a3a2a') + T(130, 370, 'fingertip', 's') + T(150, 238, 'speck', 's') + arrow(230, 290, 330, 290) + lens(570, 300, 190, ''.join(dot(570 + 150 * math.cos(k * 2.4) * math.sqrt(k / 140), 300 + 150 * math.sin(k * 2.4) * math.sqrt(k / 140), 6, '#7a5a3a') for k in range(140))) + T(570, 530, 'particles: a huge crowd', 's'))

copper = circ(130, 300, 70, '#c97a3a') + circ(130, 300, 54, '#d99a5a')
atoms_ = ''.join(circ(470 + 40 * c + (20 if r % 2 else 0), 190 + 36 * r, 18, '#d98a4a') for r in range(7) for c in range(6))
put(MO, 'term.27', bgr(0, '#fdf1dc') + title('A coin is made of atoms packed in rows') + copper + T(130, 400, 'coin', 't') + arrow(220, 300, 330, 300) + lens(580, 300, 200, atoms_) + T(580, 540, 'atoms', 't'))

def atom_big(x, y, r=110):
    return circ(x, y, r, '#cfe6f6') + circ(x, y, r * .6, '#b0d4ee') + circ(x, y, 10, '#e8593b')
put(MO, 'term.28', bgr(0, '#fdf1dc') + title('An atom, and electrons in a wire') + atom_big(210, 300) + dot(210 + 90, 300, 0) + eminus(300, 220) + T(300, 190, 'electron', 's') + T(210, 460, 'atom', 't')
    + rect(430, 280, 330, 40, '#c97a3a', 12) + ''.join(eminus(470 + 55 * k, 300, 13) + arrow(480 + 55 * k, 336, 510 + 55 * k, 336) for k in range(5)) + T(595, 400, 'electrons moving along a wire', 's'))
put(MO, 'term.29', bgr(0, '#fdf1dc') + title('A hydrogen atom, the simplest') + circ(400, 310, 150, '#e6f2fa') + pplus(400, 310, 22) + eminus(520, 220, 16) + T(400, 370, 'proton', 's') + T(520, 188, 'electron', 's') + T(400, 520, 'one proton, one electron', 't'))

put(MO, 'term.33', bgr(0, '#fdf1dc') + title('Same, mirrored') + ground(420, '#e0c28a') + circ(220, 380, 36, '#e8593b') + arrow(120, 330, 190, 330) + circ(580, 380, 36, '#e8593b') + arrow(680, 330, 610, 330) + thin(400, 90, 400, 520, '#4aa3df', 8) + T(400, 560, 'mirror line', 's') + T(220, 480, 'rolling right', 's') + T(580, 480, 'rolling left', 's'))

barge = path('M80,380 L720,380 L690,430 L110,430 Z', '#2a2f45') + ''.join(rect(130 + 58 * k, 325, 50, 55, '#e6d2a0', 6) for k in range(10)) + thin(130, 358, 680, 358, '#c9a860', 4)
canoe = path('M520,500 Q600,540 720,496 Q660,520 600,520 Q540,520 520,500 Z', '#8b5a2b') + path('M520,500 L720,496', 'none', 4)
palm = lambda x, h: thin(x, 380, x + 6, 380 - h, '#8b5a2b', 12) + ''.join(el(x + 6 + 46 * math.cos(a), 380 - h + 22 * math.sin(a), 46, 8, '#3f9a3a', math.degrees(a) * .7) for a in (-2.6, -1.8, -1.2, -.5, 0.3, 2.8))
put(MO, 'term.37', bgr(0, '#fff1c9') + rect(0, 380, 800, 220, '#6ec0c8', 0) + palm(50, 190) + palm(760, 220) + barge + canoe + T(400, 580, 'a long black barge of rice sacks, with a small canoe beside it', 's'))

# momentum: plant, cosmic rays, cobalt, canoe
tower = path('M520,550 L550,230 L690,230 L720,550 Z', '#d9d1c4') + el(620, 230, 70, 14, '#c9c1b4') + ''.join(path(f'M{x},200 q-18,-30 0,-60 q18,-30 0,-60', 'none', 8, '#ffffff') for x in (590, 640, 690)) 
put(MO, 'term.40', bgr(0, '#dbeef8') + ground(550, '#a8c870') + path('M80,550 L80,420 Q80,300 220,280 Q360,300 360,420 L360,550 Z', '#e6e0d2') + circ(220, 400, 50, '#f6efe0') + rect(360, 470, 160, 24, '#9aa0ab', 6) + tower + thin(40, 550, 40, 300, INK, 8) + thin(10, 330, 70, 330, INK, 6) + T(220, 590, 'containment building', 's') + T(620, 590, 'cooling tower', 's') + T(220, 220, 'a pipe leaves it', 's') + arrow(300, 230, 420, 400) + T(620, 120, 'steam', 's') + T(95, 270, 'power line', 's', 'start'))

shower = ''.join(dot(60 + 80 * k + 16 * j, 215 + 28 * j, 4, '#e8593b') for k in range(7) for j in (-1, 0, 1, 2))
ray = lambda x: thin(x, 20, x + 40, 160, '#fff6e0', 5) + poly([(x + 40, 172), (x + 28, 150), (x + 52, 152)], '#fff6e0')
put(MO, 'term.41', bgr(0, '#10183a') + rect(0, 170, 800, 170, '#bfe3f5', 0) + rect(0, 170, 800, 40, '#8fd0f0', 0) + ''.join(ray(40 + 80 * k) for k in range(7)) + shower
    + T(660, 150, 'cosmic rays', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#10183a"') + T(740, 200, 'top of the air', 's', 'end') + circ(400, 900, 580, '#4aa3df') + T(400, 440, 'rays hit the top of the air', 't') + T(400, 485, 'and make showers of smaller particles', 's'))
sil = poly([(120, 420), (150, 330), (210, 290), (290, 310), (330, 380), (300, 430), (200, 445)], '#d5dae4') + poly([(150, 330), (210, 290), (290, 310), (230, 340)], '#f0f3f8') + path('M170,360 q20,-18 44,-14', 'none', 4, '#ffffff')
put(MO, 'term.42', bgr(0, '#fdf1dc') + rect(0, 440, 800, 160, '#c9a070', 0) + sil + ''.join(circ(x, y, 5, '#9aa0ab') for x, y in ((360, 330), (400, 290), (440, 340), (380, 380), (430, 250))) + path('M470,440 Q470,550 600,555 Q730,550 730,440 Z', '#2f5fb8') + el(600, 440, 130, 20, '#2a4a98') + ''.join(thin(500 + 40 * k, 452, 510 + 40 * k, 535, '#7aa0e0', 3) for k in range(5)) + T(220, 490, 'a silvery lump', 's') + T(600, 585, 'cobalt-blue pottery bowl', 's') + title('Cobalt: a silvery metal, and a blue bowl'))
put(MO, 'story.4', bgr(0, '#e6f4fa') + rect(0, 380, 800, 220, '#7cc4ee', 0) + rect(660, 340, 140, 260, '#a8c870', 0) + path('M90,450 Q190,500 340,440 Q250,470 170,466 Z', '#8b5a2b') + path('M340,445 L650,390', 'none', 4, '#ffffff') + path('M340,445 L650,510', 'none', 4, '#ffffff') + ''.join(path(f'M{400 + 50 * k},{438 - 10 * k - 8 * k} Q{420 + 50 * k},{446} {400 + 50 * k},{454 + 10 * k + 8 * k}', 'none', 4, '#ffffff') for k in range(0, 5)) + ''.join(el(x, y, 34, 11, '#5fae4a') + el(x + 16, y - 9, 24, 9, '#7ac86a') for x, y in ((470, 420), (560, 540), (180, 540))) + g(el(0, 0, 16, 10, '#4f9a3a') + thin(8, 4, 28, 20, INK, 4) + thin(-8, 4, -26, 18, INK, 4) + circ(14, -6, 5, '#4f9a3a'), 700, 290, 1.2, -25) + T(400, 575, 'ripples reaching the bank', 't') + title('A still canoe, ripples spreading'))

# ---------- Newton's laws ----------
def tbl(y=470, f='#c8935a'): return rect(0, y, 800, 600 - y, f, 0) + thin(0, y, 800, y, INK, 4)
def barr(x1, y1, x2, y2, col=INK, w=14):
    a = math.atan2(y2 - y1, x2 - x1); L = 26
    hx, hy = x2 - L * math.cos(a), y2 - L * math.sin(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{hx}" y2="{hy}" stroke="{col}" stroke-width="{w}" stroke-linecap="butt"/>'
            f'<polygon points="{x2},{y2} {hx - 16 * math.sin(a)},{hy + 16 * math.cos(a)} {hx + 16 * math.sin(a)},{hy - 16 * math.cos(a)}" fill="{col}"/>')
put(NL, 'term.1', bgr(0, '#fdf1dc') + tbl() + g(water_bottle(0, 0, False, 1.6), 250, 360) + g(water_bottle(0, 0, True, 1.6), 550, 360) + T(250, 540, 'less mass', 't') + T(550, 540, 'more mass', 't') + T(250, 200, 'empty bottle', 's') + T(550, 200, 'full of water', 's') + title('Two bottles on a kitchen counter'))
put(NL, 'term.2', bgr(0, '#10183a') + earth(190, 430, 130) + moon(620, 430, 70) + g(water_bottle(0, 0, True, 1.2), 190, 190) + g(water_bottle(0, 0, True, 1.2), 620, 190) + barr(150, 250, 150, 330, '#e8593b', 12) + barr(580, 250, 580, 290, '#e8593b', 12) + T(190, 60, 'on the Earth', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#10183a"') + T(620, 60, 'on the Moon', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#10183a"') + T(190, 105, 'long arrow: strong pull', 's') + T(620, 105, 'short arrow: weak pull', 's') + T(400, 580, 'same mass', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#10183a"'))
put(NL, 'term.3', bgr(0, '#fdf1dc') + tbl(480) + thin(400, 200, 400, 440, INK, 8) + rect(340, 440, 120, 40, '#8f8f98', 6) + thin(200, 240, 600, 240, INK, 8) + circ(400, 236, 12, '#f6c744') + thin(240, 240, 240, 290, INK, 3) + thin(560, 240, 560, 290, INK, 3) + el(240, 300, 56, 12, '#c9ced8') + el(560, 300, 56, 12, '#c9ced8')
    + g(water_bottle(0, 0, True, 1.0), 240, 240) + rect(515, 224, 90, 72, '#fffdf6', 6) + T(560, 268, 'sugar', 's') + T(240, 380, '1 litre of water', 's') + T(560, 380, '1 kg of sugar', 's') + T(400, 560, 'both are 1 kilogram: the balance is level', 't') + T(400, 180, 'level', 's'))
put(NL, 'term.6', bgr(0, '#fdf1dc') + tbl(400) + ''.join(cart(150 + k * 250 - 0 + k * 0, 370, .9) for k in range(3)) + ''.join(dashed([(150 + k * 250 + 60, 340), (150 + (k + 1) * 250 - 60, 340)], INK, 3) for k in range(2)) + ''.join(T(150 + k * 250, 470, f'{k} m/s', 't') + T(150 + k * 250, 510, f'{k} second' + ('s' if k != 1 else ''), 's') for k in range(3)) + title('A cart, one second apart'))
put(NL, 'term.7', bgr(0, '#a8c870') + '<path d="M80,600 Q80,200 340,150 L760,150" fill="none" stroke="#1f2440" stroke-width="128" stroke-linecap="butt"/><path d="M80,600 Q80,200 340,150 L760,150" fill="none" stroke="#6a6f7e" stroke-width="120" stroke-linecap="butt"/>'
    + '<path d="M80,600 Q80,200 340,150 L760,150" fill="none" stroke="#fff6e0" stroke-width="5" stroke-dasharray="14 12"/>'
    + ''.join(bus_top(x, y, .55, r) for x, y, r in ((80, 500, -90), (110, 300, -62), (210, 200, -25), (400, 150, 0), (620, 150, 0)))
    + ''.join(barr(x + 40 * math.cos(math.radians(r)), y + 40 * math.sin(math.radians(r)), x + 100 * math.cos(math.radians(r)), y + 100 * math.sin(math.radians(r)), '#e8593b', 8) for x, y, r in ((80, 500, -90), (110, 300, -62), (210, 200, -25), (400, 150, 0)))
    + rect(430, 330, 330, 120, '#fffdf6', 10) + T(595, 375, 'direction keeps changing', 's') + T(595, 415, 'speed stays 30 km/h', 's') + title('A bus on a road that bends left'))
put(NL, 'term.8', bgr(0, '#fdf1dc') + tbl(400) + cart(400, 375, 1.5) + barr(470, 330, 720, 330, '#4aa3df', 14) + barr(330, 330, 190, 330, '#e8593b', 14) + T(600, 300, 'pull 5 newtons', 's') + T(260, 300, 'friction 2 newtons', 's') + barr(330, 520, 570, 520, '#2a8a4a', 20) + T(450, 575, 'net force 3 newtons', 't') + T(450, 478, '5 - 2 = 3', 's'))
bike = cycle(0, 0, 1.6)
put(NL, 'term.9', bgr(0, '#e6f4fa') + ground(420, '#6a6f7e') + g(bike, 400, 380, 1.0) + barr(430, 270, 620, 270, '#4aa3df', 14) + barr(370, 270, 180, 270, '#e8593b', 14) + T(560, 230, 'push from the pedals', 's') + T(230, 230, 'friction and air', 's') + T(400, 520, 'equal, so steady speed', 't') + title('Forces on a bicycle in balance'))
doormat = rect(60, 320, 300, 30, '#a9794a', 3) + ''.join(thin(70 + 14 * k, 322, 76 + 14 * k, 348, '#8b5a2b', 3) for k in range(20))
tiles = rect(440, 320, 340, 30, '#e8e0d0', 3) + ''.join(thin(440 + 57 * k, 320, 440 + 57 * k, 350, '#9a9a9a', 2) for k in range(1, 6))
put(NL, 'term.11', bgr(0, '#fdf1dc') + rect(0, 350, 800, 250, '#c8935a', 0) + thin(0, 350, 800, 350, INK, 4) + doormat + tiles + cart(110, 290, .8) + cart(490, 290, .8, '#4aa3df') + dashed([(160, 270), (280, 270)], INK, 4) + dashed([(540, 270), (770, 270)], INK, 4) + T(210, 420, 'doormat', 't') + T(610, 420, 'tiles', 't') + T(210, 470, 'stops soon', 's') + T(610, 470, 'rolls far', 's') + title('The same push on two floors'))
sheet = path('M-60,-8 L50,-26 L60,10 L-48,24 Z', PAPER) + thin(-50, 2, 48, -12, '#8fb8d8', 2)
put(NL, 'term.12', bgr(0, '#e6f4fa') + g(sheet, 400, 280, 1.4, -12) + barr(400, 340, 400, 520, '#e8593b', 14) + T(480, 470, 'gravity', 's', 'start') + ''.join(barr(320 + 160 * k, 440, 320 + 160 * k, 380, '#4aa3df', 8) for k in (0, 1)) + T(400, 150, 'air resistance: air pushing up', 's') + T(400, 570, 'a sheet of paper drifting down', 's') + title('A falling sheet'))
put(NL, 'term.15', bgr(0, '#e6f4fa') + g(path('M-30,-50 L30,-50 L24,50 L-24,50 Z', STEEL) + el(0, -50, 30, 9, '#e7eaf0'), 400, 220, 1.1, 200) + rect(540, 120, 220, 20, '#c8935a', 4) + rect(580, 140, 20, 200, '#a9794a', 2) + barr(400, 320, 400, 450, '#e8593b', 14) + T(480, 400, 'gravity', 't', 'start') + circ(400, 1240, 760, '#4aa3df') + T(400, 560, 'the Earth, pulling it down', 's') + T(650, 100, 'table edge', 's') + title('A steel tumbler falling'))

# ---------- speed ----------
rugfloor = lambda: rect(40, 330, 300, 26, '#c9503a', 3) + ''.join(thin(60 + 20 * k, 332, 60 + 20 * k, 354, '#8b2a1a', 3) for k in range(14))
put(SP, 'term.1', bgr(0, '#fdf1dc') + rect(0, 356, 800, 244, '#c8935a', 0) + thin(0, 356, 800, 356, INK, 4) + rugfloor() + rect(430, 330, 340, 26, '#e8e0d0', 3) + ''.join(thin(430 + 68 * k, 330, 430 + 68 * k, 356, '#9a9a9a', 2) for k in range(1, 5)) + cart(100, 300, .7) + cart(480, 300, .7, '#4aa3df') + dashed([(140, 282), (210, 282)], INK, 4) + dashed([(520, 282), (760, 282)], INK, 4) + T(190, 420, 'rug', 't') + T(600, 420, 'tiles', 't') + T(190, 465, 'stops soon', 's') + T(600, 465, 'rolls far', 's') + title('A toy car on two floors'))
compass = circ(700, 100, 50, '#fffdf6') + poly([(700, 56), (688, 100), (712, 100)], RED) + poly([(700, 144), (688, 100), (712, 100)], '#9aa0ab') + T(700, 40, 'N', 's') + T(700, 178, 'S', 's')
put(SP, 'term.11', bgr(0, '#a8c870') + rect(0, 100, 800, 400, '#a8c870', 0) + '<rect x="250" y="40" width="220" height="520" fill="#6a6f7e" stroke="#1f2440" stroke-width="4"/><line x1="360" y1="50" x2="360" y2="550" stroke="#fff6e0" stroke-width="5" stroke-dasharray="16 14"/>'
    + bus_top(310, 330, 1.3, -90) + bus_top(410, 270, 1.3, 90, '#4aa3df') + barr(310, 270, 310, 110, '#e8593b', 12) + barr(410, 330, 410, 490, '#e8593b', 12) + compass + T(150, 300, '40 km/h', 't') + T(150, 335, 'going north', 's') + T(600, 440, '40 km/h', 't') + T(600, 475, 'going south', 's') + T(400, 30, 'same speed, different direction', 's'))
put(SP, 'term.13', bgr(0, '#bfe3f5') + road(380, 160) + bus(240, 360, .9) + bus(560, 440, .9, '#4aa3df') + barr(340, 290, 460, 290, '#e8593b', 12) + barr(660, 340, 780, 340, '#e8593b', 12) + T(240, 210, '60 km/h', 't') + T(560, 250, '60 km/h', 't') + T(400, 560, 'relative speed 0', 't') + title('Two buses side by side'))
def wavy(x0, x1, y, amp, wl, col=INK, w=4):
    pts = ' '.join(f'{x:.0f},{y + amp * math.sin((x - x0) / wl * 2 * math.pi):.0f}' for x in range(int(x0), int(x1), 3))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
lampb = path('M-34,20 Q-70,-30 -34,-70 Q0,-100 34,-70 Q70,-30 34,20 Z', '#fff3b8') + rect(-26, 20, 52, 36, '#9aa0ab', 6) + thin(-20, 36, 20, 36, INK, 3)
twr = thin(0, 80, -40, 220, INK, 10) + thin(0, 80, 40, 220, INK, 10) + thin(0, -100, -30, 80, INK, 10) + thin(0, -100, 30, 80, INK, 10) + thin(-20, 20, 20, 20, INK, 6) + thin(-34, 140, 34, 140, INK, 6) + circ(0, -110, 14, RED)
put(SP, 'term.16', bgr(0, '#fdf1dc') + g(lampb, 130, 220) + wavy(190, 420, 190, 14, 30, '#f2a516') + wavy(190, 420, 240, 14, 30, '#f2a516')
    + g(twr, 130, 440, .55) + wavy(190, 420, 410, 20, 120, '#4aa3df') + wavy(190, 420, 460, 20, 120, '#4aa3df') + T(130, 330, 'light', 't') + T(130, 580, 'radio', 't') + T(300, 140, 'short waves', 's') + T(300, 520, 'long waves', 's')
    + rect(500, 220, 260, 190, '#fffdf6', 12) + arrow(530, 270, 730, 270) + arrow(530, 350, 730, 350) + T(630, 310, 'same speed', 't') + T(630, 395, 'light and radio', 's') + title('Light and radio waves'))

sat = rect(-24, -14, 48, 28, '#c9ced8', 4) + rect(-84, -10, 52, 20, '#4a6fb0', 2) + rect(32, -10, 52, 20, '#4a6fb0', 2) + thin(0, -14, 0, -30, INK, 4) + circ(0, -34, 5, RED)
def clockf(x, y, r, hh, mm):
    a1, a2 = math.radians(hh * 30 + mm * .5 - 90), math.radians(mm * 6 - 90)
    return circ(x, y, r, '#fffdf6') + thin(x, y, x + r * .5 * math.cos(a1), y + r * .5 * math.sin(a1), INK, 4) + thin(x, y, x + r * .8 * math.cos(a2), y + r * .8 * math.sin(a2), INK, 3) + dot(x, y, 4)
cream = lambda t, y, x=430, c='s': T(x, y, t, c, 'start').replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:#10183a"')
put(SP, 'term.19', bgr(0, '#10183a') + ''.join(dot(x, y, 3, '#fff') for x, y in ((50, 60), (140, 150), (600, 40), (700, 150), (740, 60))) + circ(300, 800, 420, '#4aa3df') + path('M130,420 Q190,390 230,412 Q250,440 190,450 Q140,450 130,420 Z', '#7ab648') + g(sat, 300, 110, 1.2) + clockf(300, 230, 36, 10, 14) + clockf(300, 400, 36, 10, 10) + arrow(380, 260, 380, 370).replace('class="o"', 'class="o" style="stroke:#fff6e0"')
    + cream('satellite clock', 240) + cream('clock on the ground', 410) + cream('tiny difference,', 305, 410) + cream('then corrected', 335, 410))
speck = el(130, 300, 60, 34, '#e8b896') + circ(150, 272, 4, '#4a3a2a')
ringe = ''.join(eminus(570 + 112 * math.cos(math.radians(a)), 300 + 112 * math.sin(math.radians(a)), 11) for a in range(0, 360, 45))
put(SP, 'term.25', bgr(0, '#fdf1dc') + title('A speck is made of atoms') + speck + T(130, 370, 'speck', 's') + arrow(210, 300, 330, 300) + lens(570, 300, 170, circ(570, 300, 112, '#e6f2fa').replace('class="o"', 'class="o" style="stroke-width:2"') + pplus(570, 300, 18) + ringe) + T(570, 500, 'proton in the middle', 's') + T(570, 535, 'electrons all around', 's'))
put(SP, 'term.28', bgr(0, '#fdf1dc') + title('Neutrinos pass straight through') + sun(100, 110, 44) + ''.join(arrow(160, 190 + 60 * k, 300, 190 + 60 * k).replace('class="o"', 'class="o" style="stroke:#6a8fd0;stroke-width:3"') + arrow(500, 190 + 60 * k, 700, 190 + 60 * k).replace('class="o"', 'class="o" style="stroke:#6a8fd0;stroke-width:3"') for k in range(5)) + g(path('M-60,-130 Q-80,0 -60,130 Q0,160 60,130 Q80,0 60,-130 Q0,-160 -60,-130 Z', '#e8b896'), 400, 340, 1) + g(path('M-30,-110 Q0,-130 30,-110 L30,-40 Q0,-30 -30,-40 Z', '#f8e6d6'), 400, 270, 1) + T(400, 560, 'a thumb', 's') + T(100, 190, 'the Sun', 's') + T(600, 150, 'arrows leave unchanged', 's'))
put(SP, 'term.31', bgr(0, '#fdf1dc') + title('Looking for an "ether wind"') + ''.join(dot(60 + 50 * k, 140 + 55 * j + (k % 2) * 22, 5, '#9ad0ee') for k in range(15) for j in range(2)) + ''.join(dot(60 + 50 * k, 400 + 55 * j + (k % 2) * 22, 5, '#9ad0ee') for k in range(15) for j in range(2)) + arrow(60, 100, 280, 100).replace('class="o"', 'class="o" style="stroke:#4aa3df"') + T(400, 104, 'ether wind?', 't') + rect(60, 290, 680, 20, '#f6e08a', 6) + thin(60, 300, 740, 300, '#f2a516', 4) + T(400, 345, 'light beam', 't') + T(740, 270, '?', 't') + T(400, 570, 'does the wind slow or speed the beam?', 's'))

stars2 = ''.join(dot(x, y, 3, '#fff') for x, y in ((50, 50), (700, 70), (120, 520), (720, 520), (400, 40), (60, 300), (750, 300)))
def galaxy(x, y, s=1):
    b = ''.join(f'<path d="M0,0 C{40 * k},{-30 * k} {110 * k},{-10 * k} {120 * k},{30 * k}" fill="none" stroke="#f2e6b0" stroke-width="12" stroke-linecap="round" transform="rotate({a})"/>' for a in (0, 180) for k in (1,))
    return g(el(0, 0, 150, 40, '#f2e6b0', 0) .replace('class="o"', 'class="o" style="stroke:none"') + circ(0, 0, 22, '#fff3b8') + ''.join(dot(math.cos(a) * r, math.sin(a) * r * .3, 4, '#fff') for a, r in ((0.5, 80), (2, 110), (3.5, 60), (5, 130), (1.2, 140), (4.2, 100))), x, y, s)
put(SP, 'term.32', bgr(0, '#10183a') + stars2 + circ(400, 300, 250, '#2a3a7a').replace('class="o"', 'class="o" style="stroke:#6a7ac0;stroke-dasharray:10 8"') + galaxy(400, 300, 1.2) + arrow(190, 300, 190, 190).replace('class="o"', 'class="o" style="stroke:#fff6e0"') + arrow(610, 300, 610, 410).replace('class="o"', 'class="o" style="stroke:#fff6e0"') + T(190, 330, 'fast', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10183a"') + T(610, 280, 'fast', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10183a"') + T(400, 590, 'a pale halo of dark matter', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#10183a"') + T(400, 100, 'outer stars move faster than expected', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10183a"'))

def wedge(cx, cy, r, a0, a1, f):
    x0, y0, x1, y1 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)), cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return path(f'M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.1f},{y1:.1f} Z', f)
put(SP, 'term.33', bgr(0, '#fdf1dc') + title('What the universe is made of') + wedge(300, 320, 200, -90, 155, '#4a3a8a') + wedge(300, 320, 200, 155, 270, '#f2a516') + T(380, 300, 'dark energy', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#4a3a8a"') + T(380, 335, 'about 68 in 100', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a3a8a"') + T(540, 200, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(200, 230, 'matter', 't') + T(500, 470, 'a very big slice we cannot see', 's', 'start'))
cw = lambda t, x, y, a='middle': T(x, y, t, 's', a).replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10183a"')
arcs = path('M290,240 A135,135 0 0 1 330,180', 'none', 10, '#f6c744') + path('M510,240 A135,135 0 0 0 470,180', 'none', 10, '#f6c744')
put(SP, 'term.34', bgr(0, '#10183a') + stars2 + g(el(0, 0, 22, 10, '#f2e6b0') + circ(0, 0, 5, '#fff'), 400, 90) + dashed([(400, 100), (260, 250), (300, 380), (392, 480)], '#f6c744', 3) + dashed([(400, 100), (540, 250), (500, 380), (408, 480)], '#f6c744', 3) + arcs
    + ''.join(g(el(0, 0, 22, 10, '#f2e6b0') + circ(0, 0, 5, '#fff'), x, y, 1, r) for x, y, r in ((370, 300, 10), (420, 280, -20), (400, 330, 30), (445, 320, 0), (350, 270, -10), (390, 285, 5))) + circ(400, 300, 100, 'none').replace('class="o"', 'class="o" style="stroke:#6a7ac0;stroke-dasharray:8 8;stroke-width:3"')
    + path('M380,520 L420,520 L408,490 L392,490 Z', '#c9ced8') + thin(360, 520, 440, 520, INK, 6) + rect(0, 540, 800, 60, '#4aa3df', 0) + cw('far galaxy', 450, 80, 'start') + cw('heavy cluster of galaxies', 400, 440) + cw('light bent into arcs', 560, 190, 'start') + cw('telescope on the Earth', 400, 580))
hb = ''.join(g(protein(0, 0, .8, f), x, y) for x, y, f in ((-46, -44, '#c78be0'), (48, -44, '#a98bd6'), (-46, 48, '#a98bd6'), (48, 48, '#c78be0'))) + ''.join(circ(x, y, 12, '#e8593b') for x, y in ((-46, -44), (48, -44), (-46, 48), (48, 48)))
put(SP, 'term.39', bgr(0, '#fdf1dc') + title('A gene, and the protein it makes') + dna(40, 560, 220, 36, 40, (0.4, 0.55)) + T(300, 300, 'gene', 't') + thin(300, 280, 300, 250, INK, 4) + curve('M330 270 Q420 330 480 370') + g(hb, 600, 420, 1.1) + T(560, 540, 'carries oxygen: haemoglobin', 's') + T(150, 300, 'DNA', 't'))
rail = rect(60, 380, 650, 16, '#9aa0ab', 3) + ''.join(rect(90 + 130 * k, 396, 20, 60, '#6a6f7e', 2) for k in range(5)) + rect(60, 456, 700, 16, '#6a4a3a', 0)
put(SP, 'term.42', bgr(0, '#e9ddc4') + rail + thin(690, 366, 765, 290, '#8b5a2b', 12) + g(rect(-24, -14, 48, 28, '#555a6b', 4), 690, 366, 1, -45) + ''.join(arrow(600 - 120 * k, 345, 520 - 120 * k, 345) for k in range(3)) + el(110, 330, 34, 46, '#e8b896') + path('M104,330 q8,-12 14,0 q-6,16 -2,24', 'none', 4) + T(400, 275, 'sound travels along the railing', 's') + T(700, 420, 'hammer taps here', 's') + T(110, 410, 'ear', 's') + title('Sound along a metal railing'))
put(SP, 'term.44', bgr(0, '#fdf1dc') + title('Inside an atom') + circ(400, 310, 200, '#d8ecfa').replace('class="o"', 'class="o" style="stroke-dasharray:6 10;stroke-width:3"') + ''.join(dot(400 + 190 * math.sqrt(k / 90) * math.cos(k * 2.4), 310 + 190 * math.sqrt(k / 90) * math.sin(k * 2.4), 4, '#7ab8e0') for k in range(1, 90)) + circ(400, 310, 7, '#e8593b') + thin(408, 314, 600, 400, INK, 3) + T(660, 420, 'very small centre', 's') + T(400, 530, 'a fuzzy cloud around it', 's') + T(640, 150, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(400, 570, 'quantum', 't'))

# ---------- sense of self, more ----------
def bacterium_cell(x, y, s=1): return g(el(0, 0, 40, 22, '#f2c8a0') + dot(-10, 0, 3) + dot(10, 3, 3) + path('M-22,-4 q6,-8 12,0 q-6,8 -12,0', 'none', 3), x, y, s)
row = ''
row += bacterium_cell(110, 300, 1.1) + g(el(0, 0, 90, 70, '#e6f4d4') + circ(-30, -10, 22, '#c8a0d8') + dot(-30, -10, 6, '#7a4a9a') + bacterium_cell(20, 18, .55), 330, 300, 1.0) + g(el(0, 0, 100, 76, '#e6f4d4') + circ(-34, -14, 22, '#c8a0d8') + dot(-34, -14, 6, '#7a4a9a') + el(26, 18, 36, 22, '#f2a070') + el(26, 18, 26, 14, '#fbd0b0'), 640, 300, 1.0)
put(SS, 'term.39', bgr(0, '#fdf1dc') + title('A cell changes slowly over a very long time') + row + T(110, 400, 'simple bacterium', 's') + T(330, 400, 'cell holding a bacterium', 's') + T(640, 400, 'cell with a bean-shaped part', 's') + arrow(190, 300, 230, 300) + arrow(450, 300, 520, 300) + arrow(80, 500, 720, 500) + T(400, 550, 'time', 't'))

def pot_xs(x, y, roots, seedlings):
    b = path(f'M{x-120},{y} L{x+120},{y} L{x+90},{y+200} L{x-90},{y+200} Z', '#8a6a48') + path(f'M{x-120},{y} L{x+120},{y} L{x+118},{y-24} L{x-118},{y-24} Z', '#c4673a')
    b += roots
    for sx, lean in seedlings: b += thin(x + sx, y - 24, x + sx + lean, y - 100, '#3f9a3a', 6) + el(x + sx + lean - 18, y - 104, 22, 9, '#5fae4a', -20) + el(x + sx + lean + 18, y - 108, 22, 9, '#5fae4a', 20)
    return b
def tangle(x, y, n=7):
    b = ''
    for sx in (-50, 50):
        for k in range(n):
            b += f'<path d="M{x+sx},{y-24} q{(-1)**k*30},{14+k*4} {(-1)**(k+1)*24},{34+k*6} t{(-1)**k*34},{22} t{(-1)**(k+1)*26},{26}" fill="none" stroke="#f2e6c8" stroke-width="3"/>'
    return b
def calm(x, y):
    return ''.join(f'<path d="M{x+sx},{y-24} q{d*10},40 {d*34},{70 + k*10}" fill="none" stroke="#f2e6c8" stroke-width="4"/>' for sx, d in ((-50, -1), (50, 1)) for k in range(2))
put(SS, 'expl.7', bgr(0, '#e6f4fa') + pot_xs(200, 280, tangle(200, 280), ((-50, 0), (50, 0))) + pot_xs(600, 280, calm(600, 280), ((-50, -26), (50, 26))) + T(200, 520, 'strangers', 't') + T(600, 520, 'relatives', 't') + T(200, 556, 'many tangled roots', 's') + T(600, 556, 'fewer calm roots, leaning apart', 's') + title('Sea rocket seedlings in two pots'))
put(SS, 'term.14', bgr(0, '#e6f4fa') + pot_xs(200, 280, calm(200, 280), ((-50, -26), (50, 26))) + pot_xs(600, 280, tangle(600, 280), ((-50, 0), (50, 0))) + T(200, 520, 'kin', 't') + T(600, 520, 'unrelated', 't') + T(200, 556, 'same mother: few thin roots', 's') + T(600, 556, 'strangers: many fine roots', 's') + title('Sea rocket in two pots'))

def enzyme(x, y, s=1): return g(path('M-50,-10 Q-60,-50 -10,-56 Q30,-70 56,-30 Q76,10 40,40 Q0,60 -40,36 Q-70,20 -50,-10 Z', '#c78be0') + path('M-20,20 Q0,50 24,20', 'none', 5), x, y, s)
def flags(x0, x1, y, n):
    return ''.join(thin(x0 + (x1 - x0) * k / (n - 1), y - 28, x0 + (x1 - x0) * k / (n - 1), y - 60, INK, 3) + circ(x0 + (x1 - x0) * k / (n - 1), y - 66, 10, '#f6c744') for k in range(n))
put(SS, 'term.10', bgr(0, '#fdf1dc') + title('An enzyme adds tags to DNA') + dna(60, 740, 400, 34, 50) + enzyme(260, 290, 1.1) + flags(380, 700, 400, 4) + arrow(300, 340, 340, 380) + T(260, 210, 'enzyme', 't') + T(540, 300, 'tags', 't') + T(400, 520, 'DNA', 't'))
def scissors_enz(x, y, s=1): return g(line([(-10, -6), (50, -30)], 7) + line([(-10, 6), (50, 30)], 7) + circ(-34, -18, 16, '#c78be0') + circ(-34, 18, 16, '#c78be0') + dot(-6, 0, 5), x, y, s)
put(SS, 'term.11', bgr(0, '#fdf1dc') + title('Tagged DNA is left safe') + dna(80, 720, 200, 26, 40) + flags(150, 650, 200, 6) + T(400, 280, 'tagged: left safe', 't') + dna(80, 360, 440, 26, 20) + dna(440, 720, 440, 26, 20) + scissors_enz(400, 440, 1.0) + T(400, 530, 'untagged: cut in two', 't'))
put(SS, 'expl.4', bgr(0, '#fdf1dc') + title('Tagged and untagged DNA') + circ(210, 250, 100, 'none').replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:12"') + ''.join(circ(210 + 100 * math.cos(math.radians(a)), 250 + 100 * math.sin(math.radians(a)), 12, '#f6c744') for a in range(0, 360, 60)) + path('M520,160 Q620,140 700,200', 'none', 12, '#e8593b') + path('M520,330 Q620,350 700,300', 'none', 12, '#e8593b') + scissors_enz(560, 250, 1.1) + spike_virus(680, 440, .6) + T(210, 400, 'tagged: safe', 't') + T(600, 380, 'untagged: snipped in two', 't') + T(680, 520, 'virus', 's'))
put(SS, 'term.3', bgr(0, '#fdf1dc') + title('One sheet of paper, many membranes') + rect(50, 420, 700, 8, PAPER, 2) + T(400, 462, 'one sheet', 't') + thin(400, 426, 330, 350, INK, 3) + thin(400, 426, 470, 350, INK, 3) + lens(400, 230, 125, ''.join(f'<rect x="260" y="{100 + 8 * k}" width="280" height="5" rx="2" fill="#f2a070"/>' for k in range(0, 34))) + T(400, 520, 'many thousands of thin membranes', 's') + T(400, 552, 'stacked up to the paper\'s thickness', 's'))

# ---------- more ----------
# story: wet lane wall, snail and sapling (speed)
wall = rect(0, 330, 360, 270, '#c4673a', 0) + ''.join(thin(0, 360 + 40 * k, 360, 360 + 40 * k, '#8b3a1a', 3) for k in range(7))
wall2 = rect(440, 330, 360, 270, '#b8693e', 0) + ''.join(thin(440, 360 + 40 * k, 800, 360 + 40 * k, '#6e3a1e', 3) for k in range(7)) + path('M620,330 L610,380 L628,400 L618,440', 'none', 5)
snail2 = g(path('M-30,20 Q-36,-14 -6,-22 Q30,-26 34,6 Q36,22 14,22 Z', '#e8d0a0') + path('M-4,0 Q10,-14 22,2 Q18,14 6,10', 'none', 3) + path('M-30,20 Q-50,20 -62,14 Q-50,2 -30,6 Z', '#c0a878') + thin(-62, 14, -70, -4, INK, 3) + dot(-70, -6, 4), 160, 300, 1.4)
sap = thin(620, 332, 622, 250, '#3f9a3a', 8) + el(590, 262, 26, 10, '#5fae4a', -25) + el(652, 250, 26, 10, '#5fae4a', 25) + el(600, 300, 24, 9, '#5fae4a', -20) + el(644, 296, 24, 9, '#5fae4a', 20)
put(SP, 'story.3', bgr(0, '#e9ddc4') + rect(360, 330, 80, 270, '#8f8a96', 0) + ''.join(thin(360 + 80 * k / 5, 600, 360 + 80 * k / 5, 330, '#7a7686', 2) for k in range(1, 5)) + wall + wall2 + snail2 + thin(80, 332, 140, 332, '#ffffff', 6) + thin(105, 312, 105, 332, '#ffffff', 5) + sap
    + T(180, 470, 'wall: snail and chalk mark', 's') + T(620, 470, 'peepal sapling in an old wall', 's') + T(400, 560, 'the lane between them', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a3a2a"') + title('Two slow travellers, across a lane'))

# ---------- microbes at work ----------
tank = rect(330, 160, 200, 330, '#9aa0ab', 20) + el(430, 160, 100, 24, '#c9ced8') + ''.join(rect(330, 220 + 70 * k, 200, 10, '#7a808c', 0) for k in range(4)) + rect(400, 490, 60, 50, '#7a808c', 4) + thin(430, 136, 430, 100, INK, 8) + rect(250, 270, 80, 20, '#7a808c', 6)
vial = rect(100, 390, 90, 130, '#d6eefa', 12) + rect(112, 360, 66, 34, '#3a5a8c', 6) + rect(110, 430, 70, 50, PAPER, 4) + T(145, 465, 'insulin', 's').replace('class="s"', 'class="s" style="font-size:15px"')
cell_i = el(0, 0, 70, 38, '#f2c8a0') + circ(-18, 0, 12, '#c8a0d8') + path('M10,-10 q8,-10 16,0 t16,0', 'none', 5, '#f6c744') + path('M10,8 q8,10 16,0 t16,0', 'none', 5, '#f6c744')
put(MB, 'term.42', bgr(0, '#e9ddc4') + rect(0, 540, 800, 60, '#b0a58a', 0) + tank + vial + lens(660, 270, 110, rect(540, 160, 240, 240, '#fbe8d4', 0) + g(cell_i, 660, 270, 1.2)) + thin(530, 250, 550, 260, INK, 3) + T(665, 420, 'a tiny cell in the tank', 's') + T(665, 450, 'carrying a short gene strip', 's') + T(430, 580, 'steel tank in a factory', 's') + T(145, 560, 'a small bottle', 's') + title('Insulin made by tiny cells'))
put(MB, 'term.41', bgr(0, '#e6f4fa') + rect(0, 380, 800, 220, '#b0a58a', 0) + rect(-10, 392, 230, 32, '#9aa0ab', 6) + el(400, 440, 190, 70, '#6a8a7a') + el(400, 436, 168, 56, '#8fb0a0') + ''.join(circ(340 + 40 * k, 420 + 20 * (k % 2), 7, '#d8f0e8') for k in range(4)) + rect(590, 424, 210, 32, '#6ab0d8', 0) + lens(640, 160, 95, rect(540, 60, 200, 200, '#d8ead0', 0) + ''.join(bacterium_rod(640 + dx, 160 + dy, r, .9, '#7ab648') for dx, dy, r in ((-40, -30, 20), (30, -40, -30), (40, 30, 50), (-30, 36, -10), (0, 0, 70), (-50, 4, 0))) ) + thin(480, 400, 590, 232, INK, 3) + T(95, 372, 'pipe from town', 's') + T(400, 540, 'settling pool: microbes eat the waste', 's') + T(690, 500, 'clean outflow', 's') + T(670, 400, 'to the river', 's') + T(300, 50, 'Cleaning town waste with microbes', 't'))
cert = rect(120, 100, 420, 300, '#fffdf6', 6) + rect(136, 116, 388, 268, 'none', 6) + ''.join(thin(170, 190 + 34 * k, 490, 190 + 34 * k, '#8f8f98', 3) for k in range(4)) + circ(440, 350, 40, '#f6c744') + circ(440, 350, 26, '#e0a82a') + poly([(420, 380), (410, 440), (440, 420), (470, 440), (460, 380)], '#e8593b') + T(330, 160, 'PATENT', 't')
dish_ = el(660, 400, 100, 36, '#d6eefa') + el(660, 392, 84, 26, '#f6d84a') + g(el(0, 0, 36, 14, '#7ab648') + dot(-8, 0, 3) + dot(8, 2, 3), 640, 392, 1, -10)
put(MB, 'term.40', bgr(0, '#fdf1dc') + cert + dish_ + bacterium_rod(300, 470, 10, 2.2) + T(660, 470, 'oil drop it eats', 's') + T(300, 545, 'a bacterium that eats oil,', 's') + T(300, 575, 'drawn large', 's') + arrow(380, 470, 580, 420))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

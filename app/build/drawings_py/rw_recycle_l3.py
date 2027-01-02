"""Pictures for Reduce, reuse, recycle L3 (sci.waste.reduce-reuse-recycle.L3).
python3 app/build/drawings_py/rw_recycle_l3.py <out dir>   writes <slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK, leaf
from l45_h4 import rect, path, thin, dashed, sun, can
from l5_two_strands import big

RED, GREEN, BLUE, YEL, GREY, SOIL, PURP, CREAM, ORG, TEAL, TAN = '#d9422b', '#5b9a3c', '#3f8fd0', '#f6c744', '#8f8f98', '#8a5a3a', '#8e6cc9', '#fff6e0', '#ef8f2f', '#0f766e', '#e6cfa0'
out = {}
def P(k, b, bg=CREAM): out[k] = f'<rect width="800" height="600" fill="{bg}"/>' + b
def ar(x1, y1, x2, y2, col=RED, w=9):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 22 * math.cos(a), y2 - 22 * math.sin(a)
    p = [(x2, y2)] + [(bx + s * 17 * math.sin(a), by - s * 17 * math.cos(a)) for s in (1, -1)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{u:.0f},{v:.0f}" for u, v in p)}" fill="{col}"/>'
def white(x, y, w, h, f='#ffffff'): return rect(x, y, w, h, f, 14)
# things, each about 120 wide, drawn around 0,0
def peel(): return path('M-10,-48 L10,-48 L12,-26 Q58,-14 66,34 Q40,30 18,4 Q16,34 2,52 Q-14,34 -16,4 Q-40,30 -66,34 Q-58,-14 -12,-26Z', YEL) + line([(0, -24), (1, 32)], 3) + thin(-22, -12, -46, 16, '#c79a1e', 3) + thin(22, -12, 46, 16, '#c79a1e', 3) + rect(-9, -56, 18, 12, '#7a5a2a', 2)
def packet():
    z = ' '.join(f'L{-42 + k * 14},{-62 if k % 2 else -56}' for k in range(7)); y = ' '.join(f'L{42 - k * 14},{62 if k % 2 else 56}' for k in range(7))
    return path(f'M-42,-56 {z} {y}Z', '#ffffff') + f'<rect x="-40" y="-24" width="80" height="46" fill="{BLUE}"/>' + big(0, 9, 'MILK', 27, '#fff')
def news(): return rect(-52, -40, 104, 80, '#f4f0e4', 3) + rect(-42, -30, 84, 14, '#9a9a9a', 1) + ''.join(thin(-42, y, 42, y, '#8a8a8a', 3) for y in (-4, 8, 20, 30))
def cloth(f='#a9c9ec'): return path('M-50,-38 Q-20,-48 50,-38 Q42,0 50,38 Q10,46 -50,38 Q-42,0 -50,-38Z', f) + ''.join(thin(x, -38, x, 38, '#5f8fc4', 3) for x in (-26, 0, 26)) + ''.join(thin(-46, y, 46, y, '#5f8fc4', 3) for y in (-16, 12))
def pet(): return path('M-13,-62 L13,-62 L13,-44 Q32,-34 32,-14 L32,62 L-32,62 L-32,-14 Q-32,-34 -13,-44Z', '#cfe9f7') + rect(-15, -76, 30, 15, BLUE, 3) + rect(-32, 2, 64, 26, '#7cc4ee', 0)
def glass(f='#7ab68a'): return path('M-11,-76 L11,-76 L11,-34 Q30,-22 30,0 L30,62 L-30,62 L-30,0 Q-30,-22 -11,-34Z', f) + rect(-14, -84, 28, 12, '#5a8a68', 3) + thin(-18, 4, -18, 46, '#e6f5ea', 5)
def jar(fill=None, lid=RED, lvl=0):
    b = rect(-46, -50, 92, 112, '#e8f3f6', 14)
    if fill: b += f'<path d="M-43,{lvl} L43,{lvl} L43,48 Q43,59 32,59 L-32,59 Q-43,59 -43,48Z" fill="{fill}"/>'
    return b + (rect(-48, -66, 96, 20, lid, 5) if lid else '') + thin(-34, -34, -34, 30, '#fff', 5)
def shirt(f=BLUE, buttons=0, collar=False):
    b = path('M-30,-58 Q0,-38 30,-58 L74,-34 L58,2 L40,-8 L40,62 L-40,62 L-40,-8 L-58,2 L-74,-34Z', f)
    if buttons: b += thin(0, -46, 0, 62) + ''.join(circ(0, y, 6, '#fff') for k, y in enumerate((-28, 2, 32)) if k < buttons)
    return b
def cbag(f=TAN): return path('M-26,-36 L-26,-62 Q-26,-76 0,-76 Q26,-76 26,-62 L26,-36', 'none', 7) + path('M-44,-38 L44,-38 L50,60 L-50,60Z', f)
def tbag(f=BLUE): return path('M-44,-70 L-24,-70 Q-20,-20 0,-20 Q20,-20 24,-70 L44,-70 L46,54 L-46,54Z', f) + ''.join(path(f'M{x},54 q-7,12 -2,18 M{x},54 q7,12 4,18', 'none', 5, '#2a5f90') for x in (-32, -11, 11, 32))
def plastbag(f='#dfeaf2'): return path('M-42,62 L-42,-30 L-42,-72 L-22,-72 L-22,-36 Q0,-24 22,-36 L22,-72 L42,-72 L42,62Z', f) + thin(-20, 0, -14, 40, '#9fb4c4', 3) + thin(14, -6, 20, 34, '#9fb4c4', 3)
def nbag(): return path('M-20,-38 Q-20,-74 0,-74 Q20,-74 20,-38', 'none', 9, '#a97b45') + rect(-42, -38, 84, 100, '#f4f0e4', 3) + ''.join(thin(-32, y, 32, y, '#8a8a8a', 3) for y in (-22, -8, 6, 20, 34, 48))
def factory(): return path('M-60,56 L-60,-6 L-32,-28 L-32,-6 L-4,-28 L-4,-6 L24,-28 L24,-64 L46,-64 L46,-6 L60,-6 L60,56Z', '#b9a9c9') + ''.join(rect(x, 14, 20, 20, YEL, 2) for x in (-44, -10, 24))
def truck(): return rect(-62, -36, 76, 62, ORG, 5) + path('M14,-14 L44,-14 L60,6 L60,26 L14,26Z', '#cfe3f2') + ''.join(circ(x, 30, 14, '#4a4f66') + circ(x, 30, 5, '#ddd') for x in (-38, 36))
def home(): return rect(-48, -14, 96, 74, '#f3c9a0', 2) + poly([(-62, -14), (0, -62), (62, -14)], RED) + rect(-14, 16, 28, 44, '#8a5a3a', 2)
def dump(f='#9a8c74'): return path('M-80,56 Q-50,-10 -18,-40 Q4,-62 26,-38 Q56,-6 80,56Z', f) + ''.join(rect(x, y, 14, 11, c, 2) for x, y, c in ((-44, 24, RED), (-14, -12, BLUE), (18, 12, '#fff'), (40, 34, YEL), (-16, 34, GREEN), (8, -34, '#fff')))
def chips(): return path('M-36,-56 L-24,-50 L-12,-56 L0,-50 L12,-56 L24,-50 L36,-56 L34,56 L22,50 L10,56 L-2,50 L-14,56 L-26,50 L-34,56Z', RED) + circ(0, 0, 21, YEL) + big(0, -28, 'CHIPS', 20, '#fff')
def spool(): return rect(-22, -42, 44, 10, TAN, 2) + rect(-16, -32, 32, 62, RED, 2) + ''.join(thin(-15, y, 15, y, '#a8301c', 3) for y in (-18, -4, 10, 22)) + rect(-22, 30, 44, 10, TAN, 2) + thin(34, 42, 62, -44, '#8a93a5', 6) + path('M16,18 Q44,24 56,-26', 'none', 3, RED)
def battery(): return rect(-20, -46, 40, 96, '#3f4658', 5) + rect(-20, -46, 40, 30, ORG, 5) + rect(-8, -56, 16, 11, '#c9ced8', 2) + big(0, -22, '+', 28)
def tubelight(): return rect(-9, -60, 18, 120, '#f6fbff', 6) + rect(-10, -70, 20, 14, GREY, 2) + rect(-10, 56, 20, 14, GREY, 2)
def worm(): return path('M-56,10 Q-34,-28 -8,2 Q16,30 54,-8', 'none', 24) + path('M-56,10 Q-34,-28 -8,2 Q16,30 54,-8', 'none', 16, '#e39a9a')
def plant(): return thin(0, 50, 0, -24, '#3d7a2c', 8) + leaf(-24, -14, 26, 13, 25, GREEN) + leaf(24, -30, 26, 13, -25, GREEN)
def scale_k(): return thin(0, -56, 0, 50, INK, 7) + thin(-50, -40, 50, -40, INK, 7) + ''.join(path(f'M{x},-40 L{x-20},10 L{x+20},10Z', 'none', 3) + path(f'M{x-24},10 Q{x},34 {x+24},10Z', '#c9ced8') for x in (-48, 48)) + rect(-24, 48, 48, 10, INK, 3)
def pencil(rot=0): return f'<g transform="rotate({rot})">' + rect(-50, -8, 84, 16, YEL, 2) + poly([(34, -8), (56, 0), (34, 8)], '#f3d9b0') + '</g>'
def hand(): return path('M-26,60 L-26,6 Q-26,-8 -14,-8 L-14,-46 Q-14,-58 -4,-58 Q6,-58 6,-46 L6,-10 Q32,-12 32,12 L28,60Z', '#a8683f') + path('M-34,56 L36,56 L40,100 L-38,100Z', ORG)
def page(x, y, w, h, rows, ttl=None, sz=28):
    b = rect(x, y, w, h, '#ffffff', 10) + (big(x + w / 2, y + 48, ttl, 32) if ttl else '')
    return b + ''.join(big(x + 34, yy, s, sz, INK, 'start') + thin(x + 34, yy + 44, x + w - 34, yy + 44, '#9fb0c4', 3) for s, yy in rows)
def qm(x, y, s=90, col=RED): return big(x, y, '?', s, col)
def chain(x, y, n, step=42, sq=False, f=TEAL):
    b = thin(x, y, x + (n - 1) * step, y, INK, 5)
    return b + ''.join(rect(x + k * step - 15, y - 15, 30, 30, f, 3) if sq else circ(x + k * step, y, 16, f) for k in range(n))
def enz(x, y, s=1): return g(path('M-40,-60 Q0,-86 40,-60 Q52,-30 40,0 L20,0 A20,20 0 0 0 -20,0 L-40,0 Q-52,-30 -40,-60Z', PURP), x, y, s)
def microbe(x, y, s=1, rot=0): return g(rect(-46, -22, 92, 44, '#8fcf6a', 22) + ''.join(path(f'M{46},{d} q16,{d} 30,{d/2}', 'none', 3) for d in (-8, 8)), x, y, s, rot)
def table_(y=470): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{TAN}"/>' + thin(0, y, 800, y, INK, 4)

# ---------- opening
pot = path('M170,300 L630,300 L580,560 L220,560Z', '#c9693f') + rect(150, 270, 500, 50, '#d97c4f', 8) + el(400, 272, 228, 26, SOIL)
P('hook', pot + g(peel(), 290, 130, 1.3) + g(packet(), 510, 130, 1.25) + ar(290, 212, 290, 262) + ar(510, 212, 510, 262) + qm(400, 170, 110) + big(400, 440, 'damp soil', 34, '#fff'))
P('intro', big(400, 60, 'Where will each one be in a year?', 34) + el(400, 350, 260, 200, GREY) + el(400, 350, 215, 160, '#4a4f66') + g(peel(), 300, 320, 1.15, -15) + g(news(), 420, 400, 1.2, 12) + g(packet(), 500, 290, 1.05, 18))
P('summary', f'<rect y="350" width="800" height="250" fill="{SOIL}"/>' + thin(0, 350, 800, 350, INK, 4) + g(peel(), 240, 270, 1.35) + g(packet(), 560, 262, 1.3) + qm(400, 290, 120) + big(400, 440, 'Who will eat them?', 38, '#fff'))
# ---------- cards
P('expl.0', g(leaf(0, 0, 60, 28, -20, '#d99a3a'), 320, 105) + big(320, 185, 'a leaf falls', 28) + ar(415, 125, 505, 205) + g(worm(), 560, 275, 1.1) + big(560, 340, 'a worm eats it', 28) + ar(530, 365, 455, 450)
  + path('M240,540 Q320,440 410,540Z', SOIL) + big(325, 580, 'soil', 28) + ar(210, 480, 140, 400) + g(plant(), 110, 290, 1.2) + big(118, 385, 'a plant grows', 28).replace('x="118"', 'x="118"') + ar(150, 210, 235, 125)
  + g(chips(), 700, 480, .95) + big(655, 590, 'nobody eats this', 28, RED))
def stair():
    b = ''
    for k, (n, s, it, f) in enumerate((('1 reduce', 1.0, cbag(), '#bfe0b0'), ('2 reuse', .95, jar('#e8dcb0', RED, -20), '#d9e8b0'), ('3 repair', .95, spool(), '#f6e2a8'), ('4 recycle', .95, factory(), '#f3c9a0'))):
        y = 200 + k * 88; b += rect(k * 200, y, 200, 600 - y + 20, f, 0) + g(it, 100 + k * 200, y - 66, s) + big(100 + k * 200, y + 48, n, 34)
    return b + big(590, 70, 'first try the top step', 30, RED) 
P('expl.1', stair())
oil = rect(-50, 46, 100, 12, '#6b4a3a', 2) + poly([(-20, 46), (0, -20), (20, 46)], '#c9ced8') + thin(-52, -6, 50, -36, INK, 11) + path('M42,-46 Q66,-30 54,0 L44,-4Z', RED) + thin(50, 0, 50, 46, INK, 4)
P('expl.1.0', ''.join(g(t, x, 180, 1.2) + big(x, 300, s, 27) for t, x, s in ((oil, 105, 'pump up oil'), (factory(), 305, 'make plastic'), (truck(), 505, 'carry it'), (plastbag(), 695, 'one bag'))) + ''.join(ar(x, 180, x + 34, 180) for x in (184, 384, 586))
  + white(70, 380, 660, 160, '#e4f2da') + g(cbag(), 160, 466, .9) + big(450, 450, 'Bring a cloth bag you have,', 30) + big(450, 495, 'and none of this is needed.', 30))
def row3(y, lab, a, b_, f): return white(20, y, 760, 176, f) + big(50, y + 98, lab, 34, INK, 'start') + g(a, 370, y + 92, .98) + ar(470, y + 90, 560, y + 90) + g(b_, 660, y + 92, .98)
torn = shirt('#f3b3b3', 0) + thin(0, -46, 0, 62) + circ(0, -28, 6, '#fff') + circ(0, 32, 6, '#fff') + f'<circle cx="0" cy="2" r="11" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="5 4"/>'
P('expl.2', row3(16, 'reuse', jar(), jar('#e8dcb0', RED, -20), '#e4f2da') + row3(212, 'repair', torn, shirt('#f3b3b3', 3), '#fdf0c8') + row3(408, 'upcycle', shirt(BLUE), tbag(BLUE), '#dcecf8'))
spoon = el(0, -40, 20, 28, '#c9ced8') + rect(-6, -14, 12, 74, '#c9ced8', 5)
def soiljar(thing, lid='#e9ddc4', x=0, soil=SOIL): return rect(-60, -70, 120, 160, '#e8f3f6', 14) + f'<path d="M-57,-30 L57,-30 L57,76 Q57,87 46,87 L-46,87 Q-57,87 -57,76Z" fill="{soil}"/>' + thing + rect(-64, -84, 128, 18, lid, 5)
lf = g(leaf(0, 0, 38, 20, -25, GREEN), 0, 28)
P('expl.4', white(20, 20, 760, 270, '#fbe0da') + big(60, 80, 'Not fair', 36, RED, 'start') + g(soiljar(lf), 350, 150, 1) + big(350, 274, 'damp soil', 27) + rect(540, 70, 160, 160, '#c9a06a', 6) + rect(556, 86, 128, 128, '#f3e3c0', 3) + g(spoon, 620, 150, .9) + big(620, 274, 'dry cupboard', 27)
  + white(20, 310, 760, 270, '#e4f2da') + big(60, 370, 'Fair', 36, GREEN, 'start') + g(soiljar(lf), 350, 440, 1) + big(350, 566, 'damp soil', 27) + g(soiljar(g(spoon, 0, 30, .75)), 620, 440, 1) + big(620, 566, 'damp soil', 27) + big(60, 430, 'only the thing', 27, INK, 'start') + big(60, 466, 'is different', 27, INK, 'start'))
def lleft(n):
    w = 104 * n / 5
    b = f'<ellipse cx="0" cy="0" rx="52" ry="27" fill="none" stroke="#9a9a9a" stroke-width="3" stroke-dasharray="7 6"/>'
    if n: b = f'<defs><clipPath id="c{n}"><rect x="-54" y="-32" width="{w + 4}" height="64"/></clipPath></defs>' + b + f'<g clip-path="url(#c{n})">' + leaf(0, 0, 52, 27, 0, GREEN) + '</g>' + (thin(-52 + w + 1, -20 if 1 < n < 5 else -12, -52 + w + 1, 20 if 1 < n < 5 else 12, INK, 3) if n < 5 else '')
    return b
P('expl.4.0', big(400, 80, 'How much is left?', 38) + ''.join(g(lleft(n), 72 + k * 131, 260, 1) + circ(72 + k * 131, 380, 36, '#fff') + big(72 + k * 131, 393, str(n), 38) for k, n in enumerate((5, 4, 3, 2, 1, 0))) + big(72, 470, 'all of it', 28) + big(727, 470, 'nothing', 28) + ar(150, 530, 650, 530, GREY) )
def tab():
    X, Y = (30, 130, 205, 280, 355), (150, 210, 290, 370); b = rect(30, 150, 325, 220, '#fff', 4)
    b += ''.join(thin(x, 150, x, 370, INK, 3) for x in X[1:4]) + ''.join(thin(30, y, 355, y, INK, 3) for y in Y[1:3])
    b += f'<rect x="282" y="152" width="71" height="216" fill="{YEL}" opacity=".45"/>'
    for k, t in enumerate(('day 4', 'day 8', 'day 14')): b += big(167 + k * 75, 190, t, 23)
    for r, (n, v) in enumerate((('leaf', (5, 4, 2)), ('straw', (5, 5, 4)))): b += big(80, 262 + r * 80, n, 27) + ''.join(big(167 + k * 75, 262 + r * 80, str(a), 32) for k, a in enumerate(v))
    return b
P('expl.4.1', big(190, 120, 'the table', 32) + tab() + big(190, 420, 'scores, 5 to 0', 26) + ar(375, 260, 440, 260) + big(630, 70, 'the bar chart', 32) + thin(500, 460, 770, 460, INK, 5) + thin(500, 110, 500, 460, INK, 5) + ''.join(big(476, 469 - k * 66, str(k), 27) + thin(494, 460 - k * 66, 506, 460 - k * 66, INK, 4) for k in range(6))
  + rect(540, 460 - 132, 80, 132, GREEN, 0) + rect(660, 460 - 264, 80, 264, TAN, 0) + big(580, 500, 'leaf', 28) + big(700, 500, 'straw', 28) + big(630, 560, 'how much is left on day 14', 26))
P('expl.5', f'<rect y="330" width="800" height="270" fill="{SOIL}"/>' + thin(0, 330, 800, 330, INK, 4) + g(peel(), 170, 330, 1.5) + big(170, 470, 'banana peel', 30, '#fff') + dashed([(238, 300), (410, 95)]) + dashed([(238, 360), (430, 480)]) + circ(560, 290, 226, '#fdf3dc') + circ(190, 330, 22, 'none')
  + ''.join(rect(x, y, 62, 28, '#8fcf6a', 14, f'transform="rotate({r} {x+31} {y+14})"') for x, y, r in ((420, 210, 20), (490, 150, -30), (430, 290, -10), (520, 230, 60), (560, 110, 10))) + big(520, 190 + 168, 'bacteria', 32)
  + ''.join(path(d, 'none', 9, '#b9a78c') for d in ('M600,490 Q640,400 620,330 Q610,250 680,190', 'M625,350 Q690,330 740,350', 'M640,410 Q700,420 730,400')) + big(655, 470, 'fungus', 32) + big(560, 560, 'seen through a microscope', 26, '#fff'))
P('expl.6', ''.join(white(x, 90, 250, 420) + big(x + 125, 60, s, 34) for x, s in ((10, '1'), (275, '2'), (540, '3')))
  + chain(34, 230, 6, 40) + microbe(130, 340, 1.1) + big(135, 430, 'The chain is', 27) + big(135, 464, 'too long to eat.', 27)
  + chain(305, 260, 2, 40) + chain(400, 260, 2, 40) + chain(470, 260, 1, 40) + enz(366, 240, .62) + enz(452, 240, .62) + big(400, 340, 'purple: enzymes', 27, PURP) + big(400, 430, 'Enzymes cut', 27) + big(400, 464, 'the chain.', 27)
  + chain(570, 180, 2, 38) + chain(690, 220, 2, 38) + ar(625, 215, 640, 280, INK, 6) + ar(700, 252, 685, 290, INK, 6) + microbe(660, 335, 1.3) + big(665, 430, 'Short pieces can', 27) + big(665, 464, 'go in as food.', 27) + big(400, 566, 'Everything here is drawn much bigger than it is.', 26))
P('expl.6.0', white(20, 60, 370, 440, '#e4f2da') + white(410, 60, 370, 440, '#fbe0da') + chain(75, 330, 7, 44) + enz(207, 326, 1) + big(205, 140, 'It fits.', 36, GREEN) + big(205, 430, 'The chain can be cut here.', 26)
  + chain(465, 330, 7, 44, True, ORG) + enz(597, 308, 1) + big(595, 140, 'It does not fit.', 36, RED) + big(595, 430, 'This chain stays whole.', 26) + big(400, 560, 'purple: the same enzyme, two different chains', 28, PURP))
def rj(x, t1, t2, soil, thing, res): return g(soiljar(thing, '#e9ddc4' if t1 != 'no microbes' else GREY, 0, soil), x, 260, 1.25) + big(x, 90, t1, 31) + big(x, 124, t2, 27) + big(x, 430, res[0], 30, RED) + big(x, 466, res[1], 30, RED)
pl, rot = g(peel(), 0, 30, .75), g(peel().replace(YEL, '#4a3220').replace('#c79a1e', '#2f2014'), 0, 40, .5)
P('expl.7', rj(135, 'damp', 'and warm', SOIL, rot, ('rots fast', '')) + rj(400, 'dry', 'soil', '#c9a47c', pl, ('rots very', 'slowly')) + rj(665, 'no microbes', 'heated, closed', SOIL, pl, ('hardly', 'rots')) + big(400, 540, 'The same peel after some weeks', 30))
def zig(x, y, n): return wl_([(x + k * 34, y + (22 if k % 2 else -22)) for k in range(n)])
def wl_(p): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="{INK}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/><polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="#8fb9dc" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
P('expl.8', white(20, 20, 760, 270, '#e4f2da') + g(peel(), 110, 130, 1.1) + big(110, 250, 'peel', 30) + chain(220, 200, 13, 44) + enz(440, 196, .95) + big(620, 90, 'The enzyme fits.', 32, GREEN)
  + white(20, 310, 760, 270, '#fbe0da') + g(packet(), 110, 420, 1.05) + big(110, 550, 'plastic', 30) + zig(220, 500, 17) + enz(440, 448, .95) + big(620, 380, 'It fits nowhere.', 32, RED) + big(250, 380, 'purple:', 27, PURP) + big(250, 412, 'enzyme', 27, PURP))
bk = path('M-70,-60 L70,-60 L54,80 L-54,80Z', ORG) + el(0, -60, 70, 18, '#f7b56a') + path('M-68,-62 Q0,-160 68,-62', 'none', 6)
P('expl.8.0', sun(90, 90, 44) + g(bk, 150, 330, 1) + thin(130, 300, 150, 340) + thin(150, 340, 138, 390) + ar(245, 330, 315, 330) + ''.join(poly([(x + a * s, y + b * s) for a, b in ((-20, -14), (14, -22), (24, 10), (-8, 20))], ORG) for x, y, s in ((360, 290, 1.2), (425, 340, 1), (370, 380, .9), (440, 270, .8), (415, 400, .8))) + ar(490, 330, 560, 330)
  + ''.join(dot(590 + (k * 53) % 160, 270 + (k * 37) % 130, 3 + k % 3, ORG) for k in range(34)) + big(150, 470, 'old bucket', 30) + big(400, 470, 'pieces', 30) + big(670, 470, 'microplastics', 30) + big(400, 545, 'All of it is still plastic.', 36, RED))
def bin_(x, f, n, n2, a, b_): return path(f'M{x+10},190 L{x+176},190 L{x+160},470 L{x+26},470Z', f) + rect(x + 2, 168, 182, 28, f, 6) + rect(x + 34, 222, 118, 216, '#fffdf5', 8) + a + b_ + big(x + 93, 520, n, 28) + (big(x + 93, 552, n2, 28) if n2 else '')
diaper = path('M-44,-24 Q0,-10 44,-24 L40,0 Q18,8 12,28 L-12,28 Q-18,8 -40,0Z', '#fff')
wrapd = rect(-40, -26, 80, 56, '#f4f0e4', 12) + ''.join(thin(-30, y, 30, y, '#9a9a9a', 3) for y in (-12, 0, 14)) + thin(0, -26, 0, 30, '#a97b45', 5)
P('expl.10', big(400, 80, 'Four kinds, kept apart', 40) + bin_(8, GREEN, 'WET', '', g(peel(), 101, 280, .7), g(leaf(0, 0, 34, 16, -20, '#9ccf7a'), 101, 380)) + bin_(206, BLUE, 'DRY', '', g(news(), 299, 278, .8), g(pet(), 299, 378, .62)) + bin_(404, '#d9603f', 'SANITARY', '', g(diaper, 497, 278, .95), g(wrapd, 497, 384, .9) + ar(497, 314, 497, 350, INK, 5)) + bin_(602, '#5a5f70', 'SPECIAL', 'CARE', g(battery(), 668, 330, .85), g(tubelight(), 722, 330, 1)))
P('expl.10.0', big(400, 80, 'Wrapped and marked', 38) + rect(190, 180, 420, 280, '#f4f0e4', 36) + ''.join(thin(220, y, 580, y, '#b9b4a4', 4) for y in range(210, 450, 22)) + thin(260, 180, 260, 460, '#a97b45', 9) + thin(540, 180, 540, 460, '#a97b45', 9) + rect(280, 250, 240, 140, '#fff', 8) + big(400, 310, 'BROKEN', 38, RED) + big(400, 360, 'GLASS', 38, RED) + big(400, 540, 'thick paper, tied with string', 30) + ar(400, 508, 400, 468, INK, 6))
P('expl.11', g(home(), 95, 300, 1.2) + big(95, 408, 'home', 30) + ar(165, 240, 255, 140) + ar(165, 340, 255, 430)
  + path('M285,70 Q320,50 350,70 L372,150 Q320,176 268,150Z', '#4a4f66') + big(322, 210, 'all mixed', 29) + ar(390, 120, 530, 120) + g(dump(), 650, 120, 1.25) + big(650, 226, 'dump', 31, RED) + thin(250, 262, 780, 262, '#c9b98f', 4)
  + big(322, 460, 'sorted', 31) + ar(380, 430, 440, 365) + ar(380, 470, 440, 520) + g(leaf(0, 0, 30, 14, -20, GREEN), 470, 350) + big(478, 400, 'wet', 29) + ar(520, 350, 590, 350) + path('M600,390 Q680,290 770,390Z', '#4a3220') + g(plant(), 685, 318, .55) + big(685, 426, 'compost yard', 29, GREEN)
  + big(470, 560, 'dry', 29) + g(pet(), 465, 505, .5) + ar(505, 510, 545, 510) + g(scale_k(), 610, 505, .7) + big(605, 580, 'kabadiwala', 27) + ar(665, 510, 695, 510) + g(factory(), 745, 505, .68) + big(740, 580, 'factory', 27), )
def dumpq():
    b = thin(20, 520, 780, 520, INK, 5); k = 5.6   # 5.6 px a metre
    b += path(f'M40,520 Q120,{520-45*k:.0f} 200,{520-60*k:.0f} Q245,{520-68*k:.0f} 300,{520-60*k:.0f} Q400,{520-40*k:.0f} 470,520Z', '#9a8c74') + ''.join(rect(90 + (j * 71) % 290, 500 - (j * 47) % 210, 20, 15, (RED, BLUE, '#fff', YEL, GREEN)[j % 5], 2) for j in range(20) if 0 < 1)
    h = 73 * k; w = 0; x = 620; lv = (0, 29, 43.5, 55.5, 64, 73)
    for a in range(5):
        y0, y1 = 520 - lv[a] * k, 520 - lv[a + 1] * k; r0, r1 = 40 - 26 * lv[a] / 73, 40 - 26 * lv[a + 1] / 73
        b += poly([(x - r0, y0), (x - r1, y1), (x + r1, y1), (x + r0, y0)], '#c9693f' if a < 3 else '#e8d2b4') + rect(x - r1 - 6, y1 - 4, 2 * r1 + 12, 9, '#e9b48e', 2)
    return b + thin(525, 520, 525, 511, INK, 5) + dot(525, 508, 3.5)
P('expl.11.0', dumpq() + big(250, 110, '65 metres', 34, RED) + big(250, 566, 'Ghazipur heap, 2019', 30) + big(620, 82, '73 metres', 34, RED) + big(640, 566, 'Qutub Minar', 30) + big(500, 470, 'a person', 24) + thin(512, 480, 522, 500, INK, 3))
def loop(x, y, a, b_, l1, l2, f, sz=28): return white(x, y, 374, 276, f) + g(a, x + 90, y + 106, .95) + ar(x + 146, y + 100, x + 226, y + 100) + g(b_, x + 288, y + 106, .95) + big(x + 187, y + 216, l1, 28) + big(x + 187, y + 252, l2, 28, RED)
CAN = can(0, 0, 1)
CAN = rect(-30, -50, 60, 100, '#dfe3ea', 8) + rect(-30, -20, 60, 40, RED, 0) + el(0, -50, 30, 9, '#c9ced8')
back = lambda x, y: path(f'M{x+288},{y+36} Q{x+187},{y-6} {x+96},{y+34}', 'none', 7, GREEN) + f'<polygon points="{x+84},{y+46} {x+110},{y+38} {x+96},{y+18}" fill="{GREEN}"/>'
def four():
    b = loop(16, 14, CAN, CAN, 'metal', 'again and again', '#e4f2da') + loop(410, 14, g(glass(), 0, 10, .9), g(glass(), 0, 10, .9), 'glass', 'again and again', '#e4f2da')
    b += loop(16, 308, news(), news(), 'paper', 'about 5 to 7 times', '#fdf0c8') + loop(410, 308, g(pet(), 0, 6, .9), shirt(TEAL), 'plastic bottle', 'mostly only once', '#fbe0da')
    return b
P('expl.13', four())
def fib(y, n, L): return ''.join(f'<path d="M{x:.0f},{yy:.0f} q{L*.5:.0f},{-14 if k % 2 else 14} {L},0" fill="none" stroke="#a97b45" stroke-width="5" stroke-linecap="round"/>' for k in range(n) for x, yy in ((300 + (k * 83) % (470 - L), y + (k * 29) % 90),))
P('expl.13.0', ''.join(white(20, y, 760, 170) + big(145, y + 78, a, 30) + big(145, y + 114, b_, 30) + fib(y + 40, n, L) for y, a, b_, n, L in ((18, 'new', 'paper', 20, 190), (212, 'after 3', 'times', 26, 90), (406, 'after about', '7 times', 30, 30))))
P('expl.14', ''.join(white(x, 20, 246, 270) for x in (16, 277, 538)) + g(pet(), 90, 130, 1) + g(pet(), 185, 130, 1) + big(139, 236, 'PET, number 1', 27) + big(139, 268, 'water bottles', 26) + g(packet(), 350, 125, .95) + g(packet(), 450, 125, .95) + big(400, 236, 'polyethylene', 27) + big(400, 268, 'milk packets', 26)
  + ''.join(path(f'M{x-32},80 L{x+32},80 L{x+22},180 L{x-22},180Z', '#f4f0e4') for x in (610, 710)) + big(661, 236, 'another kind', 27) + big(661, 268, 'many yogurt cups', 26) + big(400, 345, 'Each kind is melted by itself.', 32)
  + white(16, 375, 768, 210, '#fbe0da') + g(chips(), 90, 478, 1.1) + big(430, 424, 'chips packet, cut open', 27) + rect(210, 444, 330, 30, '#f3b3a6', 2) + rect(210, 474, 330, 24, '#c9ced8', 2) + rect(210, 498, 330, 30, '#cfe9f7', 2) + big(660, 468, 'plastic', 26) + big(660, 496, 'metal', 26) + big(660, 524, 'plastic', 26) + big(430, 566, 'stuck together, drawn much thicker than real', 24))
def sq():
    b = ''
    for k in range(100):
        r, c = divmod(k, 10); f = GREEN if k < 9 else ORG if k < 21 else '#a8a49a'
        x, y = 30 + c * 46, 70 + r * 46; b += path(f'M{x},{y} L{x+36},{y} L{x+30},{y+34} L{x+6},{y+34}Z', f, 3)
    return b
P('expl.15', big(260, 46, 'all plastic waste up to 2015', 30) + sq() + ''.join(rect(520, y - 30, 40, 40, f, 4) + big(575, y, a, 32, INK, 'start') + (big(575, y + 34, b_, 27, INK, 'start')) for y, f, a, b_ in ((140, GREEN, '9 recycled', ''), (230, ORG, '12 burned', ''), (320, '#a8a49a', '79 in dumps', 'or loose in nature'))) + big(650, 470, '100 buckets', 30) + big(650, 505, 'stand for all of it', 27) + big(400, 575, 'an estimate by three scientists, 2017', 26))
# ---------- flashcards
def tick(x, y): return line([(x - 16, y), (x - 4, y + 14), (x + 18, y - 16)], 9, f'stroke="{GREEN}"')
def cross(x, y): return thin(x - 15, y - 15, x + 15, y + 15, RED, 9) + thin(x - 15, y + 15, x + 15, y - 15, RED, 9)
sheet = poly([(-44, -56), (26, -56), (44, -38), (44, 56), (-44, 56)], '#fff') + ''.join(thin(-28, y, 28, y, '#9fb0c4', 3) for y in (-26, -6, 14, 34))
P('term.7', ''.join(white(x, y, 374, 276, f) + g(t, x + 160, y + 120, 1.15) + m(x + 310, y + 60) + big(x + 187, y + 250, s, 29) for x, y, t, m, s, f in ((16, 14, peel(), tick, 'banana peel', '#e4f2da'), (410, 14, cloth(), tick, 'cotton cloth', '#e4f2da'), (16, 308, sheet, tick, 'paper', '#e4f2da'), (410, 308, g(pet(), 0, 6), cross, 'plastic bottle', '#fbe0da'))))
def sug():
    b = '';  n = 0; pts = []
    for r, c in ((0, 1), (38, 7), (74, 13), (110, 18), (140, 6)):
        for k in range(c): a = 2 * math.pi * k / c + r; pts.append((540 + r * math.cos(a), 290 + r * math.sin(a)))
    for k, (x, y) in enumerate(pts): b += thin(x, y, *min(((u, v) for u, v in pts[:k] or [(x, y)]), key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2), INK, 4)
    return b + ''.join(circ(round(x), round(y), 15, ('#4a4f66', '#fff', RED, '#fff')[k % 4]) for k, (x, y) in enumerate(pts))
P('term.10', rect(70, 250, 120, 120, '#fff', 6) + poly([(70, 250), (105, 215), (225, 215), (190, 250)], '#f4f4f4') + poly([(190, 250), (225, 215), (225, 335), (190, 370)], '#e2e2e2') + big(145, 430, 'sugar cube', 30) + dashed([(230, 230), (420, 150)]) + dashed([(230, 350), (420, 440)]) + circ(540, 290, 190, '#fdf3dc') + sug() + big(540, 530, 'one sugar molecule: 45 atoms', 30) + big(400, 575, 'drawn much bigger, and not its real shape', 25))
P('term.12', table_(420) + g(packet(), 110, 320, 1.5) + g(pet(), 290, 320, 1.55) + g(bk, 490, 320, 1.1) + g(rect(-8, -120, 16, 200, '#e879a9', 6) + rect(-12, -150, 24, 44, '#e879a9', 5) + ''.join(thin(x, -142, x, -116, '#fff', 4) for x in (20,)) + rect(12, -146, 24, 36, '#fff', 3), 690, 330, 1) + ''.join(big(x, 490, s, 28) for x, s in ((110, 'milk packet'), (290, 'bottle'), (490, 'bucket'), (690, 'toothbrush'))))
P('term.13', white(20, 30, 760, 250) + chain(110, 190, 14, 44) + enz(440 - 22, 186, 1) + big(190, 90, 'the enzyme fits here', 29, PURP).replace('x="190"', 'x="200"') + white(20, 310, 760, 250) + chain(60, 430, 7, 44) + chain(440, 430, 8, 44) + big(400, 520, 'now the chain is in two pieces', 32) + ar(400, 282, 400, 330, INK, 7))
P('term.15', out['expl.11.0'].split('>', 1)[1])
# ---------- covers
def lab(x, y, t, s, n, l2=''): return g(t, x, y, s) + big(x, y + 62 * s + 46, n, 26) + (big(x, y + 62 * s + 76, l2, 26) if l2 else '')
P('flow.a1', rect(60, 90, 380, 400, '#fff', 6) + ''.join(thin(x, 90, x, 490, INK, 3) for x in (155, 250, 345)) + thin(60, 220, 440, 220, INK, 3) + g(peel(), 108, 155, .62) + g(scale_k(), 202, 155, .62) + g(jar(), 298, 155, .62) + circ(392, 155, 26, 'none') + thin(374, 173, 410, 137, INK, 5) + big(250, 540, 'a sheet with four columns', 28) + g(pencil(-30), 580, 200, 1.3) + path('M535,228 Q500,270 560,290 Q600,300 560,330', 'none', 4, '#a97b45') + big(600, 370, 'pencil on a string', 28) + circ(600, 450, 42, YEL) + circ(600, 450, 20, CREAM) + big(600, 540, 'tape', 28))
P('flow.a7', lab(140, 170, torn, 1.3, 'a shirt with a', 'missing button') + lab(400, 170, spool(), 1.3, 'needle and', 'thread') + lab(650, 170, circ(0, 0, 38, '#fff') + ''.join(dot(x, y, 6) for x in (-11, 11) for y in (-11, 11)), 1.3, 'spare button') + lab(270, 430, poly([(-44, -56), (44, -56), (44, 30), (24, 44), (6, 30), (-14, 50), (-30, 36), (-44, 46)], '#fff') + ''.join(thin(-28, y, 28, y, '#9fb0c4', 3) for y in (-34, -14, 6)), 1.1, 'torn page') + lab(540, 430, circ(0, 0, 42, YEL) + circ(0, 0, 20, CREAM), 1.1, 'tape'))
ej = rect(-46, -60, 92, 126, '#e8f3f6', 14) + thin(-32, -40, -32, 36, '#fff', 5)
P('flow.e1', table_(330) + ''.join(g(ej, 130 + k * 180, 240, 1.35) for k in range(4)) + ''.join(g(t, x, 420, .9) + big(x, 520, n, 25) for t, x, n in ((peel(), 90, 'peel'), (news(), 245, 'newspaper'), (cloth(), 400, 'cotton'), (packet(), 550, 'milk packet'), (path('M-66,40 Q0,-60 66,40Z', SOIL), 705, 'soil'))) + qm(400, 100, 84) + big(400, 570, 'Which will rot?', 32, RED))
def cray(f, L=120): return rect(-L / 2, -14, L - 24, 28, f, 4) + poly([(L / 2 - 24, -12), (L / 2, 0), (L / 2 - 24, 12)], f)
def bits(x, y, cols): return ''.join(rect(x + a, y + b, 30, 20, cols[k % len(cols)], 4, f'transform="rotate({k*47} {x+a+15} {y+b+10})"') for k, (a, b) in enumerate(((-60, 10), (-26, 14), (10, 12), (40, 8), (-44, -12), (-10, -12), (22, -14), (-28, -34), (4, -36))))
P('flow.e2', big(400, 70, 'Can old crayons become new ones?', 36) + bits(170, 250, (RED, BLUE, YEL, GREEN)) + big(170, 340, 'broken crayons', 28) + path('M300,210 L500,210 Q490,320 400,320 Q310,320 300,210Z', '#c9ced8') + el(400, 210, 100, 24, '#dfe5ee') + big(400, 370, 'steel bowl', 28) + rect(540, 180, 220, 150, '#b9a9e0', 14) + rect(565, 205, 170, 40, '#e6def6', 10) + rect(565, 265, 170, 40, '#e6def6', 10) + big(650, 370, 'empty mould', 28) + qm(400, 530, 130))
fb = ((nbag(), 'newspaper'), (plastbag(), 'thin plastic'), (tbag(TEAL), 'T-shirt'), (cbag(), 'cloth'))
P('flow.e3', big(400, 70, 'Which bag carries the most?', 38) + ''.join(g(t, 110 + k * 193, 210, 1.15) + big(110 + k * 193, 325, n, 27) for k, (t, n) in enumerate(fb)) + ''.join(g(pet(), 190 + k * 70, 465, .95) for k in range(4)) + big(590, 460, '1 kilogram', 30) + big(590, 496, 'each', 30) + big(300, 580, 'full water bottles', 27))
# ---------- steps
ruled = page(110, 70, 580, 460, (('What I think', 180), ('What I saw', 310), ('Why it happened', 440)), None, 32)
for k in ('setup.e1.5', 'setup.e2.4', 'setup.e3.3'): P(k, ruled + g(pencil(-35), 620, 180, 1.4))
P('setup.e1.0', big(400, 80, 'Which will rot fastest?', 38) + ''.join(white(20 + k * 193, 170, 180, 210) + g(t, 110 + k * 193, 272, 1.2) + big(110 + k * 193, 430, n, 27) for k, (t, n) in enumerate(((peel(), 'banana peel'), (news(), 'newspaper'), (cloth(), 'cotton cloth'), (packet(), 'milk packet')))) + big(110, 520, '1, fastest', 30, RED) + ar(200, 510, 560, 510) + big(680, 520, '4, last', 30, RED))
P('setup.e1.3', g(soiljar(''), 220, 270, 2.1) + circ(330, 260, 100, '#eef7fb') + thin(400, 332, 470, 410, INK, 22) + qm(330, 300, 110) + ''.join(circ(640, 110 + k * 76, 30, '#fff') + big(640, 122 + k * 76, str(5 - k), 34) for k in range(6)) + big(600, 62, 'score', 32, RED).replace('x="600"', 'x="640"') + big(690, 120, 'all', 28, INK, 'start') + big(690, 500, 'none', 28, INK, 'start') + big(220, 540, 'look through the glass', 29))
P('setup.e1.4', poly([(40, 330), (430, 330), (460, 560), (10, 560)], '#f4f0e4') + ''.join(thin(40, y, 430, y, '#c4bfae', 4) for y in range(360, 556, 24)) + g(soiljar(''), 130, 250, 1.1, 105) + path('M170,440 Q260,330 400,450 Q300,500 170,440Z', SOIL) + qm(290, 430, 64, '#fff') + g(spoon, 420, 250, 1.1, 40) + big(240, 140, 'one jar at a time', 29) + white(490, 110, 290, 400) + thin(540, 150, 540, 430, INK, 5) + thin(540, 430, 760, 430, INK, 5) + ''.join(big(520, 439 - k * 52, str(k), 25) for k in range(6)) + ''.join(f'<rect x="{556 + k * 50}" y="250" width="38" height="180" fill="none" stroke="#9fb0c4" stroke-width="3" stroke-dasharray="7 6"/>' for k in range(4)) + big(640, 482, 'your four bars', 27))
P('setup.e2.0', el(400, 340, 350, 170, '#dfe5ee') + el(400, 340, 290, 130, '#f4f7fb') + bits(260, 330, (BLUE,)) + bits(520, 330, (RED, BLUE, YEL)) + big(260, 420, 'one colour', 30) + big(530, 420, 'a mix', 30) + g(path('M-50,-10 Q-20,-36 10,-10 Q40,16 60,-14 L54,10 Q34,36 6,10 Q-20,-14 -44,12Z', '#fff'), 400, 100, 1.2) + big(400, 170, 'the paper, peeled off', 28))
P('setup.e2.2', rect(120, 380, 560, 170, '#b9a9e0', 16) + rect(150, 420, 230, 56, '#e6def6', 12) + rect(420, 420, 230, 56, '#e6def6', 12) + big(265, 526, 'one colour', 29) + big(535, 526, 'mix', 29) + g(path('M-90,-50 L90,-50 Q80,50 0,50 Q-80,50 -90,-50Z', '#c9ced8') + el(0, -50, 90, 22, BLUE), 180, 210, 1, 38) + path('M258,216 Q276,300 270,410', 'none', 13, BLUE) + qm(535, 330, 120) + big(500, 110, 'A grown-up pours.', 34, RED) + big(500, 160, 'The wax is hot.', 34, RED))
P('setup.e2.3', rect(60, 90, 680, 440, '#fff', 8) + ''.join(big(100, 170 + k * 140, n, 29, INK, 'start') + rect(300, 120 + k * 140, 410, 96, '#fdf9ee', 6) + ''.join(thin(325 + j * 40, 196 + k * 140, 325 + j * 40, 206 + k * 140, GREY, 4) for j in range(10)) for k, n in enumerate(('old crayon', 'one colour', 'mix'))) + big(400, 60, 'ten lines with each', 32) + big(400, 572, 'Ten marks show where your ten lines go.', 25))
P('setup.e3.2', big(400, 70, '1 coin = 1 kilogram', 38, RED) + thin(40, 400, 760, 400, INK, 5) + ''.join(f'<rect x="{65 + k * 185}" y="160" width="110" height="236" fill="none" stroke="#9fb0c4" stroke-width="4" stroke-dasharray="9 8"/>' + big(120 + k * 185, 440, n, 27) for k, n in enumerate(('newspaper', 'thin plastic', 'T-shirt', 'cloth'))) + ''.join(el(330 + (k * 67) % 150, 520 + (k * 29) % 44, 34, 15, YEL) for k in range(9)) + big(600, 535, 'your coins', 28) + qm(400, 310, 90))
P('setup.a1.2', rect(60, 50, 320, 500, '#fff', 6) + big(220, 104, 'NOTHING ELSE', 32, RED) + thin(60, 130, 380, 130, INK, 4) + g(chips(), 145, 225, 1.1) + g(path('M-50,-24 L-36,-14 L36,-14 L50,-24 L50,24 L36,14 L-36,14 L-50,24Z', PURP), 285, 220, 1.1) + g(rect(-26, -40, 52, 80, '#9fd0c0', 3) + thin(-20, -28, 20, -28), 145, 400, 1.1) + g(path('M-44,-4 Q0,-40 44,-4 Q0,36 -44,-4Z', '#dfeaf2'), 285, 400, 1.1) + big(220, 520, 'packets and wrappers', 27) + ar(400, 300, 455, 300) + rect(475, 170, 300, 260, '#fdf0a8', 4) + big(625, 232, 'This week', 30) + big(625, 270, "we don't buy:", 30) + thin(505, 350, 745, 350, INK, 4) + qm(625, 340, 56))
def signs(names, y, per, f):
    b = ''; w = 172
    for k, n in enumerate(names):
        r, c = divmod(k, per); x = 20 + c * 197; yy = y + r * 104
        b += rect(x, yy, w, 76, f, 8) + ''.join(big(x + w / 2, yy + (47 if len(n) == 1 else 33 + j * 28), s, 23) for j, s in enumerate(n))
        if k < len(names) - 1: b += ar(x + w + 2, yy + 38, x + w + 24, yy + 38, RED, 5) if c < per - 1 else ''
    return b
P('setup.a2.0', big(20, 46, 'Road 1', 32, GREEN, 'start') + signs((('SHOP',), ('HOME',), ('DRY WASTE', 'BAG'), ('KABADIWALA', 'OR PICKER'), ('SCRAP', 'DEALER'), ('FACTORY',), ('T-SHIRT',)), 66, 4, '#e4f2da') + big(20, 322, 'Road 2', 32, RED, 'start') + signs((('MIXED BAG',), ('DUMP',), ('DRAIN',), ('RIVER',), ('SEA',)), 342, 4, '#fbe0da') + big(620, 232, 'read on in this row', 24, GREY).replace('x="620"', 'x="690"') * 0 + big(500, 500, 'One sign on each sheet of paper', 28))
P('setup.a3.0', rect(50, 60, 380, 480, '#fff', 8) + big(240, 112, 'My 5 questions', 32) + ''.join(big(84, 190 + k * 76, str(k + 1), 32, RED, 'start') + thin(120, 190 + k * 76, 400, 190 + k * 76, '#9fb0c4', 3) for k in range(5)) + ''.join(rect(480, 400 - k * 26, 270, 30, '#f4f0e4', 3) for k in range(6)) + thin(570, 268, 570, 432, '#a97b45', 9) + thin(665, 268, 665, 432, '#a97b45', 9) + big(615, 490, 'old newspapers', 29) + g(pencil(-40), 600, 170, 1.4))
P('setup.a3.2', page(110, 50, 580, 500, (('We sold', 130), ('Price for 1 kilogram', 250), ("They don't buy", 370), ('This surprised me', 490 - 10)), None, 30))
def strips():
    b = rect(60, 60, 680, 130, BLUE, 4) + big(400, 136, 'bottom of the T-shirt', 32, '#fff'); D = '#24618f'; L = '#8fc4ee'
    for k in range(6):
        x = 120 + k * 112
        if k < 4: b += path(f'M{x-16},190 Q{x-20},270 {x},292', 'none', 22) + path(f'M{x-16},190 Q{x-20},270 {x},292', 'none', 15, L) + path(f'M{x+16},190 Q{x+20},270 {x},292', 'none', 22) + path(f'M{x+16},190 Q{x+20},270 {x},292', 'none', 15, D) + circ(x, 300, 19, '#5aa0d8') + thin(x - 8, 318, x - 20, 372, L, 13) + thin(x + 8, 318, x + 20, 372, D, 13)
        else: b += rect(x + 2, 190, 26, 170, D, 3) + rect(x - 26, 190, 26, 170, L, 3)
    return b + path('M142,380 Q175,430 212,380', 'none', 6, RED) + path('M254,380 Q287,430 324,380', 'none', 6, RED) + path('M366,380 Q399,430 436,380', 'none', 6, RED) + big(290, 456, 'then tie each knot to the next', 28, RED) + rect(120, 500, 34, 34, L, 3) + big(168, 528, 'front strip', 27, INK, 'start') + rect(400, 500, 34, 34, D, 3) + big(448, 528, 'strip behind it', 27, INK, 'start')
P('setup.a4.2', strips())
onion = lambda x, y: g(path('M0,-44 Q8,-24 34,-8 Q46,24 0,36 Q-46,24 -34,-8 Q-8,-24 0,-44Z', '#c06a8a'), x, y, 1)
P('setup.a4.3', ''.join(onion(x, y) for x, y in ((345, 250), (400, 232), (455, 250))) + g(tbag(BLUE), 400, 330, 2.9) + thin(345, 128, 455, 128, INK, 12) + big(400, 92, 'Lift it. Does anything fall out?', 34))
def pring(x, y, f, k): return f'<ellipse cx="{x}" cy="{y}" rx="40" ry="25" fill="none" stroke="{INK}" stroke-width="15"/><ellipse cx="{x}" cy="{y}" rx="40" ry="25" fill="none" stroke="{f}" stroke-width="9"/>' + (rect(x - 13, y - 38, 26, 22, '#fdf0a8', 2) + dot(x, y - 27, 5) if k else thin(x - 9, y - 27, x + 9, y - 27, '#4a4f66', 6))
P('setup.a6.1', table_(90).replace('height="510"', 'height="520"') + ''.join(pring(85 + j * 64, 200, '#7ab648', 1) for j in range(10)) + big(400, 275, 'dots: the enzyme fits here', 28) + ''.join(pring(85 + j * 64, 350, '#6aa9dc', 0) for j in range(10)) + big(400, 420, 'staples, no dots', 28) + big(400, 60, '1 minute for each chain', 34, RED) + g(hand(), 300, 510, .9) + g(hand(), 500, 510, .9).replace('scale(0.9)', 'scale(-0.9 0.9)') )
P('setup.c1.1', page(90, 50, 620, 500, ()) + thin(400, 50, 400, 550, INK, 4) + thin(90, 140, 710, 140, INK, 4) + big(245, 108, 'food', 34) + big(555, 108, 'what carries it', 34) + ''.join(thin(120, y, 370, y, '#9fb0c4', 3) + thin(430, y, 680, y, '#9fb0c4', 3) for y in (220, 300, 380, 460)) + g(pencil(-40), 660, 500, 1.3))
steel = '#c9ced8'
P('setup.c1.2', table_(440) + el(210, 400, 150, 44, steel) + el(210, 388, 120, 30, '#eef1f6') + big(210, 500, 'open tiffin', 29) + el(210, 250, 110, 26, steel) + big(210, 210, 'lid', 28) + g(path('M-22,-100 L22,-100 L22,-70 Q50,-58 50,-30 L50,100 L-50,100 L-50,-30 Q-50,-58 -22,-70Z', steel) + rect(-24, -122, 48, 24, '#8a93a5', 4), 490, 330, 1) + big(490, 500, 'steel bottle', 29) + poly([(600, 410), (760, 410), (740, 340), (620, 340)], '#f3b3b3') + big(685, 500, 'cloth napkin', 29) + big(400, 80, 'Pack what you planned', 36))
def bx(x, y, t, f='#fff'): return white(x, y, 250, 90, f) + big(x + 125, y + 56, t, 30)
P('setup.c1.3', el(160, 300, 130, 130, steel) + el(160, 300, 95, 95, '#eef1f6') + big(160, 310, "what's left", 29) + bx(480, 40, 'eat it later') + bx(480, 170, 'use it again') + bx(480, 300, 'compost it') + path('M530,440 L680,440 L664,570 L546,570Z', GREY) + qm(605, 540, 84, '#fff') + ''.join(ar(300, 300 + d, 466, y, c) for d, y, c in ((-40, 90, GREEN), (-15, 215, GREEN), (10, 340, GREEN), (40, 490, RED))))
mbox = rect(-64, -30, 128, 60, YEL, 3) + rect(-64, 6, 128, 24, '#c9693f', 0)
P('setup.c2.1', rect(110, 40, 580, 320, '#fff', 8) + big(400, 92, 'My toy', 36) + big(150, 150, 'It will', 30, INK, 'start') + thin(260, 156, 650, 156, '#9fb0c4', 3) + big(150, 220, 'What moves?', 30, INK, 'start') + thin(350, 226, 650, 226, '#9fb0c4', 3) + g(pencil(-30), 620, 310, 1.2) + ''.join(g(t, x, 450, 1) + big(x, 550, n, 27) for t, x, n in ((mbox, 110, 'matchbox'), (circ(-22, 0, 30, RED) + circ(26, 10, 30, BLUE), 300, 'caps'), (rect(-70, -6, 140, 12, GREEN, 5), 490, 'refill'), (el(0, 0, 54, 30, 'none') + el(0, 0, 46, 23, 'none'), 690, 'rubber band'))))
P('setup.c2.2', table_(0) + g(mbox + circ(-40, 18, 9, INK) + circ(40, 18, 9, INK), 170, 180, 1.7) + big(170, 290, 'holes in the box', 28) + ''.join(circ(430 + (k % 2) * 110, 120 + (k // 2) * 105, 44, (RED, BLUE, GREEN, ORG)[k]) + dot(430 + (k % 2) * 110, 120 + (k // 2) * 105, 8) for k in range(4)) + big(485, 310, 'holes in the caps', 28) + rect(630, 130, 150, 14, GREEN, 5) + rect(630, 190, 150, 14, GREEN, 5) + big(705, 290, 'two refills', 28) + circ(240, 430, 46, YEL) + circ(240, 430, 22, CREAM) + big(240, 520, 'tape', 28) + path('M520,390 L560,390 L566,480 L514,480Z', '#fff') + poly([(530, 390), (550, 390), (542, 362)], ORG) + big(540, 520, 'glue', 28) + big(400, 575, 'A grown-up makes the holes.', 31, RED), TAN)
P('setup.c2.3', thin(70, 90, 70, 230, RED, 9) + big(110, 75, 'start', 30, RED) + rect(70, 180, 680, 44, YEL, 3) + ''.join(thin(70 + k * 34, 180, 70 + k * 34, 198 + (10 if k % 5 == 0 else 0), INK, 3) for k in range(1, 20)) + big(420, 150, 'how far?', 34) + page(150, 280, 500, 290, (('Test 1', 320), ('Test 2', 405), ('Test 3', 490)), None, 30))
mats = (('REDUCE', g(plastbag(), 0, 0, .8) + thin(-52, 52, 52, -52, RED, 9), '#f9cfa6'), ('REUSE', g(jar(), 0, 0, .8), '#bfe6df'), ('REPAIR', g(spool(), 0, 0, .9), '#fbe8a6'), ('COMPOST', g(path('M-44,0 L44,0 L34,54 L-34,54Z', '#c9693f') + g(plant(), 0, -36, .7), 0, 0, .95), '#cfe8b4'), ('KABADIWALA', g(scale_k(), 0, 0, .8), '#d9cdf0'), ('SPECIAL CARE', g(battery(), 0, 0, .8), '#f6c2c8'), ('DUMP', g(dump(), 0, 0, .7), '#d8cdb8'))
def mat(k, x, y, w=184, h=216): return rect(x, y, w, h, mats[k][2], 10) + g(mats[k][1], x + w / 2, y + 88, 1.05) + big(x + w / 2, y + h - 22, mats[k][0], 23)
P('setup.g1.0', f'<rect width="800" height="600" fill="{TAN}"/>' + ''.join(mat(k, 14 + k * 196, 40) for k in range(4)) + ''.join(mat(k, 14 + (k - 4) * 196, 320) for k in (4, 5, 6)) + ''.join(rect(622 + d, 350 - d, 130, 160, BLUE, 8) for d in (0, 6, 12)) + big(700, 424, '30', 42, '#fff') + big(692, 560, 'the cards', 27))
P('setup.g1.1', f'<rect width="800" height="600" fill="{TAN}"/>' + rect(270, 40, 260, 320, '#fff', 14) + g(torn, 400, 170, 1.35) + big(400, 300, 'a shirt with a', 26) + big(400, 332, 'missing button', 26) + qm(640, 240, 150) + ''.join(rect(6 + k * 114, 430, 106, 150, mats[k][2], 8) + g(mats[k][1], 59 + k * 114, 505, .78) for k in range(7)))
P('setup.g1.3', table_(440) + g(glass(), 230, 320, 1.7) + g(pet(), 570, 320, 1.7) + big(230, 500, 'glass', 31) + big(570, 500, 'plastic', 31) + big(400, 70, 'Tap each one. What do you hear?', 36) + ''.join(path(f'M{x+72},{240+d} q{22},{30} 0,{60}', 'none', 5, RED) for x in (230, 570) for d in (0,)) + qm(400, 320, 110))
P('setup.g1.4', page(60, 80, 680, 430, ()) + ''.join(thin(x, 80, x, 510, INK, 4) for x in (250, 400, 570)) + ''.join(thin(60, y, 740, y, INK, 4) for y in (170, 283, 396)) + ''.join(big(x, 137, n, 29) for x, n in ((155, 'Name'), (325, 'cards'), (485, 'TEST IT'), (655, 'total'))))
P('setup.g2.2', ''.join(rect(20 + k * 127, 60, 121, 130, '#dcecf8' if k % 2 else '#e4f2da', 4) + big(50 + k * 127, 98, str(25 + k), 28) for k in range(6)) + big(715, 176, 'HOME', 29, GREEN) + circ(742, 108, 23, RED) + ar(560, 250, 690, 206) + big(390, 275, 'the first one home', 30) + rect(200, 330, 400, 220, '#fdf0a8', 4) + big(400, 390, 'This week our family', 31) + thin(240, 450, 560, 450, INK, 4) + thin(240, 510, 560, 510, INK, 4))
P('setup.p1.1', table_(470) + path('M90,150 L250,150 L230,370 L110,370Z', '#e8f3f6') + path('M97,220 L243,220 L230,368 L110,368Z', '#b4b0aa') + rect(84, 128, 172, 26, '#4a4f66', 5) + rect(96, 370, 148, 96, '#d9603f', 10) + circ(170, 418, 20, '#fff') + big(170, 520, 'mixer, for a grown-up', 27).replace('x="170"', 'x="175"') + ar(280, 260, 350, 300) + path('M370,320 L770,320 L740,466 L400,466Z', BLUE) + el(570, 320, 200, 32, '#b4b0aa') + big(570, 270, 'pulp: grey porridge', 29) + big(570, 520, '1 part pulp, 3 parts water', 27))
P('setup.p1.3', rect(470, 40, 260, 180, '#cfe9f7', 4) + thin(600, 40, 600, 220) + thin(470, 130, 730, 130) + path('M430,30 L500,30 Q490,130 440,236 L430,236Z', '#f3c9a0') + big(230, 120, 'shade and moving air', 30) + poly([(60, 330), (740, 330), (790, 560), (10, 560)], '#a9c9ec') + poly([(130, 370), (370, 364), (362, 500), (112, 506)], '#b4b0aa') + poly([(440, 364), (670, 370), (690, 506), (446, 500)], '#b4b0aa') + big(240, 448, 'wet sheet', 30) + big(565, 448, 'wet sheet', 30) + big(400, 546, 'cloth', 29))
P('setup.p1.4', table_(420) + poly([(210, 110), (560, 90), (575, 440), (215, 455)], '#cfc8b8') + poly([(210, 110), (170, 140), (178, 480), (215, 455)], '#b4ad9c') + ''.join(thin(235 + (k * 83) % 290, 130 + (k * 59) % 280, 250 + (k * 83) % 290, 126 + (k * 59) % 280, '#948d7c', 3) for k in range(26)) + big(388, 250, 'Thank you,', 44, TEAL) + thin(290, 330, 490, 330, INK, 4) + g(pencil(-35), 670, 380, 1.4) + big(400, 540, 'Write their name on the line.', 30))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))

# Birds: beaks, feet and dinosaurs (sci.animals.birds.L4): python3 rw_birds_l4.py <out>
import math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
exec(open(os.path.join(H, 'rw_birds_l1.py')).read().split("\nb = bg(")[0])  # the birds, arrows and labels of the L1 lesson
from l45_h4 import dashed
out.clear()
CREAM, MUD, ICE, BONE, KER, GREY = '#fff6e0', '#7a5436', '#d6ecf7', '#f7efdc', '#4a4650', '#8f8f98'
def fat(x, y, L): return f'<polygon points="{x-9},{y} {x+9},{y} {x+9},{y+L-26} {x+22},{y+L-26} {x},{y+L} {x-22},{y+L-26} {x-9},{y+L-26}" fill="{RED}"/>'
def tube(p, w, f): return ''.join(f'<polyline points="{" ".join(f"{x},{y}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round" stroke-linejoin="round"/>' for c, k in ((INK, w + 6), (f, w)))
def claw(x, y, r=0, s=1, f=KER): return g(path('M-7,-9 C12,-12 26,0 26,20 C16,8 4,6 -7,9 Z', f), x, y, s, r)
def panel(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)
def clip(x, y, w, h, b):
    N[0] += 1; return f'<clipPath id="k{N[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#k{N[0]})">{b}</g>'
def q(x, y, s=80, c=TEAL): return big(x, y, '?', s, c)
BK = {
    'cone': ('M40,-30 L98,4 L40,34 Z', 'M44,4 L96,4'), 'thin': ('M44,-10 C90,-16 138,0 158,52 C122,14 90,8 44,12 Z', 'M46,1 C90,-2 124,12 154,46'),
    'hook': ('M40,-32 C86,-36 110,-10 92,38 C86,16 70,18 40,26 Z', 'M44,8 C62,6 76,8 88,14'), 'flat': ('M42,-22 C76,-2 120,-8 138,4 C146,18 130,24 112,22 C86,22 62,28 42,26 Z', 'M46,8 L130,12'),
    'chisel': ('M42,-22 L138,-2 L138,8 L42,26 Z', 'M44,3 L136,3'), 'long': ('M44,-14 L236,-3 L236,5 L44,14 Z', 'M44,1 L232,1'),
    'mid': ('M40,-26 C86,-26 112,-4 124,12 L40,26 Z', 'M44,4 L118,10'), 'short': ('M44,-18 L84,2 L44,20 Z', 'M46,2 L80,2')}
def hd(x, y, s, f, beak, bc, cap=None, throat=None, extra='', neck=True):
    N[0] += 1; n = N[0]; a, m = BK[beak]
    b = path('M-46,-10 C-60,50 -84,80 -92,120 L44,120 C30,80 34,50 46,16 Z', f) if neck else ''
    b += f'<path class="o" d="{a}" fill="{bc}"/>' + path(m, 'none', 3)
    b += f'<clipPath id="q{n}"><circle cx="0" cy="0" r="52"/></clipPath><circle cx="0" cy="0" r="52" fill="{f}"/><g clip-path="url(#q{n})">' + (f'<ellipse cx="0" cy="-36" rx="60" ry="26" fill="{cap}"/>' if cap else '') + (f'<ellipse cx="34" cy="40" rx="34" ry="24" fill="{throat}"/>' if throat else '') + '</g>'
    b += path('M-50,14 A52,52 0 1 1 44,28', 'none') + circ(14, -10, 9, WHITE) + dot(16, -10, 5) + extra
    return g(b, x, y, s)
crest = path('M-30,-42 C-50,-70 -62,-84 -80,-92 C-40,-100 10,-80 30,-42 Z', '#d9402c')
HD = dict(sparrow=lambda x, y, s: hd(x, y, s, '#c9a27a', 'cone', '#3a3030', '#8d8f96', '#3a3030'), sunbird=lambda x, y, s: hd(x, y, s, '#3b2f78', 'thin', '#22222a'),
    kite=lambda x, y, s: hd(x, y, s, '#8a5f3c', 'hook', '#4a4650', extra=path('M42,-30 C56,-32 60,-20 58,-8 L42,-4 Z', YEL, 3)), duck=lambda x, y, s: hd(x, y, s, '#c9a985', 'flat', '#33343c', '#6b4f38', extra=path('M122,-3 C142,0 146,20 126,23 Z', YEL, 3) + ''.join(thin(62 + i * 9, 10, 62 + i * 9, 17, WHITE, 2) for i in range(7))),
    wood=lambda x, y, s: hd(x, y, s, '#efe6d2', 'chisel', '#3c3c46', extra=crest + path('M-46,18 L40,2', 'none', 7)), godwit=lambda x, y, s: hd(x, y, s, '#b9855a', 'long', '#e39a86', '#9a6a44', extra=poly([(170, -7), (236, -3), (236, 5), (170, 8)], '#3c3540')),
    crow=lambda x, y, s: hd(x, y, s, '#33363f', 'mid', '#15161b', '#22242b', '#7d8088'), parakeet=lambda x, y, s: hd(x, y, s, '#5fb04a', 'hook', '#d9402c'), fisher=lambda x, y, s: hd(x, y, s, '#8a3b22', 'long', '#d9402c', None, WHITE),
    finch=lambda x, y, s, d=1: hd(x, y, s, '#5d5349', 'cone', '#2f2b2b').replace('M40,-30 L98,4 L40,34 Z', f'M40,{4-30*d:.0f} L{98},4 L40,{4+30*d:.0f} Z'))
def godwit(x, y, s=1, **k):
    BEAK['god'] = lambda c: poly([(120, -82), (330, -62), (330, -57), (118, -62)], c) + poly([(262, -68), (330, -62), (330, -57), (262, -60)], '#3c3540')
    return g(''.join(line([(a, 60), (a - 8, 130), (a + 4, 200)], 6, 'stroke="#4c5a50"') + line([(a - 22, 204), (a + 4, 200), (a + 44, 206)], 5, 'stroke="#4c5a50"') + line([(a + 4, 200), (a + 34, 214)], 5, 'stroke="#4c5a50"') for a in (-6, 34)), x, y, s) + bird(x, y, s, **{**dict(body='#b9855a', belly='#e6d3bb', wing='#8d6a4c', beak='god', bc='#e39a86', legs=False, tail=.5), **k})
def dino(x, y, s=1, f='#a9793f', w='#8a5f2e', teeth=True, fuzz=None, rings=False, arm=1, flip=False, rot=0):
    sil = 'M-280,-46 C-180,-58 -100,-84 -24,-82 C36,-80 58,-104 80,-140 C92,-164 128,-170 160,-156 L204,-136 C210,-124 204,-116 192,-114 L142,-110 C122,-100 114,-70 98,-42 C82,-10 30,8 -20,2 C-90,-4 -180,-26 -280,-46 Z'
    N[0] += 1; n = N[0]
    leg = lambda c: path('M-40,-44 C-30,-76 40,-70 38,-22 C36,10 24,30 10,46 L-10,34 C-34,10 -48,-10 -40,-44 Z', c) + tube([(0, 40), (-24, 76), (-6, 118)], 11, c) + tube([(-6, 118), (34, 122)], 8, c) + tube([(-6, 118), (22, 132)], 8, c) + tube([(-6, 118), (4, 136)], 7, c)
    b = ''
    if fuzz: b += ''.join(thin(a, c, a - 16, c - 15, fuzz, 4) for a, c in [(-280 + i * 15, -46 - 34 * math.sin(min(1, i / 17) * 1.57)) for i in range(18)] + [(0 + i * 12, -81 - 3 * i) for i in range(5)] + [(56 + i * 7, -106 - 11 * i) for i in range(5)])
    b += g(leg(w), 30, 2, .96) + f'<clipPath id="d{n}"><path d="{sil}"/></clipPath><path d="{sil}" fill="{f}"/>'
    if rings: b += f'<g clip-path="url(#d{n})">' + ''.join(f'<rect x="{-270 + i * 32}" y="-120" width="15" height="130" fill="#f0dcc0"/>' for i in range(6)) + '</g>'
    b += f'<path class="o" d="{sil}" fill="none"/>' + leg(f) + path('M204,-130 L142,-126', 'none', 3)
    if teeth: b += ''.join(poly([(k, -129), (k + 5, -120), (k + 10, -129)], WHITE).replace('class="o"', 'stroke="#1f2440" stroke-width="1.5"') for k in range(154, 196, 11))
    b += g(tube([(0, 0), (26, 22), (48, 10)], 9, w) + ''.join(thin(48, 10, 62, 10 + d, KER, 4) for d in (-4, 5, 14)), 74, -44, arm)
    b += circ(128, -146, 7, WHITE) + dot(130, -146, 4)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def quill(x, y, n=7, L=70, r0=20, f='#6f4f2c'): return ''.join(g(path(f'M0,0 C8,{L*.3:.0f} 8,{L*.8:.0f} 0,{L} C-8,{L*.8:.0f} -8,{L*.3:.0f} 0,0 Z', f, 2), x - i * 8, y + i * 2, 1, r0 + i * 9) for i in range(n))
def raptor(x, y, s=1, **k): return g(dino(0, 0, 1, '#b98a52', '#8f673a', fuzz='#7c5a30', **k) + quill(112, -26, 6, 66, 10), x, y, s)
def sciss(x, y, s=1, a=14, L=400, marks=False):
    def half(sg):
        bl = poly([(-20, -12), (L * .2, -15), (L, -3), (L, 3), (-20, 12)], '#cfd6df') + path(f'M-16,0 L-70,{sg*6}', 'none', 22) + path(f'M-16,0 L-70,{sg*6}', 'none', 15, '#e8743b' if sg > 0 else '#4aa3df') + f'<ellipse cx="-118" cy="{sg*16}" rx="50" ry="34" fill="none" stroke="{INK}" stroke-width="22"/><ellipse cx="-118" cy="{sg*16}" rx="50" ry="34" fill="none" stroke="{"#e8743b" if sg > 0 else "#4aa3df"}" stroke-width="15"/>'
        if marks and sg < 0: bl += ''.join(rect(m * L - 5, -19, 10, 32, RED, 2) for m in (.22, .56, .9))
        return f'<g transform="rotate({a*sg})">{bl}</g>'
    return g(half(1) + half(-1) + circ(0, 0, 12, GREY) + thin(-6, -5, 6, 5), x, y, s)
def page(x, y, w, h, hd=''): return rect(x, y, w, h, WHITE, 8) + f'<rect x="{x+26}" y="{y+4}" width="3" height="{h-8}" fill="#e39a86"/>'
def myst(x, y, r=44): return circ(x, y, r, '#fff1b8') + big(x, y + r * .36, '?', r * 1.15, TEAL)

# ---------- opening
b = bg('#eaf3ea') + floor(470, '#a88458') + sparrow(150, 434, .36) + el(208, 411, 7, 5, YEL) + godwit(430, 302, .84) + myst(190, 300, 50)
put('hook', b + big(400, 60, 'Who can crack the grain?', 38) + big(165, 540, 'sparrow', 32) + big(480, 540, 'godwit', 32))

# ---------- cards
b = bg(CREAM) + g(path('M-60,-30 C-90,60 -120,130 -130,200 L70,200 C40,130 50,80 70,40 Z', '#7d8088') + circ(0, 0, 90, '#33363f') + path('M62,-54 C170,-62 260,-20 300,26 L76,20 Z', KER) + path('M72,-30 C160,-36 220,-10 262,12 L80,10 Z', BONE) + path('M76,28 L286,38 C220,70 140,80 64,66 Z', KER) + path('M84,40 L236,46 C190,58 140,62 84,56 Z', BONE) + circ(66, 22, 13, RED) + circ(10, -24, 15, WHITE) + dot(14, -24, 8), 220, 290)
put('expl.0', b + tag(430, 130, 'keratin outside, like your nails', 400, 245) + tag(570, 480, 'thin bone inside', 420, 338) + tag(250, 530, 'hinge', 284, 318) + big(620, 320, 'two halves', 28, TEAL) + big(400, 62, "A crow's beak, cut open", 36))
b = bg(CREAM)
for i, (n, t, sc) in enumerate([('sparrow', 'cracks seeds', .8), ('sunbird', 'drinks nectar', .8), ('kite', 'tears meat', .8), ('duck', 'strains water', .78), ('wood', 'cuts bark', .74), ('godwit', 'searches in mud', .62), ('crow', 'a bit of everything', .8)]):
    w, x, y = (186, 12 + i * 197, 30) if i < 4 else (252, 12 + (i - 4) * 262, 320)
    b += panel(x, y, w, 250) + clip(x + 2, y + 2, w - 4, 246, HD[n](x + w / 2 - (60 if n == 'godwit' else 44 if n == 'sunbird' else 30), y + 82, sc if n != 'sunbird' else .68)) + f'<rect x="{x+3}" y="{y+164}" width="{w-6}" height="82" rx="10" fill="#fff"/>' + big(x + w / 2, y + 196, {'wood': 'woodpecker'}.get(n, n), 28) + big(x + w / 2, y + 230, t, 24, TEAL)
put('expl.1', b)
def force(x, y, t, L, lab, lx, ly): return arr(x, y, x, y + L, RED, t) + big(lx, ly, lab, 27, RED)
b = bg(CREAM) + sciss(240, 170, .95, 12, 440) + big(110, 290, 'scissors', 30) + big(190, 84, 'screw = hinge', 27) + thin(200, 92, 238, 156)
b += g(path('M-70,-50 C-110,40 -130,90 -140,150 L60,150 C40,100 40,80 60,50 Z', '#7d8088') + circ(0, 0, 78, '#33363f') + path('M46,-54 C190,-90 340,-90 420,-82 L56,10 Z', KER) + path('M60,22 L420,112 C330,110 170,90 46,60 Z', KER) + circ(52, 16, 12, RED) + circ(2, -24, 13, WHITE) + dot(6, -24, 7), 188, 420) + tag(440, 548, 'hinge', 240, 438)
b += fat(350, 62, 76) + big(370, 46, 'strong here', 28, RED) + arr(630, 56, 630, 98, RED, 5) + big(648, 46, 'weak here', 28, RED)
b += fat(350, 290, 76) + arr(590, 282, 590, 328, RED, 5) + big(660, 440, 'beak', 32)
put('expl.2', b)
def arc(cx, cy, r, a1, a2, col, w=6):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = p(a1), p(a2); d = 1 if a2 > a1 else -1; t = math.radians(a2); h = 20
    ex, ey = -math.sin(t) * d, math.cos(t) * d
    return path(f'M{x1:.0f},{y1:.0f} A{r},{r} 0 0 {1 if d > 0 else 0} {x2:.0f},{y2:.0f}', 'none', w, col) + f'<polygon points="{x2+ex*h:.0f},{y2+ey*h:.0f} {x2+ey*11:.0f},{y2-ex*11:.0f} {x2-ey*11:.0f},{y2+ex*11:.0f}" fill="{col}"/>'
b = bg(CREAM) + g(poly([(0, -14), (520, -4), (520, 4), (0, 14)], '#cfc8c2'), 130, 330, 1, -24) + poly([(130, 312), (650, 326), (650, 334), (130, 348)], KER) + circ(130, 330, 18, RED)
b += arc(130, 330, 130, -24, -6, RED) + arc(130, 330, 490, -24, -3, RED) + big(130, 400, 'hinge', 30) + big(300, 400, 'moves a little', 30, RED) + big(590, 400, 'moves a lot', 30, RED) + big(300, 130, 'open', 28, GREY) + big(430, 306, 'shut', 28) + big(400, 500, 'One half of a beak, closing', 34)
put('expl.2.0', b)
b = bg(CREAM) + panel(12, 20, 776, 250) + panel(12, 300, 776, 280)
def scaled(x, y, n, k, s): return HD[n](x, y, s)
b += clip(14, 22, 772, 246, hd(420, 130, .8, '#c9a27a', 'short', '#3a3030', '#8d8f96', '#3a3030')) + dot(420 + .8 * 44, 131, 8, RED) + thin(455, 176, 487, 176, RED, 5) + big(590, 186, 'about 1 cm', 30, RED) + big(160, 120, 'sparrow', 34) + big(160, 158, 'short beak', 27, TEAL) + big(160, 190, 'hard bite', 27, TEAL)
b += clip(14, 302, 772, 276, hd(330, 410, 1.0, '#b9855a', 'short', '#e39a86', '#9a6a44').replace('M44,-18 L84,2 L44,20 Z', 'M44,-14 L364,-3 L364,5 L44,14 Z').replace('M46,2 L80,2', 'M46,1 L360,1')) + poly([(600, 407), (694, 408), (694, 415), (600, 417)], '#3c3540') + dot(374, 411, 8, RED) + thin(374, 448, 694, 448, RED, 5) + big(534, 486, 'about 10 cm', 30, RED) + big(150, 400, 'godwit', 34) + big(150, 438, 'long beak', 27, TEAL) + big(150, 470, 'far reach', 27, TEAL) + dot(478, 548, 8, RED) + big(494, 557, '= hinge', 27, RED, 'start')
put('expl.3', b)
b = bg(CREAM)
for x0, y0, L, t in ((130, 180, 90, 'short beak'), (130, 430, 480, 'long beak')):
    for sg in (-1, 1): b += g(poly([(0, -11), (L, -3), (L, 3), (0, 11)], KER), x0, y0, 1, 12 * sg)
    dx, dy = L * math.cos(.2094), L * math.sin(.2094)
    b += circ(x0, y0, 15, RED) + thin(x0 + dx + 24, y0 - dy, x0 + dx + 24, y0 + dy, RED, 5) + thin(x0 + dx + 14, y0 - dy, x0 + dx + 34, y0 - dy, RED, 5) + thin(x0 + dx + 14, y0 + dy, x0 + dx + 34, y0 + dy, RED, 5) + big(x0 + dx + 100, y0 - 2, 'gap at', 26, RED) + big(x0 + dx + 100, y0 + 28, 'the tip', 26, RED)
put('expl.3.0', b + big(130, 90, 'short beak', 32, a='start') + big(130, 320, 'long beak', 32, a='start') + big(440, 568, 'both opened by the same amount at the hinge', 28))

LEG = '#d9a24a'
def f_perch(x, y, s=1):
    return g(tube([(-30, -190), (0, -40)], 24, '#6f5d57') + el(0, 24, 205, 24, WOOD) + ''.join(tube([(0, -40), (30 + d * .4, -12 + d * .1), (60 + d * .8, 20), (54 + d * .8, 46)], 17, '#6f5d57') + claw(50 + d * .8, 52, 80, .8) for d in (0, 45, 90)) + tube([(0, -40), (-36, -12), (-46, 24), (-36, 46)], 17, '#6f5d57') + claw(-34, 50, 120, .8), x, y, s)
def f_climb(x, y, s=1):
    return g(rect(-95, -190, 190, 380, WOOD, 4) + ''.join(thin(a, c, a + 8, c + 60, '#6f4526') for a, c in ((-70, -170), (60, -120), (-60, 90), (70, 100), (-80, -20))) + tube([(0, 200), (0, 20)], 24, '#8a8f8a') + ''.join(tube([(0, 20), (a * .5, 20 + (c - 20) * .6), (a, c)], 17, '#8a8f8a') + claw(a, c, r, .9) for a, c, r in ((-26, -100, -90), (30, -100, -60), (-62, 92, 120), (62, 92, 60))), x, y, s)
def f_web(x, y, s=1):
    return g(path('M0,-30 L-100,120 Q-50,96 0,136 Q50,96 100,120 Z', '#f0a04a') + tube([(0, -190), (0, -30)], 24, '#e8743b') + ''.join(tube([(0, -30), (a, c)], 14, '#e8743b') + claw(a, c + 4, 70, .6) for a, c in ((-100, 120), (0, 136), (100, 120))) + tube([(0, -30), (22, -52)], 11, '#e8743b'), x, y, s)
b = bg(CREAM) + ''.join(panel(8 + i * 264, 20, 256, 560) for i in range(3)) + g(f_perch(0, 0, .58), 124, 260) + f_climb(400, 250, .9) + f_web(664, 250, .95)
for i, (t, l1, l2) in enumerate((('perching', '3 toes in front,', '1 behind'), ('climbing', '2 toes up,', '2 toes down'), ('webbed', 'skin between', 'the front toes'))): b += big(136 + i * 264, 480, t, 34) + big(136 + i * 264, 518, l1, 26, TEAL) + big(136 + i * 264, 550, l2, 26, TEAL)
put('expl.4', b)
def f_wade(x, y, s=1): return g(tube([(0, -130), (0, 20)], 15, '#5d6b60') + tube([(0, 20), (-58, 34)], 11, '#5d6b60') + ''.join(tube([(0, 20), (a, c)], 12, '#5d6b60') for a, c in ((150, 6), (130, 46), (62, 66))), x, y, s)
def f_talon(x, y, s=1, f=LEG, blunt=False):
    k = .7 if blunt else 1.7
    cl = (lambda a, c, r: el(a, c, 13, 10, KER, r)) if blunt else (lambda a, c, r: claw(a, c, r, k))
    return g(tube([(0, -130), (0, -20)], 28, f) + tube([(0, -20), (-50, 0), (-74, 24)], 20, f) + cl(-78, 30, 100) + ''.join(tube([(0, -20), (a * .5, -18 + c * .1), (a, c)], 20, f) + cl(a + 4, c + 3, r) for a, c, r in ((92, 10, 20), (58, 40, 30), (16, 50, 45))), x, y, s)
b = bg(CREAM)
P = [(12, 12), (404, 12), (12, 304), (404, 304)]
for (x, y) in P: b += panel(x, y, 384, 284)
b += clip(14, 14, 380, 280, rect(14, 142, 380, 50, MUD, 0) + f_wade(150, 110, .95)) + clip(406, 14, 380, 280, f_talon(590, 88, .9)) + clip(14, 306, 380, 280, f_talon(190, 400, .9, '#a8a09a', True)) + clip(406, 306, 380, 280, rect(406, 440, 380, 50, '#c9a46b', 0) + f_talon(590, 398, .9, '#e0b04a', True))
for (x, y), t, u2 in zip(P, ('godwit: for mud', 'kite: talons', 'vulture: blunt claws', 'hen: for scratching'), ('long toes spread her weight', 'catch and hold an animal', 'only have to walk', 'thick, strong toes')): b += big(x + 192, y + 226, t, 30) + big(x + 192, y + 262, u2, 25, TEAL)
put('expl.5', b)
pad = lambda x, y, r: path(f'M{x},{y} L{x+r},{y-8} A{r},{r*.34:.0f} 0 1 0 {x+r},{y+12} Z', GREEN)
b = bg('#b9dff0') + pad(190, 470, 170) + pad(520, 440, 240) + pad(700, 560, 120)
b += bird(430, 250, 1.05, body='#3a2f33', head='#22242c', belly='#3a2f33', wing='#8a5a34', beak='short', bc='#e6c04a', legs=False, tail=.35, extra=path('M64,-96 L112,-92', 'none', 7, WHITE))
b += ''.join(tube([(a, 306), (a - 12, 370), (c, d)], 9, '#7d8b62') + ''.join(tube([(c, d), (c + e, d + h)], 6, '#7d8b62') + thin(c + e, d + h, c + e * 1.4, d + h * 1.25, INK, 3) for e, h in ((96, -6), (88, 22), (44, 34), (-74, 10))) for a, c, d in ((408, 390, 432), (466, 480, 446)))
put('expl.5.0', b + tag(130, 300, 'very long toes', 318, 441) + big(400, 60, 'A jacana on lotus leaves', 36))
b = bg(CREAM) + el(330, 500, 300, 34, WOOD) + tube([(200, 70), (270, 210), (200, 330), (270, 440)], 54, '#e0b56a') + tube([(270, 440), (350, 452), (420, 484), (416, 524)], 32, '#e0b56a') + tube([(270, 440), (200, 462), (180, 500), (192, 528)], 32, '#e0b56a')
b += path('M196,76 L254,212 L184,332 L252,446 C300,466 372,464 402,488 L400,522', 'none', 8, RED) + tag(360, 130, 'tendon', 222, 138, a='start')
b += circ(610, 250, 150, WHITE) + thin(430, 484, 520, 370, GREY, 3) + clip(480, 200, 260, 110, rect(440, 190, 340, 40, '#f0c0a8', 0) + ''.join(poly([(470 + i * 26, 190), (483 + i * 26, 176), (496 + i * 26, 190)], RED) for i in range(0)))
b += rect(478, 196, 264, 34, RED, 4) + ''.join(el(496 + i * 26, 236, 9, 9, RED) for i in range(10)) + rect(478, 268, 264, 30, '#dcd2c0', 4) + ''.join(poly([(497 + i * 26, 268), (509 + i * 26, 250), (521 + i * 26, 268)], '#dcd2c0') for i in range(9)) + big(610, 180, 'tendon: tiny bumps', 25, RED) + big(610, 334, 'tube: tiny ridges', 25)
put('expl.6', b + big(400, 582, 'the bumps catch on the ridges', 28))
def stones(x, y, seed=2, n=26, w=170): R = random.Random(seed); return ''.join(el(round(x + R.uniform(-w, w)), round(y + R.uniform(-26, 40)), R.randint(9, 20), R.randint(7, 12), R.choice(('#b9a88a', '#9c8d75', '#cabb9e'))) for _ in range(n))
def segg(x, y, r): return g(egg(0, 0, .95, '#c9b78f') + ''.join(dot(a, c, d, '#3f3326') for a, c, d in ((-8, -6, 4), (6, -12, 3), (8, 4, 4), (-4, 10, 4), (0, 0, 3))), x, y, 1, r)
def nest(k, x, y):
    if k == 0: return rect(x - 190, y - 10, 380, 90, '#c9b183', 0) + stones(x, y + 20) + el(x, y + 14, 74, 24, '#a98f63') + segg(x - 28, y + 8, 60) + segg(x + 2, y + 2, 20) + segg(x + 30, y + 10, -60)
    if k == 1: return path(f'M{x-150},{y+80} Q{x-60},{y+20} {x-90},{y-60} M{x+150},{y+80} Q{x+60},{y+20} {x+90},{y-60} M{x},{y+80} L{x},{y+20}', 'none', 9, WOOD) + bulbul(x - 10, y - 38, .55, legs=False) + sticks(x, y + 14, 88, 46, 60, seed=5) + ''.join(el(x + a, y + c, 24, 12, GREEN, r) for a, c, r in ((-120, -50, 30), (-150, 10, -20), (-100, 60, 10), (120, -50, -30), (150, 10, 20), (104, 60, -10), (-60, -84, 50), (128, -96, -40)))
    if k == 2: return path(f'M{x+190},{y-118} Q{x+60},{y-116} {x-30},{y-92}', 'none', 7, WOOD) + ''.join(el(x + a, y - 112 + c, 26, 8, GREEN, r) for a, c, r in ((110, -6, 20), (60, 8, -20), (150, 10, 25))) + path(f'M{x-30},{y-92} C{x-40},{y-60} {x-86},{y-30} {x-80},{y+20} C{x-76},{y+50} {x-40},{y+52} {x-28},{y+40} L{x-30},{y+92} L{x+2},{y+92} L{x+8},{y+20} C{x+14},{y-20} {x-22},{y-60} {x-30},{y-92} Z', '#d2b264') + ''.join(path(f'M{x-74+i*6},{y-10+i*14} Q{x-30},{y+6+i*12} {x+4},{y-14+i*12}', 'none', 2) for i in range(4)) + el(x - 14, y + 92, 16, 5, '#5a4322')
    return rect(x - 190, y - 118, 380, 44, '#b9bcc2', 0) + path(f'M{x-90},{y-74} C{x-90},{y+30} {x+40},{y+40} {x+56},{y-30} L{x+112},{y-30} L{x+112},{y-74} Z', '#9a6a44') + ''.join(circ(x + a, y + c, 11, '#a97a52') for a, c in ((-66, -50), (-44, -56), (-20, -52), (4, -56), (28, -50), (-60, -26), (-36, -30), (-12, -28), (12, -32), (34, -22), (-44, -4), (-20, -2), (4, -6), (-16, 14), (56, -56), (80, -54))) + el(x + 112, y - 52, 8, 20, '#3f2b1c')
NN = (('lapwing', 'eggs look like stones'), ('bulbul', 'a cup inside a bush'), ('baya weaver', 'hangs from a thin tip'), ('red-rumped swallow', 'mud under a bridge'))
def four(size=30):
    b = bg(CREAM)
    for i, (x, y) in enumerate(P): b += panel(x, y, 384, 284, '#eef5ea') + clip(x + 2, y + 2, 380, 280, nest(i, x + 192, y + 122)) + f'<rect x="{x+3}" y="{y+216}" width="378" height="65" rx="12" fill="#fff"/>' + big(x + 192, y + 243, NN[i][0], 27) + big(x + 192, y + 271, NN[i][1], 24, TEAL)
    return b
put('expl.7', four())
def hbill(x, y, s=1, flip=False, body=True):
    b = (path('M-150,60 C-120,-40 -40,-70 20,-60 L60,20 C40,110 -60,120 -150,60 Z', '#26282f') + path('M-150,60 L-260,130 L-230,160 L-110,100 Z', WHITE) + thin(-236, 118, -206, 148, INK, 14) + path('M-40,92 L-30,130 M0,90 L10,130', 'none', 9, '#4c5a50') if body else '') + path('M-6,-46 C0,-90 30,-120 60,-120 L80,-40 L40,20 Z', '#f3e2a0') + circ(72, -96, 40, '#26282f') + path('M98,-122 C180,-130 236,-80 250,-20 C200,-66 150,-76 100,-72 Z', YEL) + path('M70,-132 C100,-156 160,-152 176,-124 C150,-128 120,-124 96,-116 Z', '#f2c94c') + circ(84, -102, 9, WHITE) + dot(86, -102, 5, RED)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
b = bg('#dcebd2') + rect(430, -10, 340, 620, WOOD, 0) + ''.join(thin(x, 0, x + 6, 600, '#7a4f2c') for x in (456, 744)) + path('M462,150 C560,110 720,170 730,320 C740,470 600,520 470,470 Z', '#4b3222')
b += hbill(606, 404, .48, True) + egg(600, 480, .9) + egg(640, 484, .9) + path('M418,150 L474,150 L470,284 L418,290 Z', '#b08a5a') + path('M418,338 L470,334 L474,470 L418,470 Z', '#b08a5a')
b += path('M0,520 Q120,500 300,520', 'none', 20, WOOD) + hbill(190, 392, .9) + circ(412, 372, 13, '#8a3b6a')
put('expl.8', b + tag(300, 90, 'opening closed up', 440, 200) + tag(330, 210, 'narrow slit', 440, 312) + big(200, 574, 'father with a fig', 30) + big(600, 566, 'mother and eggs', 30, WHITE))
def worm(x, y, r=0): return g(f'<path d="M-26,0 Q-14,-16 0,0 T26,0" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-26,0 Q-14,-16 0,0 T26,0" fill="none" stroke="#e59a90" stroke-width="8" stroke-linecap="round"/>', x, y, 1, r)
b = bg(CREAM) + clip(10, 10, 384, 580, rect(0, 0, 400, 330, '#cfe8f5', 0) + rect(0, 330, 400, 270, MUD, 0) + godwit(96, 250, .8 * .62 / .62 * .7, rot=18)) + clip(406, 10, 384, 580, rect(400, 0, 400, 330, '#dfe5ee', 0) + rect(400, 330, 400, 90, ICE, 0) + rect(400, 420, 400, 180, MUD, 0) + ''.join(path(f'M{420+i*70},{345+i%2*30} l20,24 l16,-8', 'none', 3, '#8ab4cc') for i in range(5)) + godwit(480, 236, .56, rot=18)) 
b = bg(CREAM)
for x0, win in ((10, 0), (406, 1)):
    c = rect(x0 - 4, 0, 400, 350, '#dfe5ee' if win else '#cfe8f5', 0) + rect(x0 - 4, 350, 400, 260, MUD, 0) + (rect(x0 - 4, 350, 400, 110, ICE, 0) + ''.join(path(f'M{x0+20+i*72},{374+i%2*40} l20,24 l16,-8', 'none', 3, '#8ab4cc') for i in range(5)) if win else '')
    c += ''.join(worm(x0 + a, d, r) for a, d, r in ((70, 500, 10), (250, 490, -20), (170, 540, 5), (330, 540, 20)))
    hx, hy = x0 + 210, 232 if win else 302
    c += ''.join(tube([(x0 + a, 210), (x0 + a - 8, 280), (x0 + a + 2, 346)], 6, '#4c5a50') + tube([(x0 + a - 14, 350), (x0 + a + 2, 346), (x0 + a + 36, 350)], 5, '#4c5a50') for a in (96, 126))
    c += path(f'M{x0+30},190 C{x0+60},130 {x0+140},110 {x0+170},150 L{hx-4},{hy-36} L{hx+14},{hy+4} L{hx-30},{hy+14} C{x0+160},230 {x0+90},240 {x0+30},190 Z', '#b9855a') + path(f'M{x0+18},196 C{x0+70},140 {x0+120},140 {x0+150},180 C{x0+100},220 {x0+60},210 {x0+18},196 Z', '#8d6a4c')
    L = 168 if not win else 120
    c += g(poly([(0, 20), (-7, 20), (-3, L), (3, L), (8, 20)], '#e39a86') + poly([(-5, L * .7), (-3, L), (3, L), (5, L * .7)], '#3c3540'), hx + 6, hy, 1, -8) + circ(hx, hy, 27, '#b9855a') + circ(hx + 6, hy - 6, 6, WHITE) + dot(hx + 7, hy - 5, 3.5)
    b += clip(x0, 10, 384, 580, c) + big(x0 + 192, 60, 'winter: frozen mud' if win else 'summer: soft mud', 32)
put('expl.9', b + big(598, 440, 'ice', 30, TEAL) + big(202, 582, 'worms', 28, WHITE) + big(598, 582, 'worms', 28, WHITE))

spiky = lambda x, y, s=1: g(''.join(thin(0, 0, 30 * math.cos(a), 30 * math.sin(a), INK, 5) for a in [i * .785 for i in range(8)]) + circ(0, 0, 20, '#8a6a3c'), x, y, s)
b = bg(CREAM) + rect(0, 300, 800, 300, '#dcc28c', 0) + thin(400, 20, 400, 580) + big(200, 60, 'before', 34) + big(600, 60, 'in the drought', 34)
b += HD['finch'](120, 200, .8, .72) + HD['finch'](520, 200, .8, 1.25) + grains(210, 360, 44, '#c8d08a', 150, 3) + grains(210, 400, 44, '#c8d08a', 150, 4) + ''.join(spiky(x, y, .9) for x, y in ((100, 460), (310, 450))) + ''.join(spiky(x, y, .9) for x, y in ((470, 380), (560, 430), (650, 370), (730, 440), (500, 460))) + big(200, 530, 'many small, soft seeds,', 27) + big(200, 562, 'a few hard ones', 27) + big(600, 530, 'almost only', 27) + big(600, 562, 'big, hard seeds', 27) + tag(300, 130, 'shallow beak', 186, 196, 25) + tag(690, 130, 'deep beak', 590, 186, 25)
put('expl.11', b)
b = bg(CREAM) + ''.join((lambda x, y, on: bird(x, y, .34, **(dict(body='#5d5349', wing='#463e36', bc='#2f2b2b', leg='#2f2b2b') if on else dict(body='#e4ded4', wing='#d6cfc3', bc='#d6cfc3', leg='#c9c2b6'))))(72 + (i % 7) * 109, 160 + i // 7 * 150, i in (3, 9, 18)) for i in range(20))
put('expl.11.0', b + big(400, 62, '3 out of every 20 lived', 38) + big(400, 560, '3 dark ones lived, 17 pale ones died', 30, TEAL))
b = bg(CREAM) + ''.join(panel(8 + i * 264, 20, 256, 560) for i in range(3))
for i, ds in enumerate(((.5, 1.3, .7, 1.1, .55, .8), (1.3, 1.1), (1.25, 1.1, 1.3, 1.0))):
    for j, d in enumerate(ds): b += g(HD['finch'](0, 0, 1, d), 66 + i * 264 + (j % 2) * 116, (100 + j // 2 * 130) + (40 if i == 1 else 0), .44)
b += ''.join(big(136 + i * 264, 490 + k * 34, t, 26, INK if k == 0 else TEAL) for i, l in enumerate((('1. All different', 'some beaks deep,', 'some shallow'), ('2. The drought', 'mostly deep beaks', 'are left'), ('3. Their chicks', 'have deep beaks', 'too'))) for k, t in enumerate(l))
b += arr(238, 425, 302, 425) + arr(502, 425, 566, 425)
put('expl.12', b)
b = bg('#eef3e2') + floor(480, '#cdb684') + dino(390, 330, 1.25, '#9a7b4c', '#7b603a', arm=.62)
put('expl.13', b + big(400, 62, 'Tyrannosaurus, a theropod', 36) + tag(640, 340, 'wishbone in here', 478, 276) + tag(140, 540, 'walks on two legs', 372, 440) + tag(600, 560, '3 main toes', 434, 484) + big(160, 200, 'hollow bones', 28))
b = bg(CREAM) + floor(420, '#cdb684') + hen(180, 338, .8) + raptor(590, 325, .7)
b += ''.join(rect(170 + i % 2 * 240, 30 + i // 2 * 62, 220, 48, '#fff1b8', 8) + big(280 + i % 2 * 240, 63 + i // 2 * 62, t, 25) for i, t in enumerate(('feathers', 'wishbone', 'hollow bones', '3 toes in front'))) + big(160, 490, 'hen', 36) + big(590, 490, 'Velociraptor', 36) + big(400, 560, 'both have all four', 32, TEAL)
put('expl.13.0', b)
b = bg('#eef3e2') + path('M110,570 L660,120', 'none', 14, WOOD)
br = lambda v: (110 + 550 * v, 570 - 450 * v)
for v, ex, ey in ((.1, 90, 110), (.3, 244, 346), (.52, 330, 250), (.74, 490, 200)): x, y = br(v); b += path(f'M{x:.0f},{y:.0f} L{ex},{ey}', 'none', 9, WOOD)
b += dashed([(20, 150), (780, 150)], RED, 5)
CR = path('M-160,24 Q-90,-22 20,-20 L70,-26 L164,2 L164,16 L70,24 Q-60,44 -160,24Z', '#8b8a5a') + dot(72, -16, 5) + ''.join(tube([(a, 30), (a - 6, 50)], 9, '#8b8a5a') for a in (-60, 30))
SAU = path('M-150,20 C-90,-10 -60,-30 0,-30 C40,-30 54,-60 70,-110 C76,-134 110,-134 114,-116 C112,-104 96,-106 92,-96 C84,-40 76,10 40,24 L-30,24 C-70,24 -110,22 -150,20 Z', '#7f9a8a') + ''.join(tube([(a, 18), (a, 62)], 16, '#7f9a8a') for a in (-26, 30)) + dot(98, -118, 4)
b += g(CR, 120, 84, .6) + big(120, 54, 'crocodiles', 26) + g(SAU, 244, 306, .6) + dino(330, 218, .26, arm=.6) + raptor(500, 198, .24) + hen(690, 104, .4) + big(590, 60, 'birds', 30)
b += big(400, 136, 'asteroid, 66 million years ago', 25, RED) + tag(470, 520, 'long-necked ones', 258, 388, 26) + tag(620, 420, 'Tyrannosaurus', 364, 292, 26) + tag(640, 330, 'Velociraptor', 503, 220, 26) + arr(764, 560, 764, 220, TEAL, 5) + big(704, 560, 'time', 28, TEAL)
put('expl.13.1', b)
def archae(x, y, s=1): return g(path('M-170,40 L-40,-4 L-40,22 L-170,66 Z', '#8d7b5a') + ''.join(thin(-160 + i * 16, 46 - i * 4, -172 + i * 16, 74 - i * 4, '#6b5a3c', 5) for i in range(8)) + path('M-60,10 C-40,-40 30,-50 60,-66 C70,-100 110,-104 130,-84 L160,-70 L130,-62 C100,-50 90,0 50,26 C10,46 -40,40 -60,10 Z', '#a8946a') + path('M40,-30 C-10,-90 -60,-130 -120,-140 C-110,-80 -70,-10 10,6 Z', '#6b7f9a') + ''.join(thin(-100 + i * 18, -124 + i * 14, -84 + i * 20, -60 + i * 9, INK, 2) for i in range(6)) + tube([(0, 34), (-10, 60), (6, 84), (30, 86)], 6, '#a8946a') + tube([(26, 32), (20, 60), (34, 84), (58, 86)], 6, '#a8946a') + circ(112, -84, 6, WHITE) + dot(113, -84, 3), x, y, s)
b = bg(CREAM) + thin(50, 420, 750, 420, INK, 6) + ''.join(circ(x, 420, 13, RED) + big(x, 470, yr, 36) for x, yr in ((140, '1861'), (400, '1926'), (660, '1996')))
b += archae(140, 310, .66) + g(path('M0,0 C-40,-22 -90,-22 -120,-6 L-120,120 C-90,104 -40,104 0,126 C40,104 90,104 120,120 L120,-6 C90,-22 40,-22 0,0 Z', WHITE) + thin(0, 0, 0, 126) + path('M-82,26 L-60,84 L-38,26', 'none', 7, '#8a5a33') + big(60, 84, '?', 60, RED), 400, 230) + dino(680, 320, .42, '#c0673a', '#a04f28', fuzz='#8a3f1e', rings=True, arm=.5)
put('expl.14', b + big(140, 508, 'Archaeopteryx:', 25) + big(140, 540, 'feathers and teeth', 25, TEAL) + big(400, 508, "Heilmann's book:", 25) + big(400, 540, '"no wishbone"', 25, TEAL) + big(660, 508, 'Sinosauropteryx:', 25) + big(660, 540, 'feathers, no flying', 25, TEAL) + big(400, 70, 'How the answer changed', 38))
b = bg('#eef3e2') + floor(430, '#cdb684') + dino(380, 330, 1.02, '#c0673a', '#a04f28', fuzz='#8a3f1e', rings=True, arm=.5) + hen(690, 380, .5)
put('expl.14.0', b + tag(180, 180, 'short, fluffy feathers', 250, 256) + big(330, 530, 'Sinosauropteryx', 34) + big(700, 530, 'hen', 34) + tag(110, 400, 'rings on the tail', 150, 296))
def citi(x, y, s=1): return g(el(0, 60, 180, 40, '#a98f63') + ''.join(egg(a, 50 + c, .8, '#dfe0cf', 80 + r) for a, c, r in ((-150, 4, 10), (-110, 24, 30), (-60, 34, 10), (0, 36, 0), (60, 34, -10), (112, 24, -30), (150, 4, -10))) + path('M-170,6 L-50,-30 L-40,20 Z', '#8a7a9a') + path('M-90,20 C-80,-50 40,-60 70,-20 C76,-70 70,-110 90,-130 C110,-150 150,-140 156,-116 L146,-96 C120,-96 112,-80 110,-50 C108,10 60,46 0,46 C-50,46 -90,40 -90,20 Z', '#a394b4') + path('M40,-10 C60,20 110,40 160,38 C130,60 50,60 10,20 Z', '#7b6c8e') + ''.join(thin(70 + i * 16, 26 + i * 3, 62 + i * 16, 52, '#5a4d6c', 5) for i in range(6)) + path('M92,-138 C96,-166 130,-164 134,-140 Z', '#d9783c') + circ(124, -122, 6, WHITE) + dot(125, -122, 3), x, y, s)
def curled(x, y, s=1, duck=False):
    f, w = ('#c9a985', '#8a6a4a') if duck else ('#7f9a8a', '#5f7a6a')
    b = (path('M-130,10 L-190,-10 L-120,46 Z', w) if duck else path('M-90,30 C-170,60 -120,96 -10,90 C60,88 110,80 150,54 C110,64 40,66 -20,62 Z', f)) + path('M-140,20 C-130,-50 -40,-76 40,-60 C110,-46 150,-10 130,30 C110,66 -110,72 -140,20 Z', f)
    b += path('M100,-34 C140,-80 100,-116 60,-96 C36,-84 20,-66 6,-44 L44,-34 C60,-52 80,-40 100,-34 Z', f) + path('M-100,-6 C-60,-50 20,-50 50,-26 C20,20 -60,26 -100,-6 Z', w) + path('M58,-82 q10,8 20,0', 'none', 4)
    return g(b, x, y, s)
b = bg(CREAM)
for (x, y) in P: b += panel(x, y, 384, 284)
b += citi(196, 150, .84) + g(el(0, 70, 120, 26, '#c9a04a') + ''.join(egg(a, 58, .8, '#f0dcc0', 80) for a in (-60, 0, 60)) + hen(0, 10, .8, legs=False), 590, 130, 1) + curled(200, 432, 1) + curled(600, 432, 1, True)
put('expl.15', b + ''.join(big(x + 192, y + 262, t, 27) for (x, y), t in zip(P, ('Citipati on a nest', 'a hen on her eggs', 'Mei long, asleep', 'a duck, asleep'))))
mini = lambda x, y, s, r=0: g(dino(0, 0, 1, '#b07a4a', '#8a5a32', fuzz='#7c4f28', arm=1) + quill(112, -30, 7, 90, 0), x, y, s, r)
b = bg(CREAM) + ''.join(panel(8 + i * 264, 20, 256, 560, '#eaf3f8') for i in range(3))
c = rect(20, 90, 34, 380, WOOD, 0) + el(50, 90, 80, 44, GREEN) + mini(150, 270, .34, 20) + dashed([(70, 150), (110, 176), (150, 196)], RED, 5) + arr(176, 330, 236, 400) + rect(8, 440, 256, 40, '#c9b17a', 0)
d = rect(272, 440, 256, 40, '#c9b17a', 0) + mini(394, 330, .34, -14) + el(494, 220, 12, 7, '#3f5a3a', 20) + el(486, 212, 14, 5, WHITE, -30) + arr(310, 410, 350, 380)
e = poly([(536, 480), (792, 480), (792, 210)], WOOD) + mini(652, 306, .32, -44) + arr(576, 390, 620, 346)
b += clip(10, 22, 252, 556, c) + clip(274, 22, 252, 556, d) + clip(538, 22, 252, 556, e) + ''.join(f'<rect x="{11+i*264}" y="470" width="250" height="107" rx="12" fill="#fff"/>' + big(136 + i * 264, 514, t, 30) + big(136 + i * 264, 552, v, 25, TEAL) for i, (t, v) in enumerate((('trees down', 'climb, then glide'), ('ground up', 'run, then jump'), ('up a slope', 'flap to grip'))))
put('expl.16', b)
b = bg('#8d8378') + ''.join(el(x, y, 200, 40, '#7b7168', 0, 'style="stroke-width:0"') for x, y in ((160, 90), (520, 150), (700, 60))) + floor(360, '#5f4f40') + g(rect(0, -14, 260, 28, '#2e2620', 4), 60, 350, 1, 12) + g(rect(0, -14, 240, 28, '#2e2620', 4), 520, 330, 1, -14) + rect(400, 230, 26, 140, '#2e2620', 4)
b += bird(230, 440, .8, body='#b08a5c', wing='#8a6a44', bc='#3a3030', rot=24) + bird(560, 470, .8, body='#b08a5c', wing='#8a6a44', bc='#3a3030', flip=True, rot=-20) + grains(390, 540, 22, '#f0dca0', 90, 6)
put('expl.17', b + f'<rect x="30" y="16" width="740" height="56" rx="12" fill="#fff"/>' + big(400, 54, 'After the asteroid: seeds were still in the soil', 30) + f'<rect x="300" y="556" width="180" height="40" rx="10" fill="#fff"/>' + big(390, 586, 'seeds', 28))

# ---------- flashcards
b = bg(CREAM) + panel(12, 60, 380, 430) + panel(408, 60, 380, 430) + clip(14, 62, 376, 426, HD['parakeet'](170, 230, 1.35)) + clip(410, 62, 376, 426, HD['fisher'](520, 230, 1.05)) + f'<rect x="15" y="390" width="374" height="97" rx="12" fill="#fff"/><rect x="411" y="390" width="374" height="97" rx="12" fill="#fff"/>'
put('term.0', b + big(202, 430, 'parakeet', 34) + big(202, 468, 'short and hooked', 27, TEAL) + big(598, 430, 'kingfisher', 34) + big(598, 468, 'long and straight', 27, TEAL) + big(400, 560, 'Two beaks', 36))
b = bg(CREAM) + sciss(260, 290, 1.1, 14, 420)
put('term.1', b + tag(240, 120, 'hinge (a screw)', 260, 276) + tag(600, 100, 'one lever', 540, 216) + tag(600, 520, 'the other lever', 540, 364) + big(400, 50, 'Scissors: two levers', 36))
b = bg('#e3efd9') + nest(1, 0, 0).join(('<g transform="translate(400 300) scale(1.9)">', '</g>'))
put('term.6', b + f'<rect x="130" y="520" width="540" height="60" rx="12" fill="#fff"/>' + big(400, 560, 'a bulbul warming her eggs', 32))
b = bg('#f3ead2') + floor(430, '#cdb684') + dino(200, 346, .62, '#9a7b4c', '#7b603a', arm=.6) + dino(450, 368, .42, '#a86a42', '#87512f', arm=.45) + raptor(620, 388, .3) + hen(740, 396, .32)
put('term.10', b + big(150, 486, 'Tyrannosaurus', 26) + big(400, 530, 'Rajasaurus', 26) + big(590, 486, 'Velociraptor', 26) + big(740, 530, 'hen', 26) + big(400, 64, 'Four theropods', 38) + big(400, 584, '(not to scale)', 24, GREY))
b = bg('#e6f1e2') + hen(260, 330, 1.35) + circ(372, 320, 48, '#fff1b8') + path('M352,296 L372,348 L392,296', 'none', 9, '#b9a16a') + thin(420, 312, 560, 260) + circ(650, 260, 110, WHITE) + path('M606,190 C620,240 634,290 650,336 C666,290 680,240 694,190 C674,216 664,262 650,296 C636,262 626,216 606,190 Z', BONE)
put('term.11', b + big(650, 420, 'wishbone', 34) + big(260, 530, 'at the front of her chest', 30) + big(400, 64, 'V-shaped: two collarbones joined', 32))
b = bg('#f3e6c4') + floor(430, '#dcc28c') + HD['finch'](180, 250, 1.3, 1.3) + HD['finch'](560, 250, 1.3, .6) + spiky(330, 258, 1.1) + spiky(720, 258, 1.1)
put('term.12', b + big(200, 480, 'deep beak:', 32) + big(200, 520, 'cracks the hard seed', 28, TEAL) + big(590, 480, 'shallow beak:', 32) + big(590, 520, "can't crack it", 28, TEAL) + big(400, 64, 'Two finches in a dry year', 36))

# ---------- steps
b = bg('#efe6d2') + page(110, 40, 580, 520) + big(420, 100, 'My bird', 38) + rect(170, 130, 480, 170, CREAM, 8) + big(410, 222, 'draw the beak here', 28, GREY)
put('setup.a1.1', b + rect(170, 330, 230, 180, CREAM, 8) + rect(420, 330, 230, 180, CREAM, 8) + big(285, 370, 'toes in front', 27) + big(535, 370, 'toes behind', 27) + q(285, 470) + q(535, 470))
b = bg('#efe6d2') + page(60, 40, 680, 520) + thin(414, 60, 414, 540) + big(250, 104, 'What the beak did', 29) + big(576, 104, 'What the feet did', 29) + ''.join(thin(a, 170 + i * 66, a + 280, 170 + i * 66, '#a9c3d8') for a in (108, 436) for i in range(6))
put('setup.a1.2', b + big(120, 160, '1.', 27, GREY, 'start') + big(448, 160, '1.', 27, GREY, 'start') + big(120, 226, '2.', 27, GREY, 'start') + big(448, 226, '2.', 27, GREY, 'start'))
b = bg('#2c3560') + circ(660, 110, 50, '#f6efcf') + ''.join(dot(x, y, 3, WHITE) for x, y in ((90, 80), (200, 150), (330, 60), (480, 130), (560, 50), (740, 240), (60, 260))) + path('M0,470 Q400,440 800,476', 'none', 26, WOOD) + myna(360, 350, 1.15, extra=path('M102,-88 Q116,-86 112,-72 L102,-76 Z', YEL, 2) + el(98, -80, 11, 11, '#22222a', 0, 'style="stroke-width:0"') + path('M90,-80 q9,7 18,0', 'none', 4, WHITE)) + myst(620, 320, 56)
put('setup.a2.0', b)
SK = '#c68f63'
def arm(x, y, a, hand):  # elbow at (x,y) on the table
    return rect(x - 30, y - 210, 60, 220, SK, 26) + g(rect(-38, -110, 76, 124, SK, 30) + hand, x, y - 212, 1, a)
b = bg(CREAM) + rect(40, 500, 720, 36, WOOD, 6)
for x0, a, t, s in ((210, -46, 'bend it back', -1), (590, 46, 'then forward', 1)): b += arm(x0, 498, a, circ(0, -128, 46, '#fff1b8') + big(0, -110, '?', 54, TEAL)) + arc(x0, 290, 190, -90 + s * 4, -90 + s * 34, RED) + big(x0, 60, t, 34)
put('setup.a2.1', b + big(400, 576, 'elbow on the table, hand loose', 30) + big(400, 400, 'watch your', 26, TEAL) + big(400, 432, 'fingers', 26, TEAL))
fing = lambda f=SK: ''.join(rect(-36 + i * 19, -176 + abs(i - 1.5) * 12, 17, 92, f, 8) for i in range(4))
b = bg(CREAM) + g(fing() + rect(-38, -100, 76, 116, SK, 26) + rect(30, -70, 20, 66, SK, 10, 'transform="rotate(30 40 -20)"') + rect(-30, 0, 60, 300, SK, 20), 250, 260, 1.15) + g(rect(-44, -20, 20, 110, '#a86c44', 10) + rect(-20, -30, 20, 120, '#a86c44', 10) + rect(-50, 74, 200, 74, '#a86c44', 30) + rect(110, 74, 260, 74, '#e8743b', 16), 330, 290, 1, 60)
b = bg(CREAM) + g(fing() + rect(-38, -100, 76, 116, SK, 26) + rect(-54, -70, 20, 66, SK, 10, 'transform="rotate(-30 -44 -20)"') + rect(-30, 0, 60, 300, SK, 20), 300, 250, 1.15) + g(rect(0, -36, 110, 24, '#a86c44', 12) + rect(0, -8, 116, 24, '#a86c44', 12) + rect(92, -44, 110, 92, '#a86c44', 30) + rect(180, -40, 220, 84, '#e8743b', 16), 290, 326)
put('setup.a2.3', b + tag(110, 400, 'feel here', 290, 332) + thin(440, 110, 346, 110, RED, 4) + big(600, 118, 'wiggle these fingers', 30, RED))
def kid(x, y, s=1): return girl(x, y, s)
b = bg('#cfe8f5') + floor(480, '#c9a79a') + g(rect(0, 0, 0, 0, WHITE, 0), 0, 0) + pigeon(220, 240, 1.1, legs=False) + tube([(230, 300), (258, 350), (226, 404), (256, 470)], 10, '#d9534f') + tube([(256, 470), (310, 474)], 8, '#d9534f') + tube([(256, 470), (296, 484)], 8, '#d9534f') + tube([(256, 470), (222, 480)], 7, '#d9534f') + myst(140, 406, 34) + thin(174, 406, 218, 404)
b += tube([(560, 120), (566, 280), (560, 420)], 46, '#4a6fa5') + tube([(560, 420), (574, 470)], 30, SK) + path('M552,400 C540,430 560,450 590,462 L640,466 C650,478 640,484 620,484 L588,484 C560,470 536,440 536,410 Z', SK) + myst(470, 430, 34) + thin(504, 430, 544, 430)
put('setup.a3.1', b + big(220, 60, 'her leg', 32) + big(580, 60, 'your leg, on tiptoe', 32) + big(400, 560, 'Which joint points back?', 34))
FE = ('feathers', 'scaly feet', 'claws on toes', '3 toes in front', 'walks on toes', 'lays hard eggs', 'sits on eggs', 'wishbone')
b = bg('#efe6d2') + rect(30, 20, 740, 560, WHITE, 8) + ''.join(thin(x, 20, x, 580) for x in (290, 420, 590)) + thin(30, 78, 770, 78) + big(160, 58, 'feature', 27) + big(355, 58, 'bird', 27) + big(505, 58, 'my guess', 27) + big(680, 58, 'fossils', 27)
b += ''.join(big(48, 122 + i * 61, t, 26, a='start') + thin(30, 142 + i * 61, 770, 142 + i * 61, '#a9c3d8', 2) + path(f'M340,{112+i*61} l12,12 l22,-28', 'none', 6, GREEN) for i, t in enumerate(FE))
put('setup.a3.3', b + q(680, 340, 90))
hole = lambda x, y: rect(x - 60, y - 118, 190, 240, WOOD, 0) + el(x + 30, y - 10, 44, 70, '#b08a5a') + rect(x + 24, y - 44, 11, 66, '#2b1c12', 5)
b = bg(CREAM); K = (0, 2, 3)
for i, (x, y) in enumerate(P): b += panel(x, y, 384, 284, '#eef5ea') + clip(x + 2, y + 2, 380, 280, nest(K[i], x + 192, y + 122) if i < 3 else hole(x + 160, y + 120) + ''.join(thin(x + 112 + a, y + 4, x + 116 + a, y + 230, '#7a4f2c') for a in (0, 166))) + f'<rect x="{x+3}" y="{y+216}" width="378" height="65" rx="12" fill="#fff"/>' + big(x + 192, y + 243, ('open stony ground', 'tree with snakes', 'under a bridge', 'old tree hole')[i], 27) + big(x + 192, y + 271, ('lapwing', 'baya weaver', 'red-rumped swallow', 'great hornbill')[i], 24, TEAL)
put('setup.a4.2', b)
cupn = lambda x, y, d=0: rect(x - 90, y - 120, 22, 230, '#c99a62', 2) + path(f'M{x-68},{y-30} C{x-60},{y+60+d} {x+40},{y+60} {x+66},{y-30} Z', '#7a5436') + ''.join(circ(x - 54 + i * 21, y - 30, 11, '#8f6645') for i in range(6))
b = bg(CREAM) + ''.join(panel(8 + i * 264, 90, 256, 490) for i in range(3)) + big(400, 60, 'Change one thing', 38)
b += cupn(150, 290) + ''.join(thin(110 + i * 17, 290 + (i % 3) * 12, 126 + i * 17, 276 + (i % 3) * 14, YEL, 4) for i in range(6)) + cupn(414, 290) + path('M346,250 L346,370 C380,360 400,330 408,262 Z', '#5f3f26') + cupn(700, 260) + g(circ(0, 0, 44, WHITE) + thin(0, 0, 0, -30) + thin(0, 0, 20, 8), 664, 400)
put('setup.c1.3', b + ''.join(big(136 + i * 264, 490, t, 28) + big(136 + i * 264, 526, v, 25, TEAL) for i, (t, v) in enumerate((('mix in grass', 'dry and short'), ('thicker here', 'at the cardboard'), ('wait longer', 'between rows')))))
W3 = ('near the hinge', 'middle', 'tips')
pos = lambda m, a, L, s, x, y, sg=-1: (x + s * m * L * math.cos(math.radians(a)), y + sg * s * m * L * math.sin(math.radians(a)))
b = bg('#f0e4c8') + sciss(230, 300, 1.1, 14, 440)
for m, t, tx in zip((.22, .56, .9), W3, (330, 520, 690)): x, y = pos(m, 14, 440, 1.1, 230, 300); b += tag(tx, 110, t, round(x), round(y) - 12)
put('setup.e1.0', b + tag(230, 470, 'screw = hinge', 230, 312) + big(560, 500, 'Which cuts best?', 36, TEAL))
b = bg('#f0e4c8') + sciss(210, 150, .9, 7, 460, True) + big(480, 60, '3 red marks', 30, RED)
for i in range(5):
    h = 5 + 2 ** i * 7; x = 60 + i * 145; b += rect(x, 490 - h, 108, h, '#f4f1ea', 2) + ''.join(thin(x + 4, 490 - h + 5 + j * 7, x + 104, 490 - h + 5 + j * 7, '#a9a49a', 2) for j in range(1, 2 ** i)) + big(x + 54, 530, f'{i+1} fold' + ('s' if i else ''), 27)
put('setup.e1.1', b + big(400, 582, 'How many layers does each one have?', 30, TEAL))
b = bg('#f0e4c8') + g(rect(0, -58, 190, 120, '#f4f1ea', 4) + ''.join(thin(6, -46 + j * 12, 184, -46 + j * 12, '#c9c3b6', 2) for j in range(9)), 606, 300) + sciss(210, 300, 1.05, 9, 440)
for m, t, tx, n in zip((.9, .56, .22), ('1st: tips', '2nd: middle', '3rd: near hinge'), (650, 455, 250), (1, 2, 3)): x, y = pos(m, 9, 440, 1.05, 210, 300); b += tag(tx, 130 if n != 2 else 170, t, round(x), round(y) - 6, 28)
put('setup.e1.2', b + big(400, 500, 'one hand, one squeeze', 36, TEAL) + big(400, 550, 'paper only at the place you are testing', 28))
b = bg('#f0e4c8') + sciss(200, 300, 1.05, 28, 400)
for m in (.22, .56, .9): (x, y), (x, y2) = pos(m, 28, 400, 1.05, 200, 300), pos(m, 28, 400, 1.05, 200, 300, 1); b += dashed([(round(x), round(y)), (round(x), round(y2))], RED, 6)
x = pos(.9, 28, 400, 1.05, 200, 300)[0]; b += rect(x + 24, 104, 50, 392, '#f2c94c', 4) + ''.join(thin(x + 24, 112 + i * 20, x + (48 if i % 5 == 0 else 38), 112 + i * 20, INK, 2) for i in range(19))
put('setup.e1.3', b + big(600 + 90, 300, 'ruler', 30) + big(400, 560, 'Measure all 3 gaps', 36, TEAL) + big(250, 60, 'open as wide as they go', 30))
def table(heads, rows, xs, title=None, x0=40, w=720, y0=90, rh=100):
    b = bg('#efe6d2') + rect(x0, y0, w, rh * (len(rows) + 1), WHITE, 8) + ''.join(thin(x0, y0 + rh * (i + 1), x0 + w, y0 + rh * (i + 1)) for i in range(len(rows))) + ''.join(thin(x, y0, x, y0 + rh * (len(rows) + 1)) for x in xs[1:-1])
    for i, hs in enumerate(heads): b += ''.join(big((xs[i] + xs[i + 1]) / 2, y0 + rh / 2 + 10 + (k - (len(hs) - 1) / 2) * 30, t, 25) for k, t in enumerate(hs))
    for j, r_ in enumerate(rows): b += big(xs[0] + 18, y0 + rh * (j + 1.5) + 9, r_, 27, a='start') + ''.join(q((xs[i] + xs[i + 1]) / 2, y0 + rh * (j + 1.5) + 18, 50) for i in range(1, len(heads)))
    return b
put('setup.e1.4', table((('place',), ('thickest stack', 'cut (layers)'), ('gap when', 'open (cm)')), W3, (40, 300, 540, 760)))
b = bg(CREAM) + clip(0, 0, 800, 250, hd(184, 150, 1.0, '#c9a27a', 'short', '#3a3030', '#8d8f96', '#3a3030')) + clip(0, 250, 800, 230, hd(184, 370, 1.0, '#b9855a', 'short', '#e39a86', '#9a6a44').replace('M44,-18 L84,2 L44,20 Z', 'M44,-14 L514,-3 L514,5 L44,14 Z').replace('M46,2 L80,2', 'M46,1 L510,1'))
b += ''.join(thin(228 + i * 47, 500, 228 + i * 47, 520, INK, 4) + big(228 + i * 47, 550, str(i), 26) for i in range(11)) + thin(228, 500, 698, 500, INK, 4) + big(744, 550, 'cm', 26) + dashed([(228, 60), (228, 495)], RED, 4)
put('setup.e1.5', b + big(330, 120, 'sparrow', 32, a='start') + big(330, 330, 'godwit', 32, a='start') + big(228, 44, 'hinge', 28, RED) + big(560, 220, 'Who can crack a seed?', 32, TEAL))
bowl = lambda x, y, s=1, c=MUD: g(path('M-130,-50 C-120,60 -70,90 0,90 C70,90 120,60 130,-50 Z', '#c9ced8') + path('M-112,-22 C-100,50 -60,74 0,74 C60,74 100,50 112,-22 Z', c), x, y, s)
b = bg(CREAM) + thin(400, 20, 400, 580) + bowl(200, 330, 1.25) + ''.join(bean(200 + a, 360 + c, r_, .85) for a, c, r_ in ((-70, 0, 20), (-30, 14, -30), (40, 10, 10), (74, -2, 40))) + tube([(206, 150), (200, 334)], 26, '#a86c44') + bean(200, 358, 0, .9) + thin(250, 304, 330, 304, INK, 2) + thin(320, 304, 320, 356, RED, 4) + big(200, 110, 'push each bean', 28) + big(340, 210, '2 cm', 28, RED) + big(340, 242, 'down', 28, RED) + big(200, 510, '10 beans in each bowl', 30)
b += rect(450, 90, 300, 210, '#dff0fa', 14) + bowl(600, 220, .8) + rect(480, 166, 240, 14, '#aeb6c2', 6) + big(600, 70, 'freezer, overnight', 28) + ''.join(thin(480 + 22 * math.cos(a), 130 + 22 * math.sin(a), 480 - 22 * math.cos(a), 130 - 22 * math.sin(a), '#4aa3df', 4) for a in (0, 1.05, 2.1)) + bowl(600, 440, .8) + path('M486,404 Q600,384 714,404 L724,446 L690,420 L640,436 L590,418 L530,436 L478,446 Z', '#8fc7c2') + big(600, 560, 'room, damp cloth on top', 28)
put('setup.e2.1', b)
put('setup.e2.4', table((('bowl',), ('beans',)), ('soft mud', 'frozen: straight from the freezer', 'frozen: after 20 minutes', 'frozen: after 40 minutes'), (40, 560, 760), y0=50))
def gcard(x, y, l, f=WHITE): return rect(x, y, 170, 216, f, 12) + ''.join(big(x + 85, y + 46 + i * 36, t, 24, INK if i % 3 else TEAL) for i, t in enumerate(l))
b = bg('#dcb98a') + gcard(18, 60, ('beak', 'sharp,', 'hooked', 'feet', 'talons')) + gcard(612, 60, ('beak', 'strongly', 'hooked', 'feet', 'blunt claws')) + gcard(18, 330, ('beak', 'thin,', '10 cm', 'feet', 'long toes')) + gcard(612, 330, ('beak', 'short,', 'thick', 'feet', 'small'))
put('setup.g1.2', b + myst(400, 160, 60) + myst(400, 430, 60) + big(270, 120, 'kite', 30) + big(530, 120, 'vulture', 30) + big(270, 390, 'godwit', 30) + big(530, 390, 'sparrow', 30) + big(400, 580, 'same? different?', 34))
b = bg('#e3cfa4') + rect(296, 60, 208, 140, WHITE, 12) + big(400, 120, 'Has a', 30) + big(400, 158, 'wishbone', 30) + rect(480, 130, 76, 30, '#a86c44', 14) + rect(540, 116, 260, 60, '#4aa3df', 14)
for x, t1, t2, f in ((16, 'Only birds', 'alive today', '#e2f0f8'), (276, 'Only the old', 'dinosaurs', '#f0e2cf'), (536, 'Both', '', '#e2eed9')): b += rect(x, 440, 248, 130, f, 12) + big(x + 124, 496 if t2 else 514, t1, 30) + big(x + 124, 534, t2, 30)
b += ''.join(dashed([(400, 210), (x, 410)], RED, 5) for x in (150, 400, 650)) + myst(400, 310, 42)
put('setup.g2.1', b)
b = bg('#eadcc0') + rect(394, 20, 12, 560, RED, 4)
for i, (n, side) in enumerate((('crocodile', 0), ('Barapasaurus', 0), ('Rajasaurus', 0), ('Tyrannosaurus', 0), ('Velociraptor', 0), ('Archaeopteryx', 0), ('hen, sparrow', 0))):
    y = 556 - i * 84; b += thin(300, y, 394, y, RED, 7) + rect(60, y - 25, 240, 50, WHITE, 8) + big(180, y + 9, n, 27)
for i, m in enumerate((('legs straight', 'under the body'), ('two legs, hollow bones,', '3 toes, wishbone'), ('simple', 'feathers'), ('long feathers', 'on the arms'), ('wings that', 'can fly'), ('beak with no teeth,', 'short tail'))):
    y = 514 - i * 84; b += rect(384, y - 7, 32, 14, YEL, 2) + thin(416, y, 450, y) + rect(450, y - 34, 320, 68, '#fff1b8', 8) + big(610, y - 5, m[0], 25) + big(610, y + 23, m[1], 25)
put('setup.p1.1', b)
b = bg('#eef0f5') + g(rect(394, 20, 12, 560, RED, 4) + ''.join(thin(300 if i % 2 else 400, 556 - i * 84, 400 if i % 2 else 500, 556 - i * 84, RED, 7) + rect(190 if i % 2 else 490, 530 - i * 84, 120, 52, WHITE, 8) for i in range(7)), -130, 40, .8) + ''.join(rect(440, 60 + i * 170, 340, 140, '#fff1b8', 14) + big(610, 112 + i * 170, t, 27) + big(610, 148 + i * 170, v, 27) + big(610, 184 + i * 170, '', 20) for i, (t, v) in enumerate((("Who is the hen's", 'closest relative?'), ('Which ones are', 'dinosaurs?'), ('Is a crocodile closer to', 'a lizard or a sparrow?'))))
put('setup.p1.2', b)

# ---------- things needed
def need(items):
    b = bg('#f0e4c8'); n = len(items); cols = 3; 
    for i, (d, t) in enumerate(items): x, y = 140 + (i % 3) * 260, (150 if n > 3 else 290) + i // 3 * 280; b += d(x, y) + big(x, y + 120, t, 27)
    return b
pencil = lambda x, y: g(rect(-70, -11, 120, 22, YEL, 2) + poly([(50, -11), (82, 0), (50, 11)], '#f0dcc0') + rect(-84, -11, 16, 22, '#e59a90', 3), x, y, 1, -20)
note_ = lambda x, y: page(x - 60, y - 80, 120, 160)
mar = lambda x, y: circ(x - 40, y + 20, 22, '#4aa3df') + circ(x + 10, y + 24, 22, RED) + circ(x - 12, y - 18, 22, GREEN)
phone = lambda x, y: rect(x - 42, y - 78, 84, 156, '#2b3140', 12) + rect(x - 33, y - 62, 66, 118, '#dff3ee', 4) + big(x, y + 8, '0:30', 27)
tweez = lambda x, y: path(f'M{x-70},{y-50} L{x+70},{y+36} M{x-70},{y-50} L{x+50},{y+60}', 'none', 11) + path(f'M{x-70},{y-50} L{x+70},{y+36} M{x-70},{y-50} L{x+50},{y+60}', 'none', 6, '#cfd6df')
ruler = lambda x, y: g(rect(-100, -18, 200, 36, '#f2c94c', 3) + ''.join(thin(-90 + i * 12, -18, -90 + i * 12, -4, INK, 2) for i in range(16)), x, y, 1, -14)
news = lambda x, y: ''.join(rect(x - 80 + k * 8, y - 66 + k * 10, 150, 120, '#f4f1ea', 2) for k in (0, 1)) + big(x - 2, y - 24, 'NEWS', 28) + ''.join(thin(x - 62, y - 6 + j * 14, x + 66, y - 6 + j * 14, '#a9a49a', 3) for j in range(4))
pen = lambda x, y: g(rect(-60, -10, 100, 20, RED, 6) + rect(40, -7, 22, 14, '#333', 4), x, y, 1, -20)
soil = lambda x, y: bowl(x, y, .6) 
water = lambda x, y: bowl(x, y, .6, '#8fd0ee')
grass = lambda x, y: ''.join(thin(x - 50 + i * 9, y + 40, x - 60 + i * 11, y - 40 + (i % 3) * 14, '#c9a04a', 5) for i in range(12))
put('flow.c1', need(((lambda x, y: rect(x - 66, y - 84, 132, 168, '#c99a62', 4), 'cardboard'), (soil, 'sticky wet soil'), (grass, 'dry grass'), (water, 'water'), (mar, '3 marbles'), (lambda x, y: ''.join(rect(x - 80, y + 30 - i * 32, 150 - i * 8, 28, c, 3) for i, c in enumerate((RED, '#4aa3df', GREEN))), 'books to lean on'))))
put('flow.e1', need(((lambda x, y: sciss(x - 20, y, .42, 14, 300), 'scissors'), (news, 'newspaper'), (ruler, 'ruler'), (pen, 'sketch pen'), (note_, 'notebook page'), (pencil, 'pencil'))))
beans = lambda x, y: ''.join(bean(x - 54 + (i % 5) * 27, y - 40 + i // 5 * 28, i * 37 % 90, .8) for i in range(20))
put('flow.e2', need(((lambda x, y: bowl(x - 24, y - 24, .5, '#eef1f5') + bowl(x + 24, y + 26, .5, '#eef1f5'), '2 steel bowls'), (soil, 'wet soil'), (beans, '20 rajma beans'), (tweez, 'tweezers'), (lambda x, y: el(x, y, 90, 34, '#c9ced8') + el(x, y - 4, 64, 20, '#e6eaf0'), 'steel plate'), (phone, 'timer, page, pencil'))))
put('flow.a2', need(((lambda x, y: rect(x - 90, y - 30, 180, 22, WOOD, 4) + rect(x - 76, y - 10, 16, 90, WOOD, 2) + rect(x + 60, y - 10, 16, 90, WOOD, 2), 'a table'), (pencil, 'a pencil'), (lambda x, y: g(person_small(0, 0, TEAL, 1), x, y - 50, 1.1), 'a helper'))))

# ---------- worksheets
b = bg(WHITE) + rect(60, -10, 110, 620, WOOD, 0) + path('M160,170 Q380,120 700,190', 'none', 12, WOOD) + ''.join(el(x, y, 30, 11, GREEN, r_) for x, y, r_ in ((430, 128, 20), (560, 140, -25), (690, 176, 30), (620, 180, 20))) + f'<path d="M70,560 C190,500 40,440 170,390 C230,360 150,320 120,300" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M70,560 C190,500 40,440 170,390 C230,360 150,320 120,300" fill="none" stroke="#8a7f3f" stroke-width="22" stroke-linecap="round"/>' + dot(118, 302, 4, WHITE)
put('ws.ws-core.13', b + big(300, 400, 'snake', 30) + big(520, 60, 'a thin branch', 30))
b = bg(WHITE) + path('M60,20 C180,-20 420,0 470,90 C460,190 330,230 230,200 C120,180 60,120 60,20 Z', '#d08a4e') + tube([(300, 150), (380, 220)], 46, '#d9b48a') + tube([(380, 220), (300, 350), (330, 500)], 24, YEL) + tube([(330, 500), (430, 510)], 18, YEL) + tube([(330, 500), (410, 536)], 18, YEL) + tube([(330, 500), (272, 524)], 15, YEL) + thin(250, 560, 560, 560)
for t, x, y, tx, ty in (('A', 600, 200, 400, 222), ('B', 140, 350, 288, 350), ('C', 600, 480, 440, 512)): b += thin(x + (-34 if x > 400 else 34), y, tx, ty) + dot(tx, ty, 6) + circ(x, y, 34, '#fff1b8') + big(x, y + 13, t, 38)
put('ws.ws-stretch.14', b)
b = bg(WHITE) + path('M0,230 q50,-24 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0', 'none', 6, '#4aa3df') + rect(-10, 520, 820, 90, MUD, 0) + g(circ(0, 0, 62, '#a98f63') + path('M0,0 m-8,0 a8,8 0 1 1 16,4 a22,22 0 1 1 -38,-14 a38,38 0 1 1 62,40', 'none', 5) + path('M-40,48 C-90,50 -110,64 -130,66 L40,66 Z', '#d9c39a') + thin(-118, 62, -134, 36, INK, 4), 560, 454)
put('ws.ws-challenge.14', b + big(690, 200, 'water', 30, '#2f7fb0') + big(560, 570, 'water snail', 30, WHITE) + big(240, 80, 'draw the beak here', 30, GREY))

# a duck's foot from the front, skin stretched between three long toes
def toe(d): return path(d, 'none', 44, INK) + path(d, 'none', 36, '#ee8a1d')
T3 = ('M400,215 C340,270 250,350 190,452', 'M400,215 C404,300 404,390 400,500', 'M400,215 C460,270 550,350 610,452')
b = bg('#cfe8f5') + path('M420,215 C480,205 520,222 528,250', 'none', 34, INK) + path('M420,215 C480,205 520,222 528,250', 'none', 26, '#ee8a1d')
b += path('M400,190 C330,250 240,340 180,462 Q300,420 400,512 Q500,420 620,462 C560,340 470,250 400,190Z', '#fbc274', 6)
b += ''.join(path(d, 'none', 3, '#d98a35') for d in ('M330,300 Q340,370 322,430', 'M280,350 Q285,400 268,440', 'M470,300 Q460,370 478,430', 'M520,350 Q515,400 532,440'))
b += ''.join(toe(d) for d in T3) + path('M400,40 L400,225', 'none', 54, INK) + path('M400,36 L400,225', 'none', 46, '#ee8a1d') + circ(400, 222, 34, '#ee8a1d')
b += ''.join(path(d, 'none', 4, '#a85208') for d in ('M384,80 L416,80', 'M383,115 L417,115', 'M384,150 L416,150', 'M300,300 L324,322', 'M238,372 L264,392', 'M386,310 L420,310', 'M385,400 L418,400', 'M500,300 L476,322', 'M562,372 L536,392'))
b += poly([(174, 440), (206, 462), (168, 492)], KER) + poly([(382, 500), (418, 500), (400, 540)], KER) + poly([(626, 440), (594, 462), (632, 492)], KER)
b += thin(170, 260, 318, 388, INK, 4) + dot(318, 388, 7) + big(150, 215, 'skin between', 30) + big(150, 250, 'the toes', 30) + thin(660, 320, 590, 400, INK, 4) + dot(590, 400, 7) + big(690, 308, 'toe', 30) + big(640, 110, "a duck's foot", 32)
put('term.3', b + big(400, 585, 'webbed: joined by skin', 28))
os.makedirs(sys.argv[1], exist_ok=True)
for k, v in out.items():
    p = os.path.join(sys.argv[1], k + '.svg')
    if not os.path.exists(p) or open(p).read() != v: open(p, 'w').write(v)

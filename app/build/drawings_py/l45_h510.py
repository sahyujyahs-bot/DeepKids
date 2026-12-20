"""Code-drawn diagrams for Science L5 units: the very small (molecules, nucleus, particle zoo, quantum, unfinished theories,
waves of matter), waste, water, weather. python3 app/build/drawings_py/l45_h510.py <out dir> writes <unit id>__<slot key>.svg;
render with render_svg.js, then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, DGREY, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#555a6e', '#8e6bbf'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3, mk=False): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=5): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def spring(x1, y1, x2, y2, n=7, amp=9, col=INK, w=4):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    pts = [(x1, y1)]
    for i in range(1, 2 * n):
        t = i / (2 * n); s = amp if i % 2 else -amp
        pts.append((x1 + ux * d * t + nx * s, y1 + uy * d * t + ny * s))
    pts.append((x2, y2)); return wl(pts, col, w)
def atom(x, y, r, f, lab='', lc=INK):
    return circ(x, y, r, f) + (f'<text class="s" x="{x}" y="{y + 7}" text-anchor="middle" style="stroke-width:0;font-size:{min(21, int(r * .9))}px;fill:{lc}">{lab}</text>' if lab else '')
C_, H_, O_, N_ = '#6b6f80', '#ffffff', RED, BLUE
def bead(x, y, r, f): return circ(x, y, r, f)
BEADS = [RED, YEL, GREEN, BLUE, PURP, ORG, PINK, '#3fb5a0']
def chain(pts, r=15):
    b = wl(pts, INK, 5)
    for i, (x, y) in enumerate(pts): b += bead(x, y, r, BEADS[i % len(BEADS)])
    return b
def pocket_enzyme(x, y, s=1, f=GREEN):
    return sc(f'<path class="o" d="M-90,-60 Q-100,60 -40,70 Q0,80 40,70 Q100,60 90,-60 Q60,-70 40,-50 Q20,-20 0,-20 Q-20,-20 -40,-50 Q-60,-70 -90,-60Z" fill="{f}"/>', x, y, s)
def chilli(x, y, s=1, rot=0):
    return g(f'<path class="o" d="M-60,-10 Q-20,-40 40,-20 Q80,-8 120,30 Q70,30 20,20 Q-30,15 -60,-10Z" fill="{RED}"/>' + path('M-60,-10 Q-75,-25 -85,-20 Q-80,-5 -60,5', GREEN, extra=''), x, y, s, rot)
def mint(x, y, s=1, rot=0): return g(el(0, 0, 55, 30, GREEN) + thin(-55, 0, 55, 0, INK, 2.5) + thin(-10, 0, 10, -20, INK, 2) + thin(-10, 0, 10, 20, INK, 2) + thin(-55, 0, -80, 5, INK, 4), x, y, s, rot)
def lockkey(x, y, s=1):
    return g(path('M-30,-20 Q-30,-70 0,-70 Q30,-70 30,-20', 'none', 9, '#8d8f99') + rect(-45, -20, 90, 70, '#e0b13a', 8) + circ(0, 5, 9, INK) + rect(-3, 8, 6, 22, INK, 2)
             + el(95, 35, 16, 16, '#e0b13a') + circ(95, 35, 6, CREAM) + rect(100, 28, 55, 14, '#e0b13a', 4) + rect(135, 40, 8, 14, '#e0b13a', 2), x, y, s)
M = 'sci.the-very-small.molecules.L5'
PZ, Q, WM, WA, RV, SV, WC, CC, CS, FC, IA, MO = ('sci.the-very-small.particle-zoo.L5', 'sci.the-very-small.quantum.L5', 'sci.the-very-small.waves-of-matter.L5', 'sci.waste.compost-and-disposal.L5', 'sci.water.rivers.L5', 'sci.water.saving-water.L5',
    'sci.water.water-cycle.L5', 'sci.weather.climate-change.L5', 'sci.weather.climate-science.L5', 'sci.weather.forecasting.L5', 'sci.weather.ice-ages.L5', 'sci.weather.monsoon-and-oceans.L5')

# summary
def tetra(cx, cy):
    pts = [(cx, cy - 70), (cx - 70, cy + 45), (cx + 70, cy + 45), (cx, cy + 15)]
    b = ''.join(thin(cx, cy, px, py, INK, 3) for px, py in pts)
    return b + ''.join(circ(px, py, 14, f) for (px, py), f in zip(pts, (RED, YEL, BLUE, GREEN)))
put(M, 'summary', title('Shape decides what a molecule does')
    + sc(tetra(0, 0), 140, 210) + T(140, 340, 'four dots push apart', 's')
    + chilli(430, 190, 1.1, -10) + T(420, 340, 'chilli', 's')
    + mint(660, 200, 1.4, -15) + T(660, 340, 'mint', 's')
    + lockkey(400, 470, 1.0) + T(400, 560, 'lock and key', 's'))
# term.4 tunnelling
put(M, 'term.4', title('Tunnelling') + rect(380, 120, 50, 330, '#b08a64', 4) + T(405, 490, 'barrier', 't')
    + circ(150, 300, 30, BLUE) + T(150, 360, 'particle', 's')
    + arrow(190, 270, 355, 230) + path('M355,230 Q300,215 250,150', 'none', 4, DGREY, 'marker-end="url(#a)"').replace('class="o"', 'class="o n"')
    + dashed([(190, 320), (360, 320), (455, 320), (640, 320)], BLUE, 5, True) + circ(700, 320, 22, BLUE).replace('fill="#4aa3df"', 'fill="#bfe3f5" opacity=".7"') + T(560, 380, 'tunnelling', 't') + T(260, 130, 'bounces', 's'))
# term.8 methane
def methane(cx, cy, s=1):
    b = ''
    for (dx, dy) in ((-110, 80), (110, 80), (0, -125), (45, 130)):
        b += thin(cx, cy, cx + dx * s, cy + dy * s, INK, 8)
    b = b.replace('stroke-width="8"', 'stroke-width="7"')
    b += atom(cx, cy, 36 * s, C_, 'C', '#fff')
    for (dx, dy) in ((-110, 80), (110, 80), (0, -125), (45, 130)):
        b += atom(cx + dx * s, cy + dy * s, 24 * s, H_, 'H')
    return b
put(M, 'term.8', title('Methane') + methane(250, 290, 1.25) + T(250, 585, 'carbon in the middle', 's')
    + T(400, 205, 'carbon', 't', 'start') + thin(395, 198, 290, 265, INK, 2) + T(420, 485, 'hydrogen', 't', 'start') + thin(415, 478, 340, 458, INK, 2)
    + T(560, 330, '4 electron groups', 's', 'start') + T(560, 360, 'push apart', 's', 'start') + T(560, 390, 'to a pyramid', 's', 'start'))
# term.17 hydrogen bonds
def h2o(x, y, rot=0, s=1):
    return g(thin(0, 0, -34, 30, INK, 5) + thin(0, 0, 34, 30, INK, 5) + atom(0, 0, 22, O_) + atom(-36, 32, 14, H_) + atom(36, 32, 14, H_), x, y, s, rot)
def co2(x, y, rot=0):
    return g(atom(-40, 0, 16, O_) + thin(-30, 0, -8, 0, INK, 4) + atom(0, 0, 14, C_) + thin(8, 0, 30, 0, INK, 4) + atom(40, 0, 16, O_), x, y, 1, rot)
ws = [(110, 340, 20), (210, 330, -30), (300, 350, 10), (160, 430, 160), (260, 440, 200), (120, 260, 60), (240, 250, -20)]
b = rect(60, 210, 280, 270, SKY, 14) + ''.join(h2o(x, y, r) for x, y, r in ws)
b += ''.join(dashed([(a[0], a[1]), (c[0], c[1])], PURP, 3) for a, c in ((ws[0], ws[1]), (ws[1], ws[2]), (ws[0], ws[3]), (ws[3], ws[4]), (ws[4], ws[2]), (ws[5], ws[1]), (ws[6], ws[1])))
put(M, 'term.17', title('Sticky liquid, loose gas') + b + T(200, 520, 'liquid water', 's') + T(200, 560, 'dotted line: hydrogen bond', 's')
    + ''.join(co2(x, y, r) for x, y, r in ((520, 250, 20), (680, 300, -30), (560, 380, 60), (690, 450, 10), (500, 480, -20))) + T(600, 560, 'carbon dioxide gas', 's')
    + thin(400, 100, 400, 540, GREY, 2))
# term.18 football vs C60
def ball(cx, cy, r, atoms=False):
    b = circ(cx, cy, r, '#ffffff')
    pent = [pol(cx, cy, r * .3, 72 * k) for k in range(5)]
    b += poly(pent, '#1f2440' if not atoms else '#f6c744')
    outer = [pol(cx, cy, r * .62, 72 * k) for k in range(5)]
    for (px, py), (ox, oy) in zip(pent, outer): b += thin(px, py, ox, oy, INK, 4)
    for k in range(5):
        o1, o2 = outer[k], outer[(k + 1) % 5]
        b += thin(o1[0], o1[1], o2[0], o2[1], INK, 4)
        e = pol(cx, cy, r * .98, 72 * k + 36)
        b += thin(o1[0], o1[1], e[0], e[1], INK, 4) + thin(o2[0], o2[1], e[0], e[1], INK, 4)
        b += poly([pol(cx, cy, r * .62, 72 * k + 36 + d) for d in (-14, 14)] + [pol(cx, cy, r * .86, 72 * k + 36 + 14), pol(cx, cy, r * .86, 72 * k + 36 - 14)], '#1f2440' if not atoms else '#f6c744') if False else ''
    if atoms:
        for (x, y) in pent + outer: b += circ(x, y, 9, C_)
    return b
put(M, 'term.18', title('A football in carbon') + ball(200, 290, 140) + T(200, 480, 'football', 't') + ball(600, 290, 140, True) + T(600, 480, 'buckminsterfullerene', 't')
    + T(400, 560, '12 five-sided, 20 six-sided', 's') + T(200, 520, 'black five-sided panels', 's').replace('black five-sided panels', 'black = five-sided') + T(600, 520, 'dots: carbon atoms', 's'))
# term.20 nanotube vs hair
lat = ''.join(thin(500 + i * 20, 90, 520 + i * 20, 110, INK, 3) + thin(520 + i * 20, 110, 500 + i * 20, 130, INK, 3) + thin(520 + i * 20, 110, 540 + i * 20, 110, INK, 3) for i in range(0, 5))
put(M, 'term.20', title('Carbon nanotube and a hair') + rect(60, 180, 680, 8, '#9aa0b8', 4) + T(400, 225, 'carbon nanotube', 't')
    + rect(60, 300, 680, 110, '#3a2a1a', 55) + T(400, 460, 'hair', 't') + T(400, 560, 'far thinner than a hair', 's'))
# term.23 ammonia
def amm(cx, cy):
    return thin(cx, cy, cx - 70, cy + 70, INK, 5) + thin(cx, cy, cx + 70, cy + 70, INK, 5) + thin(cx, cy, cx, cy + 90, INK, 5)
b = poly([(270, 330), (530, 330), (400, 400)], '#e6e9f2') + atom(270, 330, 26, H_, 'H') + atom(530, 330, 26, H_, 'H') + atom(400, 400, 26, H_, 'H')
b = b.replace('class="o"', 'class="o"', 1)
put(M, 'term.23', title('Ammonia flips through its triangle') + b + atom(400, 180, 38, N_, 'N', '#fff')
    + thin(400, 180, 270, 330, INK, 3) + thin(400, 180, 530, 330, INK, 3) + thin(400, 180, 400, 400, INK, 3)
    + f'<g opacity=".35">{atom(400, 520, 38, N_, "N", "#fff")}</g>' + dashed([(400, 220), (400, 300), (400, 470)], INK, 4, True)
    + T(150, 190, 'nitrogen', 's') + T(130, 380, 'three', 's') + T(130, 408, 'hydrogens', 's') + T(620, 400, 'passes through', 's') + T(620, 430, 'the flat triangle', 's'))
# term.30 infrared
mol = lambda x, y, k: circ(x - 38 - k, y, 22, RED) + spring(x - 38 - k + 22, y, x + 38 + k - 22, y, 6, 9) + circ(x + 38 + k, y, 22, '#ffffff')
hand = rect(80, 330, 90, 80, '#f7c9a0', 20) + ''.join(rect(82 + i * 22, 270 + (i % 2) * -10 + (10 if i in (0, 3) else 0), 18, 70, '#f7c9a0', 9) for i in range(4))
put(M, 'term.30', title('A wiggle soaks up infrared') + T(200, 130, 'infrared', 't')
    + wl(sine(40, 230, 330, 28, 60), RED, 5) + wl([(370 + i, 230 + 28 * math.sin(2 * math.pi * i / 60) * max(.1, 1 - i / 90)) for i in range(0, 90, 4)], '#e5a0a0', 5)
    + g(mol(0, 0, 0), 560, 230) + g(mol(0, 0, 14), 560, 400) + T(560, 285, 'wiggle', 't') + T(560, 480, 'wiggles harder', 's') + T(430, 175, 'soaked up', 's')
    + hand + T(125, 450, 'warm hand', 's') + T(125, 480, 'feels it', 's'))
# term.31 xray
lat = ''.join(circ(250 + i * 36, 260 + j * 36, 9, C_) for i in range(4) for j in range(4))
put(M, 'term.31', title('X-rays show where atoms are') + wl([(30 + i, 330 + 18 * math.sin(i / 8)) for i in range(0, 170, 3)], PURP, 4) + T(90, 280, 'X-ray', 's')
    + rect(230, 240, 150, 150, '#e3e6f0', 8) + lat.replace('250', '262') + T(305, 430, 'crystal', 's')
    + rect(560, 130, 190, 380, '#1f2440', 10) + ''.join(circ(655 + dx, 320 + dy, r, '#ffe27a') for dx, dy, r in ((0, 0, 14), (-50, -40, 8), (50, -40, 8), (-50, 40, 8), (50, 40, 8), (0, -90, 9), (0, 90, 9), (-80, 0, 7), (80, 0, 7), (-30, -75, 5), (30, 75, 5)))
    + arrow(390, 320, 540, 320) + T(655, 550, 'spot pattern shows', 's') + T(655, 578, 'where atoms are', 's'))
# term.34 laser
film = ''.join(rect(90 + k * 220, 400, 190, 110, '#f3f0e6', 6) + (atom(130 + k * 220 + 0, 455 - (0 if k == 0 else 0), 18, C_) if False else '') for k in range(3))
fr = ''
for k, gap in enumerate((30, 50, 90)):
    cx = 185 + k * 220; fr += atom(cx - gap, 455, 18, RED) + atom(cx + gap, 455, 18, BLUE) + (thin(cx - gap + 18, 455, cx + gap - 18, 455, INK, 5) if k < 2 else '')
put(M, 'term.34', title('A laser flash films a bond breaking') + rect(60, 150, 70, 50, '#8d8f99', 6) + T(95, 135, 'laser flash', 's') + thin(135, 175, 200, 175, '#e83a3a', 8) + thin(240, 175, 290, 175, '#e83a3a', 8)
    + atom(390, 175, 18, RED) + thin(408, 175, 440, 175, INK, 5) + atom(458, 175, 18, BLUE) + T(500, 130, 'molecule', 's', 'start') + film + fr + T(400, 560, 'film strip: bond breaking', 's')
    + T(500, 255, 'two very short flashes', 's', 'start') + T(560, 215, 'then it breaks', 's', 'start'))
# term.43 amino chain
put(M, 'term.43', title('Amino acids make a protein') + chain([(70 + i * 62, 300) for i in range(6)] + [(442, 270), (490, 230), (550, 215), (610, 240), (630, 300), (585, 340), (530, 320)], 20)
    + T(180, 380, 'chain', 't') + T(550, 400, 'curls into a protein', 's')
    + circ(150, 150, 60, '#fffdf5') + bead(150, 150, 32, RED) + T(150, 255, '', 's') + T(300, 150, 'amino acid: one bead', 's', 'start') + thin(215, 150, 290, 150, INK, 2))
# term.44 egg white
bowl = path('M70,300 Q70,430 200,430 Q330,430 330,300 Z', STEEL) + path('M110,300 Q200,330 290,300 Q200,280 110,300Z', '#f9f3d2')
put(M, 'term.44', title('Egg white is a folded protein') + bowl + T(200, 480, 'egg white', 't') + T(200, 515, '(raw)', 's')
    + chain([(470, 250), (520, 220), (580, 235), (610, 290), (580, 340), (520, 350), (480, 310), (520, 285), (560, 290)], 20) + T(540, 440, 'protein: a folded chain', 's'))
# term.45 DNA knot
def helix(x0, x1, y, amp=40, wlen=70):
    a = [(x0 + i, y + amp * math.sin(2 * math.pi * i / wlen)) for i in range(0, x1 - x0 + 1, 4)]
    c = [(x0 + i, y - amp * math.sin(2 * math.pi * i / wlen)) for i in range(0, x1 - x0 + 1, 4)]
    r = ''.join(thin(x0 + i, y + amp * math.sin(2 * math.pi * i / wlen), x0 + i, y - amp * math.sin(2 * math.pi * i / wlen), GREY, 3) for i in range(0, x1 - x0 + 1, 14))
    return r + wl(a, BLUE, 6) + wl(c, ORG, 6)
put(M, 'term.45', title('Enzyme untangles DNA') + helix(40, 330, 300) + circ(400, 300, 50, '#fff6e0') + path('M350,300 Q400,200 450,300 Q400,400 350,300', 'none', 7, PURP) + path('M360,260 Q440,240 440,330', 'none', 7, BLUE)
    + helix(470, 760, 300) + T(400, 190, 'knot', 's') + T(180, 215, 'DNA', 't') + pocket_enzyme(400, 510, .55) + T(400, 575, 'enzyme untangles', 's') + arrow(400, 440, 400, 370))
# term.46 starch enzyme
put(M, 'term.46', title('Saliva cuts starch into sugars') + chain([(60 + i * 44, 240) for i in range(5)], 14) + T(150, 300, 'starch', 's')
    + sc(f'<path class="o" d="M-70,-50 Q-80,50 -30,60 Q0,66 30,60 Q80,50 70,-50 Q50,-55 30,-40 Q15,-15 0,-15 Q-15,-15 -30,-40 Q-50,-55 -70,-50Z" fill="{GREEN}"/>', 400, 250, 1) + T(400, 350, 'enzyme in saliva', 's')
    + thin(400, 180, 400, 215, RED, 6) + ''.join(bead(560 + (i % 3) * 60, 200 + (i // 3) * 70, 15, BEADS[i]) for i in range(6)) + T(620, 340, 'sugars', 's')
    + arrow(255, 240, 320, 240) + arrow(480, 240, 540, 240))
# retinal: kinked and straight
def retinal(x, y, straight, s=1):
    if straight: pts = [(-120, 0), (-80, -30), (-40, 0), (0, -30), (40, 0), (80, -30), (120, 0)]
    else: pts = [(-120, 0), (-80, -30), (-40, 0), (0, -30), (30, 35), (80, 40), (110, -5)]
    return g(wl(pts, INK, 6) + ''.join(circ(px, py, 11, ORG) for px, py in pts), x, y, s)
put(M, 'term.50', title('Light straightens retinal')
    + retinal(140, 250, False, .9) + T(140, 330, 'kinked retinal', 's') + wl(sine(300, 130, 150, 14, 36), YEL, 7) + T(375, 110, 'light packet', 's')
    + arrow(300, 250, 390, 250)
    + retinal(520, 250, True, .9) + T(520, 330, 'straight retinal', 's')
    + arrow(520, 360, 520, 440) + circ(520, 500, 40, '#fffdf5') + el(520, 500, 24, 14, '#ffffff') + circ(520, 500, 8, INK) + T(520, 575, 'message: light seen', 's'))
put(M, 'expl.18', title('Inside a rod cell') + rect(40, 100, 720, 440, '#f8e0e0', 40)
    + retinal(190, 330, False, .95) + T(190, 410, 'kinked in the dark', 's')
    + wl(sine(310, 190, 120, 14, 34), YEL, 7) + T(370, 165, 'one light packet', 's') + arrow(300, 330, 440, 330)
    + retinal(600, 330, True, .95) + T(600, 410, 'straight: starts the signal', 's'))
# scale pictures
put(M, 'term.25', title('A nanometre') + rect(80, 250, 640, 22, '#fffdf5', 4) + ''.join(thin(80 + i * 64, 250, 80 + i * 64, 272 if i % 5 == 0 else 262, INK, 3) for i in range(11))
    + T(80, 305, '0', 's') + T(720, 305, '1 nm', 's') + atom(220, 170, 32, C_, 'C', '#fff') + thin(252, 170, 330, 170, INK, 8) + atom(362, 170, 24, H_, 'H') + T(290, 235, '', 's')
    + T(400, 420, 'a carbon-hydrogen bond', 't') + T(400, 460, 'is about 0.11 nanometres long', 's') + T(400, 530, '1 nm = a billionth of a metre', 's'))
put(M, 'term.26', title('A micrometre') + rect(80, 300, 640, 22, '#fffdf5', 4) + T(80, 355, '0', 's') + T(720, 355, '1 micrometre', 's')
    + wl([(90, 220), (150, 170), (210, 240), (280, 190), (350, 250), (430, 200), (500, 245), (580, 180), (650, 230), (710, 190)], BLUE, 4) + circ(90, 220, 18, ORG) + T(90, 160, 'protein', 's')
    + T(400, 440, 'a protein wanders across', 't') + T(400, 485, '1 micrometre in about 0.05 second', 's') + T(400, 540, '1 micrometre = a millionth of a metre', 's'))
def clockface(x, y, r=45, hand=1.0):
    a = math.radians(hand * 360 - 90)
    return circ(x, y, r, '#fffdf5') + thin(x, y, x + r * .7 * math.cos(a), y + r * .7 * math.sin(a), INK, 5) + thin(x, y, x, y - r * .5, INK, 3)
put(M, 'term.27', title('A femtosecond') + atom(260, 230, 30, RED) + thin(290, 230, 350, 230, INK, 8) + atom(380, 230, 24, BLUE) + atom(560, 230, 30, RED) + atom(700, 230, 24, BLUE)
    + T(320, 320, 'bond', 's') + T(630, 320, 'broken', 's') + arrow(420, 230, 520, 230) + T(470, 195, 'few hundred fs', 's')
    + T(400, 440, 'a bond breaks in a few hundred', 't') + T(400, 482, 'femtoseconds', 't') + T(400, 540, '1 fs = a millionth of a billionth of a second', 's'))
put(M, 'term.28', title('A picosecond') + h2o(250, 230, 0, 1.6) + h2o(520, 230, 40, 1.6) + dashed([(308, 281), (505, 238)], PURP, 5) + T(400, 335, 'hydrogen bond', 's')
    + T(400, 440, 'a hydrogen bond in liquid water', 't') + T(400, 482, 'lasts about a picosecond', 't') + T(400, 540, '1 ps = a millionth of a millionth of a second', 's'))
put(M, 'term.29', title('Fast and slow in molecules') + rect(90, 260, 620, 18, '#fffdf5', 4)
    + ''.join(circ(x, 269, 14, c) for x, c in ((100, RED), (400, YEL), (700, GREEN))) + T(100, 320, 'fs', 't') + T(400, 320, 'ps', 't') + T(700, 320, 's', 't')
    + T(100, 200, 'reaction', 's') + T(100, 230, 'few hundred fs', 's') + T(400, 230, 'hydrogen bond', 's') + T(700, 200, 'a fold', 's') + T(700, 230, 'about 1 s', 's')
    + T(400, 420, 'molecules work across', 't') + T(400, 460, 'a huge range of times', 't') + T(400, 530, 'femtosecond, picosecond, second: each far slower than the last', 's'))
tsp = path('M0,0 Q0,60 55,60 Q110,60 110,0 Z', STEEL) + rect(105, -2, 150, 14, STEEL, 6)
put(M, 'term.39', title('A kilojoule') + g(tsp + path('M0,0 Q50,-60 110,0 Z', '#fffdf5') + ''.join(dot(25 + i * 15, -8 - (i % 2) * 6, 3, '#e8e2d0') for i in range(5)), 260, 250, 1.6)
    + T(400, 430, 'a teaspoon of sugar holds', 't') + T(400, 472, 'about 17 kilojoules of food energy', 't') + T(400, 540, '1 kilojoule = 1,000 joules', 's'))
# expl.10 zigzag
import random
random.seed(5)
zz = [(70, 310)]
for x, y in ((190, 200), (300, 380), (400, 250), (520, 400), (620, 230), (730, 330)): zz.append((x, y))
crowd = ''.join(circ(random.randint(60, 740), random.randint(120, 500), 9, '#c9ced8') for _ in range(45))
put(M, 'expl.10', title('One air molecule in a crowd') + crowd + wl(zz, RED, 4) + circ(70, 310, 13, RED) + ''.join(circ(x, y, 7, YEL) for x, y in zz[1:-1])
    + T(70, 275, 'one molecule', 's', 'start') + thin(300, 540, 400, 540, INK, 5) + T(400, 580, 'between bumps: about 70 nanometres', 's', 'start').replace('x="400"', 'x="410"'))
# expl.12 bumping
put(M, 'expl.12', title('Only the right bump works') + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 140, 220, 1, 0)
    + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 260, 220, 1, 180)
    + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 410, 220, 1, 0) + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 540, 220, 1, 0)
    + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 650, 210, 1, 90) + g(el(-25, 0, 45, 22, '#c9ced8') + circ(40, 0, 18, ORG), 690, 280, 1, -90)
    + T(200, 380, 'works', 's') + f'<path d="M180,405 l15,18 l30,-38" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round"/>'
    + T(475, 380, 'bounces', 's') + thin(455, 400, 495, 435, RED, 9) + thin(495, 400, 455, 435, RED, 9)
    + T(670, 380, 'bounces', 's') + thin(650, 400, 690, 435, RED, 9) + thin(690, 400, 650, 435, RED, 9)
    + circ(120, 520, 14, ORG) + T(145, 527, '= reactive end', 's', 'start') + T(200, 120, 'ends touch', 's') + T(475, 120, 'wrong side', 's') + T(670, 120, 'side on', 's'))
# expl.13 film strip
fr = ''
for k, gap in enumerate((14, 22, 32, 42, 52, 58)):
    cx = 90 + k * 125; fr += rect(cx - 55, 280, 110, 120, '#f3f0e6', 6) + atom(cx - gap / 2 - 10, 340, 14, RED) + atom(cx + gap / 2 + 10, 340, 14, BLUE) + (thin(cx - gap / 2 + 4, 340, cx + gap / 2 - 4, 340, INK, 4) if k < 2 else '')
fr += ''.join(T(90 + k * 125, 440, t, 's') for k, t in enumerate(('0 fs', '50', '100', '150', '200', '250 fs')))
put(M, 'expl.13', title('Filming a bond break') + fr + ''.join(f'<path d="M{90+k*125-18},210 l14,-30 l0,16 l14,-8 l-18,34z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' for k in (0, 1))
    + T(215, 150, 'laser flash', 's') + T(500, 215, 'bond breaking', 's') + arrow(540, 230, 480, 272) + T(400, 500, 'times in femtoseconds', 's') + T(400, 540, '(1 fs = a millionth of a billionth of a second)', 's'))
# expl.14 protein walk
put(M, 'expl.14', title('A protein wanders slowly') + wl([(80, 330), (120, 290), (150, 340), (200, 280), (230, 330), (290, 270), (320, 320), (380, 280), (420, 340), (470, 290), (520, 330), (580, 285), (640, 320)], BLUE, 4)
    + circ(80, 330, 16, ORG) + T(80, 385, 'protein', 's') + thin(80, 430, 640, 430, INK, 5) + thin(80, 418, 80, 442, INK, 5) + thin(640, 418, 640, 442, INK, 5) + T(360, 470, '1 micrometre', 't')
    + T(400, 530, '1 micrometre: about 0.05 second', 's') + T(400, 565, '1 millimetre: about 14 hours', 's') + T(400, 120, 'slow over long distances', 't')
    + T(400, 150, '(a thousand times further takes far more than a thousand times longer)', 's'))
# expl.15 egg
def egg(x, y, cooked):
    return el(x, y + 15, 85, 28, '#ffffff' if cooked else '#f4f1d8') + circ(x, y + 8, 34, '#f6b73c')
put(M, 'expl.15', title('Heat undoes the fold') + chain([(100, 190), (140, 160), (190, 165), (210, 210), (180, 245), (130, 235), (118, 205)], 15) + T(160, 300, 'folded protein', 's')
    + el(310, 420, 90, 30, '#f4f1d8') + circ(310, 412, 34, '#f6b73c').replace('class="o"', 'class="o"') + T(310, 490, 'raw', 's') + T(310, 520, 'clear, folded chains', 's')
    + el(620, 420, 95, 32, '#ffffff') + circ(620, 412, 34, '#f6b73c') + T(620, 490, 'cooked: shape undone', 's') + T(620, 520, 'white, tangled chains', 's')
    + chain([(450, 185), (500, 200), (550, 175), (600, 205), (650, 180), (700, 200), (740, 190)], 15) + T(595, 150, 'chain unfolded', 's') + arrow(250, 200, 410, 195)
    + arrow(430, 395, 520, 415))
# expl.16 funnel
fun = path('M60,130 Q250,140 330,400 Q400,520 470,400 Q550,140 740,130 L740,500 L60,500 Z', 'none', 0.1)
put(M, 'expl.16', title('Folding runs downhill') + path('M60,150 C250,150 290,380 370,490 L430,490 C510,380 550,150 740,150', 'none', 6, '#7a5230')
    + f'<path d="M60,150 C250,150 290,380 370,490 L430,490 C510,380 550,150 740,150 L740,540 L60,540Z" fill="#e7d3a8" stroke="none"/>' + path('M60,150 C250,150 290,380 370,490 L430,490 C510,380 550,150 740,150', 'none', 6, '#7a5230')
    + chain([(130, 120), (160, 105), (195, 118), (225, 100), (258, 114)], 12) + T(190, 80, 'unfolded chain', 's')
    + dashed([(300, 190), (330, 300), (375, 420), (400, 465)], RED, 4, True) + T(560, 300, 'many routes down', 's') + T(560, 330, 'the funnel path', 's')
    + chain([(375, 470), (400, 450), (425, 470), (410, 490), (385, 490)], 11) + T(400, 580, 'one folded shape at the bottom', 's'))
# expl.17 enzyme fits
sub = lambda x, y, f=ORG: circ(x, y, 22, f)
put(M, 'expl.17', title('How enzymes and molecules fit')
    + pocket_enzyme(140, 300, .6) + sub(140, 150) + arrow(140, 180, 140, 245) + T(140, 420, 'lock and key', 's') + T(140, 448, 'rigid fit', 's')
    + g(path('M-70,-60 Q-80,40 -30,60 Q0,66 30,60 Q80,40 70,-60 Q55,-65 38,-45 Q25,-25 10,-25 Q-8,-25 -25,-45 Q-45,-65 -70,-60Z', GREEN), 400, 300, .9) + sub(400, 150) + arrow(400, 180, 400, 250)
    + g(path('M-30,-45 Q-10,-30 -10,-25 Q10,-25 10,-25 Q30,-30 40,-45', 'none', 6, INK), 400, 300, 1) + T(400, 420, 'closing pocket', 's') + T(400, 448, 'shuts round it', 's')
    + g(path('M-70,-60 Q-90,40 -30,50 Q0,75 30,55 Q95,50 70,-60 Q55,-65 38,-45 Q25,-25 10,-25 Q-8,-25 -25,-45 Q-45,-65 -70,-60Z', GREEN), 660, 300, .9)
    + g(path('M-70,-60 Q-95,10 -60,60', 'none', 3, GREY, 'stroke-dasharray="6 6"'), 660, 300, .9) + g(path('M70,-60 Q95,10 60,60', 'none', 3, GREY, 'stroke-dasharray="6 6"'), 660, 300, .9)
    + sub(660, 150) + arrow(660, 180, 660, 250) + T(660, 420, 'wobbling enzyme', 's') + T(660, 448, 'catches one shape', 's'))
# expl.20 smell molecules
nose = lambda x, y: path(f'M{x-8},{y-45} Q{x-6},{y+5} {x+30},{y+20} Q{x+30},{y+45} {x-5},{y+42} Q{x-40},{y+45} {x-40},{y+20} Q{x-12},{y+8} {x-8},{y-45}Z', '#f7c9a0') + dot(x - 10, y + 30, 5) + dot(x + 14, y + 33, 5)
def smellmol(x, y, k, col):
    return atom(x - 55, y, 22, ORG) + spring(x - 33, y, x + 33, y, 5 + k, 8 + k, col, 5) + atom(x + 55, y, 22, GREEN)
put(M, 'expl.20', title('Shape or wiggle?') + smellmol(170, 190, 0, BLUE) + smellmol(170, 390, 3, RED) + T(170, 120, 'same shape', 's') + T(170, 255, 'slow wiggle: loose spring', 's') + T(170, 455, 'fast wiggle: stiff spring', 's')
    + arrow(260, 190, 440, 190) + arrow(260, 390, 440, 390) + nose(500, 200) + nose(500, 400) + T(640, 300, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(640, 150, 'shape or wiggle?', 't') + T(300, 540, 'different wiggle', 's'))
# expl.21 chilli mint
lockish = lambda x, y, f: rect(x - 35, y - 25, 70, 60, f, 8) + path(f'M{x-20},{y-25} Q{x-20},{y-65} {x},{y-65} Q{x+20},{y-65} {x+20},{y-25}', 'none', 8, '#8d8f99') + circ(x, y + 5, 7, INK)
put(M, 'expl.21', title('Two sensors in the skin') + rect(40, 320, 720, 150, '#f7d7c0', 20) + chilli(160, 160, 1.1, -10) + T(160, 255, 'chilli: capsaicin', 's') + arrow(160, 275, 160, 320).replace('class="o"', 'class="o"')
    + lockish(160, 400, RED) + T(160, 515, 'opens the sensor,', 's') + T(160, 543, 'felt as heat above 43 °C', 's')
    + mint(560, 160, 1.6, -10) + T(560, 255, 'mint: cool air', 's') + arrow(560, 275, 560, 320) + lockish(560, 400, GREEN) + T(560, 515, 'opens to cool air', 's') + T(560, 543, 'so mint feels cool', 's'))
# expl.6 football and C60
put(M, 'expl.6', title('Football and carbon ball') + ball(200, 280, 130) + T(200, 450, 'football', 't') + T(200, 490, '12 pentagons', 's') + ball(600, 280, 130, True) + T(600, 450, 'carbon ball C60', 't') + T(600, 490, '20 hexagons too', 's')
    + T(400, 560, 'five-sided rings in yellow, six-sided between them', 's'))

# ---------------- particle zoo, quantum, waves of matter ----------------
put(PZ, 'term.20', title('Pushing apart by passing a photon') + circ(200, 300, 50, BLUE) + T(200, 310, '+', 't') + circ(600, 300, 50, ORG) + T(600, 310, '+', 't')
    + wl(sine(255, 300, 290, 14, 36), YEL, 6) + circ(400, 300, 16, '#fff3a0') + T(400, 235, 'photon passed between', 's')
    + arrow(140, 400, 70, 400) + arrow(660, 400, 730, 400) + T(400, 440, 'the swap pushes them apart', 's') + T(400, 520, 'electromagnetic force', 't')
    + T(200, 380, 'like charges', 's') + T(600, 380, 'like charges', 's'))
put(Q, 'expl.13', title('Why a photon stays quantum')
    + rect(40, 130, 340, 220, '#1f2440', 14) + circ(210, 240, 14, '#fff3a0') + wl(sine(70, 240, 280, 10, 56), '#fff3a0', 3) + T(210, 390, 'photon: nothing', 's') + T(210, 418, 'to disturb it', 's')
    + circ(590, 240, 46, RED) + thin(555, 225, 625, 225, '#fff', 3) + ''.join(thin(590 + 110 * math.cos(a), 240 + 110 * math.sin(a), 590 + 70 * math.cos(a), 240 + 70 * math.sin(a), '#5a6a9a', 4) + dot(590 + 118 * math.cos(a), 240 + 118 * math.sin(a), 7, '#5a6a9a') for a in [k * math.pi / 6 for k in range(12)])
    + T(590, 410, 'ball: many links', 's') + T(590, 438, 'leak away', 's') + thin(400, 120, 400, 460, GREY, 2) + T(400, 530, 'the more the surroundings are disturbed, the less quantum it looks', 's'))
# waves of matter
def stair():
    names = [('electron', 12), ('neutron', 18), ('atom', 26), ('football molecule', 36), ('2,000-atom molecule', 46)]
    b = ''
    for i, (n, r) in enumerate(names):
        x = 90 + i * 140; y = 330 - i * 40
        b += rect(x - 55, y + 30, 110, 20, '#e7d3a8', 3) + circ(x, y - r + 22, r, [BLUE, GREY, ORG, GREEN, PURP][i])
        b += ''.join(thin(x - 35, y + 70 + k * 10, x + 35, y + 70 + k * 10, '#6a6f90', 3) for k in range(3)) + T(x, y + 120, n.split(' ')[0] if len(n.split(' ')) < 2 else n.split(' ')[0] + ' ' + n.split(' ')[1], 's')
    return b
put(WM, 'expl.5', title('Waves seen in bigger and bigger things')
    + ''.join(rect(30 + i * 148, 300 - i * 30, 125, 20, '#e7d3a8', 3) + circ(92 + i * 148, 282 - i * 30 - r, r, c) + ''.join(thin(50 + i * 148, 345 - i * 30 + k * 11, 135 + i * 148, 345 - i * 30 + k * 11, '#6a6f90', 3) for k in range(3))
              + T(92 + i * 148, 400 - i * 30 + 12, n, 's') for i, (n, r, c) in enumerate((('electron', 9, BLUE), ('neutron', 13, GREY), ('atom', 18, ORG), ('football', 24, GREEN), ('big molecule', 30, PURP)))) 
    + T(400, 480, 'stripes seen: waves of matter', 's'))
# veena string and electron wave
vs = ''.join(wl(sine(60, 160 + k * 120, 300, 36, 600 / (k + 1), 0, 4), [BLUE, GREEN, RED][k], 6) + thin(60, 160 + k * 120, 360, 160 + k * 120, GREY, 2) for k in range(3))
ew = ''.join(wl([(560 + (100 + 10 * math.sin(n * math.radians(a))) * math.cos(math.radians(a)), 290 + (100 + 10 * math.sin(n * math.radians(a))) * math.sin(math.radians(a))) for a in range(0, 361, 4)], c, 4) for n, c in ((4, BLUE), (8, GREEN), (12, RED))) if False else ''
rings = ''
for n, r, c in ((2, 50, BLUE), (3, 85, GREEN), (4, 120, RED)):
    rings += wl([(570 + (r + 12 * math.sin(math.radians(a) * n * 2)) * math.cos(math.radians(a)), 300 + (r + 12 * math.sin(math.radians(a) * n * 2)) * math.sin(math.radians(a))) for a in range(0, 361, 3)], c, 4)
put(WM, 'expl.7', title('Waves that fit in the space they have') + vs + T(210, 100, 'veena string: 1, 2, 3 humps', 's') + rings + circ(570, 300, 14, ORG) + T(570, 465, 'electron wave round nucleus', 's') + T(570, 495, 'only whole numbers of waves fit', 's')
    + thin(405, 90, 405, 520, GREY, 2))
put(MO, 'term.4', title('Deficient monsoon rain')
    + ''.join(rect(x, 120, 120, 340, '#e8f4fa', 6) + rect(x, 120 + (340 - h), 120, h, BLUE, 6) for x, h in ((150, 220),))
    + rect(520, 220, 120, 240, '#e8f4fa', 6) + rect(520, 220 + (240 - 150), 120, 150, BLUE, 6)
    + thin(130, 240, 290, 240, RED, 3) + T(210, 205, 'usual line', 's') + thin(500, 310, 660, 310, RED, 3).replace(RED, RED)
    + T(580, 290, 'below 90%', 's') + T(210, 510, 'usual rain', 't') + T(580, 510, 'deficient', 't') + T(400, 570, 'this happened in 2002 and 2009', 's'))
# rain gauge usual line: gauge1 fill reaches the usual line (y=240)

# ---------------- water ----------------
def cloud(x, y, s=1, f='#ffffff'): return g(path('M-70,20 Q-95,20 -90,-5 Q-85,-30 -55,-25 Q-45,-55 -10,-50 Q20,-70 45,-40 Q85,-45 90,-5 Q100,20 70,20Z', f), x, y, s)
def mount(x, y, w, h, f='#8a8fa8', snow=True):
    b = poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], f)
    return b + (poly([(x - w * .13, y - h * .72), (x, y - h), (x + w * .13, y - h * .72), (x + w * .04, y - h * .64), (x - w * .04, y - h * .7)], '#ffffff') if snow else '')
def hill(d, f=GREEN): return path(d, f)
def tree(x, y, s=1): return g(rect(-6, 0, 12, 40, '#7a5230', 2) + circ(0, -12, 28, '#4f9a3e'), x, y, s)
# rivers
def river_panel(x, y, w, h, lab, flow):
    return rect(x, y, w, h, '#f0e6c8', 4) + rect(x + 8, y + h * .45, w - 16, h * .3, BLUE if flow else '#e0c98a', 3) + T(x + w / 2, y + h - 10, lab, 's')
mons = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
put(RV, 'term.8', title('Water in every month') + T(400, 110, 'snow melt and rain keep the river flowing', 's')
    + ''.join(rect(40 + (i % 4) * 185, 150 + (i // 4) * 135, 170, 115, '#f0e6c8', 4) + path(f'M{50 + (i % 4) * 185},{215 + (i // 4) * 135} Q{125 + (i % 4) * 185},{190 + (i // 4) * 135} {200 + (i % 4) * 185},{220 + (i // 4) * 135} L{200 + (i % 4) * 185},{240 + (i // 4) * 135} Q{125 + (i % 4) * 185},{215 + (i // 4) * 135} {50 + (i % 4) * 185},{240 + (i // 4) * 135}Z', BLUE) + T(125 + (i % 4) * 185, 255 + (i // 4) * 135, mons[i], 's') for i in range(12)))
put(RV, 'term.32', title('Three rivers cross the northern plains') + ''.join(mount(100 + i * 100, 170, 140, 90) for i in range(8)) + rect(0, 170, 800, 400, '#9ecb6a', 0)
    + ''.join(wl([(70 + k * 250 + 10 * math.sin(j / 25), 170 + j) for j in range(0, 380, 8)], BLUE, 22) for k in range(3))
    + T(120, 560, 'Indus', 't') + T(380, 560, 'Ganga', 't') + T(640, 560, 'Brahmaputra', 't').replace('x="640"', 'x="650"') + T(400, 120, 'mountains', 's') + T(400, 330, 'northern plains: rice fields', 's'))
# gauge
put(RV, 'term.48', title('Enough water for the fish') + rect(40, 120, 330, 340, '#c9ced8', 20) + circ(205, 290, 110, '#ffffff')
    + path('M95,290 A110,110 0 0 1 315,290', 'none', 22, '#e8593b') + path('M165,200 A110,110 0 0 1 245,200', 'none', 22, '#7ab648').replace('M165,200 A110,110 0 0 1 245,200', 'M135,215 A110,110 0 0 1 275,215')
    + thin(205, 290, 215, 195, INK, 7) + circ(205, 290, 12, INK) + T(205, 440, 'environmental flow', 's')
    + rect(430, 160, 320, 300, '#bfe3f5', 14) + ''.join(el(500 + i * 80, 300 + (i % 2) * 70, 38, 18, [ORG, YEL, ORG][i % 3]) + poly([(500 + i * 80 + 34, 300 + (i % 2) * 70), (500 + i * 80 + 58, 285 + (i % 2) * 70), (500 + i * 80 + 58, 315 + (i % 2) * 70)], [ORG, YEL, ORG][i % 3]) + dot(500 + i * 80 - 18, 296 + (i % 2) * 70, 4) for i in range(3))
    + T(590, 520, 'enough water for fish', 's') + T(205, 130, '', 's') + T(205, 500, 'green band: healthy flow', 's'))
# expl.2 river bend twice
def riverbed(d, col, w=64): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 8}" stroke-linecap="butt"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="butt"/>'
BEND = 'M{0},110 Q{1},190 {2},290 Q{3},370 {4},440'
def bendp(x): return BEND.format(x + 30, x + 260, x + 130, x + 40, x + 300)
put(RV, 'expl.2', title('The same river bend') + rect(30, 100, 350, 350, '#9ecb6a', 10) + riverbed(bendp(30), '#a77c4a') + T(205, 495, 'August: full and brown', 's')
    + rect(420, 100, 350, 350, '#9ecb6a', 10) + riverbed(bendp(420), '#ecd9a0') + ''.join(el(x, y, 22, 11, BLUE) for x, y in ((590, 255), (520, 345), (700, 425)))
    + el(600, 292, 18, 9, '#7a5230') + T(595, 270, '', 's') + T(595, 495, 'April: sand, a few pools', 's') + T(595, 525, 'and a pit (brown) dug in the sand', 's'))
# saving water, water cycle
tank = lambda x, y, w, f=BLUE: rect(x, y, w, 70, f, 6)
put(SV, 'term.56', title('From the toilet to a clean river')
    + rect(30, 120, 90, 90, '#e9e9ee', 10) + T(75, 108, 'toilet', 's') + path('M75,210 L75,300 L240,300', 'none', 14, '#8a6a4a').replace('class="o"', 'class="o"')
    + rect(240, 250, 90, 110, '#a77c4a', 10) + rect(350, 250, 90, 110, '#c9a86a', 10) + rect(460, 250, 90, 110, '#bfe3f5', 10)
    + T(285, 395, 'tank 1', 's') + T(395, 395, 'tank 2', 's') + T(505, 395, 'tank 3', 's') + T(395, 220, 'sewage treatment plant', 't')
    + thin(330, 305, 350, 305, INK, 5) + thin(440, 305, 460, 305, INK, 5) + path('M550,300 L700,300 L700,470', 'none', 14, '#7fc4ec') + wl(sine(560, 500, 220, 12, 60), BLUE, 10)
    + T(130, 305, 'sewage', 's', 'start').replace('x="130"', 'x="110"').replace('y="305"', 'y="330"') + T(650, 270, 'clean water', 's') + T(670, 560, 'river', 's'))
put(SV, 'expl.16', title('Three ways to share one pond') + circ(400, 320, 90, BLUE) + wl(sine(340, 320, 120, 8, 40), '#ffffff', 4) + T(400, 335, '', 's')
    + wl([(120, 150), (250, 230), (320, 280)], INK, 6) + wl([(680, 150), (550, 230), (480, 280)], INK, 6) + wl([(400, 570), (400, 500), (400, 425)], INK, 6)
    + rect(60, 90, 130, 80, '#fffdf5', 6) + T(125, 125, 'rule book', 's') + T(125, 152, '(rules)', 's')
    + rect(610, 90, 130, 80, YEL, 6) + T(675, 125, 'price tag', 's') + T(675, 152, '(prices)', 's')
    + ''.join(circ(400 + 55 * math.cos(math.radians(a)), 535 + 25 * math.sin(math.radians(a)) + 0, 14, c) for a, c in ((0, RED), (72, GREEN), (144, ORG), (216, PURP), (288, BLUE))) + T(400, 592, 'a circle of people deciding together', 's').replace('y="592"', 'y="590"'))
def water_sea(): return rect(0, 330, 800, 270, BLUE, 0) + ''.join(wl(sine(20 + k * 5, 380 + j * 50, 760, 8, 60), '#ffffff', 3) for j in range(4) for k in (j * 20,))
def sunn(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
put(WC, 'term.7', title('Most of Earth\'s water is in the sea') + rect(40, 100, 720, 440, BLUE, 20) + ''.join(wl(sine(70 + 40 * (j % 2), 180 + j * 70, 600, 8, 60), '#ffffff', 3) for j in range(5))
    + T(400, 330, 'more than a thousand million', 't') + T(400, 372, 'cubic kilometres of water', 't').replace('class="t"', 'class="t"') + T(400, 580, 'the sea', 's'))
# hillside four arrows
put(WC, 'term.15', title('Where 1,000 mm of rain goes') + path('M0,400 Q250,330 500,380 Q650,420 800,330 L800,600 L0,600Z', '#9ecb6a') + cloud(400, 160, 1.4, '#d9dde8')
    + ''.join(thin(300 + i * 50, 215, 290 + i * 50, 255, BLUE, 5) for i in range(5)) + T(400, 285, 'rain 1,000', 't')
    + path('M80,365 Q150,350 230,375 Q300,395 340,430', 'none', 22, '#4aa3df').replace('class="o"', 'class="o"') + T(150, 335, 'run-off 300', 's')
    + ''.join(curve(f'M{560+i*30},380 Q{570+i*30},330 {590+i*30},300') for i in range(3)) + T(640, 290, 'to air 600', 's')
    + arrow(450, 460, 450, 540) + rect(330, 520, 240, 60, '#a77c4a', 8) + T(450, 560, 'stored 100', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
# balloon hydrogen
put(WC, 'term.24', title('A balloon is full of hydrogen atoms') + g(el(0, 0, 90, 110, RED) + poly([(-12, 110), (12, 110), (0, 125)], RED) + thin(0, 125, 0, 190, INK, 3), 200, 270, 1)
    + circ(560, 290, 190, '#fffdf5') + ''.join(circ(560 + dx, 290 + dy, 15, '#bfe3f5') + dot(560 + dx, 290 + dy, 3) for dx, dy in ((-80, -60), (0, -90), (80, -50), (-100, 20), (-20, -10), (60, 20), (110, 60), (-60, 90), (20, 100), (-10, 60)))
    + thin(280, 215, 400, 160, GREY, 3) + thin(280, 325, 400, 400, GREY, 3) + T(200, 480, 'balloon', 's') + T(560, 520, 'hydrogen atoms: all alike', 's') + T(330, 130, 'zoom in', 's')
    + T(560, 560, 'each: a tiny dot (nucleus) in the middle', 's'))
# limestone cave
put(WC, 'term.30', title('Rain dissolves limestone') + path('M60,520 L60,230 Q160,130 400,120 Q640,130 740,230 L740,520Z', '#d9cdb0') + ''.join(thin(300 + i * 30, 112, 295 + i * 30, 140, BLUE, 5) for i in range(5)) + T(400, 98, 'rainwater seeps in', 's')
    + path('M230,520 Q230,370 340,350 Q400,340 460,350 Q570,370 570,520Z', '#4a3a2a') + ''.join(poly([(x, 355), (x + 20, 355), (x + 10, 355 + h)], '#e5dcc3') for x, h in ((290, 60), (350, 90), (410, 50), (470, 75))) + ''.join(poly([(x, 520), (x + 24, 520), (x + 12, 520 - h)], '#e5dcc3') for x, h in ((330, 40), (440, 55)))
    + T(400, 450, 'cave', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + T(150, 380, 'limestone', 't') + T(150, 410, '(rock)', 's') + T(400, 570, 'water dissolves the rock over a very long time', 's'))
# silt glasses
glass = lambda x, col: path(f'M{x-70},170 L{x-55},440 Q{x},470 {x+55},440 L{x+70},170Z', col)
put(WC, 'term.33', title('Silt makes the river muddy') + glass(180, '#8a6a46') + glass(520, '#d7eef8') + T(180, 500, 'muddy monsoon river', 's') + T(520, 500, 'clear', 's')
    + circ(690, 190, 85, '#8a6a46') + ''.join(dot(690 + dx * .9, 190 + dy * .9, 4, '#4a3320') for dx, dy in ((-40, -30), (20, -50), (50, 10), (-20, 30), (10, -5), (-60, 20), (40, 55), (-10, -65), (60, -35))) + T(690, 310, 'zoom: silt', 's') + T(690, 338, 'very fine specks', 's'))

# ---------------- weather ----------------
put(CC, 'term.13', title('One carbon dioxide molecule') + atom(250, 300, 55, RED, 'O', '#fff') + thin(305, 300, 345, 300, INK, 8) + atom(400, 300, 55, C_, 'C', '#fff') + thin(455, 300, 495, 300, INK, 8) + atom(550, 300, 55, RED, 'O', '#fff')
    + T(250, 400, 'oxygen atom', 's') + T(400, 400, 'carbon atom', 's') + T(550, 400, 'oxygen atom', 's') + path('M200,230 Q400,200 600,230', 'none', 4, PURP).replace('class="o"', 'class="o n"') + T(400, 185, 'carbon dioxide molecule', 't') + T(400, 500, 'in a straight line: O = C = O', 's'))
# ice ages
put(IA, 'term.24', title('A water molecule') + thin(400, 230, 270, 380, INK, 8) + thin(400, 230, 530, 380, INK, 8) + atom(400, 230, 70, RED, 'O', '#fff') + atom(270, 390, 42, H_, 'H') + atom(530, 390, 42, H_, 'H')
    + T(400, 120, 'oxygen atom', 's') + T(150, 470, 'hydrogen atom', 's') + T(650, 470, 'hydrogen atom', 's') + T(400, 540, 'water molecule: bent, not straight', 't'))
put(IA, 'term.27', title('Carbon dioxide in an ice bubble') + circ(200, 300, 130, '#e3f1fa') + ''.join(circ(200 + dx, 300 + dy, 8, '#fff') for dx, dy in ((-70, -60), (80, 70), (-90, 50), (60, -80), (30, 100))) + T(200, 480, 'ice core bubble', 's')
    + thin(320, 250, 470, 200, GREY, 3) + thin(320, 350, 470, 400, GREY, 3) + circ(560, 300, 160, '#fffdf5') + atom(470, 300, 34, RED, 'O', '#fff') + thin(504, 300, 530, 300, INK, 7) + atom(565, 300, 34, C_, 'C', '#fff') + thin(599, 300, 625, 300, INK, 7) + atom(660, 300, 34, RED, 'O', '#fff')
    + T(470, 355, 'oxygen', 's') + T(565, 355, 'carbon', 's') + T(660, 355, 'oxygen', 's') + T(565, 118, 'carbon dioxide', 't'))
sq = 400
put(IA, 'term.28', title('280 in a million') + rect(60, 100, sq, sq, '#d5d8e2', 4) + T(260, 540, 'a million molecules of air (the square)', 's') + rect(60 + 20, 100 + 20, 6.7, 6.7, ORG, 0) + thin(86, 126, 560, 150, INK, 2) + T(570, 150, '280 are carbon dioxide', 's', 'start')
    + T(570, 200, '(orange, to scale)', 's', 'start') + T(570, 300, '280 ppm', 't', 'start') + T(570, 335, 'parts per million', 's', 'start'))
# foraminifera vs sand
def foram(cx, cy, s=1):
    sp = [(cx + 4 * s * math.exp(.2 * t) * math.cos(t), cy + 4 * s * math.exp(.2 * t) * math.sin(t)) for t in [i * .15 for i in range(0, 62)]]
    return circ(cx, cy, 44 * s, '#f3d9b1') + wl(sp, INK, 3) + ''.join(thin(cx + 24 * s * math.cos(a), cy + 24 * s * math.sin(a), cx + 44 * s * math.cos(a), cy + 44 * s * math.sin(a), INK, 2) for a in (0.5, 1.9, 3.2, 4.5))
put(IA, 'term.21', title('Tiny shells, grain-of-sand size') + ''.join(foram(150 + i * 100, 300 + (i % 2) * 30, 1.0) for i in range(3)) + T(250, 470, 'foraminifera shells', 't')
    + poly([(560, 280), (590, 230), (650, 225), (685, 275), (665, 330), (600, 345)], '#e6c88d') + T(620, 400, 'grain of sand', 't') + T(400, 560, 'nearly the same size', 's'))
# expl.12 ship core
put(IA, 'expl.12', title('A mud core from the sea floor') + rect(0, 190, 800, 410, '#6fb6e0', 0) + path('M0,470 L800,470 L800,600 L0,600Z', '#a77c4a') + ''.join(rect(0, 470 + k * 30, 800, 2, '#8a6236', 0) for k in range(4))
    + path('M120,170 L160,130 L360,130 L380,170Z', '#fff') + rect(140, 145, 240, 25, '#e8593b', 4) + rect(240, 80, 18, 50, INK, 2) + thin(250, 170, 250, 200, GREY, 2) + T(420, 160, 'ship', 's')
    + thin(250, 200, 250, 520, '#555', 8) + rect(236, 470, 28, 100, '#c9a06a', 3) + T(250, 600, '', 's')
    + circ(600, 380, 90, '#fffdf5') + foram(600, 380, 1.3) + thin(264, 520, 520, 430, GREY, 3) + T(600, 500, 'tiny coiled shell', 's') + T(250, 252, 'sediment core', 's', 'start').replace('x="250"', 'x="275"'))
# expl.13 ice drill
put(IA, 'expl.13', title('Ice that keeps old air') + rect(100, 160, 440, 400, '#e6f4fb', 6) + ''.join(thin(100, 160 + k * 60, 540, 160 + k * 60, '#c4dcea', 2) for k in range(1, 7)) + rect(280, 110, 60, 50, '#8d8f99', 4) + thin(310, 80, 310, 110, INK, 6) + poly([(285, 110), (310, 70), (335, 110)], RED) + rect(300, 160, 18, 380, '#2a3a5a', 3)
    + T(200, 130, 'drill tower', 's') + T(430, 150, 'ice sheet', 's')
    + circ(660, 170, 70, '#f6fbff') + ''.join(dot(660 + dx, 170 + dy, 6, '#e5eef5') for dx, dy in ((-30, -20), (20, -35), (35, 20), (-20, 30), (0, 0))) + T(660, 265, 'snow', 's')
    + circ(660, 360, 70, '#e3f1fa') + ''.join(circ(660 + dx, 360 + dy, 18, '#f6fbff') for dx, dy in ((-30, -20), (25, -25), (30, 25), (-25, 28))) + T(660, 455, 'packed', 's')
    + circ(660, 530, 40, '#d4ebf7') + circ(660, 530, 9, '#fff') + T(620, 590, 'solid ice, sealed bubbles', 's'))
put(MO, 'term.6', title('A dry village') + rect(0, 380, 800, 220, '#d9b36f', 0) + ''.join(path(f'M{80 + k * 60},{520 + (k % 2) * 6} l20,18 l30,-14 l25,18', 'none', 2, '#8a6236') for k in range(3)) + rect(60, 300, 110, 160, '#b9b2a0', 6) + rect(80, 350, 70, 100, '#2a2f45', 2) + rect(105, 440, 20, 10, BLUE, 0) + T(115, 490, 'well: low water', 's')
    + el(400, 470, 150, 50, '#cdb27a') + ''.join(thin(300 + k * 30, 455, 320 + k * 30, 490, '#8a6236', 3) for k in range(6)) + T(400, 560, 'tank: dry, cracked mud', 's')
    + ''.join(g(thin(0, 0, 0, -60, '#a68a36', 5) + thin(0, -30, -20, -55, '#a68a36', 4) + thin(0, -30, 20, -55, '#a68a36', 4), 620 + k * 40, 480, 1) for k in range(4)) + T(680, 540, 'crop drying brown', 's').replace('y="540"', 'y="560"') + sunn(700, 120, 45) + T(400, 150, 'no rain', 't'))
put(MO, 'term.7', title('When the monsoon fails') + rect(40, 150, 330, 250, '#d9b36f', 8) + path('M80,400 L80,330 Q200,250 330,330 L330,400Z', '#e8d5a0') + ''.join(rect(100 + k * 70, 360, 50, 40, '#c8a45a', 8) for k in range(3)) + T(205, 440, 'empty grain store', 's') + T(205, 468, 'open sacks, bare floor', 's')
    + rect(430, 150, 330, 250, '#fffdf5', 8) + T(595, 195, 'RICE', 't') + T(595, 245, 'price: very high', 's') + ''.join(rect(460 + k * 90, 300, 70, 70, '#e8d9b0', 10) for k in range(3)) + thin(445, 280, 745, 280, INK, 3)
    + T(595, 440, 'market: high grain prices', 's') + T(400, 540, 'failed monsoon, high prices, famine', 't') + T(400, 575, 'a dry cracked field outside', 's'))
# seesaw
put(MO, 'term.15', title('The Pacific seesaw') + rect(0, 400, 800, 200, BLUE, 0) + ''.join(wl(sine(0, 440 + j * 40, 800, 6, 70, j), '#ffffff', 3) for j in range(4))
    + poly([(370, 400), (430, 400), (400, 350)], '#7a5230') + g(rect(-300, -10, 600, 20, '#c9a06a', 4), 400, 350, 1, -7)
    + T(110, 215, 'Tahiti', 't') + T(110, 245, 'air pressure high', 's') + T(690, 400, 'Darwin', 't').replace('y="400"', 'y="355"') + T(690, 385, 'air pressure low', 's')
    + arrow(110, 275, 110, 225).replace('y1="275"', 'y1="300"').replace('y2="225"', 'y2="265"') + arrow(690, 395, 690, 440).replace('y1="395"', 'y1="400"').replace('y2="440"', 'y2="440"')
    + T(400, 560, 'high at one end, low at the other', 's'))
swing_b = thin(300, 100, 300, 460, INK, 6) + thin(500, 100, 500, 460, INK, 6) + thin(280, 100, 520, 100, INK, 8)
put(MO, 'term.16', title('A swing is an oscillation') + swing_b + thin(400, 100, 270, 340, INK, 3) + rect(210, 335, 120, 14, ORG, 4) + dashed([(400, 100), (400, 360)], GREY, 2) + path('M270,420 Q400,480 530,420', 'none', 3, GREY, 'stroke-dasharray="8 7"')
    + thin(400, 100, 530, 340, GREY, 2) + rect(470, 335, 120, 14, '#f2c99a', 4) + T(270, 380, 'back', 's') + T(530, 380, 'forth', 's') + T(400, 560, 'back and forth, again and again', 's'))
put(MO, 'term.21', title('A warm bulge below the surface') + rect(40, 150, 720, 380, BLUE, 12) + rect(40, 150, 720, 40, '#6fb6e0', 12) + path('M60,330 Q200,280 400,330 Q580,380 700,300 Q690,420 400,430 Q120,430 60,330Z', '#e8593b', extra='opacity=".85"')
    + path('M260,150 L330,110 L470,110 L500,150Z', '#fff') + rect(290, 130, 180, 22, ORG, 4) + T(380, 100, 'ship', 's') + T(380, 400, 'warm bulge, deep down', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:22px"')
    + arrow(180, 480, 620, 480) + T(120, 510, 'west', 's') + T(680, 510, 'east', 's') + T(400, 570, 'the ship cannot see it from the surface', 's'))
put(MO, 'term.22', title('A tank filling with warm water') + rect(40, 180, 340, 240, '#dcebf5', 10) + rect(40, 330, 340, 90, '#e8593b', 10, 'opacity=".85"') + T(210, 470, 'fills with warm water', 's')
    + rect(430, 180, 340, 240, '#dcebf5', 10) + rect(430, 190, 340, 230, '#e8593b', 10, 'opacity=".85"') + path('M770,200 Q820,210 810,260', 'none', 8, '#e8593b') + T(600, 470, 'full: El Niño spills it away', 's') + arrow(400, 300, 425, 300))
put(MO, 'term.28', title('A pulse of rain moving east') + rect(40, 330, 720, 120, '#9ecb6a', 8) + rect(40, 330, 720, 14, '#b9d27a', 0) + T(400, 480, 'along the Equator', 's')
    + cloud(200, 230, 1.3, '#9aa0b0') + ''.join(thin(160 + i * 25, 270, 150 + i * 25, 310, BLUE, 4) for i in range(4)) + arrow(280, 230, 480, 230) + T(380, 195, 'travels east', 's') + T(200, 140, 'pulse of cloud and rain', 's')
    + cloud(590, 230, 1.0, '#cfd3de') + T(600, 120, 'India: wet spell on,', 's') + T(600, 148, 'dry spell off', 's') + T(400, 560, 'a pulse every 30 to 60 days', 't'))
# climate science
put(CS, 'term.42', title('The fingerprint of greenhouse gases') + path('M120,200 C60,200 60,330 130,360 C200,390 230,300 200,250 C180,200 170,150 120,200Z', '#f7c9a0') + ''.join(path(f'M{110+k*10},{240+k*8} Q{130+k*8},{225+k*5} {150+k*6},{250+k*10}', 'none', 3) for k in range(4)) + T(140, 460, 'fingerprint', 't')
    + rect(370, 120, 380, 150, '#4a7ec2', 6) + rect(370, 270, 380, 200, '#e8593b', 6) + T(560, 185, 'high air: cools', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:24px"')
    + T(560, 390, 'lower air: warms', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:24px"') + arrow(470, 350, 470, 200).replace('x1="470"', 'x1="720"').replace('x2="470"', 'x2="720"') + T(400, 540, 'two things at once: only more greenhouse gas does this', 's'))
put(FC, 'term.27', title('Two marbles, three forks') + path('M400,110 L400,200 L260,300 M400,200 L540,300 M260,300 L170,400 M260,300 L350,400 M540,300 L450,400 M540,300 L630,400', 'none', 14, '#7a5230').replace('class="o"', 'class="o n"')
    + circ(390, 130, 14, RED) + circ(415, 125, 14, BLUE) + T(300, 100, 'start a finger-width apart', 's', 'end') + circ(170, 450, 14, RED) + circ(630, 450, 14, BLUE)
    + T(400, 525, 'after three forks: far apart', 't') + T(400, 565, 'a tiny difference at the start grows', 's'))

# ---------------- flat-lays (objects only) ----------------
TABLE = rect(20, 20, 760, 560, '#f2dfb8', 24)
def lab(x, y, s): return T(x, y, s, 's')
def pencil(x, y, rot=0): return g(rect(-70, -9, 120, 18, YEL, 3) + poly([(50, -9), (78, 0), (50, 9)], '#f3d1a0') + poly([(70, -3), (78, 0), (70, 3)], INK) + rect(-84, -9, 14, 18, PINK, 3), x, y, 1, rot)
def squared(x, y, w=170, h=130, rot=0):
    return g(rect(-w / 2, -h / 2, w, h, '#fffdf5', 4) + ''.join(thin(-w / 2 + k * 17, -h / 2, -w / 2 + k * 17, h / 2, '#b9d3ea', 1.5) for k in range(1, int(w / 17)))
             + ''.join(thin(-w / 2, -h / 2 + k * 17, w / 2, -h / 2 + k * 17, '#b9d3ea', 1.5) for k in range(1, int(h / 17))), x, y, 1, rot)
def phone(x, y, rot=0): return g(rect(-40, -75, 80, 150, '#2a2f45', 14) + rect(-33, -58, 66, 112, '#bfe3f5', 4) + T(0, 8, '0:00', 's').replace('class="s"', 'class="s" style="stroke:none"'), x, y, 1, rot)
def clock(x, y, r=55): return circ(x, y, r, '#fffdf5') + ''.join(thin(x + (r - 8) * math.sin(math.radians(k * 30)), y - (r - 8) * math.cos(math.radians(k * 30)), x + (r - 2) * math.sin(math.radians(k * 30)), y - (r - 2) * math.cos(math.radians(k * 30)), INK, 3) for k in range(12)) + thin(x, y, x, y - r * .7, INK, 4) + thin(x, y, x + r * .45, y + r * .1, INK, 5) + thin(x, y, x - r * .3, y + r * .35, RED, 2)
def coin(x, y): return circ(x, y, 28, '#e0b13a') + T(x, y + 8, '1', 's').replace('class="s"', 'class="s" style="stroke:none;font-size:20px"')
def die(x, y, rot=0): return g(rect(-28, -28, 56, 56, '#fffdf5', 8) + ''.join(dot(dx, dy, 5) for dx, dy in ((-14, -14), (14, -14), (-14, 0), (14, 0), (-14, 14), (14, 14))), x, y, 1, rot)
def notebook(x, y, w=200, h=150, rot=0, lines=True):
    b = rect(-w / 2, -h / 2, w, h, '#fffdf5', 6) + (thin(0, -h / 2, 0, h / 2, INK, 3) if lines else '')
    if lines:
        for k in range(int((h - 40) / 20)): b += thin(-w / 2 + 14, -h / 2 + 24 + k * 20, -14, -h / 2 + 24 + k * 20, '#b9d3ea', 2) + thin(14, -h / 2 + 24 + k * 20, w / 2 - 14, -h / 2 + 24 + k * 20, '#b9d3ea', 2)
    return g(b, x, y, 1, rot)
def ruler(x, y, rot=0): return g(rect(-120, -16, 240, 32, '#f6c744', 3) + ''.join(thin(-110 + k * 20, -16, -110 + k * 20, -3 if k % 5 else -9, INK, 2) for k in range(12)), x, y, 1, rot)
def marble(x, y, c=BLUE): return circ(x, y, 16, c) + circ(x - 5, y - 5, 4, '#ffffff')
def glass(x, y): return path(f'M{x-40},{y-60} L{x-32},{y+60} Q{x},{y+72} {x+32},{y+60} L{x+40},{y-60}Z', '#e6f4fb')
def bowl(x, y, f='#e8d9b0', w=70): return path(f'M{x-w},{y} Q{x-w},{y+w} {x},{y+w} Q{x+w},{y+w} {x+w},{y}Z', f)
def scale_kitchen(x, y): return rect(x - 70, y - 20, 140, 40, '#c9ced8', 8) + rect(x - 40, y - 50, 80, 16, STEEL, 4) + rect(x - 26, y - 14, 52, 14, '#bfe3f5', 2)
def gloves(x, y): return rect(x - 30, y - 30, 60, 70, '#f6c744', 22) + ''.join(rect(x - 30 + i * 14, y - 62 + (i % 2) * 8, 12, 40, '#f6c744', 6) for i in range(4))
def soap(x, y): return rect(x - 35, y - 18, 70, 36, '#bfe3f5', 10)
def bag(x, y, f='#6aa84f'): return path(f'M{x-45},{y-30} Q{x-65},{y+60} {x},{y+60} Q{x+65},{y+60} {x+45},{y-30}Z', f) + path(f'M{x-45},{y-30} Q{x},{y-60} {x+45},{y-30}', 'none', 5)
def newspaper(x, y): return ''.join(rect(x - 60 + k * 4, y - 40 - k * 6, 120, 80, '#e9e4d2', 3) for k in range(4)) + ''.join(thin(x - 50, y - 30 + k * 12 - 18, x + 40, y - 30 + k * 12 - 18, '#9a9a9a', 3) for k in range(4)) + thin(x - 60, y - 5, x + 62, y - 5, '#a77c4a', 4)
def tincan(x, y): return rect(x - 30, y - 40, 60, 80, STEEL, 6) + ''.join(thin(x - 30, y - 25 + k * 20, x + 30, y - 25 + k * 20, '#8d8f99', 2) for k in range(3))
def tray(x, y): return rect(x - 120, y - 80, 240, 160, '#c9a06a', 10) + rect(x - 100, y - 62, 200, 124, '#e0c18a', 6)
def clay(x, y): return circ(x, y, 24, '#c46a4a')
def block(x, y, c=BLUE): return circ(x, y, 28, c)
def books(x, y): return ''.join(rect(x - 80 + k * 8, y - 14 - k * 24, 160, 22, c, 3) for k, c in enumerate((RED, GREEN, BLUE)))
def tape(x, y): return circ(x, y, 32, '#e7d3a8') + circ(x, y, 14, CREAM)
def rice_jar(x, y): return glass(x, y).replace('#e6f4fb', '#f4efe0') + rect(x - 36, y - 16, 72, 4, '#d8cfae', 0)
def spoon(x, y, rot=0): return g(el(-40, 0, 24, 14, STEEL) + rect(-18, -5, 90, 10, STEEL, 4), x, y, 1, rot)
def orange(x, y): return circ(x, y, 34, ORG) + dot(x, y - 28, 4, '#3f7d35')
def pot(x, y): return rect(x - 45, y - 40, 90, 70, STEEL, 8) + rect(x - 65, y - 22, 130, 10, STEEL, 4)
def dupatta(x, y): return path(f'M{x-120},{y-60} Q{x},{y-90} {x+120},{y-60} L{x+130},{y+60} Q{x},{y+90} {x-130},{y+60}Z', '#e56a9a') + ''.join(thin(x - 110, y - 50 + k * 22, x + 110, y - 50 + k * 22, '#f6c744', 3) for k in range(5))
def flat(unit, key, ttl, items): put(unit, key, TABLE + T(400, 80, ttl, 't') + items)
flat(PZ, 'flow.a2', 'What you need', squared(210, 290, 230, 180, -3) + lab(210, 420, 'squared paper (1 cm squares)') + pencil(520, 250, -12) + lab(520, 300, 'pencil') + clock(630, 440, 50) + lab(630, 520, 'clock') + phone(470, 440, 8) + lab(470, 545, 'or a phone'))
flat(Q, 'flow.ch1', 'What you need', coin(190, 270) + coin(260, 300) + lab(225, 350, 'coins') + die(450, 280, 12) + lab(450, 340, 'die (ludo)') + notebook(250, 450, 170, 110, -3, False) + pencil(300, 470, 10) + lab(250, 540, 'paper and pencil') + clock(620, 450, 50) + lab(620, 520, 'clock or stopwatch'))
flat(WA, 'flow.a2', 'What you need', notebook(260, 300, 300, 200, -2) + lab(260, 430, 'notebook: material | rate') + pencil(540, 220, -8) + lab(540, 260, 'pencil') + ruler(540, 320, 4) + lab(540, 365, 'ruler') + newspaper(250, 500) + lab(250, 560, 'old newspapers') + tincan(560, 480) + lab(560, 550, 'steel can'))
flat(WA, 'flow.p1', 'What you need', bag(180, 260) + bag(260, 280, BLUE) + lab(220, 360, 'containers or bags') + scale_kitchen(450, 290) + lab(450, 360, 'kitchen scale') + gloves(620, 270) + lab(620, 350, 'gloves') + notebook(220, 470, 170, 100, -3) + lab(220, 560, 'notebook') + soap(450, 470) + lab(450, 520, 'soap and water') + pencil(620, 470, 8))
flat(CS, 'flow.a2', 'What you need', rice_jar(160, 290) + lab(160, 380, 'tall clear glass') + bowl(360, 290) + lab(360, 400, 'rice (2 cups)') + bowl(560, 290, '#d9a24a', 55) + lab(560, 390, 'dal (half cup)') + spoon(260, 480, -10) + lab(260, 535, 'spoon') + notebook(520, 480, 180, 110, 3, False) + lab(520, 550, 'paper'))
flat(FC, 'flow.e1', 'What you need', tray(240, 290) + marble(200, 280) + lab(240, 400, 'tray with a low rim, 1 marble') + clay(430, 250) + lab(430, 295, 'clay ball') + block(520, 250, GREEN) + block(580, 250, ORG) + block(640, 250, PURP) + lab(580, 305, '3 round blocks')
    + books(250, 540) + lab(250, 575, 'books') + tape(500, 480) + lab(500, 540, 'tape') + ruler(650, 410, -6) + lab(650, 450, 'ruler'))
flat('sci.the-very-small.unfinished-theories.L5', 'flow.a1', 'What you need', dupatta(230, 290) + lab(230, 400, 'bedsheet or big dupatta') + orange(480, 250) + lab(480, 305, 'orange') + pot(620, 250) + lab(620, 310, 'or a steel pot') + marble(480, 440) + marble(520, 460, RED) + lab(500, 510, 'marble or small ball'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

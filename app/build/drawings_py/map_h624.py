"""Code-drawn set-up and spot pictures (batch h624): lamps, wave rings, grids, tumblers, tape, torches, bowls, graphs.
python3 app/build/drawings_py/map_h624.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, INK

W, CREAM, STEEL, WOOD = '#ffffff', '#fff6e0', '#c9d3dc', '#d9a866'
RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, rx=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def ring(cx, cy, r, col=INK, w=4, dash=None):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def grad(i, cx_col, op=1): return ''
def glow(id_, col='#fff3b0'):
    return f'<defs><radialGradient id="{id_}"><stop offset="0" stop-color="{col}" stop-opacity=".95"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
def stars(n, seed, y1=250):
    r = random.Random(seed); return ''.join(dot(r.randint(20, 780), r.randint(70, y1), r.choice((1.5, 2, 2.5)), '#fff6e0') for _ in range(n))
def lamp_post(x, base, top, glow_id=None, lit=True, s=1):
    b = rect(x - 5 * s, top, 10 * s, base - top, '#4a5068', 2)
    b += path(f'M{x},{top} q0,-{30*s} {26*s},-{30*s}', 'none', f'style="stroke-width:{8*s:.0f}"')
    hx = x + 26 * s
    b += path(f'M{hx-16*s},{top-30*s} h{32*s} l-{6*s},{14*s} h-{20*s}z', '#4a5068')
    b += el(hx, top - 12 * s, 9 * s, 5 * s, '#fff3b0' if lit else '#9aa0b4')
    return b

# ================= street lamp at night, bright circle fading =================
U = 'sci.sky.solar-system.L3'
b = rect(0, 0, 800, 600, '#1f2a5c', 0, 'style="stroke:none"') + stars(14, 3, 200)
b += rect(0, 430, 800, 170, '#3a3f58', 0, 'style="stroke:none"') + glow('g1')
b += '<ellipse cx="400" cy="470" rx="330" ry="80" fill="url(#g1)"/>'
for r, op in ((70, .5), (150, .3), (240, .15)): b += f'<ellipse cx="400" cy="470" rx="{r*1.3:.0f}" ry="{r*.32:.0f}" fill="none" stroke="#fff3b0" stroke-opacity="{op}" stroke-width="3" stroke-dasharray="8 8"/>'
b += lamp_post(360, 470, 120, s=1.6)
b += T(400, 560, 'Bright under the lamp, dimmer farther away', 't')
b = b.replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"')
put(U, 'spot.2', b)

# ================= road at dusk, two lamps =================
U = 'sci.sky.stars-and-galaxies.L4'
b = rect(0, 0, 800, 600, '#3a3f7a', 0, 'style="stroke:none"') + rect(0, 0, 800, 240, '#6d5a8f', 0, 'style="stroke:none"')
b += rect(0, 200, 800, 60, '#e8a07a', 0, 'style="stroke:none;opacity:.55"')
b += poly([(0, 600), (800, 600), (440, 250), (360, 250)], '#4a4e66') + line([(400, 590), (400, 540)], 8, 'stroke="#f4efe0"') + line([(400, 500), (400, 440)], 6, 'stroke="#f4efe0"') + line([(400, 410), (400, 375)], 4, 'stroke="#f4efe0"') + line([(400, 350), (400, 330)], 3, 'stroke="#f4efe0"')
b += glow('g2') + '<circle cx="190" cy="215" r="130" fill="url(#g2)"/>' + '<circle cx="415" cy="262" r="26" fill="url(#g2)" opacity=".6"/>'
b += lamp_post(120, 560, 230, s=1.5) + lamp_post(410, 285, 245, s=.4)
b += T(30, 585, 'near lamp: bright', 't', 'start') + T(480, 300, 'far lamp: small and dim', 't', 'start')
b = b.replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2a2f5c"')
put(U, 'spot.0', b)

# ================= adding waves: two dots, rings =================
U = 'sci.sound.adding-waves.L5'
b = rect(60, 90, 680, 440, W, 10)
x1, x2, y = 255, 545, 330
for x in (x1, x2):
    for r in range(25, 185, 30): b += ring(x, y, r, BLUE if x == x1 else RED, 3)
b += dot(x1, y, 8) + dot(x2, y, 8) + arrow(x1 + 14, y + 0, x2 - 14, y).replace('class="o"', 'class="o" style="stroke-width:3"')
b = b.replace('</svg>', '')
b += T(400, y - 14, '6 cm') 
b = f'<defs><clipPath id="p"><rect x="60" y="90" width="680" height="440" rx="10"/></clipPath></defs><g>' + b[:0] + '</g>' + b
put(U, 'setup.a1.0', b + title('Two dots, a ring round each'))

# ================= doppler: circles shifted left =================
U = 'sci.sound.doppler-and-shock.L5'
b = rect(60, 100, 680, 430, W, 10)
cy = 315; xs = [590, 525, 460, 395, 330]
b += line([(90, cy), (710, cy)], 3, 'stroke="#8c93a6"')
for i, x in enumerate(xs):
    r = 40 + 28 * (len(xs) - 1 - i) * 0 + (4 - i) * 0
for i, x in enumerate(xs):
    r = 112 - i * 22
    b += ring(x, cy, r, BLUE, 3.5) + dot(x, cy, 6, RED)
b = b
b += arrow(560, 500, 380, 500) + T(470, 470, 'centres move left') + T(110, 140, 'line', 's', 'start')
put(U, 'setup.a1.1', b + title('Circles, each centred further left'))

# ================= waves L4: hanging brass lamp =================
U = 'sci.sound.waves.L4'
b = rect(160, 70, 480, 480, '#e9d6b0', 6, 'style="stroke-width:6"') + rect(210, 120, 380, 430, '#f6efdc', 0, 'style="stroke:none"')
b += line([(210, 120), (590, 120)], 8) + line([(210, 120), (210, 550)], 8) + line([(590, 120), (590, 550)], 8)
px, py = 400, 120
b += path(f'M{px-130},{py+300} A300,300 0 0 0 {px+130},{py+300}', 'none', 'style="stroke-dasharray:10 9;stroke-width:3;opacity:.55"')
b += line([(px, py), (px, py + 190)], 3) 
lamp = path('M-34,0 C-34,-30 34,-30 34,0 L22,40 L-22,40Z', '#d9a830') + el(0, 46, 24, 10, '#f6c744') + el(0, 56, 14, 6, '#fff3b0') + circ(0, -30, 7, '#d9a830')
b += f'<g transform="translate({px} {py+190})">{lamp}</g>'
b += f'<g opacity=".4" transform="translate({px+55} {py+185}) rotate(-8)">{lamp}</g>'
b += f'<g opacity=".4" transform="translate({px-55} {py+185}) rotate(8)">{lamp}</g>'
b += T(400, 585, 'A brass lamp in a doorway, swaying slightly')
put(U, 'spot.2', b)

# ================= crystals: dot grids =================
def grid(col):
    s = rect(150, 90, 500, 440, W, 10)
    for i in range(7):
        for j in range(7):
            x, y = 205 + i * 65, 140 + j * 58
            s += circ(x, y, 15, col(i, j) if col else INK).replace('class="o"', 'class="o" style="stroke-width:3"')
    return s
put('sci.states.crystals.L5', 'setup.a1.0', grid(None) + title('7 by 7 dots, even rows'))
put('sci.states.crystals.L5', 'setup.a1.1', grid(lambda i, j: BLUE if (i + j) % 2 == 0 else RED) + title('Blue and red in turns'))

# ================= tumblers =================
def tumbler(cx, top, bot, w1, w2, fill_to, liquid, dome=0):
    """Steel tumbler: wider at top. Liquid from fill_to down to bottom."""
    L1, R1, L2, R2 = cx - w1, cx + w1, cx - w2, cx + w2
    s = path(f'M{L1},{top} L{L2},{bot} Q{cx},{bot+16} {R2},{bot} L{R1},{top}Z', STEEL)
    fw = lambda y: w1 + (w2 - w1) * (y - top) / (bot - top)
    wf = fw(fill_to)
    s += path(f'M{cx-wf},{fill_to} L{L2},{bot} Q{cx},{bot+16} {R2},{bot} L{cx+wf},{fill_to}Z', liquid)
    return s
U = 'sci.states.phase-maps.L5'
b = rect(0, 440, 800, 160, '#c9a36a', 0, 'style="stroke:none"')
b += tumbler(400, 300, 470, 90, 72, 470, '#c9d3dc') + el(400, 300, 90, 14, '#c98f5a') + el(400, 302, 70, 8, '#a8703e', 0, 'style="stroke:none"')
b += path('M300,200 C270,200 262,150 300,142 C300,100 360,98 380,126 C400,90 470,102 466,142 C510,146 510,200 466,202Z', W)
b += T(383, 170, 'white cloud', 's')
b += line([(520, 215), (520, 290)], 3) + line([(510, 215), (530, 215)], 3) + line([(510, 290), (530, 290)], 3) + T(540, 260, 'clear gap', 's', 'start')
b += T(400, 540, 'Hot chai in a steel tumbler')
put(U, 'spot.2', b)

U = 'sci.states.properties-of-water.L5'
b = rect(0, 440, 800, 160, '#c9a36a', 0, 'style="stroke:none"')
b += tumbler(400, 250, 470, 90, 72, 470, '#c9d3dc') + el(400, 250, 90, 14, '#9fd4f0')
b += path('M312,250 C318,190 482,190 488,250 C470,262 330,262 312,250Z', '#9fd4f0', 'style="stroke-width:4"')
b += line([(500, 205), (560, 175)], 3) + T(570, 175, 'water above', 's', 'start') + T(570, 200, 'the rim', 's', 'start')
b += T(400, 540, 'A steel tumbler filled past its rim')
put(U, 'spot.0', b)

# ================= camphor tablets and pencil =================
U = 'sci.states.phase-maps.L5'
b = rect(110, 110, 580, 400, W, 8)
b += circ(280, 320, 55, '#f4f6f8') + circ(520, 320, 55, '#f4f6f8')
b += f'<circle cx="280" cy="320" r="68" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>'
b += poly([(258, 212), (273, 197), (313, 237), (298, 252)], YEL) + poly([(298, 252), (313, 237), (328, 272)], '#e8c9a0') + poly([(313, 255), (319, 267), (328, 272)], INK)
b += T(280, 440, 'outlined') + T(520, 440, 'tablet') + T(400, 560, 'Two camphor tablets on paper')
put(U, 'setup.p1.0', b)

# ================= tape with a mark at 92 cm =================
U = 'sci.story-of-universe.big-bang.L4'
b = rect(60, 270, 680, 70, '#f6d84a', 6)
for i in range(0, 101, 2):
    x = 80 + i * 6.4
    b += line([(x, 270), (x, 270 + (28 if i % 10 == 0 else 14))], 2.5 if i % 10 == 0 else 1.5)
for i in range(0, 101, 20): b += T(80 + i * 6.4, 378, str(i), 's')
b += T(400, 420, 'centimetres', 's')
mx = 80 + 92 * 6.4
b += line([(mx, 232), (mx, 270)], 5, f'stroke="{RED}"') + T(mx - 44, 250, '92 cm', 's', 'middle')
ex, ey = mx, 190
b += circ(ex, ey, 30, BLUE) + path(f'M{ex-18},{ey-14} q10,-8 14,4 q4,12 -8,18 q-10,0 -6,-22z', GREEN) + path(f'M{ex+8},{ey+4} q12,-6 14,6 q-2,12 -14,8z', GREEN)
b += T(ex - 70, ey + 6, 'Earth', 's')
put(U, 'setup.p1.1', b + title('Mark the tape at 92 cm'))

# ================= three slips: up up down =================
U = 'sci.the-very-small.antimatter.L5'
b = ''
for i, (lab, ch) in enumerate((('up', '+2/3'), ('up', '+2/3'), ('down', '−1/3'))):
    x = 120 + i * 210
    b += rect(x, 150, 180, 150, '#fdf2c4', 8) + T(x + 90, 215, lab, 't') + T(x + 90, 268, ch, 't')
b += T(400, 380, '+2/3  +  2/3  −  1/3', 't') + line([(190, 410), (610, 410)], 4) + T(400, 462, 'sum = +1', 't')
put(U, 'setup.a2.1', b + title('Three slips, one sum'))

# ================= balls and ripples: scrap calm and busy =================
U = 'sci.the-very-small.balls-and-ripples.L3'
b = ''
for x0, busy in ((50, False), (430, True)):
    b += rect(x0, 120, 320, 330, '#f0f8ff', 8)
    if busy:
        d = 'M%d,300 ' % (x0 + 8) + ' '.join(f'q20,-45 40,0 q20,45 40,0' for _ in range(3)) + ' q20,-45 32,0'
        b += path(f'M{x0+4},330 q20,-60 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t36,0 V440 H{x0+4}Z', '#9fd4f0')
        b += rect(x0 + 140, 240, 46, 12, '#fdf2c4', 2, 'transform="rotate(-18 %d 246)"' % (x0 + 163))
        b += arrow(x0 + 90, 250, x0 + 90, 190) + arrow(x0 + 240, 190, x0 + 240, 250)
    else:
        b += path(f'M{x0+4},330 H{x0+316} V440 H{x0+4}Z', '#9fd4f0')
        b += rect(x0 + 137, 318, 46, 12, '#fdf2c4', 2)
    b += T(x0 + 160, 500, 'busy water, scrap bobs' if busy else 'calm water, scrap still', 's')
put(U, 'setup.a1.2', b + title('A paper scrap on the water'))

# ================= pepper on water =================
U = 'sci.the-very-small.molecules.L4'
b = rect(140, 90, 520, 440, '#f6f6f2', 12) + circ(400, 310, 180, '#fbfbf7') + circ(400, 310, 150, '#bfe3f5')
r = random.Random(9)
for _ in range(60):
    a, d = r.random() * 6.28, r.random() ** .5 * 135
    b += dot(round(400 + d * math.cos(a)), round(310 + d * math.sin(a)), 2.6, '#2b2b33')
b += T(400, 568, 'Pepper sprinkled thinly on still water')
put(U, 'setup.a1.0', b)

# ================= water cycle: tilted tray =================
U = 'sci.water.water-cycle.L5'
b = ''
tray = [(140, 260), (140, 300), (560, 440), (560, 400)]
b += poly([(140, 260), (560, 400), (560, 440), (140, 300)], '#c9d3dc')
b += poly([(150, 250), (550, 385), (550, 395), (150, 262)], '#d6f0f8').replace('class="o"', 'class="o" style="stroke-width:3;opacity:.9"')
b += path('M545,445 h120 l-14,70 h-92z', '#f2d27a') + el(605, 445, 60, 10, '#f6e8ae')
b += path('M560,390 q40,10 45,35', 'none', 'style="stroke:#4aa3df;stroke-width:6"')
b += f'<path d="M180,230 L520,350" class="o n" style="stroke-dasharray:8 8;opacity:.0"/>'
b += T(350, 200, 'plastic sheet on a tilted tray') + T(605, 545, 'bowl', 's')
b += arrow(250, 340, 480, 420).replace('class="o"', 'class="o" style="stroke-width:3;opacity:.6"')
put(U, 'setup.a2.0', b + title('Water runs down to the bowl'))

# ================= climate-science: 15 dots and a smooth line =================
U = 'sci.weather.climate-science.L5'
b = rect(110, 90, 600, 440, W, 8) + line([(150, 130), (150, 470), (680, 470)], 4)
r = random.Random(4); P = []
for i in range(15):
    x = 185 + i * 34; base = 410 - i * 9; P.append((x, base + r.choice((-1, 1)) * r.randint(15, 55)))
b += path('M185,410 L675,284', 'none', 'style="stroke:#e8593b;stroke-width:5"')
b += ''.join(circ(x, y, 8, BLUE).replace('class="o"', 'class="o" style="stroke-width:3"') for x, y in P)
b += T(415, 508, 'year', 's') + T(165, 122, 'temperature', 's', 'start') + T(400, 570, 'A made-up example: 15 dots, one smooth line')
put(U, 'setup.p1.2', b)

# ================= coins =================
U = 'sci.changes.reversible-and-irreversible.L5'
b = rect(60, 130, 680, 190, '#d98c7a', 12, 'style="opacity:.75"')
heads = [1, 0, 1, 1, 0, 1, 0, 1, 0, 1]
for i, h in enumerate(heads):
    x = 110 + i * 62
    b += circ(x, 225, 26, '#e6c36a' if h else '#d6dbe0') + T(x, 235, 'H' if h else 'T', 's')
b += T(240, 400, f'Heads: {sum(heads)}', 't') + T(560, 400, f'Tails: {len(heads) - sum(heads)}', 't')
b += T(400, 480, 'coins on a cloth, one count each', 's') + T(400, 520, 'an example row', 's')
put(U, 'setup.a1.1', b + title('Heads and tails, counted'))

# ================= torch with one cell the wrong way =================
def cell(x, y, flip):
    s = rect(x, y, 90, 56, '#c9a24a', 6) + rect(x + (90 if not flip else -14), y + 18, 14, 20, '#9aa0b4', 2)
    s += T(x + 45, y + 36, '+ →' if not flip else '← +', 's')
    return s
U = 'sci.electricity.circuits.L5'
b = rect(230, 220, 380, 140, '#4a6fb3', 24) + rect(90, 235, 160, 110, '#4a6fb3', 12)
b = ''
b += rect(250, 230, 410, 120, '#6a78a8', 20, 'style="stroke-width:4"') + rect(90, 200, 170, 180, '#6a78a8', 14)
b += path('M90,200 L40,170 L40,410 L90,380Z', '#c9d3dc') + el(52, 290, 10, 70, '#3a3f58')
b += rect(275, 245, 150, 90, '#fdf2c4', 8) + rect(450, 245, 150, 90, '#fdf2c4', 8)
b += T(350, 297, '＋ ▸', 's').replace('＋ ▸', '+ end') + T(525, 297, 'end +', 's')
b += T(350, 322, 'right way', 's') + T(525, 322, 'wrong way', 's').replace('wrong way', 'turned round')
b += T(350, 205, 'cell 1', 's') + T(525, 205, 'cell 2', 's') + T(66, 150, 'lamp: dark', 's')
b += line([(275, 245), (275, 335)], 0) 
b += T(400, 480, 'The two cells must point the same way for the lamp to light') 
put(U, 'setup.p1.2', b)

# ================= torches: slide switch and push button =================
def torch(x, y, kind):
    s = f'<g transform="translate({x} {y}) rotate(-30)">' + rect(-30, -190, 60, 60, '#c9d3dc', 8) + el(0, -194, 30, 7, '#fff3b0') + rect(-26, -130, 52, 200, '#e85a5a', 10)
    if kind == 'slide': s += rect(-8, -95, 16, 50, '#fdf2c4', 5) + rect(-12, -75, 24, 14, '#4a5068', 4)
    else: s += circ(0, -70, 14, '#4a5068')
    return s + '</g>'
U = 'sci.electricity.switches.L3'
b = torch(250, 440, 'slide') + torch(570, 440, 'push') + T(250, 560, 'slide switch', 't') + T(570, 560, 'push button', 't')
put(U, 'spot.0', b)

# ================= street light with sensor =================
U = 'sci.electricity.switches.L3'
b = rect(0, 0, 800, 600, '#41507f', 0, 'style="stroke:none"') + rect(0, 0, 800, 220, '#1f2a5c', 0, 'style="stroke:none"') + stars(12, 8, 180)
b += rect(0, 500, 800, 100, '#3a3f58', 0, 'style="stroke:none"') + glow('g3')
b += lamp_post(300, 520, 140, s=2.2) + '<circle cx="357" cy="125" r="90" fill="url(#g3)"/>'
b += circ(357, 90, 11, YEL) + arrow(430, 85, 372, 90).replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:3"') + T(440, 90, 'sensor', 't', 'start')
b = b.replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"')
b += T(400, 575, 'It lights up when the sky gets dark', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#3a3f58"')
put(U, 'spot.4', b)

# ================= peg with crocodile clips =================
U = 'sci.electricity.switches.L4'
b = ''
b += path('M300,250 L520,262 L520,282 L300,280Z', WOOD) + path('M300,288 L520,300 L520,320 L300,310Z', WOOD) + circ(410, 285, 14, '#9aa0b4')
b += T(340, 235, 'peg') + poly([(450, 240), (490, 240), (490, 270), (450, 262)], GREEN) + poly([(450, 332), (490, 332), (490, 300), (450, 296)], RED)
b += line([(470, 240), (470, 200), (160, 200), (160, 440), (230, 440)], 5, f'stroke="{GREEN}"') + line([(470, 332), (470, 380), (580, 380)], 5, f'stroke="{RED}"') + line([(580, 380), (580, 414)], 5, f'stroke="{RED}"') + line([(580, 414), (580, 440), (510, 440)], 5, f'stroke="{RED}"')
b += circ(580, 345, 36, '#fff3b0') + rect(560, 376, 40, 18, '#c9d3dc', 3)
b += T(660, 340, 'bulb', 's') + T(330, 345, 'jaws', 's')
b += rect(230, 410, 280, 60, '#c9a24a', 8) + T(370, 448, 'cell holder', 's')
b += circ(580, 360, 36, '#fff3b0') + path('M565,380 q15,-40 30,0', 'none', 'style="stroke-width:3"') + rect(560, 392, 40, 22, '#c9d3dc', 3)
put(U, 'setup.a1.1', b + title('Clips on the peg, cell and bulb'))

# ================= bowl: shell floats, rajma sinks =================
U = 'sci.ecology.how-ecosystems-change.L4'
b = path('M150,230 L190,480 Q400,520 610,480 L650,230Z', '#d6f0f8').replace('class="o"', 'class="o" style="fill-opacity:.9"')
b += path('M150,230 L190,480 Q400,520 610,480 L650,230', 'none', 'style="stroke-width:5"') + el(400, 232, 250, 18, '#bfe3f5')
b += path('M330,236 q40,-52 80,0 q-40,18 -80,0z', '#c9a36a') + T(480, 205, 'groundnut shell floats', 's', 'start')
b += el(470, 468, 22, 14, '#8a2f2f', -15) + T(560, 540, 'rajma seed sinks', 's')
b += line([(400, 232), (400, 232)], 1)
put(U, 'setup.a2.1', b + title('Float or sink'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

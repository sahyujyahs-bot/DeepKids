"""Code-drawn diagrams for Science L4/L5 units (transport and communication, mutations, Newton's laws, gas laws).
python3 app/build/drawings_py/l45_h7.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h5 import tag, MB, rect, path, thin, dashed, pl, T, bg, A, A2, sc, wave, ground, ball, flame, glass, drop, ice, pot, sun, earth, virus, space

out = {}
TC, GM, NL, GL = ('sci.community.transport-and-communication.L4', 'sci.genetics.mutations.L5',
                  'sci.motion.newtons-laws.L5', 'sci.states.gas-laws.L5')
def put(uid, key, *body): out[f'{uid}__{key}'] = wrap(''.join(body)).replace('<defs>', '<defs>' + MB, 1)
RED, BLU, GRN, YEL, PUR, ORG, GRY = '#e8786a', '#3a8fd6', '#6bbf4a', '#f2c230', '#8a6ab0', '#e8a31a', '#c8cdd8'
SKY, WHT = '#cfeaff', '#fffdf5'
def wheel(x, y, r=22): return circ(x, y, r, '#3a3a48') + circ(x, y, r * .4, GRY)
def lorry(x, y, s=1, sacks=True):
    b = rect(-100, -70, 140, 90, ORG, 6) + path('M40,-45 H80 L100,-10 V20 H40Z', BLU) + rect(52, -36, 28, 22, SKY, 3)
    b += wheel(-60, 28) + wheel(-20, 28) + wheel(70, 28)
    if sacks: b += ''.join(el(-80 + i * 40, -84, 20, 14, '#e8d9a8') for i in range(3))
    return sc(b, x, y, s)
def bus(x, y, s=1, col=BLU, eng=False):
    b = rect(-110, -60, 220, 90, col, 14) + ''.join(rect(-95 + i * 50, -45, 38, 30, SKY, 4) for i in range(4)) + rect(80, -45, 20, 60, SKY, 3)
    b += wheel(-60, 30) + wheel(60, 30)
    return sc(b, x, y, s)
def phone(x, y, s=1, screen=SKY, inner=''):
    return sc(rect(-40, -70, 80, 140, '#2b2f4a', 14) + rect(-32, -56, 64, 106, screen, 6) + inner, x, y, s)
def envelope(x, y, s=1, f=WHT):
    return sc(rect(-60, -40, 120, 80, f, 6) + pl([(-60, -40), (0, 8), (60, -40)], INK, 4), x, y, s)
def drum(x, y, s=1):
    return sc(rect(-50, -30, 100, 80, '#b5532a', 10) + el(0, -30, 50, 16, '#f4e2b0') + thin(-50, -10, 0, 40, '#f4e2b0', 4) + thin(50, -10, 0, 40, '#f4e2b0', 4) + thin(30, -80, 8, -36, INK, 6) + thin(-30, -80, -8, -36, INK, 6), x, y, s)
def arcs(x, y, rs, col=BLU, d=1, w=5):
    return ''.join(f'<path d="M{x + d * r * .7:.0f},{y - r * .7:.0f} A{r},{r} 0 0 {1 if d > 0 else 0} {x + d * r * .7:.0f},{y + r * .7:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for r in rs)
def stopwatch(x, y, r=40, ang=60):
    a = math.radians(ang - 90)
    return rect(x - 8, y - r - 16, 16, 14, GRY, 3) + circ(x, y, r, '#fff') + thin(x, y, x + r * .7 * math.cos(a), y + r * .7 * math.sin(a), '#e23b3b', 5) + dot(x, y, 4)
def cloud(x, y, s=1, f='#fff'):
    return sc(circ(-40, 10, 32, f) + circ(0, -8, 42, f) + circ(42, 8, 34, f) + rect(-62, 8, 130, 34, f, 17).replace('class="o"', 'class="o" stroke="none"'), x, y, s)
def bg_sky(h=380): return rect(-10, -10, 820, h, SKY, 0).replace('class="o"', '')
def sea(y=400, f='#4a9fe0'): return rect(-10, y, 820, 620 - y, f, 0).replace('class="o"', '') + wave(-10, 810, y, 8, 8, '#fff', 4)
def hut(x, y, s=1): return sc(rect(-40, -30, 80, 60, '#d9a066', 4) + poly([(-52, -30), (0, -75), (52, -30)], '#b5532a') + rect(-10, 0, 20, 30, '#7a4a22', 2), x, y, s)
def building(x, y, s=1, f='#e8c8a0'): return sc(rect(-70, -50, 140, 100, f, 4) + poly([(-80, -50), (0, -90), (80, -50)], '#b5532a') + rect(-14, 10, 28, 40, '#7a4a22', 2) + rect(-56, -30, 28, 24, SKY, 2) + rect(28, -30, 28, 24, SKY, 2), x, y, s)
def pillar(x, y, s=1, lines=True):
    b = rect(-34, -150, 68, 300, '#c9b793', 6) + rect(-44, -170, 88, 24, '#b09a72', 4) + rect(-46, 140, 92, 16, '#b09a72', 4)
    if lines:
        for j in range(6): b += pl([(-22 + k * 11, -110 + j * 36 + (8 if k % 2 else 0)) for k in range(5)], '#6b5a3a', 4)
    return sc(b, x, y, s)
def palm(x, y, s=1, rot=0):
    b = rect(-110, -22, 220, 44, '#d9c07a', 6) + ''.join(pl([(-90 + k * 20, -8 + (6 if k % 2 else -2)) for k in range(2)] + [(-76 + k * 20, 6)], '#6b5a3a', 3) for k in range(0))
    for r_ in (-8, 8): b += pl([(-95 + k * 14, r_ + (4 if k % 2 else -4)) for k in range(14)], '#6b5a3a', 3)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def grass(y=500): return rect(-10, y, 820, 620 - y, '#cfe3a8', 0).replace('class="o"', '')
def road(y=470, h=70): return rect(-10, y, 820, h, '#8a8a96', 0).replace('class="o"', '') + ''.join(thin(20 + i * 80, y + h / 2, 60 + i * 80, y + h / 2, '#fff', 5) for i in range(10))
def tower(x, y, s=1):
    return sc(poly([(-6, -150), (6, -150), (30, 0), (-30, 0)], '#c8cdd8') + thin(-18, -60, 18, -60, INK, 3) + thin(-12, -100, 12, -100, INK, 3) + rect(-14, -170, 28, 22, RED, 3), x, y, s)
def boxc(x, y, w, h, f=BLU): return rect(x, y, w, h, f, 3) + ''.join(thin(x + 8 + i * (w - 16) / 4, y + 5, x + 8 + i * (w - 16) / 4, y + h - 5, '#1f2440', 2) for i in range(5))

# ---------------- transport and communication L4
def slipw(x, y): return rect(x - 80, y - 40, 160, 80, WHT, 4) + T(x, y + 8, 'rice sent', 's')
put(TC, 'term.2', slipw(150, 250), T(150, 350, 'written', 's'),
    path('M300,200 H500 Q520,200 520,220 V270 Q520,290 500,290 H420 L390,330 L395,290 H320 Q300,290 300,270Z', WHT), T(410, 255, 'rice sent', 's'), arcs(560, 245, (22, 40), BLU), T(430, 380, 'spoken', 's'),
    rect(610, 280, 60, 40, GRY, 6) + rect(625, 320, 30, 40, '#8a96a8', 4) + ''.join(thin(640 + 60 * math.cos(a), 250 + 60 * math.sin(a), 640 + 90 * math.cos(a), 250 + 90 * math.sin(a), YEL, 6) for a in [k * math.pi / 4 + math.pi / 8 for k in range(8) if k in (0, 1, 5, 6, 7, 2)]), circ(640, 255, 34, '#fff2a0'), T(650, 410, 'flashed', 's'), T(400, 540, 'the same message three ways', 't'))
def knock(x, y, w): return rect(x, y, w, 36, '#b5532a', 10)
put(TC, 'term.3', T(400, 100, 'knocks', 't'), knock(160, 150, 40), knock(250, 150, 40), knock(340, 150, 110), T(400, 250, 'short  short  long', 's'), A(400, 280, 400, 330, INK, 6),
    T(400, 380, 'written as', 's'), circ(230, 450, 14, INK), circ(320, 450, 14, INK), rect(395, 438, 70, 24, INK, 12), T(400, 540, 'dot  dot  dash', 's'))
put(TC, 'term.8', bg('#cfe3a8'), path('M150,0 Q200,200 130,400 T170,600 H260 Q220,400 280,300 T250,0Z', '#4a9fe0'), path('M560,0 Q520,200 600,400 T560,600 H650 Q620,450 690,330 T640,0Z', '#4a9fe0'),
    rect(230, 255, 400, 36, '#4a9fe0', 0).replace('class="o"', '') + thin(225, 255, 635, 255, INK, 4) + thin(225, 291, 635, 291, INK, 4), path('M370,260 H470 L490,273 L470,286 H370Z', '#8b5a2b'), T(190, 70, 'river', 's'), T(600, 70, 'river', 's'), T(430, 340, 'canal joins the rivers', 's'), T(400, 560, 'a barge can travel where no river runs', 's'))
def sailboat(x, y, s=1):
    return sc(path('M-100,0 H100 L70,40 H-70Z', '#8b5a2b') + thin(0, 0, 0, -170, INK, 8) + poly([(8, -165), (8, -20), (90, -20)], WHT) + poly([(-8, -150), (-8, -20), (-70, -20)], '#f4e2b0'), x, y, s)
put(TC, 'term.9', bg_sky(), sea(380), sailboat(430, 380, 1.5), *[A(60 + i * 0, 200 + i * 40, 200, 200 + i * 40, '#6a9ad6', 6) for i in range(3)], T(130, 150, 'wind', 't'), T(400, 560, 'the sail catches the wind, no rowing', 's'))
def monsoon(big):
    b = bg(SKY) + sea(0, '#6bb0e8').replace('<rect', '<rect', 1)
    b += path('M-10,-10 H210 L170,120 Q120,220 -10,260Z', '#e8c87a') + path('M680,90 L810,90 V610 H760 Q690,420 640,300 Q620,200 680,90Z', '#7fbf6a')
    b += T(70, 60, 'Arabia', 't', 'start') + T(740, 420, 'Kerala', 't', 'end')
    b += path('M240,200 Q420,120 620,260', 'none', 6, '#e23b3b').replace('/>', ' marker-end="url(#c)"/>') + path('M630,330 Q440,470 250,300', 'none', 6, '#3a6ed6').replace('/>', ' marker-end="url(#c)"/>')
    b += T(430, 140, 'June to Sept: south-west monsoon', 's') + T(430, 520, 'Nov to Feb: north-east wind home', 's')
    b += sailboat(420, 230, .35) + sailboat(440, 440, .35)
    return b
def star(x, y, r=14, f='#ffd84a'): return poly([(x + r * math.cos(math.pi / 5 * i - math.pi / 2) * (1 if i % 2 == 0 else .45), y + r * math.sin(math.pi / 5 * i - math.pi / 2) * (1 if i % 2 == 0 else .45)) for i in range(10)], f)
def night_sky(h=380): return rect(-10, -10, 820, h, '#12183a', 0).replace('class="o"', '') + ''.join(circ(random.Random(i).randint(20, 780), random.Random(i + 7).randint(10, h - 40), 2, '#fff').replace('class="o"', '') for i in range(30))
put(TC, 'term.11', night_sky(), sea(380, '#1f4a8a'), sailboat(300, 400, 1.2), star(560, 130, 30), dashed([(300, 240), (560, 130)], '#ffd84a', 4), star(120, 90, 12), star(680, 250, 10), star(220, 180, 10), T(400, 560, 'steer by a star when no land shows', 's'))
def compass(x, y, r=110, ang=0):
    b = circ(x, y, r, '#fff') + circ(x, y, r - 14, '#f4ecd8') + T(x, y - r + 34, 'N', 't') + T(x, y + r - 14, 'S', 's') + T(x + r - 24, y + 7, 'E', 's') + T(x - r + 24, y + 7, 'W', 's')
    return b + f'<g transform="rotate({ang} {x} {y})">' + poly([(x - 14, y), (x + 14, y), (x, y - r + 46)], '#e23b3b') + poly([(x - 14, y), (x + 14, y), (x, y + r - 46)], '#8a96a8') + '</g>' + circ(x, y, 7, INK)
put(TC, 'term.12', bg_sky(), cloud(260, 120, 1.6), cloud(520, 90, 1.3), compass(400, 400, 130), T(400, 590, 'north is still found under cloud', 's').replace('y="590"', 'y="585"'))
put(TC, 'term.45', compass(400, 300, 190, -20), T(400, 570, 'the needle turns to point north', 's'))
put(TC, 'term.13', bg_sky(), grass(420), bus(400, 380, 1.5), rect(70, 330, 110, 50, '#e23b3b', 6), T(125, 362, 'engine', 's'), thin(180, 355, 340, 395, '#f2c230', 8), thin(340, 395, 340, 410, '#f2c230', 8), T(400, 540, 'the engine turns the wheels', 's'))
def rails_persp():
    b = bg(SKY) + grass(300) + poly([(340, 300), (460, 300), (700, 600), (100, 600)], '#a89a80')
    for i in range(8): y = 320 + i * i * 4.6 + i * 12; b += thin(400 - (y - 300) * .72 - 8 * (y - 300) / 100, y, 400 + (y - 300) * .72 + 8 * (y - 300) / 100, y, '#6a4a2a', 6 + i)
    return b + thin(385, 300, 190, 600, '#8a96a8', 10) + thin(415, 300, 610, 600, '#8a96a8', 10)
put(TC, 'term.15', rails_persp(), T(400, 120, 'two rails side by side', 't'))
def wheelset(x, y, gap, ok=True):
    return rect(x - gap / 2 - 18, y - 36, 18, 72, '#4a4a58', 3) + rect(x + gap / 2, y - 36, 18, 72, '#4a4a58', 3) + rect(x - gap / 2, y - 6, gap, 12, '#8a96a8', 2)
put(TC, 'term.18', bg_sky(), sea(330), path('M60,330 H400 L360,400 H100Z', '#4a4a58'), boxc(120, 280, 80, 50), boxc(210, 280, 80, 50), boxc(300, 280, 80, 50), T(230, 450, 'by ship', 't'),
    A(420, 340, 520, 340, INK, 6), grass(400) if False else '', rect(520, 355, 270, 18, '#6a6a76', 4), boxc(540, 312, 80, 43), boxc(630, 312, 80, 43), wheel(560, 385, 14) + wheel(610, 385, 14) + wheel(680, 385, 14) + wheel(730, 385, 14), T(650, 450, 'then by train', 't'), T(400, 560, 'the same boxes, never unpacked', 's'))
put(TC, 'term.20', bg_sky(), path('M-10,330 Q120,300 260,470 H-10Z', '#8a9a5a'), path('M810,320 Q700,300 560,470 H810Z', '#8a9a5a'), rect(-10, 470, 820, 150, '#6a8a4a', 0).replace('class="o"', ''), drum(90, 270, .8), arcs(150, 260, (40, 80, 120, 160, 200, 240, 280), BLU, 1, 4), hut(720, 275, .9), T(400, 560, 'a drum beat carries across a valley', 's'))
put(TC, 'term.22', bg(WHT), rect(100, 360, 260, 40, '#8b5a2b', 6), rect(150, 330, 20, 30, GRY, 3), path('M170,325 H300', 'none', 10, '#8a96a8'), circ(310, 325, 16, '#e8a31a'),
    path('M120,380 H60 V200 H520', 'none', 5), rect(520, 170, 70, 60, BLU, 6), T(555, 210, 'cell', 's'), path('M590,200 H660 V380 H330', 'none', 5), T(250, 300, 'press: current on', 's'),
    T(400, 450, 'on and off makes dots and dashes', 's'), circ(260, 500, 12, INK), circ(300, 500, 12, INK), rect(335, 488, 60, 24, INK, 12), circ(430, 500, 12, INK))
def bulb(x, y, lit=True, s=1):
    return sc(''.join(thin(70 * math.cos(a), -20 + 70 * math.sin(a), 100 * math.cos(a), -20 + 100 * math.sin(a), YEL, 6) for a in [k * math.pi / 5 + math.pi * 1.1 for k in range(0, 5)]) * lit + circ(0, -20, 46, '#fff2a0' if lit else '#e8f0f8') + rect(-22, 22, 44, 36, GRY, 5), x, y, s)
put(TC, 'term.23', bg(WHT), path('M200,400 H100 V220 H350', 'none', 6), rect(170, 360, 60, 80, '#3a8fd6', 6) if False else '', rect(160, 330, 80, 120, BLU, 8), rect(190, 312, 20, 20, GRY, 3), T(200, 400, '+', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"'), T(200, 490, 'battery', 's'),
    path('M350,220 H450', 'none', 6), bulb(500, 270, True), path('M600,300 V430 H240', 'none', 6), A(300, 215, 380, 215, '#e8a31a', 8), A(600, 380, 600, 420, '#e8a31a', 8), T(500, 480, 'bulb', 's'), T(400, 560, 'current runs round the loop', 's'))
put(TC, 'term.24', bg_sky(), sea(260, '#4a9fe0'), rect(-10, 500, 820, 120, '#8a7a5a', 0).replace('class="o"', ''), path('M60,480 Q200,520 400,500 T740,480', 'none', 8, '#2b2f4a'), path('M0,250 H130 V150 H70 V250', 'none', 0) if False else '',
    building(100, 190, .6), building(700, 190, .6, '#d6c0a0'), T(100, 90, 'Bombay', 's'), T(700, 90, 'London', 's'), T(400, 580, 'a cable along the sea floor', 's'))
def waves3(x, y, d=1): return arcs(x, y, (26, 46, 66), BLU, d)
put(TC, 'term.25', bg(WHT), phone(250, 300, 1.7), phone(560, 300, 1.7), arcs(330, 290, (30, 55, 80), BLU), arcs(480, 290, (30, 55, 80), '#e8a31a', -1), A(330, 200, 480, 200, BLU, 5), A(480, 400, 330, 400, '#e8a31a', 5), T(405, 560, 'sends and receives radio waves', 's'))
put(TC, 'term.26', bg_sky(), grass(480), phone(110, 440, .8), phone(690, 440, .8), tower(400, 480, 1.7), arcs(400, 140, (30, 60, 90), BLU), arcs(400, 140, (30, 60, 90), BLU, -1), dashed([(140, 380), (380, 140)], BLU, 4), dashed([(420, 140), (660, 380)], BLU, 4), T(400, 575, 'the tower aerial passes the call on', 's'))
def graph(x, y, pts, edges, col):
    return ''.join(thin(x + a[0], y + a[1], x + b[0], y + b[1], INK, 4) for a, b in edges) + ''.join(circ(x + p[0], y + p[1], 16, col) for p in pts)
P5 = [(0, 0), (-70, 70), (70, 70), (-40, 150), (50, 150)]
E5 = [(P5[0], P5[1]), (P5[0], P5[2]), (P5[1], P5[3]), (P5[2], P5[4]), (P5[1], P5[2]), (P5[3], P5[4])]
put(TC, 'term.27', bg(WHT), *[graph(150 + i * 250, 200, P5, E5, c) for i, c in enumerate((RED, BLU, GRN))], T(150, 460, 'the post', 't'), T(400, 460, 'telephone lines', 't'), T(650, 460, 'the internet', 't'), T(400, 540, 'each is a network of linked places', 's'))
put(TC, 'term.28', bg(WHT), rect(150, 130, 500, 300, '#fffdf5', 10), *[thin(190, 190 + i * 40, 440, 190 + i * 40, '#8a96a8', 5) for i in range(3)], rect(470, 150, 150, 60, '#fff', 4), T(545, 192, '600001', 't'), T(545, 245, 'PIN code', 's'), thin(470, 215, 620, 215, '#e23b3b', 4),
    T(400, 500, 'part of the address', 't'), pl([(470, 330), (545, 270)], '#e23b3b', 0))
put(TC, 'term.29', bg(WHT), envelope(160, 280, 1.2), T(160, 275, '600001', 's'), A(250, 280, 450, 280, INK, 6), building(600, 300, 1.2), rect(550, 170, 100, 36, '#fff', 4), T(600, 197, '600001', 's'), T(400, 520, 'the right PIN finds the right post office', 's'))
put(TC, 'term.30', bg(WHT), rect(60, 190, 160, 120, '#8ccf9a', 8) + poly([(60, 310), (110, 250), (150, 285), (180, 235), (220, 310)], '#4a8a4a') + circ(170, 225, 16, '#ffd84a'), T(140, 350, 'photo', 's'),
    *[rect(330 + (i % 2) * 90, 170 + (i // 2) * 80, 78, 66, c, 6) + T(369 + (i % 2) * 90, 214 + (i // 2) * 80, str(i + 1), 't') for i, c in enumerate(('#8ccf9a', '#bfe6c0', '#a0d890', '#6bbf4a'))], A(230, 250, 320, 250, INK, 5), A(530, 250, 600, 250, INK, 5),
    rect(620, 190, 130, 100, '#8ccf9a', 8) + poly([(620, 290), (660, 240), (690, 270), (720, 230), (750, 290)], '#4a8a4a') + thin(685, 190, 685, 290, INK, 3) + thin(620, 240, 750, 240, INK, 3), T(550, 380, 'cut into packets, joined at the end', 's'))
def globe(x, y, r=120): return earth(x, y, r)
put(TC, 'term.33', bg('#12183a'), earth(400, 300, 90), circ(400, 300, 190, 'none').replace('class="o"', 'class="o" stroke="#fff" stroke-dasharray="10 9" stroke-width="3"'), rect(575, 250, 50, 30, GRY, 4) + rect(540, 255, 30, 20, '#ffd84a', 2) + rect(630, 255, 30, 20, '#ffd84a', 2), A(560, 410, 460, 480, '#fff', 4),
    T(400, 570, 'a satellite circles the Earth', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(TC, 'term.34', bg(WHT), rect(150, 200, 40, 200, '#8b5a2b', 6), arcs(200, 300, (30, 60, 90), BLU), stopwatch(500, 300, 70, 0), T(400, 430, 'arrives at once', 't'), T(500, 190, '0 seconds', 's'), T(400, 520, 'a knock code has almost no delay', 's'))
put(TC, 'term.35', bg(WHT), T(200, 140, 'one letter', 't'), circ(130, 250, 14, INK), circ(190, 250, 14, INK), rect(240, 238, 70, 24, INK, 12), stopwatch(560, 250, 70, 150), T(560, 350, 'several seconds', 's'), T(400, 450, 'slow: a low rate', 't'), T(400, 520, 'each letter takes time to knock', 's'))
put(TC, 'term.36', bg_sky(), grass(450), pillar(400, 290, 1.1), T(400, 580, 'edicts cut in stone', 's'), T(200, 200, 'Ashoka', 't'), A(260, 215, 340, 240, INK, 5))
put(TC, 'term.38', bg(WHT), palm(400, 160, 1.6), palm(400, 280, 1.6), palm(400, 400, 1.6), thin(400, 120, 400, 440, '#e23b3b', 5), circ(400, 280, 12, '#e23b3b'), T(400, 540, 'poems kept on palm leaves', 's'))
put(TC, 'term.41', bg_sky(), grass(430), road(430, 80), bus(400, 400, 1.5, '#4aa04a'), thin(250, 330, 250, 360, '#f2c230', 6) if False else '', T(400, 160, 'no exhaust in the street', 't'), T(400, 580, 'it runs on a battery', 's').replace('it runs', 'runs'))
put(TC, 'term.42', bg(WHT), rect(70, 250, 90, 70, '#8a96a8', 8), T(115, 345, 'charger', 's'), A(160, 285, 250, 285, '#e8a31a', 6), rect(250, 240, 120, 90, BLU, 8) + rect(370, 265, 14, 40, GRY, 3), T(310, 375, 'battery', 's'), A(400, 285, 500, 285, '#e8a31a', 6), phone(580, 290, 1.1), T(400, 500, 'in, then out', 't').replace('in, then out', 'charge goes in, then comes out'))
put(TC, 'term.43', bg_sky(), road(430, 80), rect(260, 370, 240, 60, RED, 14) + rect(310, 320, 130, 60, RED, 14) + rect(325, 332, 45, 40, SKY, 4) + rect(380, 332, 45, 40, SKY, 4) + wheel(310, 430, 26) + wheel(460, 430, 26), *[circ(210 - i * 55, 380 - i * 22, 22 + i * 8, '#b8b8c4') for i in range(3)], T(100, 270, 'CO2', 't'), T(400, 550, 'burning petrol puts CO2 into the air', 's'))
put(TC, 'term.44', bg(WHT), path('M110,430 Q80,300 170,230 Q260,140 400,170 Q540,150 620,250 Q720,330 670,430 Q600,500 400,490 Q200,500 110,430Z', '#8a8a96'), poly([(220, 330), (260, 270), (300, 330), (260, 380)], '#fff'), poly([(420, 260), (450, 200), (500, 250), (480, 330), (430, 320)], '#e8c8f8'), poly([(520, 380), (570, 340), (610, 390), (560, 430)], '#fff'), poly([(330, 400), (360, 350), (400, 390), (370, 430)], '#e8c8f8'),
    T(260, 330, 'salt', 's').replace('class="s"', 'class="s" style="font-size:16px"'), T(470, 270, 'quartz', 's').replace('class="s"', 'class="s" style="font-size:16px"'), T(400, 560, 'crystals inside a piece of rock', 's'))
# expl
def horse(x, y, s=1, flip=1):
    b = el(0, 0, 70, 38, '#8b5a2b') + path('M50,-20 Q85,-60 100,-45 L112,-24 Q100,-14 70,10Z', '#8b5a2b') + ''.join(rect(-55 + i * 28, 20, 14, 62, '#6b4a2a', 4) for i in (0, 1, 3, 4)) + path('M-70,-10 q-30,10 -20,50', 'none', 8, '#2b2f4a') + dot(100, -38, 4)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
put(TC, 'expl.3', bg_sky(250), rect(-10, 250, 820, 70, '#4a9fe0', 0).replace('class="o"', ''), rect(-10, 320, 820, 300, '#cfe3a8', 0).replace('class="o"', ''), path('M70,235 H370 L340,275 H100Z', '#8b5a2b'), *[boxc(95 + i * 85, 185, 70, 50, ORG) for i in range(3)], thin(40, 230, 70, 235, INK, 3), horse(110, 355, .7, 1), thin(80, 345, 110, 310, INK, 3), T(220, 160, 'barge: 30 tonnes', 's'),
    horse(520, 440, .7), rect(590, 410, 100, 40, '#d9a066', 4) + wheel(610, 460, 16) + wheel(670, 460, 16) + boxc(620, 380, 50, 30, ORG), thin(590, 430, 580, 420, INK, 3), T(620, 360, 'cart: 1 tonne', 's'), T(400, 580, 'water carries far more', 's'))
put(TC, 'expl.5', night_sky(380), sea(380, '#1f4a8a'), path('M240,0 H560 L520,40 H280Z', '#8b5a2b') if False else '', sc(path('M-130,0 H130 L100,36 H-100Z', '#a8703a') + path('M-130,0 H130 L100,36 H-100Z', 'none') + rect(-150, 8, 50, 22, '#8b5a2b', 6) + rect(100, 8, 50, 22, '#8b5a2b', 6) + thin(-40, 0, -40, -110, INK, 6) + poly([(-34, -106), (-34, -10), (50, -10)], WHT), 400, 395, 1),
    star(620, 330, 18), dashed([(580, 395), (620, 340)], '#ffd84a', 4), *[path(f'M-10,{470 + i * 40} Q100,{440 + i * 40} 200,{470 + i * 40} T400,{470 + i * 40} T600,{470 + i * 40} T820,{470 + i * 40}', 'none', 4, '#fff') for i in range(3)], star(200, 100, 14), star(520, 80, 12), star(330, 200, 10), T(400, 580, 'swells and stars show the way', 's'))
put(TC, 'story.3', bg(WHT), rect(-10, 480, 820, 140, '#d9c9a0', 0).replace('class="o"', ''), rect(80, 330, 140, 150, '#b5532a', 14), rect(70, 310, 160, 36, '#8a3a1a', 8), *[circ(120 + i * 38, 400, 20, '#7a3a1a') for i in range(3)], phone(500, 330, 1.7, '#fff', T(0, -35, 'parcel', 's').replace('class="s"', 'class="s" style="font-size:12px"') + ''.join(circ(-16, 0 + i * 30, 6, '#e8a31a') + thin(-16, i * 30 + 6, -16, i * 30 + 24, '#e8a31a', 3) * (i < 2) + thin(-4, i * 30, 22, i * 30, '#8a96a8', 4) for i in range(3))), T(400, 570, 'a parcel and the places it passed', 's'))

put(TC, 'term.0', bg_sky(), grass(380), road(380, 80), lorry(400, 395, 1.3), T(120, 190, 'Thanjavur', 't'), T(680, 190, 'Chennai', 't'), A(210, 250, 600, 250, INK, 6), T(400, 560, 'sacks of rice go by road', 's'))
put(TC, 'term.7', rect(-10, -10, 420, 620, '#4a9fe0', 0).replace('class="o"', ''), rect(410, -10, 410, 630, '#cfe3a8', 0).replace('class="o"', ''), thin(410, 0, 410, 600, INK, 4), path('M40,330 H370 L340,380 H70Z', '#8b5a2b'), *[boxc(65 + i * 100, 270, 85, 60, ORG) for i in range(3)], T(205, 440, '1 barge', 't'),
    *[sc(rect(-20, -12, 40, 26, '#d9a066', 3) + wheel(-11, 16, 8) + wheel(11, 16, 8), 470 + (i % 5) * 70, 70 + (i // 5) * 62, 1) for i in range(30)], T(610, 480, '30 carts', 't'), T(400, 570, 'one barge carries as much as 30 carts', 's'))
put(TC, 'term.14', bg_sky(), grass(400), rect(-10, 395, 820, 14, '#6a6a76', 0).replace('class="o"', ''),
    rect(560, 300, 160, 80, '#3a8fd6', 8) + rect(680, 270, 60, 40, '#3a8fd6', 6) + rect(575, 270, 24, 36, '#2b2f4a', 4) + wheel(590, 395, 18) + wheel(640, 395, 18) + wheel(700, 395, 18),
    *[rect(30 + i * 100, 330, 90, 55, ORG, 4) + wheel(55 + i * 100, 395, 12) + wheel(95 + i * 100, 395, 12) for i in range(5)], T(300, 250, 'a goods locomotive pulls', 't'), T(300, 285, 'thousands of tonnes', 't'))
put(TC, 'term.17', bg(WHT), boxc(300, 110, 200, 100, '#3a8fd6'), T(400, 260, 'one standard steel box', 't'),
    rect(40, 400, 200, 36, '#4a4a58', 8) + boxc(85, 350, 100, 50, '#3a8fd6') + T(140, 480, 'ship', 's'),
    rect(300, 410, 200, 24, '#6a6a76', 6) + boxc(340, 360, 120, 50, '#3a8fd6') + wheel(340, 442, 14) + wheel(460, 442, 14) + T(400, 480, 'train', 's'),
    lorry(660, 430, .8, False) + boxc(585, 335, 105, 50, '#3a8fd6') + T(660, 510, 'lorry', 's'))
def cycle(x, y):
    b = circ(-90, 0, 70, 'none') + circ(110, 0, 70, 'none') + thin(-90, 0, 0, 0, INK, 7) + thin(-90, 0, -50, -85, INK, 7) + thin(0, 0, -50, -85, INK, 7) + thin(-50, -85, 55, -85, INK, 7) + thin(0, 0, 55, -85, INK, 7) + thin(55, -85, 110, 0, INK, 7) + thin(55, -85, 50, -110, INK, 7) + thin(40, -112, 80, -108, INK, 7) + thin(-60, -95, -35, -95, INK, 9)
    return sc(b, x, y)
put(TC, 'term.19', bg_sky(), grass(470), cycle(280, 400), *[A(760, 220 + i * 50, 600 - (i % 2) * 40, 220 + i * 50, '#6a9ad6', 6) for i in range(5)], T(400, 560, 'riding fast, the air pushes back on you', 's'))
put(TC, 'term.32', bg('#12183a'), circ(400, 450, 190, '#3a8fd6'), path('M300,400 q40,-60 90,-10 q30,50 -20,70 q-50,20 -70,-60Z', '#5fae4a'), path('M440,420 q60,-20 90,30 q-10,50 -60,40Z', '#5fae4a'),
    thin(400, 100, 559, 347, '#ffd84a', 4) + thin(400, 100, 241, 347, '#ffd84a', 4), path('M241,347 A190,190 0 0 1 559,347', 'none', 12, '#ffd84a'), rect(375, 70, 50, 30, GRY, 4) + rect(335, 75, 30, 20, '#ffd84a', 2) + rect(435, 75, 30, 20, '#ffd84a', 2),
    T(560, 90, '36,000 km up', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"'), T(400, 580, 'sees about a third of the world (not to scale)', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(TC, 'term.37', bg(WHT), pillar(180, 300, .9), T(180, 90, '?', 't'), T(180, 520, 'script forgotten', 's'), A(300, 300, 480, 300, INK, 6), T(390, 270, 'worked out', 's'), T(390, 340, '1837 CE', 't'), pillar(620, 300, .9), T(620, 520, 'read again', 's'))
put(TC, 'expl.0', bg_sky(), grass(430), road(430, 80), lorry(200, 445, 1.0), A(330, 330, 620, 330, INK, 6), T(400, 130, 'the message "rice sent"', 't'),
    rect(60, 160, 150, 70, WHT, 4) + T(135, 205, 'rice sent', 's'), T(135, 260, 'on a paper slip', 's'),
    rect(325, 170, 150, 50, '#2b2f4a', 6) + thin(400, 220, 400, 250, INK, 5) + thin(150, 250, 650, 250, INK, 0) + T(400, 205, 'rice sent', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'), T(400, 280, 'on a telephone wire', 's'),
    circ(660, 190, 28, '#fff2a0') + ''.join(thin(660 + 40 * math.cos(a), 190 + 40 * math.sin(a), 660 + 58 * math.cos(a), 190 + 58 * math.sin(a), YEL, 6) for a in [k * math.pi / 4 for k in range(8)]), T(660, 280, 'as lamp flashes', 's'))
put(TC, 'expl.11', bg_sky(), grass(430), *[sc(rect(-24, -80, 48, 80, '#c9b793', 4) + thin(0, -80, 0, -140, INK, 6) + ('' if a is None else thin(0, -140, 40 * math.cos(math.radians(a)), -140 - 40 * math.sin(math.radians(a)), '#e23b3b', 8) + thin(0, -140, -40 * math.cos(math.radians(b)), -140 - 40 * math.sin(math.radians(b)), '#e23b3b', 8)), 100 + i * 150, 440, 1) for i, (a, b) in enumerate(((30, 90), (90, 30), (None, None), (60, 20), (20, 80)))],
    cloud(400, 290, 1.5, '#9aa4b4'), T(400, 90, 'towers pass a message by arm positions', 's'), T(400, 580, 'cloud hides a tower: the line is broken', 's'))
put(TC, 'expl.12', bg(WHT), rect(-10, 330, 250, 290, '#cfe3a8', 0).replace('class="o"', ''), rect(560, 330, 250, 290, '#cfe3a8', 0).replace('class="o"', ''), rect(240, 330, 320, 290, '#4a9fe0', 0).replace('class="o"', ''),
    rect(20, 300, 160, 20, '#8b5a2b', 4), rect(60, 270, 70, 30, GRY, 4), thin(70, 270, 90, 250, INK, 5), T(100, 350, 'key', 's'),
    rect(190, 160, 10, 170, '#8b5a2b', 2), rect(380, 190, 10, 140, '#8b5a2b', 2), thin(130, 285, 195, 170, INK, 4), thin(195, 170, 385, 200, INK, 4), thin(385, 200, 250, 330, INK, 4), path('M250,330 Q280,480 330,500 H470 Q520,480 550,330', 'none', 5), thin(550, 330, 610, 285, INK, 4),
    rect(600, 300, 160, 20, '#8b5a2b', 4), rect(640, 270, 70, 30, GRY, 4), rect(710, 240, 70, 40, WHT, 4), circ(727, 260, 5, INK), rect(742, 256, 24, 8, INK, 4), T(745, 225, 'paper strip', 's'), T(400, 560, 'wire under the sea', 's'), T(400, 100, 'on and off current, far away', 's'))
put(TC, 'expl.14', bg(WHT), *[rect(40 + i * 62, 90, 54, 70, '#fff', 6) + T(67 + i * 62, 138, str(d), 't') for i, d in enumerate('600001')], pl([(40, 175), (40, 190), (94, 190), (94, 175)], INK, 4), T(67, 220, 'zone', 's'), pl([(102, 175), (102, 190), (210, 190), (210, 175)], INK, 4), T(156, 220, 'district', 's'), pl([(226, 175), (226, 190), (372, 190), (372, 175)], INK, 4), T(300, 220, 'post office', 's'),
    rect(60, 340, 120, 90, '#8ccf9a', 8) + T(120, 460, 'photo', 's'), *[rect(300 + (i % 2) * 90, 320 + (i // 2) * 70, 76, 56, '#8ccf9a', 6) + T(338 + (i % 2) * 90, 360 + (i // 2) * 70, str(i + 1), 's') for i in range(4)], A(190, 385, 290, 385, INK, 5), phone(660, 400, .9), A(480, 385, 600, 385, INK, 5), T(400, 560, 'pieces take different paths to one phone', 's'))



# ---------------- genetics L5 (mutations)
LC = {'A': RED, 'T': YEL, 'U': YEL, 'G': GRN, 'C': BLU}
CMP = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
def lt(x, y, ch, w=46, f=None): return rect(x, y, w, w, f or LC[ch], 8) + text(x + w / 2, y + w * .7, ch, 't')
def lrow(x, y, seq, w=46, gap=4, skip=()): return ''.join(lt(x + i * (w + gap), y, c, w) for i, c in enumerate(seq) if i not in skip)
def ring(x, y, r=34, col='#e23b3b'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="6"/>'
def ladder(x, y, w, h=80, seq='ATGCCGTA', spark=(), gapat=None):
    n = len(seq); b = ''
    for i, c in enumerate(seq):
        xx = x + 30 + i * (w - 60) / (n - 1)
        if gapat is not None and i == gapat: continue
        b += f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y + h / 2}" stroke="{LC[c]}" stroke-width="14"/><line x1="{xx}" y1="{y + h / 2}" x2="{xx}" y2="{y + h}" stroke="{LC[CMP[c]]}" stroke-width="14"/>'
        if i in spark: b += star(xx, y + h / 2, 22, '#fff2a0')
    return b + rect(x, y - 8, w, 16, '#8a96a8', 8) + rect(x, y + h - 8, w, 16, '#8a96a8', 8)
def helix(cx, y0, y1, amp=70, n=14):
    b = ''; pts1 = []; pts2 = []
    for i in range(n + 1):
        t = i * .55; y = y0 + (y1 - y0) * i / n; x1 = cx + amp * math.sin(t); pts1.append((x1, y)); pts2.append((2 * cx - x1, y))
        if i % 1 == 0 and 0 < i < n: b += f'<line x1="{x1:.0f}" y1="{y:.0f}" x2="{2 * cx - x1:.0f}" y2="{y:.0f}" stroke="{[RED, YEL, GRN, BLU][i % 4]}" stroke-width="9"/>'
    return b + pl(pts1, '#3a6ed6', 9) + pl(pts2, '#e23b3b', 9)
def enz(x, y, s=1, col=PUR, lab=''):
    return sc(el(0, 0, 70, 46, col) + circ(-30, 36, 22, col) + circ(34, -34, 24, col) + (T(0, 8, lab, 's') if lab else ''), x, y, s)
def strand(x0, x1, y, seq, w=40):
    n = len(seq); return ''.join(circ(x0 + i * (x1 - x0) / (n - 1), y, w / 2 - 2, LC[c]) for i, c in enumerate(seq)) + thin(x0, y, x1, y, INK, 3)
def rbc(x, y, r=30, f='#d94a4a'): return circ(x, y, r, f) + circ(x, y, r * .4, '#b83a3a')
def sickle(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M-40,10 Q0,-40 40,10 Q0,-14 -40,10Z', '#d94a4a') + '</g>'
G1, G2, G3 = 'ATGCCA', 'ATGTCA', 'GGATCA'
put(GM, 'term.0', bg(WHT), lrow(120, 150, 'ATGCCATG', 56), lrow(120, 330, 'ATGTCATG', 56), ring(120 + 3 * 60 + 28, 358, 40), T(400, 100, 'original', 's'), T(400, 280, 'copy', 's'), T(400, 480, 'one letter is different', 't'))
def shape_a(x, y): return circ(x, y, 50, RED) + text(x, y + 10, 'A', 't')
put(GM, 'term.2', bg(WHT), circ(160, 250, 55, RED), text(160, 262, 'A', 't'), rect(280, 195, 110, 110, YEL, 10), text(335, 262, 'T', 't'), poly([(500, 305), (560, 195), (620, 305)], GRN), text(560, 285, 'G', 't'), poly([(670, 250), (700, 200), (750, 200), (780, 250), (750, 300), (700, 300)], BLU) if False else rect(655, 195, 110, 110, BLU, 30), text(710, 262, 'C', 't'),
    T(160, 360, 'A', 's'), T(335, 360, 'T', 's'), T(560, 360, 'G', 's'), T(710, 360, 'C', 's'), T(400, 480, 'the four letters of DNA', 't'))
put(GM, 'term.3', bg(WHT), lrow(100, 200, 'ATGGCATTAC', 56, 4), pl([(110, 280), (110, 300), (640, 300), (640, 280)], INK, 5), T(375, 345, 'a gene: a stretch of letters', 't'), T(375, 420, 'a recipe for one protein', 's'))
put(GM, 'term.4', bg(WHT), lrow(150, 150, 'ATGCCATG', 56)[0:0], lrow(120, 200, 'ATGCCATG', 56), ring(120 + 3 * 60 + 28, 228, 40), A(120 + 3 * 60 + 28, 280, 120 + 3 * 60 + 28, 370, '#e23b3b', 7), lt(120 + 3 * 60, 380, 'T', 56), T(400, 500, 'one letter swapped for another', 't'))
put(GM, 'term.5', bg(WHT), lrow(120, 220, 'ATGCCATG', 56), thin(120 + 3 * 60 - 4, 215, 120 + 3 * 60 + 60, 285, '#e23b3b', 9), thin(120 + 3 * 60 + 60, 215, 120 + 3 * 60 - 4, 285, '#e23b3b', 9), T(400, 420, 'one letter lost', 't'))
put(GM, 'term.6', bg(WHT), lrow(110, 220, 'ATGCC', 56), rect(110 + 5 * 60 + 4, 220, 56, 56, '#fff', 8) + lt(110 + 5 * 60 + 4, 140, 'G', 56), A(110 + 5 * 60 + 32, 200, 110 + 5 * 60 + 32, 215, '#e23b3b', 6), lrow(110 + 6 * 60 + 60, 220, 'ATG', 56), T(400, 420, 'one new letter added', 't'))
put(GM, 'term.7', bg(WHT), sc(path('M-30,-150 Q0,-60 -30,0 Q-60,60 -40,150 L-10,150 Q10,60 -10,0 Q30,-60 -2,-150Z', '#c06ab8') + path('M30,-150 Q0,-60 30,0 Q60,60 40,150 L10,150 Q-10,60 10,0 Q-30,-60 2,-150Z', '#d890d0'), 250, 300, 1.4), helix(560, 120, 480, 55, 16), A(330, 300, 470, 300, INK, 6), T(560, 530, 'DNA thread', 's'), T(250, 560, 'chromosome', 's'))
put(GM, 'term.8', bg(WHT), lrow(90, 190, 'ATGCCATTAGGC'[:12], 46, 8), *[pl([(90 + k * 162, 260), (90 + k * 162, 278), (90 + k * 162 + 142, 278), (90 + k * 162 + 142, 260)], INK, 5) for k in range(4)], T(400, 360, 'read in groups of three', 't'))
put(GM, 'term.9', bg(WHT), T(400, 95, 'original', 's'), lrow(110, 120, 'GATTACAG', 56), T(400, 295, 'copy', 's'), lrow(110, 320, 'GATCACAG', 56), ring(110 + 3 * 60 + 28, 348, 40), T(400, 480, 'the copy differs at one place', 't'))
put(GM, 'term.11', bg(WHT), ladder(80, 220, 640, 120, 'ATGCCGTAGC', (3, 7)), T(400, 440, 'sparks of damage on two rungs', 't'))
def xray(x, y): return circ(x, y, 50, '#2b2f4a') + text(x, y + 10, 'X', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
put(GM, 'term.12', bg(WHT), ladder(200, 250, 400, 100, 'ATGCCGTA', (2, 5)), sun(100, 100, 40), cloud(640, 110, .9, '#b8b8c4') if False else '', *[circ(620 + i * 30, 120 - i * 20, 24 + i * 4, '#9a9aa8') for i in range(3)], xray(120, 480), T(120, 565, 'X-ray', 's'), T(620, 190, 'smoke', 's'), T(100, 180, 'sun', 's'), A(160, 140, 260, 230, YEL, 5), A(580, 150, 520, 230, '#9a9aa8', 5), A(170, 450, 260, 365, '#2b2f4a', 5), T(400, 565, 'things that can damage DNA', 's'))
put(GM, 'term.13', bg(SKY), sun(150, 130, 70), *[dashed([(220 + i * 0, 150 + i * 22), (700, 250 + i * 70)], '#8a6ab0', 4) for i in range(3)], T(500, 130, 'invisible rays (UV)', 't'), T(400, 560, 'we cannot see them, but they reach us', 's'))
def scissors(x, y, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + thin(-60, -30, 70, 8, INK, 8) + thin(-60, 30, 70, -8, INK, 8) + circ(-70, -34, 20, 'none').replace('fill="none"', 'fill="none"') + circ(-70, 34, 20, 'none') + '</g>'
put(GM, 'term.14', bg(WHT), ladder(80, 330, 640, 100, 'ATGCCGTAGC', (4,), 4), enz(250, 200, .9, PUR, 'cut'), enz(550, 200, .9, '#e8a31a', 'fill'), A(250, 255, 300, 320, INK, 5), A(550, 255, 500, 320, INK, 5), rect(367, 322, 66, 116, 'none', 8).replace('fill="none"', 'fill="none" stroke="#e23b3b" stroke-width="4" stroke-dasharray="8 7"'), T(400, 520, 'cut out the damaged piece, fill the gap', 't'))
put(GM, 'term.17', bg(WHT), ladder(40, 250, 330, 100, 'ATGCC'), ladder(430, 250, 330, 100, 'GTAGC'), T(400, 450, 'a break through both strands', 't'), star(400, 300, 30, '#e23b3b'))
put(GM, 'term.18', bg(WHT), ladder(80, 330, 640, 100, 'ATGCCGTAGC'), scissors(400, 230, 0, 1.2), A(400, 280, 400, 320, INK, 6), T(400, 520, 'scissors guided to one spot', 't'))
def eggcell(x, y): return circ(x, y, 100, '#fff0c8') + circ(x, y, 100, 'none') + sc(helix(0, -45, 45, 25, 8), x, y)
put(GM, 'term.20', bg(WHT), eggcell(240, 280), el(560, 290, 55, 40, '#f2c9a0'), path('M610,290 Q690,230 740,300', 'none', 6, '#b0845a'), sc(helix(0, -20, 20, 14, 5), 545, 290), T(240, 430, 'egg', 's'), T(580, 380, 'sperm', 's'), T(400, 520, 'each carries a little DNA', 't'))
def plant(x, y, s=1, f='#5fae4a'): return sc(thin(0, 0, 0, -120, '#3a8a3a', 10) + el(-35, -90, 36, 16, f, -30) + el(35, -70, 36, 16, f, 30) + el(0, -140, 26, 36, f), x, y, s)
put(GM, 'term.21', bg(SKY), grass(480), el(190, 470, 28, 18, '#8b5a2b'), plant(190, 470, .5), plant(580, 480, 1.4), A(280, 430, 420, 400, INK, 5), T(190, 560, 'seed', 's'), T(580, 560, 'plant', 's'), T(400, 140, 'a seedling looks like its parent', 't'))
put(GM, 'term.22', bg(WHT), *[rect(40 + i * 24, 220, 24, 120, '#c8cdd8', 0) for i in range(30)], *[rect(40 + i * 24, 220, 24, 120, '#e8a31a', 0) for i in (6, 7, 8, 18, 19)], *[circ(60 + i * 36, 280 + (i % 2) * 20 - 10, 9, '#e23b3b') for i in (1, 3, 4, 7, 9, 11, 12, 14, 16, 18)], T(400, 140, 'long DNA strip', 't'), T(400, 420, 'grey: most of it', 's'), T(400, 460, 'orange: genes', 's'), T(400, 500, 'red dots: small changes, mostly on the grey', 's'))
put(GM, 'term.23', bg(WHT), rect(40, 270, 720, 50, '#c8cdd8', 8), rect(330, 270, 90, 50, '#ffd84a', 6), T(375, 245, 'a short bright stretch', 's'), T(400, 400, 'a gene on a long strand', 't'))
def beadchain(pts, cols=(RED, BLU, GRN, YEL)): return pl(pts, INK, 4) + ''.join(circ(x, y, 15, cols[i % 4]) for i, (x, y) in enumerate(pts))
put(GM, 'term.24', bg(WHT), beadchain([(400 + (40 + i * 6.5) * math.cos(i * .55), 290 + (40 + i * 6.5) * math.sin(i * .55)) for i in range(26)]), T(400, 570, 'a chain folded into a ball', 's'))
put(GM, 'term.25', bg(WHT), path('M40,300 Q200,250 400,300 T760,300', 'none', 5), *[circ(80 + i * 62, 300 + (-24 if i % 2 else -4) * (1 if i % 4 else 0) , 22, [RED, BLU, GRN, YEL][i % 4]) for i in range(12)], T(400, 480, 'coloured beads on a thread', 't'))
put(GM, 'term.26', bg(WHT), rbc(400, 280, 140), path('M340,300 q20,-60 60,-20 q40,30 20,70 q-30,30 -60,-10 q-30,-15 -20,-40Z', '#f2c230'), *[circ(x, y, 12, '#3a8fd6') for x, y in ((330, 180), (470, 200), (500, 320), (310, 370))], T(400, 480, 'a red cell holding oxygen', 's'), T(400, 520, 'on a folded protein', 's'))
put(GM, 'term.27', bg(WHT), rect(30, 200, 740, 200, '#ffc9c0', 100), rect(30, 200, 740, 200, 'none', 100), *[rbc(110 + i * 110, 300 + (i % 2) * 20 - 10, 32) for i in (0, 1, 3, 5)], sickle(330, 290, 1.2, -20), sickle(570, 300, 1.2, 30), sickle(700, 290, 1.1, -10), T(400, 470, 'round cells and a few curved ones', 's'))
put(GM, 'term.29', bg(WHT), path('M400,60 C520,230 560,290 560,360 C560,440 490,500 400,500 C310,500 240,440 240,360 C240,290 280,230 400,60Z', '#e86a6a'), *[rbc(360 + (i % 2) * 70, 330 + (i // 2) * 60, 24) for i in range(3)], T(400, 560, 'fewer red cells in the blood', 's'))
put(GM, 'term.34', bg(SKY), path('M-10,520 Q150,200 300,300 Q400,90 520,260 Q640,180 810,520Z', '#8a9a5a'), hut(300, 340, .6), hut(380, 310, .5), hut(450, 330, .55), sc(helix(0, -50, 50, 20, 8), 400, 130), T(400, 580, 'a village in the mountains', 's'))
put(GM, 'term.35', bg(WHT), circ(400, 300, 230, '#fff'), circ(400, 300, 215, '#fff2c8'), circ(400, 300, 70, '#fffdf5'), rect(375, 275, 50, 50, '#f4f0e6', 25), *[circ(400 + 150 * math.cos(a), 300 + 150 * math.sin(a), 8, '#e8c870') for a in [k * math.pi / 7 for k in range(14)]], circ(380, 290, 9, '#6bbf4a'), circ(425, 310, 9, '#6bbf4a'), T(400, 280, 'tablet', 's').replace('class="s"', 'class="s" style="font-size:15px"') if False else '', T(400, 580, 'clear ring around the tablet, a few survivors inside', 's'))
def dish(x, y, n, r=70, seed=1):
    rr = random.Random(seed); b = circ(x, y, r, '#fff') + circ(x, y, r - 10, '#fff2c8')
    for _ in range(n): a = rr.random() * 6.28; d = rr.random() * (r - 22); b += circ(x + d * math.cos(a), y + d * math.sin(a), 6, '#6bbf4a')
    return b
put(GM, 'term.37', bg(WHT), *[dish(130 + i * 180, 170 + j * 200, n, 75, i + j * 4) for j in range(2) for i, n in enumerate(((1, 6, 2, 12), (0, 4, 9, 3))[j])], T(400, 560, 'many dishes: very different numbers survive', 's'))
put(GM, 'term.38', bg(WHT), rect(40, 270, 720, 50, '#c8cdd8', 8), *[circ(x, 295, 9, '#e23b3b') for x in (80, 100, 120, 170, 175, 180, 185, 190, 200, 340, 520, 530, 535, 545, 550, 560, 700)], T(400, 200, 'changes fall unevenly along the strip', 't'), T(150, 380, 'thick', 's'), T(450, 380, 'thin', 's'), T(550, 380, 'thick', 's'))
put(GM, 'term.40', bg(WHT), sc(el(0, 0, 70, 190, '#e8c24a') + ''.join(circ(-40 + (i % 3) * 40, -150 + i * 18, 11, '#7a3a9a' if (i * 7) % 5 < 2 else '#f2c230') for i in range(16)), 250, 290, 1), sc(helix(0, -100, 100, 40, 10), 580, 300), A(360, 300, 480, 300, INK, 5), thin(620, 190, 700, 140, YEL, 6), T(250, 560, 'speckled maize cob', 's'), T(580, 560, 'DNA piece hops', 's'))
put(GM, 'term.41', bg(WHT), virus(400, 290, 110, '#9a6ab0'), T(400, 520, 'a round shape with spikes', 's'))
put(GM, 'term.42', bg(WHT), path('M40,300 Q100,230 160,300 T280,300 T400,300 T520,300 T640,300 T760,300', 'none', 6), *[circ(40 + i * 60, 300 + (-1 if i % 2 else 1) * (0 if True else 0), 0, '#000') for i in range(0)], *[lt(30 + i * 100, 360 if i % 2 else 200, c, 44) for i, c in enumerate('AUGCCAUG')], T(400, 520, 'one strand of letters', 't'))
put(GM, 'term.45', bg(WHT), path('M80,300 H240', 'none', 6), path('M240,300 L400,180 H600', 'none', 6), path('M240,300 L400,420 H600', 'none', 6), path('M400,180 L520,120 H700', 'none', 6), path('M400,180 L520,240 H700', 'none', 6), *[thin(x, y - 14, x + 8, y + 14, '#e23b3b', 6) for x, y in ((160, 300), (320, 240), (320, 360), (500, 180), (500, 420), (460, 150), (610, 120))], stopwatch(130, 500, 44, 110), T(400, 560, 'more ticks on longer branches', 's'))
put(GM, 'term.47', bg(SKY), grass(470), *[plant(80 + i * 105, 480, .6, '#5fae4a') for i in range(7) if i != 3], sc(thin(0, 0, 0, -170, '#8a3a9a', 12) + el(-40, -120, 42, 18, '#5fae4a', -30) + el(40, -90, 42, 18, '#5fae4a', 30) + el(0, -190, 30, 40, '#5fae4a'), 395, 490, 1), T(395, 570, 'one tall purple-stemmed plant', 's'))
put(GM, 'term.48', bg(WHT), *[el(70 + i * 60, 220, 22, 14, '#8b5a2b') for i in range(5)], rect(30, 150, 330, 14, '#8a96a8', 6), poly([(150, 90), (240, 90), (270, 150), (120, 150)], '#e8a31a'), *[thin(70 + i * 55, 165, 70 + i * 55, 195, YEL, 5) for i in range(5)], T(200, 290, 'seeds under a lamp', 's'), A(380, 220, 440, 220, INK, 6), rect(450, 200, 330, 280, '#cfe3a8', 8), *[plant(480 + i * 60, 440 - (i % 3) * 20, .22) for i in range(5)], ring(600, 400, 40) if False else '', T(615, 530, 'a field: one plant circled', 's'), ring(540, 370, 36))
put(GM, 'term.49', bg(WHT), poly([(300, 80), (500, 80), (540, 160), (260, 160)], '#e8a31a'), *[thin(300 + i * 50, 170, 300 + i * 50, 300, YEL, 6) for i in range(5)], el(400, 400, 60, 36, '#8b5a2b'), thin(400, 340, 400, 340, INK, 1), sc(helix(0, -20, 20, 12, 5), 400, 400), T(400, 520, 'rays pass through a seed', 's'))
put(GM, 'term.50', bg(WHT), *[f'<g transform="rotate({a} 400 520)">' + rect(380, 120, 40, 360, '#c8cdd8', 18) + ''.join(rect(380, 140 + k * 36, 40, 18, LC['ATGC'[(k + int(a)) % 4]], 3) for k in range(9)) + '</g>' for a in (-50, -25, 0, 25, 50)], T(400, 575, 'many different strips, none "the right one"', 's'))
put(GM, 'term.51', bg(WHT), *[circ(400 + 90 * math.cos(t) * (0.3 + t / 14), 290 + 90 * math.sin(t) * (0.3 + t / 14), 12, [RED, BLU, GRN, YEL][int(t * 3) % 4]) for t in [i * .17 for i in range(70)]], rect(40, 520, 720, 24, '#e8a31a', 12) if False else '', T(400, 570, 'a long bar rolled up like a thread', 's'))
put(GM, 'term.52', bg(WHT), rect(250, 330, 300, 30, '#d9c9a0', 10), path('M180,300 H620 Q600,440 400,440 Q200,440 180,300Z', '#e8d9b0'), *[circ(260 + i * 40, 300 - (i % 2) * 8, 18, '#fff') for i in range(5)], path('M420,300 Q500,240 600,300 Z', '#e8a31a'), T(400, 520, 'dal and rice: protein, starch, minerals', 's'), tag(220, 190, 120, 'starch'), tag(560, 190, 130, 'protein'), tag(400, 150, 150, 'minerals'))
put(GM, 'term.55', bg(WHT), path('M180,300 H620 Q600,440 400,440 Q200,440 180,300Z', '#e8d9b0'), *[circ(260 + i * 50, 300 - (i % 2) * 10, 20, '#8a4a2a') for i in range(6)], *[el(300 + i * 60, 285, 20, 13, '#d9a066') for i in range(4)], T(400, 520, 'ragi and groundnuts', 't'), T(400, 560, 'iron, zinc, phosphorus', 's'))



put(GM, 'term.10', bg(WHT), strand(60, 740, 200, 'ATGCCATGGC', 52), strand(60, 480, 300, 'TACGGTACC', 52), enz(560, 250, 1.1, PUR, 'copier'), A(640, 340, 730, 340, INK, 6), T(400, 120, 'old strand', 's'), T(260, 380, 'new strand grows behind', 's'))
put(GM, 'term.31', bg(SKY), grass(470), rect(180, 220, 440, 250, '#e8c8a0', 6), poly([(160, 220), (400, 120), (640, 220)], '#b5532a'), rect(350, 300, 100, 170, '#7a4a22', 4),
    *[rect(330 - i * 40, 470 - (3 - i) * 30, 40, (3 - i) * 30, '#b0b0bc', 2) for i in range(3)], poly([(460, 470), (460, 380), (680, 470)], '#a0c8a0'), T(220, 545, 'steps', 's'), T(580, 520, 'ramp', 's'), T(400, 590, 'one door, two ways in', 's'))



def circle_dash(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffd84a" stroke-width="4" stroke-dasharray="8 7"/>'
# ---------------- Newton's laws L5
def rocket(x, y, s=1, rot=0, fl=True):
    b = (path('M-22,60 Q-22,100 0,150 Q22,100 22,60Z', '#f5a31a') + path('M-12,60 Q-12,90 0,120 Q12,90 12,60Z', '#ffe066')) if fl else ''
    b += poly([(-22, 40), (-48, 80), (-22, 70)], RED) + poly([(22, 40), (48, 80), (22, 70)], RED) + path('M-24,-60 Q0,-130 24,-60 V62 H-24Z', WHT) + path('M-24,-60 Q0,-130 24,-60Z', RED) + circ(0, -20, 12, SKY)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def ar(x1, y1, x2, y2, col=RED, w=8): return A(x1, y1, x2, y2, col, w)
def hand(x, y, s=1, rot=0):
    b = rect(-40, -30, 80, 60, '#f2c9a0', 18) + ''.join(rect(-36 + i * 20, -62, 16, 46, '#f2c9a0', 8) for i in range(4)) + rect(30, -8, 36, 16, '#f2c9a0', 8)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def cartc(x, y, s=1, f=ORG, load=0):
    return sc(rect(-60, -30, 120, 40, f, 6) + wheel(-35, 24, 16) + wheel(35, 24, 16) + (''.join(rect(-50 + i * 34, -62 - 0, 30, 32, '#8b5a2b', 3) for i in range(load))), x, y, s)
def tomato(x, y, r=40): return circ(x, y, r, '#e23b3b') + path(f'M{x-14},{y-r+4} l14,-10 l14,10 l-14,4Z', '#3a8a3a')
def mango(x, y, s=1): return sc(el(0, 0, 36, 46, '#f2b134', 20) + path('M8,-42 q10,-14 24,-12', 'none', 6, '#3a8a3a'), x, y, s)
put(NL, 'summary', bg(WHT), thin(60, 200, 740, 200, INK, 4), rect(40, 190, 16, 20, '#8a96a8', 3), rect(744, 190, 16, 20, '#8a96a8', 3),
    rect(300, 180, 160, 16, '#e8d9a8', 8), sc(el(0, 0, 70, 52, RED) + poly([(70, -14), (96, -22), (96, 22), (70, 14)], RED) + thin(-14, -30, 14, -30, '#fff', 5), 540, 240, 1) if False else '',
    el(520, 225, 70, 50, RED) + poly([(450, 210), (420, 218), (420, 232), (450, 240)], RED) + rect(380, 196, 12, 8, '#e8d9a8', 2) + rect(470, 198, 80, 14, '#e8d9a8', 6), *[path(f'M{405 - i * 50},{225 + (i % 2) * 6 - 3} q-20,14 -40,0', 'none', 5, '#9a9aa8') for i in range(3)], A(560, 330, 700, 330, INK, 6), T(630, 370, 'balloon moves this way', 's'), A(300, 330, 160, 330, '#9a9aa8', 6), T(230, 370, 'air blows out back', 's'), T(400, 520, 'the air goes back, the balloon goes forward', 't'))
put(NL, 'term.0', bg(SKY), rect(520, 100, 200, 400, '#c9b793', 4), *[thin(520, 140 + i * 80, 720, 140 + i * 80, '#a8956a', 3) for i in range(5)], hand(350, 300, 1.6, 90), ar(150, 300, 250, 300, RED, 10) if False else '', ar(180, 300, 290, 300, RED, 10), T(400, 560, 'push on the wall; the wall pushes back', 's'), ar(520, 380, 440, 380, '#3a6ed6', 10))
put(NL, 'term.2', bg(WHT), rect(300, 250, 200, 120, '#d9a066', 8), ar(300, 310, 180, 310, RED, 10), ar(500, 310, 620, 310, '#3a6ed6', 10), T(400, 450, 'equal pulls, opposite ways', 't'), T(400, 500, 'the box stays still', 's'))
put(NL, 'term.4', bg(SKY), grass(430), cartc(210, 400, 1.3, ORG, 3), cartc(590, 400, 1.3, '#6bbf4a', 0), T(210, 550, 'heavy cart', 't'), T(590, 550, 'light cart', 't'), T(400, 150, 'which is harder to get moving?', 's'))
put(NL, 'term.5', bg('#dff3ff'), rect(-10, 400, 820, 220, '#bfe6fb', 0).replace('class="o"', ''), rect(300, 360, 100, 40, '#2b2f4a', 12), *[thin(120 + i * 10, 380 - i * 0, 160 + i * 12, 380, '#9ac', 3) for i in range(0)], *[thin(60 + i * 40, 380, 100 + i * 40, 380, '#9ac', 4) for i in range(4)], A(420, 380, 640, 380, INK, 6), T(400, 530, 'a puck keeps sliding on ice', 's'))
put(NL, 'term.7', bg(SKY), road(400, 90), *[sc(rect(-50, -22, 100, 38, RED, 10) + rect(-20, -40, 56, 24, RED, 8) + wheel(-28, 18, 14) + wheel(28, 18, 14), 110 + i * 80 + i * i * 14, 390, .6) for i in range(5)], *[thin(110 + i * 80 + i * i * 14, 440, 110 + i * 80 + i * i * 14, 500, INK, 4) for i in range(5)], T(400, 550, 'speed marks every second', 's'), T(250, 150, 'closer marks: slower', 's'), T(590, 150, 'wider: faster', 's'))
put(NL, 'term.8', bg(SKY), grass(430), cartc(210, 400, 1.3, ORG, 3), cartc(590, 400, 1.3, '#6bbf4a', 0), ar(60, 340, 140, 340, RED, 10), ar(440, 340, 520, 340, RED, 10), T(210, 550, 'heavy: speeds up slowly', 's'), T(590, 550, 'light: speeds up fast', 's'), T(400, 140, 'same push on both', 't'))
put(NL, 'term.11', bg(SKY), grass(500), rect(330, 220, 140, 180, '#8a4a2a', 20), thin(370, 220, 370, 160, INK, 6), thin(430, 220, 430, 160, INK, 6), pl([(370, 160), (400, 130), (430, 160)], INK, 6), ar(400, 410, 400, 500, RED, 10), T(400, 560, 'weight pulls the bag down', 's'))
put(NL, 'term.12', bg(SKY), grass(500), thin(400, 40, 400, 60, '#3a8a3a', 0), path('M200,40 H600', 'none', 8, '#8b5a2b'), thin(400, 40, 400, 80, '#3a8a3a', 6), mango(400, 200, 1.6), ar(500, 150, 500, 380, RED, 8), mango(400, 460, 1.1), T(400, 570, 'a falling mango speeds up', 's'), *[thin(380, 270 + i * 20, 380, 280 + i * 20, '#9ac', 4) for i in range(0)])
put(NL, 'term.14', bg(WHT), el(400, 290, 130, 170, RED), poly([(380, 450), (360, 490), (440, 490), (420, 450)], RED), rect(375, 480, 50, 18, YEL, 4), *[thin(300, 260 + i * 0, 300, 260, INK, 0) for i in range(0)], T(400, 340, 'balloon', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"'), A(400, 540, 400, 590, '#9a9aa8', 8) if False else '', T(560, 495, 'nozzle', 's'), thin(500, 488, 440, 488, INK, 3), T(400, 60, 'a balloon with its nozzle marked', 's'))
put(NL, 'term.15', bg(SKY), grass(540), rocket(400, 270, 1.4), ar(560, 380, 560, 170, '#3a6ed6', 12), T(660, 280, 'thrust', 't'), T(400, 585, 'gas pushed down, rocket pushed up', 's'))
put(NL, 'term.17', space(), rocket(400, 300, 1.4, 90), A(300, 440, 120, 440, '#fff', 6), T(400, 540, 'in space there is no air, yet it still pushes on', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.21', bg(SKY), grass(500), rect(330, 480, 140, 30, '#8a8a96', 4), thin(300, 500, 300, 330, '#8a8a96', 10), thin(300, 350, 360, 350, '#8a8a96', 6), rocket(400, 350, 1.2, 0, False), T(400, 575, 'a rocket waits on its launch pad', 's'))
put(NL, 'term.24', bg('#2a5a9a'), circ(400, 300, 230, '#fff'), *[path(f'M400,300 m{10 + i * 8},0 a{10 + i * 8},{10 + i * 8} 0 1 1 {-(20 + i * 16)},0 a{18 + i * 8},{18 + i * 8} 0 1 1 {36 + i * 16},0', 'none', 10, '#9fb8d8') for i in range(0)], *[pl([(400 + (8 + t * 8) * math.cos(t * .5 + k * 2.1), 300 + (8 + t * 8) * math.sin(t * .5 + k * 2.1)) for t in [i * .5 for i in range(30)]], '#b8d0ec', 22) for k in range(3)], circ(400, 300, 18, '#2a5a9a'), T(400, 585, 'a spiral of cloud seen from above', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.25', space(), earth(300, 300, 90), circ(300, 300, 220, 'none').replace('class="o"', 'class="o" stroke="#fff" stroke-dasharray="10 9" stroke-width="3"'), circ(520, 300, 36, '#d8d8e0'), A(520, 250, 480, 200, '#fff', 4), T(400, 575, 'the Moon circles the Earth', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.26', space(), *[poly([(560 - i * 0, 200), (80 + i * 20, 330 - i * 10), (80 + i * 20, 330 - i * 10 + 0)], '#fff') for i in range(0)], path('M580,210 Q360,260 80,430 Q330,340 560,260Z', '#cfeaff'), path('M580,230 Q360,300 140,480 Q350,350 570,270Z', '#e8f4ff'), circ(600, 230, 36, '#fff'), T(400, 560, 'a comet with a long tail', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
def bow(x, y, s=1): return sc(path('M0,-120 Q90,0 0,120', 'none', 10, '#8b5a2b') + thin(0, -120, 0, 120, INK, 3), x, y, s)
put(NL, 'term.28', bg(SKY), grass(500), bow(200, 320, 1.4), thin(200, 320, 520, 320, INK, 8), poly([(520, 305), (560, 320), (520, 335)], '#8a96a8'), poly([(200, 312), (170, 300), (170, 340), (200, 328)], RED) if False else '', T(400, 560, 'the string pushes the arrow forward', 's'))
put(NL, 'term.30', space(), earth(560, 400, 140), rect(270, 140, 60, 40, GRY, 4) + rect(220, 148, 40, 24, '#ffd84a', 2) + rect(340, 148, 40, 24, '#ffd84a', 2), A(330, 200, 410, 270, '#fff', 4), T(300, 100, 'satellite', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.33', bg(SKY), road(400, 90), bus(200, 380, 1.2), sc(cycle(0, 0), 560, 390, .5), A(60, 480, 340, 480, RED, 12), A(430, 480, 560, 480, RED, 8), T(200, 550, 'bus: big push needed', 's'), T(560, 550, 'bicycle: small push', 's'))
put(NL, 'term.35', space(), rect(250, 270, 60, 60, GRY, 4), poly([(330, 150), (610, 100), (610, 500), (330, 450)], '#f4ecd8'), thin(310, 300, 330, 300, INK, 4), A(250, 120, 250, 70, '#ffd84a', 6) if False else '', *[A(80, 240 + i * 60, 240, 260 + i * 40, '#ffd84a', 6) for i in range(3)], sun(70, 90, 30), T(400, 570, 'light pushes a thin, wide sail', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.36', bg(SKY), rocket(400, 280, 1.2), A(520, 380, 520, 470, '#f5a31a', 12), T(640, 440, 'gas goes down', 's'), A(300, 250, 300, 160, '#3a6ed6', 12), T(190, 210, 'rocket goes up', 's'))
put(NL, 'term.37', bg(SPACEBG := '#12183a'), circ(400, 300, 70, '#8a8a96'), circ(400, 300, 190, 'none').replace('class="o"', 'class="o" stroke="#fff" stroke-dasharray="10 9" stroke-width="3"'), circ(590, 300, 16, YEL), A(590, 340, 570, 400, '#fff', 4), T(400, 570, 'a dot circling a ball', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(NL, 'term.38', bg(WHT), rect(180, 130, 440, 330, '#f4f0e6', 14), *[circ(random.Random(i).randint(210, 590), random.Random(i + 50).randint(160, 430), 11, RED) for i in range(22)], *[thin(random.Random(i).randint(220, 580), random.Random(i + 50).randint(170, 420), random.Random(i).randint(220, 580), random.Random(i + 50).randint(170, 420), 'none', 0) for i in range(0)], T(400, 530, 'dots flying about in a box', 's'))
put(NL, 'expl.1', bg(SKY), *[rect(40, 40 + i * 190, 720, 150, c, 8) for i, c in enumerate(('#c9a06a', '#e6d5b0', '#dff3ff'))] if False else '',
    rect(30, 130, 740, 90, '#c9a06a', 8), rect(30, 260, 740, 90, '#e6d5b0', 8), rect(30, 390, 740, 90, '#dff3ff', 8), *[circ(70, y, 20, RED) for y in (175, 305, 435)],
    A(100, 175, 180, 175, INK, 6), A(100, 305, 430, 305, INK, 6), A(100, 435, 730, 435, INK, 6), T(400, 115, 'rough: a short way', 's'), T(400, 245, 'smooth: a long way', 's'), T(400, 375, 'perfectly smooth: without end', 's'), T(400, 560, 'less rubbing, the further it goes', 't'))
put(NL, 'expl.4', bg(SKY), grass(430), horse(200, 380, .9), rect(400, 350, 200, 60, '#d9a066', 6) + wheel(440, 430, 28) + wheel(570, 430, 28) + boxc(430, 310, 100, 40, ORG), thin(260, 360, 400, 380, INK, 5), ar(300, 300, 400, 300, '#3a6ed6', 8), ar(400, 270, 300, 270, RED, 8), ar(250, 500, 340, 500, '#2a8a2a', 8), ar(660, 470, 560, 470, '#8a3a9a', 8), T(350, 330, 'horse pulls cart', 's').replace('350', '350') if False else '', T(400, 130, 'four pushes, each on its own body', 't'), T(350, 250, 'pull on cart / pull on horse', 's'), T(300, 535, 'ground pushes hooves forward', 's'), T(620, 520, 'rubbing on wheels', 's'))
put(NL, 'expl.11', bg(SKY), grass(540), rocket(300, 340, 1.5), ar(480, 440, 480, 200, '#3a6ed6', 12), ar(560, 200, 560, 440, RED, 12), T(570, 150, 'thrust up', 's'), T(640, 480, 'weight down', 's'), T(400, 585, 'thrust is bigger than weight, so it rises', 's'))
put(NL, 'expl.14', bg(WHT), T(200, 60, 'seen from the road', 't'), T(600, 60, 'seen from inside the bus', 't'), thin(400, 80, 400, 560, INK, 3),
    rect(90, 140, 220, 90, BLU, 14), *[rect(105 + i * 50, 155, 38, 30, SKY, 4) for i in range(4)], wheel(140, 240, 20), wheel(260, 240, 20), circ(220, 205, 14, RED), A(240, 205, 300, 205, INK, 5), A(60, 140, 20, 140, INK, 5), T(200, 330, 'ball keeps straight on', 's'), T(200, 365, 'bus slows under it', 's'),
    rect(490, 140, 220, 90, BLU, 14), *[rect(505 + i * 50, 155, 38, 30, SKY, 4) for i in range(4)], wheel(540, 240, 20), wheel(660, 240, 20), circ(650, 205, 14, RED), A(670, 205, 720, 205, INK, 5), T(600, 330, 'ball seems pushed forward', 's'), T(400, 480, 'the "push" is only the bus slowing', 's'))
put(NL, 'story.3', bg('#f4a050'), rect(-10, 450, 820, 170, '#2a5a9a', 0).replace('class="o"', ''), *[path(f'M-10,{480 + i * 40} Q100,{455 + i * 40} 200,{480 + i * 40} T400,{480 + i * 40} T600,{480 + i * 40} T820,{480 + i * 40}', 'none', 4, '#fff') for i in range(3)], path('M60,160 Q300,60 740,260', 'none', 26, '#f5a31a'), path('M60,160 Q300,60 740,260', 'none', 12, '#ffe066'), T(400, 420, 'a glowing trail across the evening sky', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))



put(NL, 'expl.7', space(), earth(330, 300, 130), circ(560, 300, 40, '#d8d8e0'), circle_dash(425, 300, 95), circ(425, 300, 9, '#ffd84a'), dot(330, 300, 5, '#fff'), T(425, 470, 'the point they both circle', 's').replace('class="s"', 'class="s" style="fill:#ffd84a;stroke:none"'), A(425, 440, 425, 315, '#ffd84a', 4), T(400, 560, 'Earth wobbles in a small loop around that point', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))



# ---------------- gas laws L5
def pdots(x, y, w, h, n, seed=1, col=BLU, r=7, m=14):
    rr = random.Random(seed); return ''.join(circ(rr.randint(int(x + m), int(x + w - m)), rr.randint(int(y + m), int(y + h - m)), r, col) for _ in range(n))
def pbox(x, y, w, h, n, seed=1, col=BLU, r=7, f='#fff'): return rect(x, y, w, h, f, 10) + pdots(x, y, w, h, n, seed, col, r)
def syringe(x, y, fill=.5, L=300, H=70, col=SKY, finger=False):
    b = rect(x, y - H / 2, L, H, '#fff', 6) + f'<rect x="{x + 3}" y="{y - H / 2 + 3}" width="{fill * L - 3}" height="{H - 6}" fill="{col}"/>'
    b += rect(x - 36, y - 9, 36, 18, '#fff', 3) + rect(x + fill * L - 10, y - H / 2 + 3, 14, H - 6, '#2b2f4a', 3) + rect(x + fill * L + 4, y - 8, L - fill * L + 50, 16, GRY, 3) + rect(x + L + 50, y - 34, 14, 68, '#8a96a8', 4)
    if finger: b += rect(x - 78, y - 24, 56, 48, '#f2c9a0', 22)
    return b
def thermo2(x, y, h=300, lvl=.6, col='#e23b3b'): return rect(x - 14, y, 28, h, '#fff', 14) + rect(x - 7, y + h * (1 - lvl), 14, h * lvl, col, 5) + circ(x, y + h + 14, 28, col)
def tyre(x, y, R=170, r=105): return circ(x, y, R, '#3a3a48') + circ(x, y, r, '#f4f0e6') + circ(x, y, 24, GRY)
GAS = '#6a9ad6'
put(GL, 'intro', bg(WHT), syringe(250, 300, .5, 300, 80, SKY, True), rect(580, 250, 100, 100, '#f2c9a0', 24), T(400, 440, 'a finger seals the tip; the plunger goes in', 's'))
put(GL, 'term.0', bg(WHT), tyre(400, 290, 220, 140), pdots(260, 150, 280, 280, 26, 3, GAS, 10, 10), T(400, 565, 'air spreads to fill the whole tyre', 's'))
put(GL, 'term.1', bg(WHT), pbox(200, 100, 400, 330, 70, 4, GAS, 9), T(400, 490, 'too many particles to count, all flying about', 's'))
put(GL, 'term.2', bg(WHT), rect(40, 400, 720, 40, '#8b5a2b', 4), rect(110, 330, 160, 70, '#f2c9a0', 20), ar(190, 220, 190, 320, RED, 10), poly([(540, 330), (580, 330), (560, 400)], '#8a96a8'), rect(525, 305, 70, 28, '#8a96a8', 6), ar(560, 220, 560, 300, RED, 10), T(190, 480, 'wide area: gentle', 's'), T(560, 480, 'tiny area: hurts', 's'), T(400, 560, 'the same push, spread thin or tight', 's'))
put(GL, 'term.3', bg(WHT), rect(60, 370, 680, 50, '#8b5a2b', 4), rect(180, 354, 440, 16, '#fff', 3), ar(400, 270, 400, 350, RED, 4), T(400, 220, 'about 1 pascal', 't'), T(400, 500, 'a sheet of paper on a table', 's'))
put(GL, 'term.4', bg(SKY), rect(-10, 500, 820, 120, '#8a9a5a', 0).replace('class="o"', ''), *[A(80 + i * 100, 100, 80 + i * 100, 480, GAS, 8) for i in range(7)], T(400, 570, 'air at sea level pushes with about 101 kilopascals', 's'), T(400, 60, 'the weight of the air above', 's'))
def gauge(x, y, r=110, v=0):
    a = math.radians(210 - v * 240); return circ(x, y, r, '#fff') + ''.join(thin(x + (r - 18) * math.cos(math.radians(210 - k * 40)), y - (r - 18) * math.sin(math.radians(210 - k * 40)), x + (r - 6) * math.cos(math.radians(210 - k * 40)), y - (r - 6) * math.sin(math.radians(210 - k * 40)), INK, 4) for k in range(7)) + thin(x, y, x + (r - 25) * math.cos(a), y - (r - 25) * math.sin(a), RED, 7) + circ(x, y, 8, INK)
put(GL, 'term.5', bg(WHT), gauge(200, 270, 130, 0), T(200, 450, 'gauge reads 0', 's'), tyre(600, 270, 130, 85), pdots(540, 210, 120, 120, 12, 2, GAS, 8, 8), T(600, 450, 'still 1 atmosphere inside', 's'), T(400, 550, 'zero on the gauge is not zero air', 't'))
put(GL, 'term.6', bg(WHT), rect(300, 330, 200, 200, '#fff', 4) + T(400, 440, '1 cm', 's') , ''.join(A(320 + i * 40, 170, 320 + i * 40, 320, GAS, 6) for i in range(5)), T(400, 130, 'about 10 newtons', 't'), T(400, 570, 'on every square centimetre of air at sea level', 's'))
put(GL, 'term.7', bg(WHT), el(200, 330, 120, 18, '#e8786a'), T(200, 400, 'flat', 's'), el(580, 290, 120, 150, '#e8786a'), poly([(570, 435), (590, 435), (580, 460)], '#e8786a'), T(580, 500, 'blown up: more room', 's'), T(400, 570, 'the same balloon takes more space', 's'))
def spoon(x, y): return el(x, y, 50, 24, '#c8cdd8') + rect(x + 40, y - 6, 90, 12, '#c8cdd8', 5)
put(GL, 'term.8', bg(WHT), syringe(80, 220, 1, 300, 70, SKY), T(230, 320, '10 mL of air', 's'), A(450, 260, 520, 330, INK, 5), spoon(560, 380), spoon(560, 460), T(650, 360, 'teaspoon', 's').replace('650', '690'), T(400, 560, 'two teaspoons of air', 't'))
put(GL, 'term.9', bg(WHT), syringe(230, 280, .6, 300, 100, SKY), pdots(235, 235, 170, 90, 12, 5, GAS, 8, 10), T(400, 420, 'sealed tip: a small box of air', 't'), T(400, 470, 'push or pull the plunger to change its room', 's'))
put(GL, 'term.10', bg(WHT), rect(330, 220, 140, 280, '#fff', 8), rect(332, 360, 136, 138, SKY, 6), rect(335, 270, 130, 22, '#2b2f4a', 4), rect(390, 150, 20, 130, GRY, 4), rect(340, 130, 120, 20, '#8a96a8', 6), A(540, 150, 540, 250, INK, 7), T(400, 560, 'push the handle, the plunger moves down', 's'), rect(380, 500, 40, 40, '#fff', 4))
put(GL, 'term.11', bg(WHT), pbox(60, 200, 130, 200, 14, 6, GAS, 8), rect(190, 200, 520, 200, '#fff', 10), pdots(190, 200, 520, 200, 14, 9, GAS, 8), thin(190, 200, 190, 400, 'none', 0), A(400, 120, 480, 120, INK, 6), T(125, 450, 'small space', 's'), T(450, 450, 'let into a bigger space: spreads out', 's'))
put(GL, 'term.12', bg(SKY), rect(-10, 460, 820, 160, '#6a6a76', 0).replace('class="o"', ''), sun(680, 90, 50), tyre(380, 320, 150, 100), pdots(310, 250, 140, 140, 8, 3, '#e23b3b', 9, 8), *[thin(330 + i * 40, 270 + i * 15, 365 + i * 40, 290 + i * 15, '#e23b3b', 4) for i in range(3)], T(400, 540, 'hot road: particles move faster', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"'))
put(GL, 'term.13', bg(WHT), thermo2(260, 100, 340, .55), thin(300, 220, 360, 220, INK, 4), T(375, 227, '27 degrees Celsius', 't', 'start'), thin(300, 280, 360, 280, INK, 4), T(375, 287, '300 kelvin', 't', 'start'), T(400, 560, 'a warm room, two ways of writing it', 's'))
put(GL, 'term.14', bg(WHT), syringe(80, 180, 1, 260, 80, SKY), pdots(83, 143, 255, 74, 8, 2, GAS, 8, 10), T(230, 260, 'full room: low pressure', 's'), syringe(80, 400, .5, 260, 80, SKY), pdots(83, 363, 125, 74, 8, 3, GAS, 8, 10), T(230, 480, 'half the room: twice the pressure', 's'), gauge(600, 200, 80, .3), gauge(600, 400, 80, .6), T(600, 520, 'pressure', 's'))
put(GL, 'term.15', bg(WHT), rect(330, 280, 140, 220, '#e8f6ff', 22), rect(375, 230, 50, 60, '#e8f6ff', 6), rect(240, 250, 300, 16, '#fff', 6), circ(500, 258, 10, GAS), A(500, 220, 590, 220, INK, 5), thin(400, 150, 400, 150, INK, 0), T(400, 560, 'warm air inside pushes the drop outward', 's'), *[thin(350 + i * 25, 470, 350 + i * 25, 440, '#e23b3b', 4) for i in range(5)])
def barseg(x, y, w, h, parts):
    b = ''; cx = x
    for f, p, lab in parts: ww = w * p; b += rect(cx, y, ww, h, f, 0) + (T(cx + ww / 2, y + h / 2 + 8, lab, 's') if lab else ''); cx += ww
    return b
put(GL, 'term.16', bg(WHT), barseg(60, 200, 680, 100, ((BLU, .78, 'nitrogen'), (RED, .21, 'oxy'), (GRN, .01, ''))), T(400, 160, 'air: 101 kPa in all', 't'), T(400, 360, 'nitrogen and oxygen share most of it', 's'), T(400, 400, 'small gases add the rest', 's'), T(400, 560, 'each gas pushes with its own share', 's'))
put(GL, 'term.17', bg(WHT), rect(200, 90, 400, 330, '#fff', 10), pdots(200, 90, 400, 330, 60, 1, BLU, 8) + pdots(200, 90, 400, 330, 16, 2, RED, 8) + pdots(200, 90, 400, 330, 3, 3, GRN, 8) + pdots(200, 90, 400, 330, 2, 4, YEL, 8) + pdots(200, 90, 400, 330, 3, 5, '#8a96a8', 8), *[circ(120, 470 - 0, 0, '#000')], circ(130, 480, 10, BLU), T(145, 487, 'nitrogen', 's', 'start'), circ(300, 480, 10, RED), T(315, 487, 'oxygen', 's', 'start'), circ(440, 480, 10, GRN), T(455, 487, 'argon', 's', 'start'), circ(130, 530, 10, YEL), T(145, 537, 'carbon dioxide', 's', 'start'), circ(380, 530, 10, '#8a96a8'), T(395, 537, 'water vapour', 's', 'start'))
put(GL, 'term.18', bg(WHT), rect(60, 200, 680, 100, '#e8f0f8', 0), rect(60, 200, 680 * .21, 100, RED, 0), T(130 + 0, 260, '21', 't'), T(400, 160, 'oxygen: about 21 of 101 kPa', 't'), T(400, 360, 'its share of the total push', 's'), thin(60, 190, 740, 190, INK, 3), T(740, 340, '101 kPa', 's', 'end'))
put(GL, 'term.20', bg(WHT), pot(400, 470, 1.5), *[f'<path d="M{340 + i * 40},400 q-14,-20 0,-40 q14,-20 0,-40 q-14,-20 0,-40" fill="none" stroke="#9aa4b4" stroke-width="6" stroke-linecap="round"/>' for i in range(4)], T(400, 560, 'steam: water vapour that is starting to cool', 's'))
put(GL, 'term.21', space(), *[circ(60 + i * 160, 200 + (i % 3) * 120, 3, '#fff') for i in range(5)], circ(200, 300, 4, '#7aa8e0'), circ(580, 220, 4, '#7aa8e0'), circ(660, 420, 4, '#7aa8e0'), T(400, 540, 'between the stars: almost no particles, close to a vacuum', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))
put(GL, 'term.22', bg(WHT), glass(400, 320, 150, 230, '#e8a31a', .8), thin(430, 130, 430, 430, '#e23b3b', 14), thin(430, 130, 430, 430, '#fff', 8), *[A(260 + i * 0, 200, 340, 260, GAS, 6) for i in range(0)], *[A(310 + i * 160, 220, 310 + i * 160, 270, GAS, 8) for i in range(2)], A(520, 160, 520, 210, GAS, 6) if False else '', T(400, 540, 'air presses the drink down; the pushes up the straw', 's').replace('the pushes', 'it pushes') if False else T(400, 550, 'air pressing on the drink pushes it up the straw', 's'))
put(GL, 'term.25', bg(WHT), rect(300, 200, 200, 300, '#e8c47a', 14), rect(350, 120, 100, 90, '#e8c47a', 8), rect(345, 105, 110, 22, '#b5532a', 5), *[circ(330 + (i % 4) * 45, 440 - (i // 4) * 50 - (i % 3) * 10, 8 + (i % 3) * 3, '#fff6dc') for i in range(12)], *[circ(380 + 20 * (-1) ** i, 70 - i * 6, 6 + i % 3, '#9ac') for i in range(3)], T(400, 570, 'open the bottle: dissolved gas forms bubbles', 's'))
put(GL, 'term.26', bg(SKY), drum(160, 310, 1.2), arcs(240, 300, (30, 70, 110, 150), BLU, 1, 5), pdots(300, 200, 400, 200, 0), *[circ(310 + i * 22, 290 + (i % 3) * 14, 5, '#fff') for i in range(28)], T(400, 540, 'the drum skin pushes the nearest air', 's'))
put(GL, 'term.29', bg(WHT), thermo2(280, 100, 360, .35, BLU), thin(310, 460, 400, 460, INK, 4), T(410, 467, '0 K: absolute zero (lowest)', 's', 'start'), thin(310, 230, 400, 230, INK, 4), T(410, 237, '273 K: ice melts', 's', 'start'), ice(620, 230, 1.1), T(400, 575, 'ice melts far above absolute zero', 's'))
put(GL, 'term.30', bg(WHT), rect(300, 200, 200, 300, '#e8c47a', 14), rect(350, 120, 100, 90, '#e8c47a', 8), rect(345, 105, 110, 22, '#b5532a', 5), *[A(330 + i * 70, 30, 330 + i * 70, 100, GAS, 8) for i in range(3)], pdots(310, 250, 180, 240, 26, 6, '#fff6dc', 8, 10), T(400, 570, 'gas pressed hard on the drink: a lot dissolves', 's'))
put(GL, 'expl.0', bg(WHT), rect(80, 120, 40, 380, '#c9b793', 4), *[circ(240 - (i % 4) * 36, 160 + i * 35, 8, GAS) + A(260 - (i % 4) * 36, 160 + i * 35, 120, 160 + i * 35, GAS, 2) for i in range(0)], pdots(140, 150, 220, 330, 24, 3, GAS, 9, 10), *[A(220 + (i % 3) * 40, 160 + i * 60, 130, 160 + i * 60, GAS, 4) for i in range(5)],
    T(100, 540, 'wall', 's'), T(250, 540, 'many tiny hits', 's'), rect(520, 440, 200, 20, '#8a96a8', 4), poly([(600, 440), (640, 440), (620, 400)], '#8a96a8'), thin(620, 120, 620, 340, '#e8c47a', 8), *[circ(620, 350 + i * 20, 5, '#e8c47a') for i in range(4)], T(620, 520, 'sand: a steady push', 's'))
put(GL, 'expl.2', bg(WHT), tyre(400, 330, 160, 100), pdots(330, 260, 140, 140, 10, 3, GAS, 8, 8), tag(130, 120, 190, 'how much air'), tag(670, 120, 190, 'how much room'), tag(130, 560, 190, 'how hard it pushes'), tag(670, 560, 190, 'how hot'), A(190, 140, 300, 230, INK, 4), A(610, 140, 500, 230, INK, 4), A(190, 530, 300, 420, INK, 4), A(610, 530, 500, 420, INK, 4))
put(GL, 'expl.4', bg(WHT), T(200, 60, 'not pulled up', 't'), T(600, 60, 'pushed up', 't'), thin(400, 80, 400, 560, INK, 3),
    glass(200, 260, 150, 240, '#e8a31a', .8), thin(215, 120, 215, 380, '#e23b3b', 14), thin(215, 120, 215, 380, '#fff', 8), A(215, 150, 215, 100, GAS, 6), thin(130, 300, 280, 440, '#e23b3b', 10), thin(280, 300, 130, 440, '#e23b3b', 10),
    glass(600, 260, 150, 240, '#e8a31a', .8), thin(615, 120, 615, 380, '#e23b3b', 14), thin(615, 120, 615, 380, '#fff', 8), *[A(540 + i * 50, 200, 540 + i * 50, 260, GAS, 7) for i in (0, 1, 3)], A(615, 360, 615, 300, GAS, 6), T(600, 520, 'air pushes down on the drink', 's'))
put(GL, 'expl.6', bg(WHT), thermo2(330, 80, 380, .5, '#e23b3b'), thin(360, 480, 420, 480, INK, 4), T(430, 487, '-273 °C = 0 K', 's', 'start'), thin(360, 380, 420, 380, INK, 4), T(430, 387, '0 °C = 273 K', 's', 'start'), thin(360, 230, 420, 230, INK, 4), T(430, 237, '27 °C = 300 K', 's', 'start'),
    pdots(60, 450, 150, 80, 5, 3, GAS, 8, 8), T(135, 560, 'slow at the bottom', 's'), pdots(60, 100, 150, 100, 9, 4, '#e23b3b', 8, 8), *[thin(70 + i * 40, 140 + i * 5, 100 + i * 40, 160 + i * 5, '#e23b3b', 4) for i in range(3)], T(135, 230, 'fast at the top', 's'))
def balloon_on(x, y, s): return el(x, y - s * .9, s * .7, s, '#e8786a') + rect(x - 30, y + s * .0, 60, 30, '#c8cdd8', 4) + rect(x - 36, y + 30, 72, 80, '#e8f6ff', 14)
put(GL, 'expl.8', bg(WHT), balloon_on(140, 330, 50), T(140, 500, 'cold: small', 's'), balloon_on(400, 330, 90), T(400, 500, 'room: middle', 's'), balloon_on(660, 330, 130), T(660, 500, 'warm hands: big', 's'), T(400, 570, 'the same bottle, the air takes more room when warm', 's'))
put(GL, 'expl.10', bg(WHT), pbox(60, 120, 300, 280, 8, 3, GAS, 9), pbox(440, 120, 300, 280, 16, 4, GAS, 9), gauge(210, 470, 70, .3), gauge(590, 470, 70, .6), T(210, 560, 'few dots: low push', 's'), T(590, 560, 'twice the dots: twice the push', 's'))
put(GL, 'expl.11', bg(WHT), pbox(30, 150, 240, 240, 8, 2, GAS, 8), T(150, 430, 'gas: far apart', 's'), pbox(280, 150, 240, 240, 26, 3, GAS, 8), T(400, 430, 'squeezed together', 's'), rect(530, 150, 240, 240, '#fff', 10), rect(530, 330, 240, 60, '#9ac8f0', 10), pdots(530, 150, 240, 170, 4, 4, GAS, 8), pdots(530, 330, 240, 60, 14, 5, '#3a6ed6', 6, 8), T(650, 430, 'a liquid layer at the bottom', 's'), T(400, 540, 'dots: how close the particles are', 's'))
put(GL, 'expl.15', bg(WHT), T(200, 60, 'sealed', 't'), T(600, 60, 'opened', 't'), thin(400, 80, 400, 560, INK, 3),
    rect(130, 190, 140, 280, '#e8c47a', 14), rect(165, 130, 70, 70, '#e8c47a', 6), rect(160, 114, 80, 18, '#b5532a', 5), pdots(135, 260, 130, 200, 26, 6, '#fff6dc', 7, 8), A(200, 30, 200, 100, GAS, 9), T(200, 520, 'gas pressed in: dissolved', 's'),
    rect(530, 190, 140, 280, '#e8c47a', 14), rect(565, 130, 70, 70, '#e8c47a', 6), *[circ(560 + (i % 3) * 35, 440 - (i // 3) * 60, 8, '#fff6dc') for i in range(9)], *[circ(580 + 20 * (-1) ** i, 100 - i * 26, 7 + i, '#9ac') for i in range(3)], T(600, 520, 'bubbles rise out', 's'))
put(GL, 'expl.16', bg(WHT), T(200, 60, 'cool pond', 't'), T(600, 60, 'hot pond', 't'), thin(400, 80, 400, 560, INK, 3), rect(20, 130, 370, 380, '#8ccbe8', 8), rect(420, 130, 370, 380, '#8ccbe8', 8),
    pdots(30, 150, 350, 350, 20, 2, '#fff', 7, 10), pdots(430, 150, 350, 350, 4, 3, '#fff', 7, 10), *[el(100 + i * 100, 430 - (i % 2) * 40, 40, 20, '#e8a31a') + poly([(60 + i * 100, 430 - (i % 2) * 40), (40 + i * 100, 410 - (i % 2) * 40), (40 + i * 100, 450 - (i % 2) * 40)], '#e8a31a') for i in range(3)], *[el(520 + i * 100, 170, 40, 20, '#e8a31a') + poly([(480 + i * 100, 170), (460 + i * 100, 150), (460 + i * 100, 190)], '#e8a31a') for i in range(2)], T(200, 545, 'many oxygen dots; fish swim low', 's'), T(600, 545, 'few dots; fish gulp at the top', 's'))
put(GL, 'expl.17', bg(WHT), drum(130, 300, .9), *[rect(230 + i * 70, 190, 20 + (i % 2) * 24, 220, '#9ac8f0', 0) for i in range(0)], *[pdots(210 + i * 120, 200, 70 if i % 2 == 0 else 40, 200, 14 if i % 2 == 0 else 3, i, GAS, 6, 6) for i in range(4)], A(240, 450, 500, 450, INK, 6), T(370, 490, 'crowded, thin, crowded, thin', 's'), path('M540,330 Q580,280 620,330 T700,330 T780,330', 'none', 6, BLU), T(660, 400, 'pressure up and down', 's'))



# ---------------- restored
put(TC, 'term.1', phone(150, 250, 1.4), envelope(400, 250, 1.3), drum(650, 270, 1.2), arcs(215, 220, (30, 55), BLU), T(150, 400, 'phone call', 's'), T(400, 400, 'letter', 's'), T(650, 400, 'drum beat', 's'), T(400, 520, 'all are communication', 't'))
put(TC, 'term.10', monsoon(0)); put(TC, 'expl.4', monsoon(1))
put(TC, 'term.16', bg(SKY), T(200, 100, 'wide gauge', 't'), T(600, 100, 'narrow gauge', 't'),
    rect(110, 370, 180, 16, '#8a6a4a', 2), rect(128, 340, 14, 32, '#8a96a8', 2), rect(258, 340, 14, 32, '#8a96a8', 2), wheelset(200, 304, 130),
    rect(510, 370, 180, 16, '#8a6a4a', 2), rect(562, 340, 14, 32, '#8a96a8', 2), rect(624, 340, 14, 32, '#8a96a8', 2), wheelset(600, 304, 130),
    T(200, 450, 'fits', 't'), T(600, 450, 'does not fit', 't'), thin(570, 470, 630, 520, '#e23b3b', 8), thin(630, 470, 570, 520, '#e23b3b', 8), T(400, 570, 'a train runs only on track of its own gauge', 's'))
put(TC, 'term.31', bg(WHT), *[thin(100 + i * 150, 300, 250 + i * 150, 300, INK, 5) for i in range(4)], *[rect(70 + i * 150, 260, 60, 80, '#8a96a8', 8) if i != 2 else rect(70 + i * 150, 260, 60, 80, '#e8a31a', 8) for i in range(5)],
    T(370, 390, 'router', 't'), T(370, 140, 'one stop in the relay', 't'), A(370, 160, 370, 245, INK, 5), rect(95, 200, 30, 24, '#8ccf9a', 3), T(100, 450, 'photo leaves', 's'), T(700, 450, 'photo arrives', 's'))
put(GM, 'term.1', bg(WHT), helix(400, 60, 540), T(400, 585, 'DNA: a twisted ladder', 's'))
put(GM, 'term.39', bg(WHT), rect(60, 130, 300, 110, '#c06ab8', 20), rect(520, 100, 220, 70, '#c06ab8', 20), rect(520, 190, 220, 70, '#c06ab8', 20), *[thin(540 + i * 28, 195, 530 + i * 28 + 40, 255, '#fff', 8) for i in range(6)], A(370, 185, 500, 185, INK, 6), T(210, 290, 'one bar', 's'), T(630, 310, 'copied into two', 's'), T(630, 350, 'one turned off (striped)', 's'), T(400, 500, 'one copy is switched off', 't'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

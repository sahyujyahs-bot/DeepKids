"""Card-front pictures for science L5 sound, states, universe-scale units (batch h372).
python3 app/build/drawings_py/card_h372.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK
from card_h357 import P, R, L, Q, table, flame, drop, steam, glass, bowl, bottle, spark, bubble, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN, GOLD, TAN, MILK, WATER
from card_h364 import bg, stars, cloud, waves, arcs, heap, katori, jar, ground, piano, mixer

D = {}
def put(key, body): D[key] = wrap(body)
def ring(x, y, a, b, col, w, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="none" stroke="{col}" stroke-width="{w}" transform="rotate({rot} {x} {y})"/>'
def sine(x0, x1, y, amp, n=2, col=INK, w=5, ph=0):
    pts = ' '.join(f'{x0 + (x1 - x0) * i / 60:.0f},{y + amp * math.sin(ph + 2 * math.pi * n * i / 60):.0f}' for i in range(61))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def shine(x, y, w=60, h=8): return L(x, y, x + w, y, h, '#ffffffaa')
def tilt(body, x, y, rot, s=1): return g(body, x, y, s, rot)

# ================= sound =================
def half(x0, x1, y, amp, col, w=4): return f'<path d="M{x0},{y} Q{(x0+x1)/2},{y-2*amp} {x1},{y}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def string_wave(amp, y=300):
    b = R(50, y - 80, 50, 160, '#a9794a', 8) + R(700, y - 80, 50, 160, '#a9794a', 8)
    b += half(100, 700, y, amp, '#b8b8c4', 5) + half(100, 700, y, -amp, '#b8b8c4', 5) + L(100, y, 700, y, 3, '#8f8f98')
    return b + half(100, 700, y, amp * .5, INK, 6)
put('string_hard', bg('#f3e6c8') + string_wave(190, 300) + spark(400, 90, 1, YEL))
put('string_gentle', bg('#f3e6c8') + string_wave(40, 300))
def drum(x, y, w=300, h=150, rim=RED):
    return P(f'M{x-w/2},{y} L{x-w/2+20},{y+h} L{x+w/2-20},{y+h} L{x+w/2},{y}Z', rim) + el(x, y, w / 2, 40, '#f3e6c8') + ''.join(L(x - w / 2 + 40 + i * 55, y + 30, x - w / 2 + 52 + i * 55, y + h - 8, 4) for i in range(5))
put('drum_gentle', table(500) + drum(400, 340) + tilt(R(-6, -150, 12, 150, '#e8cf9c', 5) + circ(0, 0, 14, '#e8cf9c'), 520, 270, 35) + Q('M300,320 q100,12 200,0', 3, '#bbb'))
put('drum_hard', table(500) + drum(400, 360, 320, 140) + tilt(R(-6, -170, 12, 150, '#e8cf9c', 5) + circ(0, 0, 14, '#e8cf9c'), 430, 330, 20) + Q('M250,355 q150,44 300,0', 4, '#8f8f98') + Q('M215,350 q185,70 370,0', 4, '#8f8f98') + spark(640, 250, 1.1) + spark(150, 260, .8))
def veena():
    b = P('M-300,0 L260,-10 L260,10 L-300,20Z', '#a9794a') + el(-340, 12, 62, 56, '#c8934f') + el(-340, 12, 26, 22, '#6b4226') + el(300, 0, 52, 46, '#c8934f')
    b += ''.join(L(-290, 4 + i * 4, 270, -3 + i * 3, 3, '#fff6e0') for i in range(3))
    b += ''.join(L(-200 + i * 70, -6, -200 + i * 70, 18, 5, '#6b4226') for i in range(7)) + circ(-380, -6, 8, '#6b4226')
    return b
put('veena_pluck', bg('#f3e6c8') + tilt(veena(), 400, 320, -14, .95) + arcs(560, 200, 2, INK, 1, 5) + sine(150, 300, 435, 14, 3, RED, 4))
put('veena_string', bg('#f3e6c8') + tilt(veena(), 400, 320, -14, .95) + sine(160, 560, 300, 22, 5, RED, 5).replace('<polyline', '<polyline transform="rotate(-14 400 300)"'))
put('bansuri', bg('#f3e6c8') + tilt(R(-320, -30, 640, 60, '#e8cf9c', 28) + ''.join(circ(-120 + i * 52, 0, 11, '#6b4226') for i in range(6)) + circ(-260, 0, 12, '#6b4226') + R(-320, -34, 14, 68, '#c8693a', 4) + R(300, -34, 14, 68, '#c8693a', 4) + sine(-250, 280, 0, 14, 6, BLUE, 5), 400, 300, -12) + arcs(700, 190, 2, INK, 1, 5))
def spoon(): return el(0, 90, 38, 54, STEEL) + R(-9, -140, 18, 190, STEEL, 8) + el(-12, 80, 8, 30, '#ffffffaa')
put('spoon_hang', bg('#f3e6c8') + R(150, 50, 500, 28, '#8b5a2b', 8) + L(400, 78, 400, 180, 4) + g(spoon(), 400, 330, 1, 180).replace('rotate(180)', 'rotate(0)') + tilt(R(-6, -130, 12, 130, '#a9794a', 5) + circ(0, 0, 16, '#e8593b'), 530, 330, 55))
put('spoon_vibrate', bg('#f3e6c8') + R(150, 50, 500, 28, '#8b5a2b', 8) + L(400, 78, 400, 180, 4) + g(spoon(), 400, 330) + ''.join(Q(f'M{x},{y} q{14*s},-30 0,-60', 6) for x, y, s in ((310, 430, -1), (290, 430, -1), (490, 430, 1), (510, 430, 1))) + g(spoon(), 400, 330, 1, 12).replace('<g', '<g opacity=".35"', 1))
put('whale', bg('#7cc4ee') + P('M60,330 Q120,160 400,180 Q640,190 720,300 Q760,260 780,200 Q790,300 750,360 Q780,400 790,450 Q720,420 690,380 Q600,470 380,470 Q150,470 60,330Z', '#4a6f9a') + P('M110,380 Q300,470 600,420 Q400,430 110,380Z', '#bcd3e8') + circ(180, 300, 10, WHITE) + dot(182, 300, 5) + Q('M120,350 Q190,370 260,350', 4) + Q('M330,170 q-10,-60 -40,-90 M330,170 q10,-60 40,-90', 6, '#ffffff'))
def thali(x, y, w=500): return el(x, y + 12, w / 2, w * .17, '#8f98a4') + el(x, y, w / 2, w * .17, STEEL) + el(x, y, w * .38, w * .12, '#dfe4ec') + shine(x - w * .25, y - 8, 70)
put('thali_spoon', table(480) + thali(400, 400) + tilt(R(-14, -190, 28, 190, '#c8934f', 10) + el(0, -200, 42, 30, '#c8934f'), 450, 380, 30))
put('thali_vibrate', table(480) + thali(400, 400) + ''.join(Q(f'M{x},{y} q-30,-10 -30,{-v}', 5) for x, y, v in ((120, 420, 40), (680, 420, -40))) + el(400, 400, 270, 90, 'none', 0, 'stroke-dasharray="10 12" style="stroke-width:3"') + el(400, 400, 300, 105, 'none', 0, 'stroke-dasharray="10 12" style="stroke-width:3"'))
def cling_bowl(grains=0):
    b = bowl(400, 330, 420, 200, '#e8593b') + el(400, 330, 210, 40, '#e8f6fb') + el(400, 330, 210, 40, '#bfe3f5aa')
    for k in range(grains): b += circ(300 + (k * 53) % 200, 270 - (k * 37) % 90, 7, '#f3e0a8')
    return b
put('cling_bowl', table(540) + cling_bowl() + sine(240, 560, 330, 6, 4, '#7cc4ee', 3))
put('rava_jump', table(540) + cling_bowl(12) + ''.join(Q(f'M{x},{y} l0,-20', 3) for x, y in ((310, 300), (360, 250), (440, 270), (500, 300))))
put('amplifier', table(500) + R(120, 160, 560, 330, '#2f323c', 20) + circ(260, 320, 105, '#4a4d57') + circ(260, 320, 55, '#1f2230') + circ(260, 320, 16, STEEL) + circ(540, 250, 38, '#d8d8de') + L(540, 250, 556, 226, 8) + circ(540, 360, 26, '#d8d8de') + L(540, 360, 548, 342, 6) + R(470, 430, 150, 22, '#f6c744', 6) + arcs(690, 230, 2, INK, 1, 6))
put('radio', table(500) + R(150, 190, 500, 270, '#e8593b', 28) + R(180, 220, 240, 200, '#4a4d57', 16) + ''.join(L(200, 245 + i * 30, 400, 245 + i * 30, 5, '#8f8f98') for i in range(6)) + circ(520, 300, 50, '#fff3c4') + L(520, 300, 545, 270, 6) + R(450, 380, 170, 26, '#fff3c4', 8) + L(600, 190, 690, 90, 8, '#6b6f7a') + circ(692, 88, 10, '#6b6f7a'))
put('door_mixie', bg('#f3e6c8') + R(60, 60, 330, 470, '#a9794a', 12) + R(95, 95, 260, 190, '#c8934f', 8) + R(95, 310, 260, 190, '#c8934f', 8) + circ(340, 310, 16, GOLD) + mixer(580, 200).replace('<svg', '<svg') + arcs(430, 340, 2, INK, 1, 5).replace('q', 'q'))
put('whistle', bg('#f3e6c8') + P('M180,250 L460,250 Q560,250 580,330 Q570,420 480,430 Q420,430 380,380 L180,380Z', STEEL) + R(120, 250, 80, 130, '#d9d9e0', 14) + circ(480, 335, 50, '#f3e6c8') + circ(480, 335, 20, '#8f8f98') + el(300, 250, 60, 12, '#2f323c') + arcs(600, 200, 2, INK, 1, 5))
put('peg_tight', bg('#f3e6c8') + P('M120,200 L520,200 Q600,200 620,260 Q600,330 520,330 L120,330Z', '#a9794a') + ''.join(circ(200 + i * 100, 150, 18, STEEL) + L(200 + i * 100, 168, 200 + i * 100, 200, 8) for i in range(4)) + ''.join(L(110, 215 + i * 28, 700, 215 + i * 28, 3, '#8f8f98') for i in range(4)) + curve('M300,100 q40,-50 90,-20'))
put('peg_loose', bg('#f3e6c8') + P('M120,200 L520,200 Q600,200 620,260 Q600,330 520,330 L120,330Z', '#a9794a') + ''.join(circ(200 + i * 100, 150, 18, STEEL) + L(200 + i * 100, 168, 200 + i * 100, 200, 8) for i in range(4)) + ''.join(L(110, 215 + i * 28, 700, 215 + i * 28, 3, '#8f8f98') for i in range(4)) + curve('M390,100 q-40,-50 -90,-20'))
put('guitar', bg('#f3e6c8') + tilt(R(-30, -300, 60, 300, '#6b4226', 10) + ''.join(L(-24 + i * 10, -300, -24 + i * 10, 140, 3, '#fff6e0') for i in range(6)) + el(0, 170, 130, 110, '#c8693a') + el(0, 100, 90, 70, '#c8693a') + circ(0, 140, 38, '#2f323c') + R(-60, -340, 120, 60, '#4a3322', 10), 400, 300, 28, .95))
put('cat', bg('#dff0f7') + P('M250,240 L270,90 L360,170Z', '#f2a65a') + P('M550,240 L530,90 L440,170Z', '#f2a65a') + P('M275,200 L283,125 L335,175Z', PINK) + P('M525,200 L517,125 L465,175Z', PINK) + el(400, 320, 170, 150, '#f2a65a') + el(400, 380, 80, 56, '#fbf6ea') + el(335, 290, 24, 30, '#9fd36a') + el(465, 290, 24, 30, '#9fd36a') + el(335, 290, 8, 24, INK) + el(465, 290, 8, 24, INK) + P('M385,350 L415,350 L400,370Z', PINK) + Q('M400,370 q-20,20 -45,8 M400,370 q20,20 45,8', 4) + ''.join(L(x, y, x + dx, y + dy, 3) for x, y, dx, dy in ((330, 375, -90, -10), (330, 390, -90, 14), (470, 375, 90, -10), (470, 390, 90, 14))))
put('dog', bg('#dff0f7') + P('M250,230 Q200,140 220,100 Q300,110 330,190Z', '#8b5a2b') + P('M550,230 Q600,140 580,100 Q500,110 470,190Z', '#8b5a2b') + el(400, 310, 160, 140, '#d9a56a') + el(400, 390, 100, 70, '#fbf6ea') + circ(335, 280, 18, WHITE) + circ(465, 280, 18, WHITE) + dot(338, 282, 9) + dot(462, 282, 9) + el(400, 350, 36, 24, '#2f323c') + Q('M400,375 l0,26 M400,401 q-30,22 -56,0 M400,401 q30,22 56,0', 5) + el(400, 430, 26, 22, PINK))
put('tuning_fork', bg('#f3e6c8') + R(310, 70, 36, 260, STEEL, 10) + R(450, 70, 36, 260, STEEL, 10) + P('M310,300 Q320,370 398,370 Q476,370 486,300 L486,330 Q470,400 398,400 Q326,400 310,330Z', STEEL) + R(380, 395, 36, 130, STEEL, 8) + arcs(520, 150, 3, INK, 1, 6) + arcs(280, 150, 3, INK, -1, 6) + shine(318, 100, 4, 6) )
put('piano_c', bg('#f3e6c8') + R(70, 110, 660, 100, '#2f323c', 12) + piano(100, 200, 75, 280, 0) + text(137, 455, 'C', 't') + spark(137, 170, .7, YEL))
put('batimg', bg('#2b3158') + stars(16) + g(P('M-40,0 Q-120,-120 -280,-110 Q-220,-60 -240,-20 Q-170,-40 -150,10 Q-100,-10 -70,40Z', '#4a3a3a') + P('M40,0 Q120,-120 280,-110 Q220,-60 240,-20 Q170,-40 150,10 Q100,-10 70,40Z', '#4a3a3a') + el(0, 20, 52, 66, '#6b5050') + circ(0, -50, 34, '#6b5050') + P('M-30,-70 L-26,-110 L-8,-80Z', '#6b5050') + P('M30,-70 L26,-110 L8,-80Z', '#6b5050') + dot(-12, -54, 5, WHITE) + dot(12, -54, 5, WHITE), 400, 320))
# ================= states of matter =================
SIL, ICE = '#dfe4ec', '#cfeaf7'
put('steel_spoon', table(480) + tilt(el(0, -100, 60, 90, STEEL) + R(-14, -20, 28, 250, STEEL, 12) + el(-18, -110, 12, 50, '#ffffffaa'), 400, 300, 50, 1.1))
put('steel_tumbler', table(500) + P('M270,150 L530,150 L500,490 L300,490Z', STEEL) + el(400, 150, 130, 22, '#e4e8ef') + el(400, 156, 112, 14, '#8f98a4') + L(320, 190, 335, 450, 12, '#ffffffbb') + L(300, 400, 500, 400, 3, '#8f98a4'))
put('window', bg('#bfe3f5') + R(140, 60, 520, 480, '#a9794a', 10) + R(170, 90, 225, 205, '#e8f6fb', 4) + R(405, 90, 225, 205, '#e8f6fb', 4) + R(170, 305, 225, 205, '#e8f6fb', 4) + R(405, 305, 225, 205, '#e8f6fb', 4) + ''.join(L(x, y, x + 60, y - 70, 8, '#ffffffcc') for x, y in ((200, 190), (440, 190), (200, 410), (440, 410))))
def cube(x, y, s, f=ICE):
    return P(f'M{x-s},{y-s*.5} L{x},{y-s} L{x+s},{y-s*.5} L{x+s},{y+s*.5} L{x},{y+s} L{x-s},{y+s*.5}Z', f) + L(x - s, y - s * .5, x, y, 4) + L(x + s, y - s * .5, x, y, 4) + L(x, y, x, y + s, 4) + L(x - s * .6, y - s * .4, x - s * .1, y - s * .65, 5, '#ffffffcc')
put('ice_cube', bg('#e8f6fb') + cube(400, 300, 180) + spark(190, 140, 1, WHITE) + spark(620, 150, .8, WHITE) + spark(640, 440, 1, WHITE) + spark(160, 450, .7, WHITE))
put('camphor', table(440) + el(400, 440, 270, 60, '#e8f6fb') + el(400, 430, 230, 40, WHITE) + ''.join(el(x, y, 62, 28, WHITE) + el(x, y - 6, 52, 18, '#f4f4f8') for x, y in ((320, 400), (460, 410), (390, 360))) + Q('M520,330 q-30,-30 0,-60 q30,-30 0,-60', 5, '#c9d3dc'))
put('coconut_oil', table(500) + bottle(310, 190, 180, 300, '#eaf6fb', '#2f8f5a', '#f4efe0', .7) + R(250, 330, 120, 90, '#7cc27a', 6) + g(el(0, 0, 120, 100, '#6b4226') + el(0, 4, 96, 80, WHITE) + el(0, 4, 40, 34, '#eaf6fb'), 570, 440))
put('honey', table(500) + jar(400, 220, 260, 280, '#e8a21a', '#c8693a', .85) + g(R(-8, -90, 16, 160, '#c8934f', 6) + el(0, 80, 30, 20, '#c8934f') + Q('M-20,70 l-4,60 M10,80 l0,70', 8, '#e8a21a'), 640, 340, 1, 20))
def cyl(x, y, w, h, f): return R(x - w / 2, y, w, h, f, 40) + L(x - w / 4, y + 50, x - w / 4, y + h - 50, 10, '#ffffffaa')
put('gas_cylinder', table(520) + cyl(400, 200, 240, 320, RED) + R(350, 150, 100, 60, '#6b6f7a', 8) + R(375, 110, 50, 50, '#8f8f98', 6) + circ(400, 100, 22, STEEL) + R(310, 505, 180, 20, '#4a4d57', 6))
put('petrol_can', table(520) + P('M250,200 L550,200 L550,500 L250,500Z', RED) + R(300, 150, 80, 60, '#e8593b', 8) + R(460, 140, 70, 70, '#2f323c', 10) + R(300, 270, 200, 100, '#fbf6ea', 6) + drop(400, 320, 1.5, ORG) + P('M255,280 L300,240 L300,300Z', '#b5301a', 'style="stroke-width:0"') + L(260, 230, 260, 470, 8, '#ffffff66'))
put('candle_melt', bg('#f3e6c8') + R(0, 520, 800, 80, '#d9b27c', 0) + R(310, 230, 180, 290, '#fbf6ea', 24) + P('M310,260 q20,70 30,10 q15,90 40,0 q20,50 40,-20 q30,60 50,0 q10,-40 20,0 L490,250 L310,250Z', '#fff3c4') + L(400, 230, 400, 195, 6) + flame(400, 160, 1) + el(400, 232, 90, 18, '#fff3c4'))
put('thermo', bg('#f3e6c8') + R(340, 70, 120, 400, '#eaf6fb', 40) + circ(400, 470, 62, '#eaf6fb') + circ(400, 470, 38, '#b8bec8') + R(386, 180, 28, 290, '#b8bec8', 12) + ''.join(L(450, 120 + i * 40, 470 - (i % 2) * 14, 120 + i * 40, 4) for i in range(8)) + L(360, 100, 360, 440, 6, '#ffffffaa'))
put('cycle_wheel', bg('#f3e6c8') + circ(400, 300, 230, '#2f323c') + circ(400, 300, 190, '#f3e6c8') + circ(400, 300, 28, STEEL) + ''.join(L(400, 300, round(400 + 190 * math.cos(a * .5236)), round(300 + 190 * math.sin(a * .5236)), 3, '#8f8f98') for a in range(12)) + L(400, 70, 400, 130, 6, '#fff6e0') + L(230, 300, 300, 300, 0) )
put('balloons', bg('#cfe4f0') + ''.join(Q(f'M{x},{y+60} Q{x+20},{y+200} 400,540', 3) + el(x, y, 70, 90, c) + P(f'M{x-12},{y+86} L{x+12},{y+86} L{x},{y+102}Z', c) + L(x - 30, y - 40, x - 15, y - 60, 7, '#ffffffaa') for x, y, c in ((260, 190, RED), (410, 150, YEL), (550, 210, BLUE))))
put('chips_packet', table(520) + P('M250,130 Q330,110 400,130 Q470,110 550,130 L520,500 L280,500Z', '#f6c744') + P('M250,130 l30,0 l-8,-26 l22,26 l24,-26 l16,26 l24,-26 l16,26 l24,-26 l16,26 l24,-26 l20,26 l24,-26 l16,26 L550,130Z', '#e8a21a') + el(400, 310, 110, 90, '#e8593b') + el(400, 310, 70, 56, WHITE) + ''.join(el(x, y, 34, 22, '#f2c860', r) for x, y, r in ((620, 480, 20), (190, 490, -15), (680, 440, 60))))
def fogtree(x, y, s, f): return g(R(-8, 0, 16, 90, '#6b4226', 4) + P('M0,-110 L-60,20 L60,20Z', f) + P('M0,-60 L-80,70 L80,70Z', f), x, y, s)
put('fog', bg('#dfe6ec') + ''.join(fogtree(x, 330 + k * 8, 1.1 - k * .1, c) for k, (x, c) in enumerate(((150, '#4e8a5a'), (350, '#6a9a74'), (560, '#8fb59a'), (700, '#aac5b0')))) + ''.join(el(400, y, 480, 34, '#ffffffdd', 0, 'style="stroke-width:0"') for y in (250, 330, 420, 500)))
put('agarbatti', bg('#f3e6c8') + R(240, 500, 320, 40, '#c8693a', 14) + tilt(R(-4, -330, 8, 330, '#a9794a', 3) + R(-6, -330, 12, 60, '#6b4226', 3), 400, 500, -8, .8) + circ(363, 239, 8, ORG) + Q('M362,228 q-45,-35 0,-70 q45,-35 0,-70 q-30,-25 15,-55', 7, '#b8bec8') + dot(330, 300, 4, ORG))
put('sponge', table(500) + R(220, 210, 360, 240, '#f6c744', 36) + P('M220,260 L580,260 L580,226 Q580,210 560,210 L240,210 Q220,210 220,226Z', '#4aa36a') + ''.join(el(x, y, r, r * .75, '#c99a1c', 0, 'style="stroke-width:3"') for x, y, r in ((270, 330, 16), (340, 390, 22), (420, 330, 18), (490, 400, 20), (540, 330, 14), (300, 290, 10), (460, 285, 12), (390, 420, 12))))
put('kalkandu', table(480) + ''.join(P(d, c) for d, c in (('M220,430 L260,320 L360,300 L420,370 L390,450Z', '#fffbe8'), ('M360,300 L430,230 L520,260 L540,360 L420,370Z', '#f8efc8'), ('M420,370 L540,360 L590,430 L480,470 L390,450Z', '#fdf6d8'))) + L(300, 350, 360, 420, 4, '#ffffffaa') + L(470, 280, 500, 320, 4, '#ffffffaa'))
put('boiled_sweet', table(500) + circ(400, 330, 150, '#f2b04a') + circ(400, 330, 120, '#f8c860') + el(340, 270, 50, 26, '#ffffffbb', -30) + spark(580, 230, .8, WHITE) + spark(220, 410, .6, WHITE))
put('pencil', table(500) + tilt(R(-300, -34, 480, 68, '#f6c744', 4) + P('M180,-34 L300,0 L180,34Z', '#e8cf9c') + P('M262,-12 L300,0 L262,12Z', '#4a4d57') + R(-310, -34, 40, 68, '#f4a6b8', 4) + R(-270, -34, 30, 68, STEEL, 0) + L(-230, -10, 180, -10, 4, '#fff3c4'), 400, 300, -12, .95))
put('diamond_ring', bg('#e8f6fb') + circ(400, 390, 120, '#e2a63b') + circ(400, 390, 90, '#e8f6fb') + P('M340,260 L460,260 L500,210 L400,140 L300,210Z', '#bfe8f5') + L(300, 210, 500, 210, 4) + L(340, 260, 400, 210, 4) + L(460, 260, 400, 210, 4) + L(400, 140, 400, 210, 3) + R(360, 260, 80, 40, '#e2a63b', 6) + spark(250, 120, 1, WHITE) + spark(560, 130, .8, WHITE))
put('chalk_sticks', table(470) + ''.join(g(R(-18, -140, 36, 280, c, 8) + R(-18, -140, 36, 26, '#ffffff66', 8), x, y, 1, r) for x, y, r, c in ((300, 340, -80, WHITE), (400, 360, 85, '#f6c744'), (500, 330, -70, '#f4a6b8'))))
def bangle(x, y, r, c): return circ(x, y, r, c) + circ(x, y, r * .78, '#f3e6c8') + L(x - r * .6, y - r * .6, x - r * .2, y - r * .85, 8, '#ffffffaa')
put('gold_bangle', bg('#f3e6c8') + bangle(400, 300, 220, GOLD) + ''.join(circ(round(400 + 200 * math.cos(a)), round(300 + 200 * math.sin(a)), 9, '#c8861a') for a in [i * .6283 for i in range(10)]))
put('glass_bangle', bg('#f3e6c8') + ''.join(bangle(x, 300, 170, c).replace('#f3e6c8', '#f3e6c800') for x, c in ((290, '#e8593b'), (400, '#4aa3df'), (510, '#7ab648'))) + ''.join(L(x - 140, 280, x - 100, 230, 7, '#ffffffbb') for x in (290, 400, 510)))
put('bone', bg('#f3e6c8') + tilt(R(-250, -22, 500, 44, '#fbf6ea', 20) + ''.join(circ(sx * 260, sy * 26, 36, '#fbf6ea') for sx in (-1, 1) for sy in (-1, 1)) + R(-250, -10, 500, 20, '#fbf6ea', 10).replace('class="o"', 'class="n"'), 400, 300, -22))
put('silicon_wafer', bg('#e8f6fb') + circ(400, 300, 240, '#8f98a4') + circ(400, 300, 222, '#b8bec8') + ''.join(R(220 + (i % 6) * 62, 150 + (i // 6) * 50, 56, 44, '#7a8497', 2, 'style="stroke-width:2"') for i in range(30)) + L(200, 160, 300, 100, 10, '#ffffffaa'))
put('fridge', bg('#f3e6c8') + R(250, 40, 300, 520, '#e8f6fb', 24) + L(250, 220, 550, 220, 5) + R(500, 90, 14, 90, '#8f98a4', 6) + R(500, 260, 14, 120, '#8f98a4', 6) + spark(330, 130, 1.4, '#7cc4ee') + spark(330, 380, 1.4, '#7cc4ee') + L(280, 70, 280, 200, 8, '#ffffffcc'))
put('sea_ice', bg('#bfe3f5') + R(0, 300, 800, 300, '#4a8fc8', 0) + ''.join(Q(f'M{x},{y} q30,-24 60,0 t60,0', 5, WHITE) for x, y in ((40, 380), (300, 430), (520, 380), (100, 500), (420, 520))) + ''.join(P(f'M{x-70},{y} L{x-50},{y-30} L{x+50},{y-26} L{x+80},{y}Z', '#f4fbff') for x, y in ((220, 330), (560, 320), (390, 470))) + spark(150, 150, 1.2, WHITE) + spark(650, 120, 1, WHITE))

# ================= floating and sinking =================
put('pinewood', table(480) + R(160, 330, 480, 70, '#e8c89a', 6) + R(190, 400, 480, 70, '#dcb888', 6) + R(130, 260, 480, 70, '#efd3a8', 6) + ''.join(Q(f'M{x},{y} q60,-14 120,0', 3, '#b88a52') for x, y in ((190, 300), (400, 370), (250, 440), (470, 300))))
put('oil_bottle', table(500) + bottle(400, 200, 190, 300, '#eaf6fb', '#c8693a', '#f2c230', .8) + R(325, 330, 150, 90, '#7cc27a', 6) + drop(400, 372, 1.6, '#f2c230'))
put('polythene', bg('#f3e6c8') + P('M260,200 Q330,170 400,190 Q470,170 540,200 L560,480 Q400,520 240,480Z', '#ffffffcc') + Q('M300,200 Q310,100 350,90 Q380,110 360,200 M500,200 Q490,100 450,90 Q420,110 440,200', 8) + Q('M300,300 q40,20 80,0 M430,380 q40,20 80,0', 3, '#bfc8d0') + L(300, 250, 280, 400, 8, '#ffffff'))
put('milk_glass', table(500) + glass(400, 160, 260, 340, MILK, .8) + drop(400, 330, 1.6, '#ffffff'))
put('sea_water', bg('#bfe3f5') + R(0, 220, 800, 380, '#4a8fc8', 0) + ''.join(Q(f'M{x},{y} q30,-26 60,0 t60,0 t60,0', 6, WHITE) for x, y in ((20, 300), (260, 380), (80, 470), (460, 300), (480, 480))) + g(P('M-120,0 L120,0 L90,50 L-90,50Z', RED) + R(-8, -130, 10, 130, '#6b4226', 2) + P('M2,-130 L100,-20 L2,-20Z', WHITE), 400, 240))
put('eraser', table(500) + g(R(-160, -70, 320, 140, '#f4a6b8', 22) + R(-60, -70, 120, 140, '#4aa3df', 0) + R(-160, -70, 100, 140, '#f4a6b8', 22).replace('class="o"', 'class="n"'), 400, 330, 1, -8) + ''.join(el(x, 500, 10, 6, '#f4a6b8') for x in (200, 240, 600)))
put('brick', table(500) + ''.join(R(x, y, 200, 80, '#c8553a', 6) + L(x + 30, y + 24, x + 170, y + 24, 3, '#8f3a22') for x, y in ((220, 420), (430, 420), (320, 340))) + R(320, 340, 200, 80, '#c8553a', 6) + L(350, 364, 490, 364, 3, '#8f3a22'))
put('marbles', table(500) + ''.join(circ(x, y, r, c) + circ(x - r * .3, y - r * .3, r * .22, '#ffffffcc') + Q(f'M{x-r*.6},{y+r*.1} q{r*.6},{r*.6} {r*1.2},0', 4, '#ffffff99') for x, y, r, c in ((290, 400, 80, '#6fc4f0'), (460, 410, 90, '#7ab648'), (370, 280, 70, '#f28c28'), (530, 280, 55, '#e8593b'))))
put('foil', table(500) + g(R(-200, -80, 400, 160, '#d4d8e0', 30) + el(-200, 0, 30, 80, '#b8bec8') + el(200, 0, 30, 80, '#eef0f4') + el(200, 0, 12, 36, '#8f98a4'), 400, 340) + P('M240,420 Q300,470 400,430 Q520,480 580,420 L560,500 L260,500Z', '#e4e8ef') + L(260, 330, 330, 300, 10, '#ffffffcc'))
put('hex_nut', table(500) + g(P('M-130,0 L-65,-112 L65,-112 L130,0 L65,112 L-65,112Z', '#aeb6c4') + circ(0, 0, 50, '#e8f0f8') + circ(0, 0, 40, '#8f98a4'), 400, 330, 1.3) + L(300, 240, 340, 190, 10, '#ffffffcc'))
put('iron_nails', table(500) + ''.join(g(el(0, -118, 34, 12, '#6b6f7a') + R(-7, -118, 14, 230, '#8f8f98', 3) + P('M-7,112 L7,112 L0,150Z', '#8f8f98'), x, y, 1, r) for x, y, r in ((300, 350, -70), (430, 330, 70), (360, 400, 85))))
put('silver_ingot', table(500) + P('M180,430 L260,300 L540,300 L620,430Z', '#cdd2da') + R(180, 430, 440, 60, '#aeb6c4', 6) + L(280, 330, 380, 330, 12, '#ffffffcc') + spark(600, 260, 1, WHITE))
put('lead_sinker', table(500) + ''.join(g(P('M0,-110 Q60,0 60,60 Q60,120 0,120 Q-60,120 -60,60 Q-60,0 0,-110Z', '#5d6370') + circ(0, -110, 14, '#5d6370') + circ(0, -110, 5, CREAM) + L(-30, 10, -30, 80, 8, '#ffffff55'), x, y, s) for x, y, s in ((340, 330, 1.5), (520, 410, .9))))
put('gold_ingot', table(500) + P('M180,430 L260,300 L540,300 L620,430Z', '#f6c744') + R(180, 430, 440, 60, '#e2a63b', 6) + L(280, 330, 380, 330, 12, '#fff3c4') + spark(600, 260, 1, YEL) + spark(210, 280, .7, YEL))
put('water_glass', table(500) + glass(400, 160, 260, 340, WATER, .8) + L(330, 260, 340, 400, 8, '#ffffffaa') + Q('M270,250 q43,14 86,0 t86,0 t60,0', 4, '#ffffffaa'))

# ================= big and small =================
def galaxy(x, y, s=1, rot=0):
    b = ''
    for arm in range(2):
        for k in range(26):
            t = k * .22; r = 14 + k * 8.5; a = t + arm * math.pi
            b += circ(round(r * math.cos(a)), round(r * math.sin(a) * .55), 8 - k * .22, '#fff3c4' if k % 2 else '#f4a6b8').replace('class="o"', 'class="o" style="stroke-width:2"')
    return g(el(0, 0, 36, 22, YEL) + b, x, y, s, rot)
put('milky_way', bg('#1f2440') + stars(50) + galaxy(400, 300, 2.6, -15))
put('universe_web', bg('#1f2440') + stars(60) + ''.join(galaxy(x, y, s, r) for x, y, s, r in ((180, 160, .45, 20), (460, 120, .3, -30), (620, 250, .5, 50), (300, 330, .4, 0), (520, 430, .45, -40), (130, 470, .3, 30), (690, 480, .25, 10), (400, 230, .25, 70))))
put('nearest_star', bg('#1f2440') + stars(40) + P('M400,100 L430,270 L600,300 L430,330 L400,500 L370,330 L200,300 L370,270Z', '#fff3c4') + circ(400, 300, 50, WHITE))
put('sun_width', bg('#cfe4f0') + circ(400, 300, 230, ORG) + circ(400, 300, 195, YEL) + ''.join(L(round(400 + 250 * math.cos(a * .5236)), round(300 + 250 * math.sin(a * .5236)), round(400 + 285 * math.cos(a * .5236)), round(300 + 285 * math.sin(a * .5236)), 8, ORG) for a in range(12)) + L(205, 300, 595, 300, 4) + arrow(215, 300, 205, 300))
put('jupiter', bg('#1f2440') + stars(24) + circ(400, 300, 230, '#e8c89a') + ''.join(el(400, y, w, 22, c, 0, 'style="stroke-width:0"') for y, w, c in ((210, 205, '#c8864a'), (290, 230, '#f3e0c0'), (350, 220, '#b86a3a'), (420, 190, '#e8b88a'))) + el(470, 380, 50, 30, '#c8553a') )
put('earth', bg('#1f2440') + stars(24) + circ(400, 300, 230, '#4aa3df') + P('M280,160 Q340,120 400,170 Q440,230 380,270 Q330,300 300,250 Q260,210 280,160Z', '#6fb94a') + P('M450,290 Q540,260 580,330 Q590,420 500,450 Q440,400 450,290Z', '#6fb94a') + P('M300,380 Q350,360 360,420 Q330,470 290,440Z', '#6fb94a') + ''.join(Q(f'M{x},{y} q50,-18 100,0', 14, '#ffffffcc') for x, y in ((250, 220), (430, 140), (460, 420))))
put('chennai_road', bg('#cfe4f0') + R(0, 340, 800, 260, '#9ed27a', 0) + P('M330,340 L470,340 L760,600 L40,600Z', '#4a4d57') + L(400, 350, 400, 380, 8, '#fff6e0') + L(400, 420, 400, 470, 10, '#fff6e0') + L(400, 520, 400, 600, 12, '#fff6e0') + g(P('M-40,0 L40,0 L36,-30 L10,-44 L-30,-40 L-40,-20Z', '#e8593b') + circ(-22, 4, 10, '#2f323c') + circ(22, 4, 10, '#2f323c'), 330, 520, 1.3) + g(P('M-130,0 L-80,-40 L-10,0Z', '#9fb8c8') + P('M-10,0 L50,-60 L130,0Z', '#9fb8c8'), 400, 340))
put('everest', bg('#9fd3ee') + P('M-20,560 L250,260 L330,330 L470,70 L820,560Z', '#8f98a4') + P('M410,150 L470,70 L560,200 L520,180 L490,230 L450,190Z', WHITE) + P('M250,260 L290,300 L240,310Z', WHITE) + cloud(180, 130, .6, WHITE) + cloud(650, 210, .5, WHITE))
put('football_field', bg('#7ab648') + ''.join(R(x, 0, 80, 600, '#6aa83a', 0, 'style="stroke-width:0"') for x in range(0, 800, 160)) + R(60, 60, 680, 480, 'none', 0, 'style="stroke:#fff;stroke-width:8"') + L(400, 60, 400, 540, 8, WHITE) + circ(400, 300, 70, 'none').replace('fill="none"', 'fill="none" style="stroke:#fff"') + R(60, 190, 120, 220, 'none', 0, 'style="stroke:#fff;stroke-width:8"') + R(620, 190, 120, 220, 'none', 0, 'style="stroke:#fff;stroke-width:8"') + circ(400, 300, 20, WHITE))
put('cricket_pitch', bg('#7ab648') + R(60, 235, 680, 130, '#e8cf9c', 6) + ''.join(R(x, 255, 12, 90, '#fbf6ea', 3) for x in (86, 104, 122)) + ''.join(R(x, 255, 12, 90, '#fbf6ea', 3) for x in (680, 698, 716)) + L(150, 250, 150, 350, 5, WHITE) + L(650, 250, 650, 350, 5, WHITE))
put('mango', bg('#f3e6c8') + P('M400,150 Q620,140 640,350 Q620,520 400,520 Q200,500 180,330 Q200,160 400,150Z', '#f6a82a') + P('M450,170 Q620,170 640,350 Q610,200 450,170Z', '#e86a2a') + P('M200,380 Q260,500 400,520 Q300,480 200,380Z', '#9ed27a') + L(400, 150, 400, 100, 12, '#6b4226') + leaf(470, 105, 70, 26, -25) + L(300, 240, 270, 300, 10, '#ffffff88'))
put('rice_grain', bg('#f3e6c8') + g(el(0, 0, 230, 70, '#fffbe8') + L(-190, 5, 190, 5, 3, '#e8dfc0') + L(-170, -22, 150, -22, 8, '#ffffffcc'), 400, 300, 1, -18) + ''.join(el(x, y, 40, 12, '#fffbe8', r) for x, y, r in ((200, 470, 20), (320, 500, -10), (560, 480, 40))))
put('mustard', bg('#f3e6c8') + circ(400, 300, 90, '#3a2a22') + L(350, 250, 380, 225, 12, '#ffffff55') + ''.join(circ(x, y, 14, '#3a2a22') for x, y in ((220, 450), (280, 490), (560, 460), (620, 400), (180, 400), (650, 480))))
put('hair_strand', bg('#f3e6c8') + Q('M60,500 Q300,380 420,330 Q600,260 750,100', 40, INK).replace('stroke="#1f2440"', 'stroke="#1f2440"') + Q('M60,500 Q300,380 420,330 Q600,260 750,100', 22, '#4a3a3a') + Q('M80,484 Q300,370 420,312', 6, '#ffffff55'))
put('rbc', bg('#f9d0d0') + ''.join(g(el(0, 0, 130, 130, '#d8323a') + el(0, 0, 54, 54, '#b01f2a'), x, y, s, r) for x, y, s, r in ((300, 280, 1.2, 0), (560, 360, .8, 0), (440, 480, .6, 0), (600, 130, .7, 0))))
put('bacterium', bg('#e4f2e8') + g(R(-230, -85, 460, 170, '#7ab648', 85) + R(-200, -60, 400, 120, '#9ed27a', 60) + ''.join(circ(x, y, 9, '#4a8a2a') for x, y in ((-80, -10), (20, 20), (90, -20), (-20, 30))), 400, 300, 1, -12) + ''.join(Q(f'M{-230*math.cos(.21)+400:.0f},{y} q-70,-40 -130,{d}', 6, '#4a8a2a') for y, d in ((340, 60), (300, -20))))
put('virus_img', bg('#e8dcf2') + circ(400, 300, 140, '#9a6fc8') + circ(400, 300, 100, '#b79ae0') + ''.join(L(round(400 + 140 * math.cos(a)), round(300 + 140 * math.sin(a)), round(400 + 200 * math.cos(a)), round(300 + 200 * math.sin(a)), 8) + circ(round(400 + 210 * math.cos(a)), round(300 + 210 * math.sin(a)), 14, '#e8593b') for a in [i * .5236 for i in range(12)]))
put('dna', bg('#e8f6fb') + ''.join(L(round(400 + 120 * math.sin(y / 60)), y, round(400 - 120 * math.sin(y / 60)), y, 8, [RED, BLUE, YEL, GREEN][(y // 40) % 4]) for y in range(40, 580, 40)) + Q('M' + ' L'.join(f'{400 + 120 * math.sin(y / 60):.0f},{y}' for y in range(20, 600, 10)), 14, '#7a5ab8') + Q('M' + ' L'.join(f'{400 - 120 * math.sin(y / 60):.0f},{y}' for y in range(20, 600, 10)), 14, '#e8593b'))
put('nucleus', bg('#1f2440') + ''.join(circ(x, y, 56, c) for x, y, c in ((340, 260, RED), (460, 270, BLUE), (400, 350, RED), (330, 360, BLUE), (470, 370, RED), (400, 220, BLUE), (400, 290, RED))))
put('proton', bg('#1f2440') + stars(10) + circ(400, 300, 200, '#f4a6b8') + circ(330, 380, 55, BLUE) + circ(470, 380, 55, BLUE) + circ(400, 220, 55, RED) + ''.join(L(a, b, c, d, 6, '#ffffff') for a, b, c, d in ((330, 380, 470, 380), (330, 380, 400, 220), (470, 380, 400, 220))))
put('red_giant', bg('#2b3158') + stars(30) + circ(120, 300, 400, '#e8593b') + circ(120, 300, 330, ORG) + circ(120, 300, 260, YEL) + circ(560, 150, 20, '#b8bec8') + circ(620, 300, 34, '#e8c04a') + circ(700, 440, 40, '#4aa3df'))

put('cork', table(500) + R(290, 170, 220, 300, '#d9a25f', 14) + el(400, 170, 110, 26, '#e8c08a') + el(400, 470, 110, 26, '#c08a4a') + ''.join(el(x, y, 8, 5, '#a9743a') for x, y in ((350, 270), (440, 320), (380, 400), (450, 230), (340, 340), (430, 440))) + L(320, 210, 330, 430, 8, '#ffffff55'))
put('filter_coffee', table(500) + P('M290,330 L510,330 L490,470 L310,470Z', STEEL) + el(400, 330, 110, 20, '#e4e8ef') + el(400, 334, 94, 13, '#6b4226') + P('M240,420 L300,420 L310,470 L250,470Z', STEEL) + ''.join(circ(350 + k * 25, 332, 10, '#f3e6c8') for k in range(4)) + steam(350, 300, 3, 50))
put('beach_sand', bg('#cfe4f0') + R(0, 250, 800, 60, '#7cc4ee', 0) + R(0, 310, 800, 290, '#f3e0a8', 0) + Q('M0,310 Q200,290 400,310 T800,310', 8, WHITE) + P('M150,560 Q250,360 400,400 Q550,360 650,560Z', '#e8cf8a') + ''.join(dot((k * 83) % 760 + 20, 330 + (k * 41) % 250, 4 + k % 3, '#c8a050') for k in range(40)) + g(P('M0,-40 Q-50,-30 -50,10 Q-30,40 0,30 Q30,40 50,10 Q50,-30 0,-40Z', '#f4a6b8') + L(0, -40, 0, 30, 3) + L(-25, -34, -25, 32, 3) + L(25, -34, 25, 32, 3), 560, 490, 1))
put('atom_img', bg('#1f2440') + stars(20) + ''.join(ring(400, 300, 260, 90, '#bfe3f5', 5, r) for r in (0, 60, 120)) + circ(400, 300, 38, RED) + circ(380, 290, 18, BLUE) + circ(420, 312, 18, RED) + ''.join(circ(round(400 + 260 * math.cos(a) * math.cos(math.radians(r)) - 90 * math.sin(a) * math.sin(math.radians(r))), round(300 + 260 * math.cos(a) * math.sin(math.radians(r)) + 90 * math.sin(a) * math.cos(math.radians(r))), 14, YEL) for a, r in ((0.5, 0), (2.5, 60), (4.4, 120))))
put('copper_coil', table(500) + ''.join(ring(400, 410 - i * 36, 190 - i * 4, 52, INK, 26) + ring(400, 410 - i * 36, 190 - i * 4, 52, '#c8693a', 16) for i in range(4)))
put('rubber_band', bg('#f3e6c8') + ''.join(ring(400, 300, a, b, c, 20, r) for a, b, c, r in ((230, 110, RED, 0), (210, 140, YEL, 45), (190, 120, BLUE, -40))))
put('kettle_cloud', bg('#bfe3f5') + R(0, 500, 800, 100, '#d9b27c', 0) + P('M200,500 L480,500 L460,300 Q340,230 220,300Z', STEEL) + R(290, 240, 100, 30, '#2f323c', 12) + P('M480,330 L590,230 L610,250 L500,380Z', STEEL) + Q('M210,320 Q120,320 130,420 Q140,470 210,450', 22, '#2f323c') + cloud(660, 150, .8, WHITE) + cloud(560, 70, .5, '#ffffffee'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

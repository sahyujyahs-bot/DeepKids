"""Card-front pictures for science L1/L2 units (signs of life, consciousness, perception, air, animal babies, animals around us,
basic needs, festivals, caring). python3 app/build/drawings_py/card_h351.py <out dir>  writes <slug>.svg and locs.tsv;
render with render_svg.js, then card_drawing.py for each location in locs.tsv."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK
from card_h349 import (P, R, L, Q, sun, cloud, drop, tumbler, grass, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY,
                       STEEL, BROWN, WHITE, DGREEN, DBROWN)

D, LOCS = {}, {}
SOL = 'sci.what-is-life.signs-of-life.L2'; CON = 'sci.what-is-real.consciousness.L2'
PER = 'sci.what-is-real.perception-and-reality.L2'; AIR = 'sci.air.air-around-us.L1'
BAB = 'sci.animals.animal-babies.L1'; ARO = 'sci.animals.animals-around-us.L1'
NEED = 'sci.basic-needs.basic-needs.L1'; FES = 'sci.community.festivals-around-me.L1'; CAR = 'sci.environment.caring.L1'

def put(slug, body, *locs, bg=None):
    D[slug] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
    LOCS[slug] = [(u, l) for u, ls in locs for l in ls.split(';')]
def shadow(cx=400, cy=530, rx=230): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .09}" fill="#000" opacity=".15"/>'
def dots(pts, r, f): return ''.join(dot(x, y, r, f) for x, y in pts)
NIGHT, MOON = '#2a3160', '#f6ecc0'

# ---- signs of life
put('toycar', shadow() + R(120, 330, 560, 120, RED, 30) + P('M240,330 L300,220 L500,220 L570,330Z', RED) + P('M270,325 L315,240 L395,240 L395,325Z', SKY)
    + P('M415,325 L415,240 L488,240 L540,325Z', SKY) + R(660, 360, 40, 30, YEL, 8) + R(100, 360, 30, 30, ORG, 8)
    + circ(240, 455, 62, '#2f3350') + circ(240, 455, 26, STEEL) + circ(560, 455, 62, '#2f3350') + circ(560, 455, 26, STEEL), (SOL, 'g1/0/0'))
put('cloud', cloud(400, 300, 2.6, '#f4f7fa'), (SOL, 'g1/0/1'), bg=SKY)
put('phone', R(270, 70, 260, 460, '#2f3350', 40) + R(292, 120, 216, 340, '#bfe3f5', 10) + circ(400, 495, 18, STEEL) + R(370, 92, 60, 10, STEEL, 5)
    + circ(400, 290, 55, BLUE) + R(375, 255, 50, 70, WHITE, 25) + Q('M360,320 Q400,370 440,320', 6) + Q('M215,230 Q190,290 215,350', 6, BLUE) + Q('M585,230 Q610,290 585,350', 6, BLUE),
    (SOL, 'g1/0/2'))
put('robovac', shadow(400, 480, 280) + el(400, 360, 270, 130, '#5a5f72') + el(400, 330, 270, 130, '#dfe4ee') + el(400, 330, 200, 90, '#c9ced8')
    + circ(400, 330, 40, GREEN) + circ(400, 330, 14, WHITE) + P('M150,300 Q170,215 260,200', 'none', 'style="stroke-width:12"') + Q('M560,200 Q640,215 655,300', 8, '#8f8f98'), (SOL, 'g1/0/3'))
def fan():
    b = L(400, 40, 400, 190, 14, '#8f8f98') + R(355, 180, 90, 60, STEEL, 20) + R(330, 235, 140, 34, '#8f8f98', 14)
    for rot in (-8, 8):
        b += el(400 + (-200 if rot < 0 else 200), 255, 150, 26, '#e0c49a' if rot < 0 else '#d2b383', rot)
    return b + circ(400, 252, 24, YEL)
put('fan', fan(), (SOL, 'g1/0/4'), (CON, 'g1/0/0'))
put('fan_air', g(fan(), 0, -40) + ''.join(Q(f'M{x},{y} q40,-18 80,0 t80,0', 7, BLUE) for x, y in ((180, 380), (340, 430), (180, 490), (500, 380), (500, 490))), (AIR, 'g1/0/4'))
put('moong', shadow() + ''.join(el(x, y, 78, 56, '#6fa43f', r) + Q(f'M{x-38},{y} Q{x},{y+12} {x+38},{y}', 4, '#e8f2c0') + el(x - 30, y - 18, 22, 9, '#9ccb62', r - 30)
    for x, y, r in ((270, 330, -20), (470, 250, 25), (540, 400, -5), (330, 470, 15), (640, 240, 40)) if x < 700), (SOL, 'g1/0/5'))
def potato():
    b = ''.join(P(f'M{x},{y} q{dx},-90 {dx*2},-170', 'none', 'style="stroke-width:12;stroke:#7a5230"') + Q(f'M{x},{y} q{dx},-90 {dx*2},-170', 6, '#9ccb62') for x, y, dx in ((330, 290, -25), (470, 270, 45)))
    b += ''.join(el(x, y, 26, 18, '#9ccb62', r) for x, y, r in ((300, 120, -40), (390, 90, 30), (545, 110, 25))) 
    b += P('M180,380 Q170,280 300,270 Q420,230 560,270 Q650,310 630,390 Q600,480 450,490 Q250,510 180,380Z', '#c79a62')
    return b + dots([(300, 360), (420, 330), (540, 400), (380, 440)], 9, '#7a5230')
put('potato', shadow(400, 520, 260) + potato(), (SOL, 'g1/0/6'))
put('curd', shadow(400, 500, 260) + P('M130,300 L670,300 Q650,470 540,500 L260,500 Q150,470 130,300Z', STEEL) + el(400, 300, 270, 60, '#e6e9ee') + el(400, 296, 240, 46, '#fffdf5')
    + Q('M300,296 Q400,270 500,296', 5, '#e8dcc0') + P('M560,260 L680,200 L700,225 L590,285Z', STEEL) + dots([(350, 290), (450, 300)], 4, '#e8dcc0'), (SOL, 'g1/0/7'))
put('coconut_husk', shadow() + el(400, 300, 190, 215, '#a1703d') + ''.join(Q(f'M{400+dx},{110 + abs(dx) * .1} Q{400+dx*1.1},300 {400+dx*.8},{500 - abs(dx)*.2}', 4, '#6b4226') for dx in range(-150, 151, 38))
    + el(400, 300, 190, 215, 'none') + circ(400, 380, 24, '#6b4226') + circ(350, 345, 8, '#4d2f18') + circ(450, 345, 8, '#4d2f18') + P('M390,100 q-40,-30 -80,-10 q40,10 80,40Z', '#c79a62'), (SOL, 'g1/0/9'))
SHIRT = P('M250,90 L330,70 Q400,130 470,70 L550,90 L690,200 L610,260 L560,225 L560,520 L240,520 L240,225 L190,260 L110,200Z', WHITE)
put('shirt', SHIRT + Q('M330,70 Q400,140 470,70', 5) + L(400, 130, 400, 520, 4) + ''.join(circ(400, y, 9, '#c9ced8') for y in (190, 270, 350, 430)), (SOL, 'g1/0/10'))
put('shirt_blue', P('M250,90 L330,70 Q400,130 470,70 L550,90 L690,200 L610,260 L560,225 L560,520 L240,520 L240,225 L190,260 L110,200Z', BLUE) + Q('M330,70 Q400,140 470,70', 5)
    + ''.join(L(x, 140, x, 520, 3, '#8cc8ef') for x in (290, 340, 460, 510)), (NEED, 'g1/0/3'))

# ---- consciousness / perception
def bulb():
    b = ''.join(L(400 + 190 * math.cos(a), 260 + 190 * math.sin(a), 400 + 250 * math.cos(a), 260 + 250 * math.sin(a), 9, ORG) for a in [math.radians(k * 30) for k in range(12)])
    return L(400, 0, 400, 100, 8) + b + P('M400,120 C290,120 250,230 320,300 C350,330 350,360 350,380 L450,380 C450,360 450,330 480,300 C550,230 510,120 400,120Z', '#fff2a6') \
        + R(345, 380, 110, 70, STEEL, 12) + L(345, 400, 455, 400, 4) + L(350, 425, 450, 425, 4) + Q('M370,260 L400,320 L430,260', 5, ORG)
put('bulb', bulb(), (CON, 'g1/0/11'))
def cooker():
    b = P('M180,250 L620,250 L600,500 Q400,540 200,500Z', STEEL) + P('M160,215 Q400,150 640,215 L630,255 L170,255Z', '#e6e9ee') + R(375, 150, 50, 28, ORG, 8) + R(395, 120, 10, 36, INK, 3)
    b += R(80, 280, 100, 34, INK, 14) + R(620, 280, 100, 34, INK, 14) + Q('M240,320 L240,440', 10, '#fff', 'opacity=".6"')
    return b + ''.join(Q(f'M{x},{y} q-28,-30 0,-60 q28,-30 0,-60', 7, '#c9ced8') for x, y in ((380, 110), (420, 80)))
put('cooker', cooker(), (PER, 'g1/0/4'), (CON, 'g2/0/4'))
put('lemon', el(280, 330, 150, 105, '#f6dd4a', -15) + P('M110,300 q-30,-20 -10,-40 q30,10 10,40Z', '#f6dd4a')
    + circ(560, 330, 120, '#f6dd4a') + circ(560, 330, 92, '#fff6b0') + ''.join(L(560, 330, 560 + 90 * math.cos(math.radians(k * 45)), 330 + 90 * math.sin(math.radians(k * 45)), 4, '#f6dd4a') for k in range(8))
    + circ(560, 330, 14, '#f6dd4a') + P('M280,230 q50,-80 110,-60 q-30,50 -110,60Z', GREEN), (CON, 'g2/0/7'))
put('balloon', P('M400,60 C260,60 220,200 270,300 C300,370 370,420 400,430 C430,420 500,370 530,300 C580,200 540,60 400,60Z', RED) + P('M390,430 L360,470 L440,470 L410,430Z', RED)
    + Q('M400,470 Q370,510 410,540 Q440,570 400,590', 5) + el(330, 160, 30, 50, '#f48a76', 25), (PER, 'g1/0/0;g1/0/1'), bg=SKY)
def clothesline():
    b = R(40, 200, 22, 380, '#a9794a', 4) + R(738, 200, 22, 380, '#a9794a', 4) + Q('M50,215 Q400,300 750,215', 6)
    b += P('M180,250 L360,275 Q380,330 350,420 Q300,460 230,420 Q190,400 170,340Z', PINK) + P('M470,278 Q560,270 640,245 L660,420 Q600,470 520,440 Q470,420 470,278Z', YEL)
    b += ''.join(R(x, y, 16, 34, RED, 4) for x, y in ((170, 248), (355, 265), (470, 270), (630, 240)))
    return b + ''.join(Q(f'M{x},{y} q40,-20 80,0', 7, BLUE) for x, y in ((640, 330), (660, 400), (700, 470)))
put('clothesline', clothesline(), (PER, 'g1/0/3'), bg='#e6f4fb')
put('rain_night', cloud(400, 190, 2.4, '#8f93a8') + ''.join(drop(120 + i * 70 + (i % 2) * 30, 380 + (i % 3) * 60, .7) for i in range(9)) + circ(660, 90, 45, MOON) + circ(685, 78, 40, NIGHT)
    + dots([(100, 70), (210, 40), (560, 40), (720, 200)], 6, '#fff6c0'), (PER, 'g1/0/8'), bg=NIGHT)
def wet_road():
    b = P('M300,0 L500,0 L800,600 L0,600Z', '#6b6f80')
    b += ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff6e0"/>' for x, y, w, h in ((392, 40, 16, 50), (388, 150, 24, 80), (380, 320, 40, 130)))
    b += el(220, 470, 130, 38, '#8cc8ef') + el(570, 400, 100, 28, '#8cc8ef') + el(430, 250, 50, 12, '#8cc8ef')
    return b + ''.join(Q(f'M{x},{y} q{w},-14 {w*2},0', 4, WHITE) for x, y, w in ((170, 462, 40), (530, 394, 30))) + ''.join(drop(x, y, .45) for x, y in ((120, 120), (700, 150), (650, 300), (90, 330)))
put('wet_road', wet_road(), (PER, 'g1/0/9;g2/0/6'), bg=SKY)
put('bottle', shadow(400, 560, 150) + P('M340,90 L460,90 L460,160 Q560,230 560,330 L560,540 Q560,560 520,560 L280,560 Q240,560 240,540 L240,330 Q240,230 340,160Z', '#dff1fa')
    + R(340, 50, 120, 48, BLUE, 8) + Q('M290,330 q30,-30 60,0 t60,0 t60,0', 6, '#8cc8ef') + Q('M290,420 q30,-30 60,0 t60,0 t60,0', 6, '#8cc8ef') + Q('M290,500 q30,-30 60,0 t60,0', 6, '#8cc8ef')
    + Q('M280,250 Q270,320 275,400', 7, WHITE), (PER, 'g1/0/10'))
def vada(cx, cy, r=62): return circ(cx, cy, r, '#c47a2c') + circ(cx, cy, r * .3, '#e9c07a') + Q(f'M{cx-r*.7},{cy-r*.4} Q{cx-r*.3},{cy-r*.8} {cx+r*.2},{cy-r*.7}', 5, '#e0a65a')
put('vada_pan', shadow(400, 530, 330) + P('M80,330 L720,330 Q700,500 560,520 L240,520 Q100,500 80,330Z', '#4a4f66') + el(400, 330, 320, 70, '#2f3350') + el(400, 335, 290, 54, '#e0a030')
    + vada(290, 330, 50) + vada(430, 345, 55) + vada(540, 322, 48) + R(700, 300, 90, 28, '#4a4f66', 12) + dots([(350, 320), (480, 330), (240, 335)], 8, '#fff2a6')
    + ''.join(Q(f'M{x},{y} q-25,-30 0,-60 q25,-30 0,-60', 7, '#c9ced8') for x, y in ((300, 240), (450, 220), (560, 235))), (PER, 'g1/0/14'))
def elephant(cx, cy, s=1, calf=False):
    c = '#8f93a8'; b = ''
    for dx in (-85, -50, 55, 90): b += R(dx - 22, 70, 46, 130, c, 18) 
    b += el(0, 0, 150, 100, c) 
    # head right with trunk
    b += circ(145, -70, 75, c) + P('M190,-50 Q250,-30 245,40 Q240,110 285,135 Q300,160 262,150 Q205,120 205,40 Q200,10 175,-15Z', c)
    b += el(105, -85, 50, 70, '#a9adc0', -20) + dot(180, -90, 7) + P('M205,-5 Q235,25 250,10', 'none', 'style="stroke-width:3"')
    b += P('M200,-5 L255,35 L215,5Z', WHITE)
    b += Q('M-145,-30 Q-185,10 -170,80', 10, INK) + Q('M-145,-30 Q-185,10 -170,80', 5, c) + circ(-170, 84, 10, INK)
    if calf: b += P('M95,-135 q20,-30 50,-15 q-20,25 -50,15Z', '#4d4f5c')
    return g(b, cx, cy, s)
put('elephant_baby', shadow(400, 545, 220) + elephant(390, 330, 1.05, True), (BAB, 'g1/0/3'))
put('elephant_mother', shadow(400, 520, 330) + elephant(300, 270, 1.3) + elephant(560, 400, .55, True), (BAB, 'g2/0/8'))
put('elephant_pocket', P('M170,190 L630,190 L630,540 Q400,590 170,540Z', '#3f5a9a') + P('M170,190 L630,190 L630,260 Q400,310 170,260Z', '#2f4a8a') + Q('M200,230 Q400,290 600,230', 5, '#8cb0e6', 'stroke-dasharray="14 10"')
    + g(elephant(0, 0, 1), 400, 140, .5) + L(170, 190, 630, 190, 5), (PER, 'g2/0/5'))

# ---- air unit
def stone():
    return shadow(400, 480, 260) + P('M130,420 Q110,320 210,250 Q300,170 440,200 Q580,215 650,320 Q690,420 590,460 Q400,500 200,470Q150,460 130,420Z', '#8f8f98') \
        + Q('M260,300 Q310,260 380,270', 6, '#b9bdc8') + dots([(480, 340), (540, 400), (320, 420)], 7, '#6e6e78')
put('stone', stone(), (AIR, 'g1/0/0'))
put('tumbler_water', shadow() + tumbler(400, 310, 130, 380, True) + Q('M330,170 L330,300', 10, WHITE, 'opacity=".6"'), (AIR, 'g1/0/1'), (NEED, 'g1/1/2;g2/0/5'))
put('pillow', shadow(400, 500, 300) + P('M100,330 Q80,200 220,170 Q400,130 580,170 Q720,200 700,330 Q720,450 580,480 Q400,520 220,480 Q70,450 100,330Z', '#bfe3f5')
    + Q('M170,230 Q150,330 190,430', 5, '#8cc8ef') + Q('M630,230 Q650,330 610,430', 5, '#8cc8ef') + Q('M300,300 Q400,270 500,300', 5, '#8cc8ef') + Q('M300,370 Q400,340 500,370', 5, '#8cc8ef'), (AIR, 'g1/0/2'))
def idli(cx, cy): return P(f'M{cx-80},{cy} Q{cx-80},{cy-80} {cx},{cy-85} Q{cx+80},{cy-80} {cx+80},{cy} Q{cx},{cy+30} {cx-80},{cy}Z', '#fffdf5') + Q(f'M{cx-50},{cy-45} Q{cx-20},{cy-70} {cx+10},{cy-65}', 5, '#e8dcc0')
put('idli', shadow(400, 520, 330) + el(400, 400, 330, 120, '#e6e9ee') + el(400, 395, 270, 90, '#f6f8fa') + idli(300, 400) + idli(500, 420) + idli(400, 350)
    + el(560, 470, 50, 18, '#e8903b') , (AIR, 'g1/0/3'))
put('breeze', ''.join(Q(f'M{x},{y} q60,-40 120,0 t120,0 t100,0', 9, BLUE) for x, y in ((60, 160), (140, 270), (40, 380), (180, 480)))
    + ''.join(g(P('M0,0 Q30,-50 80,-30 Q50,20 0,0Z', c) + L(0, 0, 70, -25, 3), x, y, 1, r) for x, y, c, r in ((560, 170, GREEN, -10), (620, 330, YEL, 20), (500, 440, ORG, 40))), (AIR, 'g1/0/5'), (NEED, 'g1/0/0;g2/0/1'))
put('rainbow', '<rect width="800" height="600" fill="#bfe3f5"/>' + ''.join(f'<path d="M{70+i*30},520 A{330-i*30},{330-i*30} 0 0 1 {730-i*30},520" fill="none" stroke="{c}" stroke-width="32"/>' for i, c in enumerate((RED, ORG, YEL, GREEN, BLUE, '#5a4fb0')))
    + cloud(130, 480, 1.1) + cloud(670, 490, 1.1) + grass(530), (AIR, 'g1/0/8'))
put('star', '<rect width="800" height="600" fill="#2a3160"/>' + dots([(100, 90), (200, 480), (680, 110), (700, 500), (540, 540), (140, 290), (620, 300)], 6, '#fff6c0')
    + poly([(400 + r * math.cos(math.radians(-90 + 36 * k)), 300 + r * math.sin(math.radians(-90 + 36 * k))) for k, r in enumerate([200, 80] * 5)], YEL), (AIR, 'g1/0/11'))

# ---- animals
def duckling(cx, cy, s=1):
    return g(L(-30, 60, -34, 100, 8, ORG) + L(30, 60, 34, 100, 8, ORG) + P('M-34,100 l-30,8 M34,100 l30,8', 'none') + el(0, 20, 110, 80, '#f8dc4a') + P('M-100,0 q-30,-30 -10,-60 q20,20 10,60Z', '#f8dc4a')
        + circ(70, -70, 62, '#f8dc4a') + P('M120,-65 Q180,-70 170,-45 Q160,-30 120,-40Z', ORG) + dot(88, -85, 8) + el(0, 30, 60, 35, '#f1c52f', -10), cx, cy, s)
put('duckling', shadow(400, 530, 200) + duckling(400, 330, 1.7), (BAB, 'g1/0/7'))
def dog(cx, cy, s=1):
    c = '#c58b4e'
    return g(''.join(R(x - 18, 40, 36, 100, c, 14) for x in (-100, -55, 60, 105)) + el(0, 0, 150, 80, c) + P('M140,-20 Q170,-50 160,-90 L190,-90 Q205,-40 175,-15Z', c)
        + circ(190, -70, 78, c) + P('M215,-55 Q300,-60 295,-15 Q285,20 215,10Z', '#e8c597') + circ(292, -35, 14, INK) + P('M135,-110 Q100,-150 100,-60 Q120,-40 145,-70Z', '#8a5a2a') + dot(200, -95, 9) + P('M-150,-10 Q-210,-60 -190,-110 Q-160,-90 -135,-40Z', c)
        + Q('M240,5 Q255,45 235,60', 5, '#e87a8a'), cx, cy, s)
put('puppy', shadow(400, 530, 260) + dog(380, 330, 1.2), (BAB, 'g1/0/1'))
def calf(cx, cy, s=1):
    c = '#f2e3c4'
    return g(''.join(R(x - 14, 40, 28, 130, '#c9a06a', 10) for x in (-115, -75, 75, 115)) + el(0, 0, 150, 75, c) + el(-40, -10, 50, 35, '#a9794a', -10) + el(60, 20, 40, 28, '#a9794a', 20)
        + P('M135,-30 Q170,-40 180,-90 L225,-70 Q215,-20 175,0Z', c) + circ(215, -50, 58, c) + P('M235,-45 Q300,-40 295,0 Q285,30 225,20Z', '#f4b6a8') + dot(292, -10, 7) + dot(262, -5, 5)
        + dot(215, -85, 8) + P('M190,-100 q-25,-50 -45,-25 q10,30 40,35Z', '#a9794a') + P('M245,-100 q10,-40 35,-30 q-5,30 -30,40Z', '#d9c9a3') + Q('M-148,-10 Q-190,40 -170,110', 7, '#a9794a'), cx, cy, s)
put('calf', shadow(400, 530, 260) + calf(360, 320, 1.1), (BAB, 'g1/0/2'))
put('tadpole', '<rect width="800" height="600" fill="#bfe3f5"/>' + '<rect y="470" width="800" height="130" fill="#8cc8ef"/>' + circ(300, 300, 95, '#4d5a3a')
    + P('M390,280 Q520,190 700,290 Q540,370 390,330Z', '#6b7a4a') + dot(270, 260, 14, WHITE) + dot(274, 260, 7) + dot(335, 270, 14, WHITE) + dot(338, 270, 7)
    + ''.join(circ(x, y, r, '#eaf7ff') for x, y, r in ((140, 160, 22), (90, 220, 14), (180, 90, 10))), (BAB, 'g1/0/8'))
def caterp(cx, cy, s=1):
    b = ''.join(circ(cx - 150 * s + i * 52 * s, cy + (8 if i % 2 else 0) * s, 52 * s, '#7bbf4e') + L(cx - 150 * s + i * 52 * s, cy - 30 * s, cx - 150 * s + i * 52 * s, cy + 40 * s, 3, '#5a9a3a') for i in range(6))
    return b + circ(cx + 160 * s, cy - 10 * s, 56 * s, '#e8743b') + dot(cx + 180 * s, cy - 25 * s, 9 * s) + Q(f'M{cx+170*s},{cy+15*s} q15,12 30,0', 5)
put('caterpillar', el(400, 440, 340, 85, '#5fae4a') + L(80, 440, 720, 440, 5) + caterp(400, 330, 1.05), (BAB, 'g1/0/9'))
put('maggot', shadow(400, 520, 260) + P('M110,420 Q100,330 210,320 Q330,310 450,300 Q600,290 690,330 Q720,400 650,430 Q500,460 300,470 Q150,480 110,420Z', '#f4efe0')
    + ''.join(Q(f'M{x},{y1} Q{x+20},{y1+55} {x},{y1+105}', 4, '#cfc6a8') for x, y1 in ((200, 340), (280, 335), (360, 330), (440, 320), (520, 320), (600, 325))) + dot(660, 355, 8), (BAB, 'g1/0/10'))
put('silkworm', leaf(400, 430, 330, 70, 0) + ''.join(circ(190 + i * 50, 300 + (i % 2) * 6, 48, '#f6f1e2') for i in range(7)) + circ(560, 290, 48, '#f6f1e2') + dot(580, 275, 8)
    + ''.join(L(150 + i * 50, 340, 150 + i * 50, 372, 6) for i in range(7)) + Q('M600,300 q16,12 30,0', 5), (BAB, 'g1/0/11'))
def pigeon(cx, cy, s=1, chick=False):
    c = '#f2d86a' if chick else '#8f93a8'
    b = L(-20, 100, -20, 160, 8, '#d95a6b') + L(35, 100, 35, 160, 8, '#d95a6b') + P('M-130,-20 Q-230,10 -270,70 Q-150,60 -80,40Z', '#6b6f80' if not chick else '#f2d86a')
    b += el(0, 20, 140, 90, c) + el(-20, 20, 80, 50, '#a9adc0' if not chick else '#fbe98c', -15) + circ(110, -60, 58, c)
    b += P('M160,-65 L215,-50 L160,-40Z', '#e0c49a' if not chick else ORG) + dot(125, -75, 9) + circ(125, -75, 14, 'none')
    if not chick: b += el(90, -15, 45, 22, '#59a77a', -20)
    return g(b, cx, cy, s)
put('pigeon', shadow(400, 550, 240) + pigeon(400, 330, 1.45), (ARO, 'g2/0/3'))
put('pigeon_chick', shadow(400, 530, 200) + g(pigeon(0, 0, 1, True), 400, 340, 1.2), (BAB, 'g1/0/12'))
put('beetle_dead', shadow(400, 520, 240) + ''.join(Q(f'M{400+sx*80},{y} q{sx*70},-30 {sx*50},-90', 8, INK) for sx in (-1, 1) for y in (340, 400, 460))
    + el(400, 400, 130, 150, '#3b2f2f') + el(400, 400, 92, 108, '#5a4036') + L(400, 300, 400, 500, 4) + circ(400, 255, 50, '#3b2f2f') + L(360, 215, 320, 160, 6) + L(440, 215, 480, 160, 6), (ARO, 'g1/1/12'))

# ---- basic needs
put('water_drop', '<rect y="400" width="800" height="200" fill="#8cc8ef"/>' + Q('M0,430 q50,-25 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0', 6, WHITE) + P('M400,60 C470,190 560,270 560,370 A160,160 0 0 1 240,370 C240,270 330,190 400,60Z', BLUE)
    + Q('M310,380 Q315,440 360,470', 12, WHITE, 'opacity=".6"'), (NEED, 'g1/0/1'))
put('thali', shadow(400, 530, 330) + el(400, 330, 340, 230, '#d5dbe2') + el(400, 330, 290, 190, '#eef2f6') + el(310, 300, 110, 80, WHITE) + el(310, 290, 90, 60, '#fffdf5')
    + circ(520, 250, 60, '#e0b050') + circ(520, 250, 40, '#c98a2a') + circ(540, 400, 55, '#f6c744') + circ(540, 400, 38, '#e8a22a') + circ(270, 410, 40, '#8cc86a') + circ(380, 430, 30, '#e8743b')
    + dots([(290, 280), (330, 300), (310, 320)], 6, '#e8dcc0'), (NEED, 'g1/0/2'))
def house(roof=RED):
    return grass(500) + R(180, 270, 440, 240, '#f4d9a8', 6) + P('M130,285 L400,100 L670,285Z', roof) + R(335, 360, 130, 150, '#a9794a', 8) + circ(447, 440, 7, YEL) + R(220, 320, 80, 80, SKY, 4) + R(500, 320, 80, 80, SKY, 4) + L(260, 320, 260, 400, 5) + L(540, 320, 540, 400, 5)
put('house', house(), (NEED, 'g1/0/4'), bg='#bfe3f5')
put('matka', shadow(400, 560, 230) + P('M300,130 L500,130 L480,190 Q690,260 660,400 Q630,540 400,545 Q170,540 140,400 Q110,260 320,190Z', '#d9693a') + el(400, 130, 100, 22, '#e07c4b') + P('M300,100 Q400,50 500,100 L500,130 L300,130Z', '#c85a2d')
    + Q('M180,330 Q400,380 620,330', 6, '#8b3a1a') + Q('M200,420 Q400,470 600,420', 6, '#8b3a1a') + circ(400, 70, 24, '#c85a2d'), (NEED, 'g1/1/3'))
put('raincoat', P('M260,60 Q400,10 540,60 L600,180 L720,420 L620,450 L590,330 L590,540 L210,540 L210,330 L180,450 L80,420 L200,180Z', YEL) + P('M260,60 Q400,170 540,60 Q500,10 400,10 Q300,10 260,60Z', '#e8a22a')
    + L(400, 140, 400, 540, 5) + ''.join(circ(400 + dx, y, 10, ORG) for dx in (-26, 26) for y in (230, 330, 430)) + ''.join(drop(x, y, .6) for x, y in ((60, 130), (730, 160), (90, 280), (720, 300))), (NEED, 'g1/1/6'), bg='#d8edf8')
put('roof', P('M70,340 L400,110 L730,340Z', '#c85a2d') + ''.join(Q(f'M{x1},{y1} L{x2},{y2}', 4, '#8b3a1a') for x1, y1, x2, y2 in ((150, 295, 400, 110), (230, 335, 400, 110), (400, 340, 400, 110), (570, 335, 400, 110), (650, 295, 400, 110)))
    + ''.join(Q(f'M{x},{y} L{x+int(w)},{y}', 4, '#8b3a1a') for x, y, w in ((190, 270, 420), (140, 305, 520))) + R(100, 340, 600, 36, '#a9794a', 5) + sun(640, 80, 38, 10) + ''.join(drop(x, y, .55) for x, y in ((120, 130), (160, 220), (80, 60), (700, 440)))
    + R(140, 376, 520, 130, '#f4d9a8', 4), (NEED, 'g1/1/8'), bg='#d8edf8')
def nest():
    b = R(60, 400, 680, 120, '#c9ced8', 10) + L(60, 440, 740, 440, 3, '#8f8f98')
    b += P('M180,390 Q180,300 400,300 Q620,300 620,390 Q400,450 180,390Z', '#a9794a') + ''.join(Q(f'M{200+k*35},{390-abs(k-6)*2} l{30-(k%3)*10},-60', 6, '#7a5230') for k in range(11))
    return b + el(330, 330, 38, 50, WHITE, 15) + el(420, 320, 38, 50, WHITE, -10) + el(500, 335, 38, 50, WHITE, 20)
put('pigeon_nest', nest() + P('M180,390 Q400,455 620,390 L610,420 Q400,490 190,420Z', '#8b6335'), (NEED, 'g1/1/9'), bg='#d8edf8')
put('rain_cloud', cloud(400, 190, 2.5, '#c9ced8') + ''.join(drop(120 + i * 75 + (i % 2) * 35, 350 + (i % 3) * 70, .8) for i in range(9)), (NEED, 'g2/0/0'), bg='#d8edf8')
put('hot_sun', sun(400, 280, 120, 16) + grass(500), (NEED, 'g2/0/2'), bg='#fff2a6')
put('cold_night', circ(400, 280, 140, MOON) + circ(470, 250, 125, NIGHT) + ''.join(poly([(x + r * math.cos(math.radians(-90 + 36 * k)), y + r * math.sin(math.radians(-90 + 36 * k))) for k, r in enumerate([s, s * .45] * 5)], '#fff6c0') for x, y, s in ((140, 120, 26), (640, 120, 20), (180, 470, 20), (620, 480, 26), (700, 300, 16)))
    + ''.join(Q(f'M{x},{y} l20,-20 M{x},{y} l-20,-20 M{x},{y} l0,28', 5, '#bfe3f5') for x, y in ((260, 150), (340, 500))), (NEED, 'g2/0/3'), bg=NIGHT)
def mosq(cx, cy, s=1):
    b = ''.join(Q(f'M{x1},{y1} q{dx},{dy} {dx*1.6},{dy*2.4}', 5) for x1, y1, dx, dy in ((-30, 40, -30, 40), (0, 45, 5, 60), (30, 40, 30, 40)) if True)
    b += el(-70, -50, 90, 28, '#dfeffa', -35) + el(-20, -75, 90, 28, '#dfeffa', -10)
    b += el(0, 0, 80, 34, '#5a4a4a') + circ(90, -5, 28, '#3b2f2f') + L(115, 0, 210, 40, 7) + Q('M-80,0 L-120,10', 8) + dot(98, -12, 6, WHITE)
    b += ''.join(L(-60 + k * 30, -26, -60 + k * 30, 26, 4, WHITE) for k in range(4)) + L(95, -30, 130, -80, 5)
    return g(b, cx, cy, s)
put('mosquito', mosq(360, 250, 1.5), (NEED, 'g2/0/4'))
# ---- festivals
put('laddu_six', shadow(400, 520, 300) + el(400, 360, 330, 150, '#e6e9ee') + el(400, 350, 280, 118, '#f6f8fa') + circ(400, 330, 160, '#f2a52b')
    + ''.join(L(400, 330, 400 + 160 * math.cos(math.radians(60 * k + 30)), 330 + 160 * math.sin(math.radians(60 * k + 30)), 6) for k in range(6)) + dots([(350, 270), (450, 300), (330, 380), (470, 390), (400, 330)], 7, '#d9871b'), (FES, 'g2/1/0'))
put('pongal_pot', shadow(400, 545, 250) + P('M210,250 Q150,420 220,500 Q400,560 580,500 Q650,420 590,250Z', '#d98a3a') + el(400, 250, 190, 40, '#b8702a') + el(400, 235, 175, 52, WHITE)
    + ''.join(circ(x, y, r, WHITE) for x, y, r in ((270, 200, 40), (350, 170, 46), (440, 165, 50), (530, 195, 42), (400, 210, 40))) + P('M200,260 Q195,420 255,470', 'none', 'style="stroke:#fff;opacity:.5;stroke-width:12"') + Q('M180,330 Q400,380 620,330', 6, '#8b4a1a'),
    (FES, 'g2/1/2'))
put('torch_wall', P('M300,0 L800,0 L800,600 L300,600Z', '#dfe7ee') + P('M240,260 L780,60 L780,520Z', '#fff2a6', 'style="opacity:.8"') + R(60, 215, 180, 90, '#2f3350', 14) + R(200, 195, 70, 130, '#c9ced8', 10) + circ(250, 260, 44, '#fff2a6')
    + R(80, 235, 40, 50, ORG, 8) + L(300, 20, 300, 580, 5), (FES, 'g2/1/3'), bg='#3a3f66')
def pile(cx, cy, c, s=1): return g(P('M-110,0 Q-90,-90 0,-110 Q90,-90 110,0Z', c) + el(0, 0, 110, 20, c), cx, cy, s)
put('holi_powder', shadow(400, 530, 330) + pile(180, 450, '#e83a8a', 1) + pile(420, 470, '#f6c744', 1.1) + pile(630, 440, '#4aa3df', 1) + pile(300, 290, '#6fb94a', .9) + pile(530, 270, '#8a4ab0', .9)
    + ''.join(circ(x, y, 7, c) for x, y, c in ((120, 90, '#e83a8a'), (230, 130, '#f6c744'), (660, 100, '#4aa3df'), (560, 140, '#6fb94a'), (700, 200, '#8a4ab0'), (80, 220, '#f28c28'))), (FES, 'g2/1/8'))
def glass_w(cx, s=1):
    return g(P('M-60,-120 L60,-120 L48,120 L-48,120Z', '#cfe6f4') + P('M-56,-70 L56,-70 L46,115 L-46,115Z', '#fffdf5') + Q('M-36,-40 L-30,70', 7, '#e6e9ee'), cx, 330, s)
put('buttermilk', shadow(400, 465, 330) + glass_w(170, 1.3) + glass_w(400, 1.3) + glass_w(630, 1.3), (FES, 'g2/1/11'))
# ---- caring
put('toffee', P('M230,230 L120,150 Q70,160 60,220 Q50,290 100,300 L230,300Z', PINK) + P('M570,230 L680,150 Q730,160 740,220 Q750,290 700,300 L570,300Z', PINK) + el(400, 265, 190, 75, '#e8593b')
    + ''.join(Q(f'M{x},{y} q-30,25 0,50', 4, '#fff', 'opacity=".7"') for x, y in ((300, 235), (360, 230), (430, 230), (500, 235))) + Q('M230,235 L170,170 M570,235 L630,170', 4) + Q('M100,170 L190,215 M700,170 L610,215', 3), (CAR, 'g1/0/0'))
put('plastic_bag', shadow(400, 540, 260) + P('M270,60 Q250,200 300,260 L330,260 Q320,150 340,100Z', '#dff1fa') + P('M530,60 Q550,200 500,260 L470,260 Q480,150 460,100Z', '#dff1fa') + P('M230,250 Q400,290 570,250 Q620,400 580,540 Q400,560 220,540 Q180,400 230,250Z', '#e6f4fb')
    + Q('M290,330 Q330,420 300,500', 4, '#a9d3ea') + Q('M520,320 Q480,410 510,490', 4, '#a9d3ea') + Q('M400,300 Q420,400 380,520', 4, '#a9d3ea') + Q('M270,60 Q250,200 300,260', 5) + Q('M530,60 Q550,200 500,260', 5), (CAR, 'g1/0/1'))
put('paper_cup', shadow(400, 545, 200) + P('M210,160 L590,160 L520,520 Q400,550 280,520Z', WHITE) + P('M200,140 L600,140 L595,185 L205,185Z', '#e6e9ee') + P('M246,330 L554,330 L534,440 L266,440Z', RED) + el(400, 385, 70, 40, 'none') + Q('M300,230 Q290,370 330,490', 8, '#e6e9ee'), (CAR, 'g1/0/2'))
put('dry_leaf', shadow(400, 520, 220) + el(400, 300, 280, 140, '#b8742a', -25) + Q('M200,420 L600,180', 6, '#7a4a1a') + ''.join(Q(f'M{x},{y} l{dx},{dy}', 4, '#7a4a1a') for x, y, dx, dy in ((280, 360, 30, -80), (350, 320, 30, 70), (400, 295, 25, -80), (460, 255, 20, 70), (520, 225, 25, -70)))
    + Q('M200,420 L150,470', 8, '#7a4a1a') + dots([(330, 270), (470, 350)], 12, '#e0a65a'), (CAR, 'g1/0/4'))
put('newspaper', P('M130,140 L640,90 L680,470 L610,500 L560,455 L500,520 L420,470 L330,510 L250,455 L150,480Z', '#efe9d8')
    + R(190, 170, 380, 46, '#3b3f55', 3, 'style="stroke-width:0"') + ''.join(L(190, y, 560 - (y % 3) * 40, y, 5, '#8f93a8') for y in range(250, 440, 26)) + R(190, 250, 90, 70, '#b9bdc8', 3, 'style="stroke-width:0"'), (CAR, 'g1/0/5'))
put('pebbles', shadow(400, 500, 330) + P('M110,420 Q100,330 190,320 Q280,320 310,390 Q320,470 200,480 Q120,480 110,420Z', '#9a9aa6') + P('M270,430 Q280,320 400,300 Q520,300 540,400 Q540,490 400,500 Q290,500 270,430Z', '#b4b4be')
    + P('M520,440 Q530,380 600,370 Q680,380 690,440 Q680,490 600,490 Q530,490 520,440Z', '#8a8a96') + Q('M320,360 Q370,330 430,340', 6, '#d0d0d8') + dots([(150, 400), (560, 430), (440, 430)], 7, '#6e6e78'), (CAR, 'g1/0/6'))
put('banana_peel', shadow(400, 520, 330) + P('M400,330 Q300,300 160,330 Q110,420 200,470 Q290,420 380,400Z', '#f1c93b') + P('M400,330 Q500,300 640,330 Q690,420 600,470 Q510,420 420,400Z', '#f1c93b') + P('M400,330 Q330,200 400,110 Q470,200 400,330Z', '#f1c93b') + R(385, 70, 30, 60, '#6b6b30', 8)
    + P('M200,470 Q300,440 380,400 Q300,380 170,420Z', '#fff2a6') + P('M600,470 Q500,440 420,400 Q500,380 630,420Z', '#fff2a6') + dots([(180, 380), (610, 380), (400, 220)], 6, '#7a5230'), (CAR, 'g1/0/7'))
put('steel_spoon', shadow(400, 500, 330) + P('M110,260 Q130,230 220,228 Q300,230 320,290 Q310,350 220,360 Q130,350 110,260Z', '#c9ced8') + P('M300,285 L700,265 Q715,290 700,315 L305,300Z', '#c9ced8') + el(215, 290, 80, 42, '#e6e9ee') + Q('M330,290 L690,282', 5, WHITE), (CAR, 'g1/0/8'))
put('coconut_shell', shadow(400, 520, 280) + P('M120,300 Q120,500 400,510 Q680,500 680,300Z', '#6b4226') + el(400, 300, 280, 70, '#8a5a30') + el(400, 300, 252, 52, '#fffdf5') + Q('M200,310 Q400,350 600,310', 5, '#e8dcc0') + ''.join(Q(f'M{x},{y} q10,40 0,80', 4, '#4d2f18') for x, y in ((220, 380), (300, 410), (400, 420), (500, 410), (580, 380))), (CAR, 'g1/0/9'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    open(os.path.join(sys.argv[1], 'locs.tsv'), 'w').write(''.join(f'{k}\t{u}\t{l}\n' for k, ls in LOCS.items() for u, l in ls))
    print(len(D), 'drawn')

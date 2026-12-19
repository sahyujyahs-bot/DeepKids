"""Card-front pictures for science L4 changes and chemistry units (fire, kitchen, reversible, acids, bonds, industry, earth, electro, reactions, formulas).
python3 app/build/drawings_py/card_h357.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

D = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN = (
    '#fff6e0', '#e8593b', '#4aa3df', '#6fb94a', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8',
    '#a9794a', '#ffffff', '#3f7d35', '#6b4226')
GOLD, TAN, MILK, WATER = '#e2a63b', '#e8cf9c', '#fbf6ea', '#9fd3ee'

def put(key, body): D[key] = wrap(body)
def P(d, f=WHITE, extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def R(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def L(x1, y1, x2, y2, w=4, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def Q(d, w=4, col=INK): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def table(y=470): return R(0, y, 800, 600 - y, '#d9b27c', 0) + L(0, y, 800, y, 4)
def flame(x, y, s=1, big=1):
    return g(P('M0,-70 C32,-35 34,-5 0,24 C-34,-5 -32,-35 0,-70Z', ORG) + P('M0,-36 C16,-16 16,0 0,16 C-16,0 -16,-16 0,-36Z', YEL), x, y, s)
def drop(x, y, s=1, f=BLUE): return g(P('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', f), x, y, s)
def steam(x, y, n=3, gap=40):
    return ''.join(Q(f'M{x+i*gap},{y} q-18,-25 0,-50 q18,-25 0,-50', 6, '#c9d3dc') for i in range(n))
def glass(x, y, w, h, liq=WATER, lev=0.8):
    t, b = w, w * .78
    top = y + h * (1 - lev)
    tw = b + (t - b) * (1 - lev)
    body = P(f'M{x-tw/2},{top} L{x+tw/2},{top} L{x+b/2},{y+h} L{x-b/2},{y+h} Z', liq)
    return body + P(f'M{x-t/2},{y} L{x+t/2},{y} L{x+b/2},{y+h} L{x-b/2},{y+h} Z', 'none') + L(x - t / 2 + 14, y + 20, x - b / 2 + 12, y + h - 22, 5, '#ffffffaa')
def bowl(x, y, w, h, f=WHITE): return P(f'M{x-w/2},{y} Q{x-w/2+10},{y+h} {x},{y+h} Q{x+w/2-10},{y+h} {x+w/2},{y} Z', f)
def pan(x, y, w=300, h=70, f='#6b6f7a'):
    return R(x + w / 2 - 10, y - 8, 190, 22, '#4a3a2a', 10) + P(f'M{x-w/2},{y-h/2} L{x+w/2},{y-h/2} L{x+w/2-30},{y+h/2} L{x-w/2+30},{y+h/2} Z', f)
def pan_with(x, y, liq, w=300, h=70):
    return pan(x, y, w, h) + el(x, y - h / 2 + 6, w / 2 - 6, 18, liq)
def tawa(x, y, r=190, f='#4a4d57'):
    return R(x + r - 20, y - 14, 170, 28, '#7a4a2a', 12) + el(x, y, r, r * .42, f) + el(x, y - 6, r - 18, r * .42 - 12, '#5b5f6b')
def spark(x, y, s=1, col=YEL): return g(P('M0,-26 L7,-7 L26,0 L7,7 L0,26 L-7,7 L-26,0 L-7,-7Z', col), x, y, s)
def bubble(x, y, r, f='#ffffffcc'): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:3"/>'
def bottle(x, y, w, h, f, cap, liq=None, lev=.7):
    b = ''
    if liq: b += P(f'M{x-w/2},{y+h*(1-lev)} L{x+w/2},{y+h*(1-lev)} L{x+w/2},{y+h-10} Q{x+w/2},{y+h} {x+w/2-10},{y+h} L{x-w/2+10},{y+h} Q{x-w/2},{y+h} {x-w/2},{y+h-10} Z', liq)
    b = P(f'M{x-w/2},{y+40} Q{x-w/2},{y+16} {x-w/5},{y+10} L{x-w/5},{y-30} L{x+w/5},{y-30} L{x+w/5},{y+10} Q{x+w/2},{y+16} {x+w/2},{y+40} L{x+w/2},{y+h-10} Q{x+w/2},{y+h} {x+w/2-10},{y+h} L{x-w/2+10},{y+h} Q{x-w/2},{y+h} {x-w/2},{y+h-10} Z', f) + (P(f'M{x-w/2+3},{y+h*(1-lev)} L{x+w/2-3},{y+h*(1-lev)} L{x+w/2-3},{y+h-8} Q{x+w/2-3},{y+h-3} {x+w/2-12},{y+h-3} L{x-w/2+12},{y+h-3} Q{x-w/2+3},{y+h-3} {x-w/2+3},{y+h-8} Z', liq, 'style="stroke:none"') if liq else '')
    return b + R(x - w / 5 - 4, y - 52, w * .4 + 8, 26, cap, 6)
def sack(x, y, w, h, f, lab, c='#1f2440'):
    return P(f'M{x-w/2},{y} Q{x-w/2-12},{y+h/2} {x-w/2+6},{y+h} L{x+w/2-6},{y+h} Q{x+w/2+12},{y+h/2} {x+w/2},{y} Z', f) + P(f'M{x-w/2},{y} L{x-w/2+14},{y-26} L{x+w/2-14},{y-26} L{x+w/2},{y} Z', f) + L(x - w / 2 + 6, y - 6, x + w / 2 - 6, y - 6, 3) + text(x, y + h * .6, lab, 't')

# ---------- fire ----------
put('candle', table(480) + R(350, 280, 100, 200, '#fff3c4', 10) + L(400, 280, 400, 250, 6) + flame(400, 225, 1.1)
    + P('M350,300 q-6,30 8,40 q10,-20 0,-40Z', '#fff3c4') + P('M445,310 q10,30 -4,60 q-12,-30 4,-60Z', '#fff3c4') + L(340, 480, 460, 480, 4))
put('diya_wax', table(470) + P('M210,330 Q240,465 400,465 Q560,465 590,330 Z', '#c8693a') + el(400, 330, 190, 36, '#ffe9a8') + el(380, 336, 100, 14, '#fff3c4') + L(400, 330, 400, 300, 6) + flame(400, 270, .9))
put('apple_brown', table(400) + el(400, 450, 250, 70, '#ffffff') + el(400, 440, 190, 44, '#e6ecf2')
    + P('M250,330 C250,230 320,220 400,250 C480,220 550,230 550,330 C550,420 480,450 400,430 C320,450 250,420 250,330Z', '#d8503a')
    + P('M285,340 C285,270 330,262 400,285 C470,262 515,270 515,340 C515,400 470,415 400,402 C330,415 285,400 285,340Z', '#d8a96a')
    + ''.join(dot(x, y, 5, '#6b4226') for x, y in ((340, 330), (390, 350), (440, 320), (470, 360))) + L(400, 250, 410, 205, 6))
put('boil_pan', table(500) + pan_with(400, 400, '#9fd3ee') + ''.join(bubble(x, y, r) for x, y, r in ((330, 370, 14), (400, 362, 18), (470, 372, 12), (370, 350, 9))) + steam(330, 300, 3, 70)
    + flame(340, 520, .6) + flame(400, 520, .6) + flame(460, 520, .6))
put('lpg_stove', R(150, 380, 500, 80, '#8f8f98', 10) + ''.join(el(x, 380, 70, 14, '#4a4d57') for x in (280, 520)) + pan_with(280, 330, '#9fd3ee', 240, 60)
    + ''.join(P(f'M{x},{y-30} C{x+14},{y-14} {x+14},{y} {x},{y+14} C{x-14},{y} {x-14},{y-14} {x},{y-30}Z', BLUE) for x, y in ((520, 370), (490, 372), (550, 372))) + el(520, 400, 90, 12, '#5a5d67') + R(300, 460, 200, 60, '#3a6fb0', 8) + text(400, 502, 'LPG', 't'))
put('wet_cloth', f'<rect width="800" height="600" fill="{SKY}"/>' + R(0, 480, 800, 120, '#8fc26a', 0) + L(120, 150, 120, 480, 10, '#7a4a2a') + L(680, 150, 680, 480, 10, '#7a4a2a') + Q('M120,170 Q400,230 680,170', 5)
    + P('M260,190 L540,190 L545,420 Q400,445 255,420 Z', '#e8836b') + ''.join(L(x, 195, x, 420, 3, '#f4b09c') for x in (320, 400, 480)) + drop(280, 460, .5) + drop(520, 470, .5)
    + circ(690, 70, 40, YEL) + ''.join(L(690 + 52 * math.cos(a * .7854), 70 + 52 * math.sin(a * .7854), 690 + 72 * math.cos(a * .7854), 70 + 72 * math.sin(a * .7854), 5, ORG) for a in range(8)))
put('sparkler', f'<rect width="800" height="600" fill="#2a2f55"/>' + L(400, 560, 400, 330, 8, '#b8bcc8') + L(400, 560, 400, 330, 3, '#8f8f98') + R(386, 270, 28, 70, '#5a5d67', 6)
    + ''.join(L(400 + 30 * math.cos(a), 270 + 30 * math.sin(a), 400 + 170 * math.cos(a), 270 + 170 * math.sin(a), 5, YEL if k % 2 else '#fff6e0') for k, a in enumerate(math.radians(x) for x in range(190, 360, 14)))
    + ''.join(spark(400 + 120 * math.cos(math.radians(a)), 270 + 120 * math.sin(math.radians(a)), .5, '#fff6e0') for a in range(200, 350, 30)))
put('ice_melt', table(440) + glass(400, 190, 220, 270, '#d8eef9', .35) + P('M330,300 L400,285 L440,330 L370,350Z', '#e4f6ff') + P('M410,330 L470,320 L480,365 L420,372Z', '#e4f6ff') + el(400, 478, 130, 22, '#bfe3f5') + drop(560, 455, .8))
put('heater_wire', R(120, 380, 560, 60, '#c9ced8', 12) + R(150, 250, 40, 140, '#c9ced8', 6) + R(610, 250, 40, 140, '#c9ced8', 6) + Q('M190,300 q20,-70 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0', 18, '#ff4a2a') + Q('M190,300 q20,-70 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0', 7, '#ffd36a') + ''.join(L(x, 170, x, 130, 6, ORG) for x in (260, 400, 540)))
put('torch_bulb', P('M400,60 C520,60 570,150 570,230 C570,310 500,330 470,390 L330,390 C300,330 230,310 230,230 C230,150 280,60 400,60Z', '#fffbe0') + R(335, 390, 130, 30, STEEL, 6) + R(345, 420, 110, 30, '#8f8f98', 6) + R(365, 450, 70, 30, '#4a4d57', 6)
    + Q('M360,380 L370,250 L400,160 L430,250 L440,380', 5) + Q('M370,250 q15,-40 30,0 q15,40 30,0', 8, ORG) + ''.join(L(400 + 190 * math.cos(math.radians(a)), 190 + 190 * math.sin(math.radians(a)), 400 + 230 * math.cos(math.radians(a)), 190 + 230 * math.sin(math.radians(a)), 6, YEL) for a in range(-60, 241, 30) if a not in (90, 60, 120)))
put('tea_sugar', table(470) + glass(380, 230, 210, 240, '#b8742f', .8) + R(342, 195, 40, 40, WHITE, 6) + R(392, 175, 36, 36, WHITE, 6, 'transform="rotate(14 410 193)"') + L(380, 250, 470, 200, 7, '#c9ced8') + el(380, 270, 70, 8, '#d9954a') + steam(400, 190, 1))
put('salt_water', table(450) + bowl(330, 250, 400, 190, '#ffffff') + el(330, 252, 190, 24, '#bfe3f5') + ''.join(dot(x, y, 4, '#fff') for x, y in ((350, 262), (380, 250), (300, 258), (410, 262))) + el(640, 440, 110, 26, WHITE) + P('M560,440 Q600,340 640,330 Q680,340 720,440Z', WHITE) + ''.join(dot(x, y, 4, '#bfe3f5') for x, y in ((610, 410), (650, 390), (690, 420))))

# ---------- kitchen and reversible ----------
put('dosa', table(500) + tawa(380, 330, 250) + el(380, 322, 205, 80, '#e0a24a') + el(380, 322, 205, 80, 'none') + ''.join(el(380 + 90 * math.cos(a), 322 + 34 * math.sin(a), 22, 9, '#b9701f') for a in (0.5, 1.8, 3.2, 4.4, 5.6)) + el(380, 322, 60, 24, '#efc070'))
put('popcorn', table(480) + el(260, 440, 40, 56, '#f6c744', 0) + P('M260,390 Q300,420 300,450 Q300,500 260,500 Q220,500 220,450 Q220,420 260,390Z', YEL)
    + ''.join(g(circ(0, 0, 30, '#fffdf2') + circ(-26, 12, 24, '#fffdf2') + circ(24, 16, 22, '#fffdf2') + circ(2, 22, 18, '#f6c744'), x, y, s, r) for x, y, s, r in ((520, 400, 1.2, 0), (640, 450, 1, 20), (580, 330, .9, -20), (470, 480, .8, 10), (690, 340, .8, 30))))
put('phulka', R(0, 470, 800, 130, '#4a4d57', 0) + L(0, 470, 800, 470, 4) + ''.join(flame(x, 520, .8) for x in (260, 400, 540)) + el(400, 320, 230, 170, '#e8b768') + el(400, 318, 170, 120, '#f4cf8a') + ''.join(el(400 + 120 * math.cos(a), 300 + 70 * math.sin(a), 30, 14, '#c8873d') for a in (.3, 2, 3.8, 5)))
put('ice_tray', R(120, 200, 560, 260, '#4aa3df', 18) + ''.join(R(150 + 130 * i, 235 + 100 * j, 105, 80, '#e4f6ff', 10) for i in range(4) for j in range(2)) + ''.join(L(165 + 130 * i, 250 + 100 * j, 190 + 130 * i, 245 + 100 * j, 5, WHITE) for i in range(4) for j in range(2)) + ''.join(spark(x, y, .6, '#bfe3f5') for x, y in ((90, 150), (710, 520), (720, 170))))
put('towel_line', f'<rect width="800" height="600" fill="{SKY}"/>' + L(60, 120, 60, 560, 10, '#7a4a2a') + L(740, 120, 740, 560, 10, '#7a4a2a') + Q('M60,140 Q400,190 740,140', 5)
    + P('M240,170 L560,170 L575,430 Q400,450 225,430 Z', '#4aa3df') + ''.join(L(235 + 8 * k, 400, 235 + 8 * k, 436 + 4 * (k % 3), 3, '#2d6f9f') for k in range(0, 40, 2)) + ''.join(L(x, 190, x, 400, 6, '#ffffff77') for x in (300, 400, 500)) + ''.join(R(x, 156, 14, 32, '#f6c744', 4) for x in (260, 520)) + drop(380, 480, .5))
put('sand_water', table(520) + P('M230,170 L570,170 L540,500 L260,500 Z', '#9aa1a8') + el(400, 170, 170, 24, '#d9c08a') + P('M240,230 L560,230 L545,490 L255,490 Z', '#b88f5a') + P('M262,420 L538,420 L545,490 L255,490 Z', '#d9b27c') + Q('M230,170 Q400,60 570,170', 7) + ''.join(dot(x, y, 4, '#8a6a3a') for x, y in ((320, 300), (420, 340), (470, 280), (360, 390))))
put('pins_sawdust', table(430) + P('M150,300 L650,300 L610,500 L190,500 Z', '#c8873d') + el(400, 300, 250, 30, '#e8cf9c') + ''.join(L(x, y, x + 40 * math.cos(a), y + 40 * math.sin(a), 6, '#8f8f98') for x, y, a in ((300, 290, .4), (380, 310, 2.2), (480, 296, 1.2), (540, 306, 3)))
    + ''.join(dot(x, 292, 6, '#e8593b') for x in (300, 478)) + P('M470,120 L470,80 Q470,40 530,40 Q590,40 590,80 L590,120 L560,120 L560,85 Q560,70 530,70 Q500,70 500,85 L500,120Z', RED) + R(470, 120, 30, 40, STEEL, 2) + R(560, 120, 30, 40, STEEL, 2))
put('phone_battery', R(240, 50, 320, 500, '#2a2f55', 40) + R(262, 90, 276, 420, '#cde6f7', 14) + R(320, 260, 160, 80, WHITE, 10) + R(480, 285, 14, 30, WHITE, 3) + R(328, 268, 28, 64, RED, 4) + Q('M300,170 l30,50 l-30,0 l30,50', 0) + circ(400, 535, 10, STEEL))
put('batter_tawa', table(500) + tawa(380, 330, 250) + el(380, 322, 130, 54, '#fbf6ea') + el(380, 322, 130, 54, 'none') + ''.join(bubble(x, y, 7) for x, y in ((340, 310), (400, 335), (430, 305))) + Q('M520,330 q50,-10 70,10', 8, '#fbf6ea'))
put('egg_boiled', table(480) + el(260, 340, 110, 140, '#f3e3c8') + el(520, 370, 140, 90, '#fffdf2') + el(520, 370, 70, 52, YEL) + L(150, 510, 650, 510, 0) + P('M200,300 Q260,230 330,300', 'none'))
put('toast', table(500) + P('M220,240 Q200,120 330,110 Q400,70 470,110 Q600,120 580,240 L580,440 Q580,470 550,470 L250,470 Q220,470 220,440Z', '#c8873d') + P('M255,250 Q250,160 340,150 Q400,120 460,150 Q550,160 545,250 L545,430 L255,430Z', '#9a5a1f') + ''.join(dot(x, y, 6, '#6b3a10') for x, y in ((330, 250), (450, 300), (380, 370), (500, 400), (300, 410))))
put('curd', table(470) + bowl(400, 270, 420, 200, WHITE) + el(400, 272, 200, 28, '#fbf6ea') + el(370, 268, 80, 9, WHITE) + L(540, 258, 600, 200, 8, '#c9ced8') + el(618, 190, 24, 12, '#c9ced8'))
put('matchstick', f'<rect width="800" height="600" fill="#eadfc8"/>' + L(220, 520, 560, 220, 22, '#d9b27c') + L(220, 520, 560, 220, 5, '#b88f5a') + circ(574, 206, 30, '#5a2a2a') + flame(592, 165, 1.0) + P('M150,520 q60,30 100,0 q-10,20 -60,30Z', '#4a4d57') + ''.join(dot(x, y, 9, '#7a7d87') for x, y in ((190, 540), (230, 545), (250, 525))))
put('rust_gate', f'<rect width="800" height="600" fill="#eadfc8"/>' + R(100, 100, 600, 28, '#c8693a', 6) + R(100, 500, 600, 28, '#c8693a', 6)
    + ''.join(R(x, 128, 26, 372, '#b8602a', 8) for x in range(130, 700, 90)) + ''.join(el(x, y, r, r * .6, '#7a3a14') for x, y, r in ((143, 250, 14), (232, 380, 16), (410, 220, 12), (501, 330, 18), (590, 430, 14), (320, 450, 14))) + ''.join(dot(x, y, 5, '#e08a3a') for x, y in ((150, 330), (330, 180), (600, 190))))
put('wheat_atta', f'<rect width="800" height="600" fill="#fff6e0"/>' + ''.join(L(x, 540, x + d, 200, 6, '#c9a54a') + ''.join(el(x + d + (-1) ** k * 14, 200 - 30 * (k // 2) + (k // 2) * 0, 12, 22, GOLD, (-1) ** k * 25) for k in range(8)) for x, d in ((110, -30), (190, 0), (270, 30)))
    + bowl(560, 340, 300, 160, WHITE) + P('M420,340 Q500,260 560,262 Q620,260 700,340Z', '#fbf3df'))
put('chana_root', f'<rect width="800" height="600" fill="#cfe7f5"/>' + R(0, 330, 800, 270, '#a9794a', 0) + L(0, 330, 800, 330, 4) + el(400, 300, 95, 70, '#c9a05a') + Q('M340,270 q14,-26 40,-28', 4) + Q('M420,380 q8,60 -6,100 q-8,30 8,70', 16, INK) + Q('M420,380 q8,60 -6,100 q-8,30 8,70', 10, WHITE) + Q('M418,470 q40,10 60,-8', 8, WHITE) + Q('M412,500 q-40,12 -56,36', 8, WHITE))
put('rice_dal_soak', table(500) + bowl(400, 230, 460, 240, WHITE) + el(400, 232, 215, 30, '#cfe9f5') + ''.join(el(300 + 30 * i + 10 * (j % 2), 230 + 6 * j, 13, 6, '#fffdf2', 20 * ((i + j) % 3 - 1)) for i in range(7) for j in range(2)) + ''.join(el(330 + 40 * i, 238, 10, 8, '#e8cf6a') for i in range(5)))
put('batter_smooth', table(500) + bowl(400, 230, 460, 240, WHITE) + el(400, 232, 215, 32, '#fbf6ea') + Q('M290,238 q30,10 60,0 t60,0 t60,0', 4, '#e5dcc5') + L(560, 200, 640, 120, 9, '#c9ced8') + el(650, 108, 26, 14, '#c9ced8'))
put('batter_risen', table(500) + P('M180,230 L620,230 L590,440 Q400,500 210,440Z', WHITE) + P('M200,240 Q210,150 300,160 Q340,110 410,150 Q470,110 520,160 Q600,150 600,240Z', '#fbf6ea') + ''.join(bubble(x, y, r) for x, y, r in ((300, 190, 14), (380, 170, 11), (450, 195, 16), (520, 180, 10), (350, 220, 9), (560, 215, 12))))
put('idli', table(480) + el(400, 430, 330, 80, WHITE) + ''.join(P(f'M{x-100},{y} Q{x-100},{y-90} {x},{y-95} Q{x+100},{y-90} {x+100},{y} Q{x},{y+30} {x-100},{y}Z', '#fffdf2') + Q(f'M{x-60},{y-30} q60,-30 120,0', 3, '#e5dcc5') for x, y in ((250, 430), (550, 430), (400, 350))) + steam(380, 220, 1))
put('milk_cold', table(470) + glass(400, 150, 240, 320, MILK, .75) + ''.join(g(''.join(L(0, 0, 30 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a)), 5, '#4aa3df') for a in range(0, 360, 60)), x, y, 1) for x, y in ((190, 180), (620, 150), (650, 380))))
put('milk_hot', table(500) + pan_with(400, 400, MILK) + steam(330, 340, 3, 70) + flame(340, 530, .6) + flame(400, 530, .6) + flame(460, 530, .6))
put('curds_whey', table(500) + pan_with(400, 400, '#efe6b0') + ''.join(el(x, y, 28, 14, WHITE, r) for x, y, r in ((330, 366, 20), (390, 378, -10), (450, 364, 15), (500, 380, -20), (360, 384, 5))))
put('paneer', table(500) + ''.join(P(f'M{x},{y} l90,-30 l80,24 l-90,32Z', WHITE) + P(f'M{x},{y} l80,26 l0,70 l-80,-26Z', '#f2ecd8') + P(f'M{x+80},{y+26} l90,-32 l0,70 l-90,32Z', '#e8e0c8') for x, y in ((230, 250), (400, 330))))
put('cream', table(470) + P('M270,110 L530,110 L540,460 L260,460Z', '#ffffff') + P('M272,120 L528,120 L531,230 L269,230Z', '#fff4cf') + P('M269,230 L531,230 L538,452 L262,452Z', MILK) + el(400, 118, 130, 14, '#fff4cf') + R(260, 90, 280, 24, '#e8593b', 8))
put('butter_ball', table(480) + el(400, 440, 270, 60, WHITE) + circ(400, 330, 130, '#fbe27a') + Q('M300,300 q60,-60 150,-20', 5, '#ffffff99') + Q('M320,390 q80,40 170,-10', 4, '#e0b43a'))
put('butter_melted', table(500) + pan_with(400, 400, '#fbd24a') + el(380, 372, 90, 7, '#fff1a0') + ''.join(bubble(x, y, 9, '#ffe98a') for x, y in ((470, 380), (310, 372))) + flame(340, 530, .6) + flame(400, 530, .6) + flame(460, 530, .6))
put('ghee_jar', table(480) + P('M270,170 Q250,180 250,230 L250,430 Q250,470 290,470 L510,470 Q550,470 550,430 L550,230 Q550,180 530,170Z', '#fff6c8') + P('M255,250 L545,250 L545,430 Q545,465 510,465 L290,465 Q255,465 255,430Z', '#f2b72e') + el(400, 252, 145, 14, '#fbd24a') + R(260, 120, 280, 52, '#8a4a2a', 10) + L(300, 270, 300, 440, 7, '#ffffff88'))
put('sugar_crystals', table(500) + el(400, 440, 280, 60, WHITE) + P('M200,430 Q300,260 400,250 Q500,260 600,430Z', '#ffffff') + ''.join(P(f'M{x},{y-18} l16,18 l-16,18 l-16,-18Z', '#dff2ff', 'style="stroke-width:3"') for x, y in ((330, 340), (400, 300), (470, 350), (380, 390), (440, 410), (310, 410), (520, 410))))
put('sugar_syrup', table(500) + pan_with(400, 400, '#fbeec0') + L(470, 380, 600, 250, 9, '#c9ced8') + el(610, 240, 28, 14, '#c9ced8') + ''.join(bubble(x, y, 9) for x, y in ((340, 378), (420, 372))) + flame(340, 530, .6) + flame(400, 530, .6) + flame(460, 530, .6))
put('caramel_nuts', table(500) + pan_with(400, 400, '#a8561a') + ''.join(el(x, y, 20, 14, '#e2b87a', r) for x, y, r in ((340, 372, 20), (400, 380, -15), (460, 370, 30), (500, 384, 5), (370, 358, 60))) + ''.join(bubble(x, y, 8, '#e8a13b') for x, y in ((430, 360), (320, 384))) + steam(330, 320, 2, 80))
put('brittle', table(480) + P('M130,330 L640,290 L680,420 L180,470Z', '#a8561a') + P('M130,330 L640,290 L650,312 L140,356Z', '#c8783a') + ''.join(el(x, y, 24, 15, '#e2b87a', r) for x, y, r in ((230, 380, 20), (330, 370, -10), (440, 360, 30), (540, 345, 0), (300, 420, 40), (500, 400, -20), (200, 345, 10))))
put('urad_flour', table(500) + bowl(400, 240, 460, 230, WHITE) + P('M200,250 Q300,150 400,140 Q500,150 600,250Z', '#e8e0d0') + ''.join(el(x, y, 16, 10, '#2a2a2a', r) for x, y, r in ((640, 470, 20), (590, 490, -10), (690, 500, 40), (540, 470, 30))))
put('papad_dough', table(500) + el(400, 380, 300, 70, '#fffdf2') + R(250, 250, 300, 40, '#c8873d', 18) + L(250, 270, 190, 270, 14, '#c8873d') + L(550, 270, 610, 270, 14, '#c8873d'))
put('papad_dry', f'<rect width="800" height="600" fill="{SKY}"/>' + circ(690, 90, 50, YEL) + ''.join(L(690 + 62 * math.cos(a * .7854), 90 + 62 * math.sin(a * .7854), 690 + 84 * math.cos(a * .7854), 90 + 84 * math.sin(a * .7854), 6, ORG) for a in range(8)) + R(0, 440, 800, 160, '#c8693a', 0) + L(0, 440, 800, 440, 4) + el(400, 440, 280, 60, '#eadfc8') + el(400, 436, 240, 46, '#f4ead2') + ''.join(Q(f'M{x},432 q10,-6 20,0', 3, '#d9c9a0') for x in (320, 400, 460)))
put('papad_roast', table(500) + el(400, 380, 300, 100, '#e8b768') + ''.join(el(x, y, r, r * .7, '#8a4a1a') for x, y, r in ((300, 360, 30), (440, 340, 38), (520, 400, 26), (380, 410, 24), (340, 340, 16))) + ''.join(el(x, y, 10, 7, '#f4cf8a') for x, y in ((290, 352), (432, 332), (512, 394))))

# ---------- acids and bases ----------
def lemon_half(x, y, s=1):
    return g(el(0, 0, 90, 70, '#f6e45a') + el(0, 0, 70, 52, '#fff6a8') + ''.join(L(0, 0, 62 * math.cos(math.radians(a)), 46 * math.sin(math.radians(a)), 4, '#f2d84a') for a in range(0, 360, 45)), x, y, s)
put('toilet_cleaner', table(520) + bottle(400, 130, 190, 390, '#3f9ec9', RED, '#7ad0f2', .75) + R(325, 300, 150, 120, WHITE, 8) + P('M400,320 l32,56 l-64,0Z', YEL) + text(400, 368, '!', 't'))
put('lemon_juice', table(480) + glass(330, 200, 200, 280, '#f6e8a0', .7) + lemon_half(560, 400, 1.1) + L(300, 300, 300, 440, 6, '#ffffff99'))
put('vinegar', table(520) + bottle(400, 130, 180, 390, '#e9e5d4', '#8a4a2a', '#f1ead0', .8) + R(325, 290, 150, 130, WHITE, 8) + circ(400, 355, 30, '#c9a05a'))
put('fizzy_drink', table(500) + bottle(400, 110, 200, 390, '#7a3a1a', RED, '#5a2a14', .8) + R(310, 270, 180, 130, RED, 8) + Q('M335,340 q30,-40 60,0 t60,0', 6, WHITE) + ''.join(bubble(x, y, r, '#ffffffaa') for x, y, r in ((340, 220, 8), (460, 250, 10), (380, 200, 6))) + ''.join(bubble(x, y, r) for x, y, r in ((620, 400, 12), (660, 340, 9), (600, 300, 14))))
put('orange_juice', table(480) + glass(320, 200, 210, 280, '#f9a82a', .8) + circ(570, 410, 70, ORG) + L(575, 330, 590, 300, 6) + P('M590,340 q40,-30 60,0 q-20,30 -60,0Z', GREEN) + Q('M530,390 q20,-10 40,-4', 4, '#f6c06a'))
put('tomato_juice', table(480) + glass(320, 200, 210, 280, '#d8402a', .8) + circ(570, 410, 70, '#e8402a') + P('M540,350 l30,18 l30,-18 l-12,28 l12,10 l-30,-6 l-30,6 l12,-10Z', GREEN))
put('buttermilk', table(480) + glass(350, 200, 210, 280, '#fbf6ea', .75) + ''.join(g(P('M0,0 Q20,-30 50,-20 Q40,10 0,0Z', GREEN) + L(0, 0, 40, -12, 3), x, y, 1, r) for x, y, r in ((570, 430, 10), (610, 400, -50), (590, 460, 40))))
put('black_coffee', table(480) + el(400, 440, 300, 55, WHITE) + P('M270,250 L530,250 L505,420 Q400,450 295,420Z', '#fff') + el(400, 250, 130, 26, '#3a2414') + Q('M530,280 q80,-10 70,50 q-10,50 -80,40', 16, INK) + Q('M530,280 q80,-10 70,50 q-10,50 -80,40', 8, WHITE) + steam(360, 210, 3, 40))
put('rain_open', f'<rect width="800" height="600" fill="#9fb4c4"/>' + R(0, 470, 800, 130, '#8fc26a', 0) + L(0, 470, 800, 470, 4) + g(el(0, 0, 150, 60, '#c9ced8') + el(-100, 25, 80, 40, '#c9ced8') + el(110, 25, 90, 40, '#c9ced8'), 400, 130) + ''.join(drop(x, y, .7) for x, y in ((250, 290), (330, 350), (410, 280), (490, 340), (570, 290), (300, 420), (450, 420), (540, 430))) + g(P('M0,0 L0,-70 M0,-30 L-24,-52 M0,-45 L24,-65', 'none'), 100, 470))
put('milk_glass', table(480) + glass(400, 120, 250, 360, MILK, .8) + L(330, 230, 330, 440, 7, '#ffffffaa'))
put('tap_water', R(280, 100, 120, 70, STEEL, 12) + R(380, 140, 190, 56, STEEL, 14) + R(520, 140, 56, 110, STEEL, 14) + R(300, 60, 80, 40, RED, 8) + Q('M548,250 l0,0', 1) + ''.join(drop(548, y, .8) for y in (300, 380)) + R(470, 440, 160, 120, '#bfe3f5', 10, 'fill-opacity=".6"') + el(548, 440, 80, 14, WATER))
put('sea_water', f'<rect width="800" height="600" fill="{SKY}"/>' + circ(660, 110, 50, YEL) + R(0, 280, 800, 320, '#2f86c7', 0) + ''.join(Q(f'M{x},{y} q30,-34 60,0 t60,0 t60,0', 6, '#ffffff') for x, y in ((40, 340), (300, 410), (120, 480), (480, 360), (520, 500))) + L(0, 280, 800, 280, 4))
put('soda_water', table(480) + glass(560, 230, 200, 250, WATER, .75) + bowl(260, 310, 300, 160, WHITE) + P('M130,320 Q220,230 260,228 Q320,230 390,320Z', '#ffffff') + P('M330,260 q70,-60 150,-40 l-14,32 q-60,-6 -120,50Z', STEEL))
put('soapy_water', table(480) + el(400, 440, 260, 50, '#bfe3f5') + R(250, 350, 200, 90, '#f4a6b8', 18) + ''.join(bubble(x, y, r, '#ffffffbb') for x, y, r in ((300, 290, 36), (390, 240, 46), (480, 300, 30), (540, 200, 26), (240, 220, 22), (430, 160, 18), (580, 340, 20))))
put('milk_magnesia', table(520) + bottle(340, 130, 190, 390, '#ffffff', '#4aa3df', '#ffffff', .7) + R(255, 300, 170, 110, '#bfe3f5', 8) + R(565, 410, 130, 70, WHITE, 10) + P('M550,410 L710,410 L690,380 L570,380Z', WHITE) + el(630, 392, 55, 10, MILK))

# ---------- industry, earth, electro ----------
put('fuel_can', table(520) + P('M250,170 L520,170 L540,200 L540,500 Q540,520 520,520 L270,520 Q250,520 250,500 L250,200Z', RED) + R(260, 120, 100, 52, RED, 8) + P('M520,170 L610,120 L620,150 L540,200Z', STEEL) + R(300, 250, 190, 160, '#ffd9a8', 10) + drop(395, 330, 2, '#a8561a') + L(280, 215, 520, 215, 4))
put('paracetamol_tablet', f'<rect width="800" height="600" fill="#fff6e0"/>' + R(110, 180, 580, 240, STEEL, 20) + ''.join(el(190 + 105 * i, 260 + 80 * 0, 38, 32, WHITE) for i in range(5)) + ''.join(el(190 + 105 * i, 350, 38, 32, WHITE) for i in range(5)) + ''.join(L(165 + 105 * i, 250, 215 + 105 * i, 270, 4, '#ffffffcc') for i in range(0)) + el(150, 505, 70, 36, WHITE, -20) + L(110, 480, 190, 530, 4))
put('paint_wall', f'<rect width="800" height="600" fill="#fff6e0"/>' + P('M220,260 L580,260 L560,540 Q400,570 240,540Z', '#c9ced8') + el(400, 260, 180, 40, '#ffffff') + P('M222,265 Q260,330 270,290 Q290,360 320,285 Q350,320 380,280 L220,260Z', WHITE) + R(250, 330, 300, 110, '#4aa3df', 10) + R(330, 90, 14, 160, '#7a4a2a', 6) + R(300, 40, 74, 80, '#c8873d', 8) + L(150, 580, 650, 580, 0))
put('sack_p', sack(400, 170, 300, 340, '#e8cf9c', 'P'))
put('sack_k', sack(400, 170, 300, 340, '#d9b8e0', 'K'))
put('cinchona', f'<rect width="800" height="600" fill="#cfe7f5"/>' + R(0, 500, 800, 100, '#8fc26a', 0) + L(0, 500, 800, 500, 4) + R(350, 220, 100, 290, '#8a5a32', 10) + ''.join(L(375 + 16 * k, 240, 380 + 16 * k, 490, 3, '#5a3a1f') for k in range(0, 4)) + ''.join(circ(x, y, r, '#4f9a45') for x, y, r in ((400, 160, 100), (320, 200, 70), (480, 200, 70), (400, 90, 60))) + P('M560,420 q70,-20 120,10 l-10,70 q-60,20 -120,-10Z', '#8a5a32') + Q('M575,440 q50,-10 90,6', 3, '#5a3a1f'))
put('wormwood', f'<rect width="800" height="600" fill="#cfe7f5"/>' + R(0, 520, 800, 80, '#8fc26a', 0) + L(0, 520, 800, 520, 4) + L(400, 520, 400, 120, 10, '#4f7a35') + ''.join(g(L(0, 0, 100, 0, 6, '#4f7a35') + ''.join(el(20 + 20 * k, ((-1) ** k) * 14, 22, 6, '#6fb94a', ((-1) ** k) * 30) for k in range(5)), 400, y, 1, a) for y, a in ((190, 205), (190, -25), (270, 200), (270, -20), (350, 205), (350, -25), (430, 200), (430, -20))) + ''.join(dot(400 + dx, 110 + dy, 8, YEL) for dx, dy in ((0, 0), (-14, 14), (14, 14))))
put('biogas', f'<rect width="800" height="600" fill="#cfe7f5"/>' + R(0, 440, 800, 160, '#a9794a', 0) + L(0, 440, 800, 440, 4) + P('M80,440 Q80,250 220,250 Q360,250 360,440Z', '#c9ced8') + el(220, 440, 140, 24, '#7a5a2a') + P('M190,250 L250,250 L240,190 L200,190Z', STEEL) + Q('M220,190 L220,150 L520,150 L520,330', 12, INK) + Q('M220,190 L220,150 L520,150 L520,330', 6, '#7a7d87') + R(440, 340, 160, 100, '#4a4d57', 8) + el(520, 340, 70, 12, '#2a2d37') + ''.join(P(f'M{x},{y-40} C{x+16},{y-20} {x+16},{y-6} {x},{y+10} C{x-16},{y-6} {x-16},{y-20} {x},{y-40}Z', BLUE) for x, y in ((520, 330), (495, 334), (545, 334))))
put('water_drop', f'<rect width="800" height="600" fill="{SKY}"/>' + drop(400, 330, 7.5) + Q('M310,380 q10,40 50,50', 8, '#ffffffcc'))
put('soot_exhaust', f'<rect width="800" height="600" fill="#e9eef2"/>' + R(0, 500, 800, 100, '#7a7d87', 0) + L(0, 500, 800, 500, 4) + R(60, 380, 280, 70, STEEL, 20) + R(330, 395, 70, 40, '#8f8f98', 6) + ''.join(circ(x, y, r, c) for x, y, r, c in ((450, 410, 30, '#4a4d57'), (520, 380, 44, '#3a3d47'), (600, 330, 56, '#4a4d57'), (670, 260, 66, '#3a3d47'), (600, 190, 50, '#4a4d57'), (710, 140, 40, '#5a5d67'))) + ''.join(dot(x, y, 5, '#2a2d37') for x, y in ((540, 460), (600, 480), (660, 450))))
put('microbe', f'<rect width="800" height="600" fill="#e8f3e0"/>' + ''.join(g(el(0, 0, 90, 44, '#8fcf6a') + ''.join(L(-80 + 20 * k, 40, -84 + 20 * k, 70, 4) + L(-80 + 20 * k, -40, -84 + 20 * k, -68, 4) for k in range(0, 9, 2)) + Q('M-60,-4 q30,18 60,0 t60,0', 4, '#5a9a3a'), x, y, s, r) for x, y, s, r in ((330, 300, 1.4, -20),)) + circ(580, 170, 46, '#f4a6b8') + circ(600, 430, 40, '#f6c744') + circ(160, 160, 34, '#4aa3df') + dot(570, 160, 8, '#fff') + dot(592, 424, 7, '#fff'))
put('remote_aaa', f'<rect width="800" height="600" fill="#fff6e0"/>' + R(300, 50, 200, 330, '#2a2f55', 30) + circ(400, 110, 22, RED) + ''.join(circ(350 + 50 * i, 180 + 52 * j, 15, STEEL) for i in range(3) for j in range(3)) + ''.join(R(150 + 330 * i, 440, 230, 56, BLUE, 28) + R(150 + 330 * i + 170, 440, 60, 56, '#ffd36a', 28) + R(150 + 330 * i - 14, 458, 16, 20, STEEL, 4) for i in range(2)))
put('copper_pot', table(500) + P('M220,230 Q200,240 210,330 Q220,470 400,480 Q580,470 590,330 Q600,240 580,230Z', '#c8693a') + el(400, 232, 180, 30, '#e08a3a') + P('M230,330 Q260,300 300,330 Q320,360 280,380 Q240,390 230,330Z', '#5fc0a0') + P('M470,380 Q520,350 560,390 Q570,430 520,440 Q470,430 470,380Z', '#5fc0a0') + P('M330,260 Q380,250 410,290 Q380,320 340,300Z', '#5fc0a0') + R(190, 262, 40, 30, '#8a4a2a', 8))
put('peroxide', table(520) + bottle(400, 120, 200, 400, '#8a5a2a', '#ffffff', '#b8883a', .6) + R(310, 300, 180, 110, WHITE, 8) + ''.join(bubble(x, y, r) for x, y, r in ((380, 70, 10), (430, 40, 8), (350, 30, 6), (460, 90, 7))))
put('electrolysis', table(520) + P('M220,230 L580,230 L560,500 L240,500Z', '#e4f1f6') + P('M232,320 L568,320 L556,490 L244,490Z', WATER) + ''.join(R(x, 170, 36, 280, '#4a4d57', 6) for x in (330, 440)) + ''.join(bubble(x, y, 9) for x, y in ((348, 400), (352, 360), (458, 410), (462, 370), (455, 340))) + Q('M348,170 L348,90 L280,90', 5) + Q('M458,170 L458,90 L520,90', 5) + R(280, 40, 240, 50, '#f6c744', 8) + text(400, 76, '+  -', 't'))

# ---------- molecules ----------
def atom(x, y, r, f, lab='', tc=INK):
    return circ(x, y, r, f) + (text(x, y + 9, lab, 't') if lab else '')
def bond(x1, y1, x2, y2, n=1):
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a), math.cos(a); d = [0] if n == 1 else ([-8, 8] if n == 2 else [-14, 0, 14])
    return ''.join(f'<line x1="{x1+nx*o}" y1="{y1+ny*o}" x2="{x2+nx*o}" y2="{y2+ny*o}" stroke="{INK}" stroke-width="{7 if n == 1 else 5}" stroke-linecap="round"/>' for o in d)
H_, O_, C_, N_, CL_ = (WHITE, 'H'), (RED, 'O'), ('#8f8f98', 'C'), (BLUE, 'N'), (GREEN, 'Cl')
def mol(atoms, bonds, rs=None):
    b = ''.join(bond(atoms[i][1], atoms[i][2], atoms[j][1], atoms[j][2], n) for i, j, n in bonds)
    for k, (t, x, y) in enumerate(atoms):
        f, lab = t; r = {'H': 36, 'O': 58, 'C': 56, 'N': 54, 'Cl': 62}[lab]
        b += atom(x, y, r, f, lab)
    return b
put('m_h2o', mol([(O_, 400, 260), (H_, 270, 380), (H_, 530, 380)], [(0, 1, 1), (0, 2, 1)]))
put('m_co2', mol([(C_, 400, 300), (O_, 220, 300), (O_, 580, 300)], [(0, 1, 2), (0, 2, 2)]))
put('m_o2', mol([(O_, 300, 300), (O_, 500, 300)], [(0, 1, 2)]))
put('m_n2', mol([(N_, 300, 300), (N_, 500, 300)], [(0, 1, 3)]))
put('m_h2', mol([(H_, 330, 300), (H_, 470, 300)], [(0, 1, 1)]))
put('m_co', mol([(C_, 300, 300), (O_, 510, 300)], [(0, 1, 3)]))
put('m_h2o2', mol([(H_, 190, 400), (O_, 320, 300), (O_, 480, 300), (H_, 610, 200)], [(0, 1, 1), (1, 2, 1), (2, 3, 1)]))
put('m_o3', mol([(O_, 400, 220), (O_, 250, 400), (O_, 550, 400)], [(0, 1, 2), (0, 2, 1)]))
put('m_ch4', mol([(C_, 400, 300), (H_, 400, 130), (H_, 250, 400), (H_, 550, 400), (H_, 400, 470)], [(i, 0, 1) for i in (1, 2, 3, 4)] and [(0, i, 1) for i in (1, 2, 3, 4)]))
put('m_nh3', mol([(N_, 400, 250), (H_, 250, 400), (H_, 400, 460), (H_, 550, 400)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)]))
put('m_c3h8', mol([(C_, 200, 300), (C_, 400, 300), (C_, 600, 300)] + [(H_, 200, 170), (H_, 100, 390), (H_, 200, 430), (H_, 400, 170), (H_, 400, 430), (H_, 600, 170), (H_, 700, 390), (H_, 600, 430)], [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1), (2, 9, 1), (2, 10, 1)]))
put('gold_bars', table(450) + P('M170,400 L260,300 L620,300 L690,400Z', '#fbd24a') + R(170, 400, 520, 90, '#e2a63b', 4) + R(300, 320, 280, 60, '#fbd24a', 4) + L(230, 420, 250, 470, 6, '#ffffff99'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

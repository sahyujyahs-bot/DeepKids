"""Card-front pictures for science L1 units (push-pull, gravity, habitats, body, feelings, hygiene, light, colour, materials).
python3 app/build/drawings_py/card_h353.py <out dir>   writes <slug>.svg and locs.json; render with render_svg.js, then card_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

D, LOC = {}, {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN = (
    '#fff6e0', '#e8593b', '#4aa3df', '#6fb94a', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8',
    '#a9794a', '#ffffff', '#3f7d35', '#6b4226')
PU, GU, HU, BU, FU, YU, SU, WU, LU, CU, MU = ('sci.forces.push-and-pull.L1', 'sci.gravity.falling.L1', 'sci.habitats.local-environments.L1',
    'sci.health.breathe-and-stretch.L1', 'sci.health.feelings-and-wellbeing.L1', 'sci.health.hygiene.L1', 'sci.health.safe-messages.L1',
    'sci.how-we-know.stories-of-discovery.L1', 'sci.light.light-sources.L1', 'sci.light.colour.L1', 'sci.materials.properties.L1')

def put(slug, body, *locs):
    D[slug] = wrap(body)
    for u, spec in locs:
        LOC.setdefault(slug, []).extend((u, s) for s in spec.split(';'))
def R(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def P(d, f=WHITE, w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def Q(d, w=3, col=INK, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(x1, y1, x2, y2, w=3, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s): return text(x, y, s, 't')
def ground(y=470, f='#e9d3a8'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def sun(cx, cy, r=55, rays=12):
    b = ''.join(L(cx + (r + 12) * math.cos(a), cy + (r + 12) * math.sin(a), cx + (r + 38) * math.cos(a), cy + (r + 38) * math.sin(a), 6, ORG)
                for a in [math.radians(360 / rays * k) for k in range(rays)])
    return b + circ(cx, cy, r, YEL)
def cloud(cx, cy, s=1, f=WHITE):
    cs = [(-70, 10, 40), (-25, -20, 55), (35, -10, 48), (80, 15, 36)]
    b = ''.join(circ(cx + x * s, cy + y * s, r * s, f) for x, y, r in cs) + R(cx - 70 * s, cy + 10 * s, 150 * s, 40 * s, f, 20 * s)
    b += ''.join(f'<circle cx="{cx + x * s}" cy="{cy + y * s}" r="{r * s - 2.5}" fill="{f}"/>' for x, y, r in cs)
    return b + f'<rect x="{cx - 68 * s}" y="{cy + 8 * s}" width="{146 * s}" height="{40 * s}" rx="{19 * s}" fill="{f}"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def bolt(cx, cy, s=1): return g(f'<polygon class="o" points="10,-70 -35,10 -5,10 -20,70 40,-20 8,-20 30,-70" fill="{YEL}"/>', cx, cy, s)
def glints(x, y, s=1): return g(Q('M0,-22 L0,22 M-22,0 L22,0', 4, '#ffffff') + Q('M-12,-12 L12,12 M12,-12 L-12,12', 3, '#ffffff'), x, y, s)
def notes(cx, cy, s=1):
    n = lambda x, y: el(x, y, 26, 19, INK, -20) + L(x + 22, y - 6, x + 22, y - 110, 7)
    return g(n(0, 0) + n(100, -20) + P('M22,-116 L122,-136 L122,-110 L22,-90Z', INK), cx, cy, s)
def ball(cx, cy, r=60):
    b = circ(cx, cy, r, WHITE)
    b += poly([(cx + r * .45 * math.cos(math.radians(a)), cy + r * .45 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], INK)
    for a in range(-90, 270, 72):
        b += L(cx + r * .45 * math.cos(math.radians(a)), cy + r * .45 * math.sin(math.radians(a)), cx + r * .98 * math.cos(math.radians(a)), cy + r * .98 * math.sin(math.radians(a)), 3)
    return b
def redball(cx, cy, r=45): return circ(cx, cy, r, RED) + Q(f'M{cx - r * .7},{cy - r * .7} Q{cx},{cy} {cx - r * .7},{cy + r * .7}', 3, WHITE) + Q(f'M{cx + r * .7},{cy - r * .7} Q{cx},{cy} {cx + r * .7},{cy + r * .7}', 3, WHITE)

# ---------- push and pull
def tissue_box(pull=False):
    b = P('M320,330 Q300,160 380,140 Q420,40 470,130 Q520,180 480,330Z' if pull else 'M330,330 Q320,230 390,210 Q440,160 480,220 Q520,260 490,330Z', WHITE) + Q('M390,300 Q400,220 400,170', 3, '#b8c4d6')
    b = R(230, 320, 340, 190, BLUE, 16) + el(400, 322, 150, 28, '#2f7fb8') + el(400, 322, 85, 10, '#14315a') + b
    b += R(300, 400, 200, 60, '#e8f4ff', 30) if False else ''
    return b + (arrow(560, 250, 640, 120) if pull else '')
put('tissue_pull', tissue_box(True), (PU, 'g1/0/0'))
put('tissue_box', tissue_box(), (YU, 'g1/0/3'))
def shoe(x, y): return P(f'M{x},{y} L{x + 110},{y} L{x + 125},{y + 100} Q{x + 210},{y + 110} {x + 230},{y + 150} L{x + 230},{y + 175} L{x - 10},{y + 175}Z', RED) + R(x - 10, y + 160, 240, 28, WHITE, 8)
put('kick', shoe(90, 300) + ball(560, 400, 75) + L(430, 340, 360, 340, 6) + L(430, 400, 340, 400, 6) + L(430, 460, 360, 460, 6) + arrow(560, 250, 700, 250) + ground(500), (PU, 'g1/0/2'), (BU, 'g1/0/6'))
put('lift', R(260, 40, 280, 520, STEEL, 24) + R(300, 80, 200, 70, '#14315a', 8) + T(400, 133, '7') + circ(400, 280, 52, '#e8f4ff') + poly([(400, 255), (378, 295), (422, 295)], INK)
    + circ(400, 420, 52, YEL) + poly([(400, 445), (378, 405), (422, 405)], INK) + arrow(700, 420, 470, 420), (PU, 'g1/0/6'))
put('drawer', R(160, 80, 480, 400, '#c58f5a', 12) + R(190, 110, 420, 130, '#a9794a', 8) + L(400, 175, 400, 175, 1) + circ(400, 175, 14, STEEL)
    + poly([(190, 270), (610, 270), (650, 330), (150, 330)], '#8a5f38') + R(150, 320, 500, 150, '#d9a56a', 10) + circ(400, 395, 16, STEEL) + arrow(400, 520, 400, 590) , (PU, 'g1/0/8'))
put('throw', curve('M150 460 Q330 60 620 300') + redball(130, 470, 55) + redball(640, 330, 40), (PU, 'g1/0/9'))
put('kite', Q('M400,260 Q330,380 420,450 Q500,520 350,590', 4) + poly([(400, 40), (500, 150), (400, 270), (300, 150)], RED) + poly([(400, 40), (500, 150), (400, 150)], YEL)
    + poly([(400, 150), (300, 150), (400, 270)], YEL) + L(400, 40, 400, 270, 3) + L(300, 150, 500, 150, 3) + ''.join(poly([(x, y), (x + 30, y + 15), (x + 5, y + 40)], BLUE) for x, y in ((385, 330), (400, 420)))
    + arrow(360, 560, 280, 590), (PU, 'g1/0/10'))
def chapati(pin=True, arrows=False):
    b = circ(400, 330, 190, '#f2d9a0') + ''.join(circ(x, y, 12, '#c98f4a') for x, y in ((320, 270), (470, 300), (380, 400), (500, 410), (300, 380), (420, 230)))
    if pin: b += R(150, 300, 500, 60, '#c58f5a', 28) + R(100, 315, 70, 30, '#8a5f38', 12) + R(630, 315, 70, 30, '#8a5f38', 12)
    if arrows: b += arrow(300, 130, 220, 130) + arrow(500, 130, 580, 130)
    return b
put('chapati_pin', chapati(True, True), (PU, 'g1/0/11'))
put('chapati_pin2', chapati(True), (YU, 'g1/0/6'))

# ---------- gravity
def fall(obj, slow=False, y0=140):
    path = Q('M400,250 Q330,310 400,360 Q470,410 400,450' , 4, GREY, 'stroke-dasharray="10 9"') if slow else L(400, 250, 400, 440, 5, GREY)
    return ground(500) + path + arrow(400, 440, 400, 495) + obj if not slow else ground(500) + path + obj + arrow(400, 430, 400, 480)
put('spoon', g(el(0, 0, 38, 60, STEEL) + R(-9, 40, 18, 130, STEEL, 9) + el(-8, -12, 8, 28, WHITE), 400, 90, 1, 0) + L(400, 270, 400, 440, 5, GREY) + arrow(400, 440, 400, 495) + ground(500), (GU, 'g1/0/0'))
put('feather', fall(g(P('M0,-110 Q60,-40 40,40 Q20,90 0,110 Q-20,90 -40,40 Q-60,-40 0,-110Z', '#7fc3e8') + L(0, -110, 0, 140, 5) + ''.join(L(0, y, 38 - abs(y) // 4, y - 25, 3) + L(0, y, -38 + abs(y) // 4, y - 25, 3) for y in (-60, -20, 20, 60)), 400, 150, .8, 20), True), (GU, 'g1/0/1'))
put('mango', R(0, 20, 800, 70, '#6b4226', 30) + ''.join(el(x, 105, 60, 22, DGREEN, r) for x, r in ((200, 20), (600, -20), (400, 5))) + L(400, 90, 400, 125, 6, '#6b4226')
    + el(400, 200, 62, 78, '#f5a623') + el(380, 180, 18, 36, '#f6c744', 20) + el(412, 118, 22, 10, DGREEN, -30) + L(400, 290, 400, 455, 5, GREY) + arrow(400, 455, 400, 498) + ground(500), (GU, 'g1/0/2'))
put('cotton', fall(circ(330, 150, 55, WHITE) + circ(400, 120, 60, WHITE) + circ(470, 150, 55, WHITE) + circ(400, 180, 55, WHITE) + circ(395, 145, 46, WHITE), True), (GU, 'g1/0/3'))
put('raindrop', cloud(400, 120, 1.4, '#c9d3e0') + ''.join(L(x, 270 + (i % 2) * 40, x, 330 + (i % 2) * 40, 4, GREY) for i, x in enumerate((260, 330, 400, 470, 540))) + drop(400, 400, 1.6) + arrow(400, 440, 400, 495) + ground(500), (GU, 'g1/0/4'))
put('balloon', fall(g(el(0, 0, 80, 100, RED) + poly([(-12, 98), (12, 98), (0, 118)], RED) + el(-30, -30, 14, 28, '#ff9b8a', 25) + Q('M0,118 Q-30,170 10,220', 4), 400, 90, .9), True), (GU, 'g1/0/5'))
put('paper', fall(g(P('M-110,-60 L100,-90 L110,60 L-100,90Z', WHITE) + ''.join(L(-85 + 5, -40 + k * 22, 85, -62 + k * 22, 3, '#b8c4d6') for k in range(5)), 400, 150, .8, 10), True), (GU, 'g1/0/6'))
put('lemon', fall(g(el(0, 0, 90, 62, '#f5df3a') + el(-90, 0, 14, 12, '#f5df3a') + el(90, 0, 14, 12, '#f5df3a') + el(-30, -22, 30, 12, '#fff59a', -10) + L(-80, 14, -80, 14, 1), 400, 150, .9, -20)), (GU, 'g1/0/7'))
put('bubble', fall(circ(400, 150, 80, '#e6f6ff') + Q('M345,110 Q360,80 395,75', 6, WHITE) + Q('M455,190 Q440,215 410,222', 4, '#f4a6b8') + Q('M350,195 Q360,215 380,222', 4, '#9be3b0'), True), (GU, 'g1/0/8'))
smoke = Q('M400,380 C340,330 460,290 400,240 C340,190 460,150 400,100', 14, '#b8bcc8')
put('agarbatti', R(300, 470, 200, 40, '#c58f5a', 10) + L(400, 470, 400, 385, 8, '#a02828') + circ(400, 380, 8, ORG) + smoke + arrow(400, 90, 400, 40) + ground(520), (GU, 'g1/0/9'))

# ---------- habitats
tiles = ''.join(L(x, 380, 400 + (x - 400) * 2.2, 600, 3, '#9a8a6a') for x in range(40, 800, 60)) + ''.join(L(0, y, 800, y, 3, '#9a8a6a') for y in (430, 490, 560))
put('hot_floor', f'<rect y="380" width="800" height="220" fill="#e9d3a8"/><line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="4"/>' + tiles + sun(400, 130, 70)
    + ''.join(Q(f'M{x},470 q15,-25 0,-50 q-15,-25 0,-50', 5, '#e8593b') for x in (200, 330, 470, 600)), (HU, 'g2/0/0'))
put('flowerpot', ground(430, '#8a6a4a') + ''.join(leaf2 for leaf2 in [el(330, 190, 70, 26, GREEN, -30), el(470, 190, 70, 26, GREEN, 30), el(400, 150, 26, 70, GREEN, 0)])
    + P('M290,240 L510,240 L475,430 L325,430Z', '#d9763e') + R(275, 215, 250, 38, '#c4632f', 8) + el(400, 520, 140, 30, '#4a3220') + ''.join(drop(x, 520, .4) for x in (350, 410, 460)), (HU, 'g2/0/1'))
put('newspaper', f'<rect y="400" width="800" height="200" fill="#e9d3a8"/>' + tiles.replace('380', '400') + P('M150,150 L650,120 L690,430 L190,470Z', WHITE) + R(200, 175, 380, 50, '#14315a', 4) + T(390, 215, 'NEWS')
    + ''.join(L(210, 270 + k * 28, 600, 252 + k * 28, 6, '#b8c4d6') for k in range(5)) + R(205, 255, 0, 0, WHITE, 0) + sun(700, 80, 40), (HU, 'g2/0/2'))
put('wet_leaves', ground(440, '#6a5030') + ''.join(el(x, y, 110, 34, c, r) for x, y, c, r in ((400, 400, '#8a5a2a', 0), (300, 380, '#c4632f', -15), (500, 380, '#6b8f3a', 15), (360, 340, '#a0562a', 10), (450, 330, '#8a7a2a', -10), (400, 295, '#5a7a2a', 5)))
    + ''.join(drop(x, y, .45) for x, y in ((230, 360), (570, 350), (330, 260), (480, 255))), (HU, 'g2/0/3'))
put('windowsill', R(150, 70, 500, 400, '#bfe3f5', 10) + sun(400, 200, 62) + L(400, 70, 400, 470, 8, '#8a5f38') + L(150, 270, 650, 270, 8, '#8a5f38') + R(110, 460, 580, 50, '#c58f5a', 8), (HU, 'g2/0/4'))
put('stone', R(0, 360, 800, 240, '#8ccf5a', 0) + L(0, 360, 800, 360, 4) + ''.join(L(x, 380, x + 8, 340, 5, DGREEN) for x in range(40, 800, 70)) + P('M190,440 Q180,290 330,250 Q480,220 580,300 Q640,360 610,450 Q400,500 190,440Z', '#a0a4ae') + Q('M300,330 Q360,300 420,320 M450,380 Q500,370 530,340', 4, '#7a7e88'), (HU, 'g2/0/5'))
put('dusty_road', f'<rect y="300" width="800" height="300" fill="#6a5a4a"/>' + P('M330,300 L470,300 L800,600 L0,600Z', '#c9a46a') + L(400, 330, 400, 360, 6, '#fff6e0') + L(400, 420, 400, 480, 8, '#fff6e0') + L(400, 540, 400, 600, 10, '#fff6e0')
    + ''.join(circ(x, y, r, '#e8d4a8') for x, y, r in ((300, 250, 40), (360, 220, 50), (440, 240, 45), (500, 270, 35), (250, 290, 30))) + sun(680, 90, 50), (HU, 'g2/0/6'))

# ---------- body
put('heart', P('M400,540 C150,380 120,200 270,140 C340,115 390,150 400,190 C410,150 460,115 530,140 C680,200 650,380 400,540Z', '#e0434e') + P('M300,160 L300,60 L350,60 L370,150Z', '#c9333e') + P('M470,130 L470,50 L530,50 L520,130Z', '#4a7fc0')
    + Q('M290,230 Q330,190 360,230', 5, '#f08a92') + Q('M440,260 Q500,240 520,300', 5, '#a02430'), (BU, 'g1/0/0'))
put('stomach', P('M300,90 L300,200 Q150,230 170,380 Q200,520 400,490 Q580,460 560,330 Q540,240 470,260 Q390,280 370,200 L370,90Z', '#f0a090') + Q('M230,360 Q300,330 360,390 M270,440 Q360,400 440,450', 5, '#c9707a')
    + P('M560,330 Q680,330 690,420 Q700,520 560,520 Q430,520 440,470', '#f6c2a8', 3), (BU, 'g1/0/1'))
put('notes', notes(300, 450, 1.2) + Q('M600,150 Q640,200 600,250 M650,110 Q710,200 650,290', 5, YEL), (BU, 'g1/0/7'), (YU, 'g1/0/11'))
put('lungs', R(375, 40, 50, 180, '#9fd0ee', 20) + P('M375,180 C260,150 130,230 110,380 C100,480 190,530 280,500 C340,480 375,420 375,330Z', '#f08a9a') + P('M425,180 C540,150 670,230 690,380 C700,480 610,530 520,500 C460,480 425,420 425,330Z', '#f08a9a')
    + Q('M375,220 L300,300 M375,260 L320,380 M425,220 L500,300 M425,260 L480,380', 6, '#a02430'), (BU, 'g1/0/8'))
put('eye', P('M90,300 Q400,60 710,300 Q400,540 90,300Z', WHITE) + circ(400, 300, 115, '#6b8f3a') + circ(400, 300, 52, INK) + circ(365, 262, 20, WHITE) + Q('M90,300 Q400,60 710,300', 12) + ''.join(L(x, y, x + dx, y - 50, 8) for x, y, dx in ((180, 220, -25), (260, 165, -15), (350, 130, -5), (450, 128, 5), (545, 150, 18), (625, 200, 28))), (BU, 'g1/0/9'))

# ---------- feelings
put('icecream_floor', ground(430) + P('M180,300 L250,430 L120,430Z', '#d9a56a') + Q('M135,415 L240,385 M150,395 L230,420', 3, '#a9794a') + P('M270,430 C260,380 330,360 380,375 C440,360 520,380 500,430 C520,450 460,460 430,445 C400,470 330,470 300,450 C270,455 255,445 270,430Z', PINK)
    + el(330, 395, 20, 10, '#fbd0dc', -10), (FU, 'g1/0/0'))
put('thunder', cloud(400, 160, 1.7, '#8a93a6') + bolt(410, 420, 1.5) + ''.join(L(x, y, x - 10, y + 40, 5, BLUE) for x, y in ((220, 300), (240, 420), (580, 310), (600, 430))), (FU, 'g1/0/2'))
put('crayons', P('M120,330 L680,330 L650,520 L150,520Z', '#4aa3df') + ''.join(R(165 + i * 85, 130 + (i % 2) * 25, 60, 250, c, 8) + poly([(165 + i * 85, 130 + (i % 2) * 25), (225 + i * 85, 130 + (i % 2) * 25), (195 + i * 85, 80 + (i % 2) * 25)], c)
    for i, c in enumerate((RED, ORG, YEL, GREEN, '#4aa3df', '#8a4fb5')) if i < 6) + P('M120,330 L680,330 L650,520 L150,520Z', 'none') + R(120, 360, 560, 30, '#2f7fb8', 0), (FU, 'g1/0/3'))
def wheel(x, y, r=110): return circ(x, y, r, 'none') + circ(x, y, r - 10, 'none') + circ(x, y, 14, STEEL) + ''.join(L(x, y, x + (r - 10) * math.cos(a), y + (r - 10) * math.sin(a), 2) for a in [k * math.pi / 6 for k in range(12)])
put('bicycle', wheel(220, 400) + wheel(580, 400) + L(220, 400, 340, 230, 9, RED) + L(340, 230, 520, 230, 9, RED) + L(520, 230, 580, 400, 9, RED) + L(340, 230, 400, 400, 9, RED) + L(400, 400, 520, 230, 9, RED) + L(220, 400, 400, 400, 9, RED)
    + L(340, 230, 330, 180, 8) + R(290, 165, 90, 24, INK, 12) + L(520, 230, 505, 160, 8) + L(490, 150, 560, 160, 10), (FU, 'g1/0/8'))
dog_b = (el(420, 360, 190, 100, '#c58f5a') + ''.join(R(x, 410, 44, 130, '#a9794a', 18) for x in (270, 340, 480, 540)) + Q('M600,310 Q690,260 700,190', 20, '#a9794a') + circ(220, 280, 90, '#c58f5a') + P('M150,210 L125,300 L190,260Z', '#8a5f38')
    + el(160, 320, 70, 45, '#e0b58a') + el(120, 300, 22, 16, INK) + dot(235, 255, 10) + Q('M130,350 Q170,390 210,350', 5))
put('dog', dog_b + P('M120,335 Q170,420 215,340Z', '#e0434e') + T(190, 120, 'Woof!') + arrow(60, 230, 20, 200), (FU, 'g1/0/9'))
put('dog_cat', g(dog_b, 0, 130, .6) + g(el(400, 400, 100, 70, '#9a9ea8') + circ(300, 330, 55, '#9a9ea8') + poly([(262, 300), (258, 240), (300, 285)], '#9a9ea8') + poly([(330, 285), (350, 240), (350, 320)], '#9a9ea8') + dot(285, 325, 7) + dot(320, 325, 7) + Q('M470,420 Q560,430 540,340', 18, '#9a9ea8') + L(260, 345, 220, 335, 3) + L(260, 352, 220, 360, 3), 280, 40, .9), (YU, 'g1/0/5'))
put('torn_drawing', P('M120,120 L370,100 L350,200 L390,300 L350,400 L380,500 L130,510Z', WHITE) + P('M430,100 L680,130 L670,520 L410,500 L440,400 L400,300 L440,200Z', WHITE) + sun(240, 270, 40) + P('M160,430 L240,360 L300,430Z', RED) + P('M470,450 L560,330 L650,450Z', '#8a4fb5') + sun(580, 250, 30), (FU, 'g1/0/10'))
teddy = (circ(250, 120, 45, '#c58f5a') + circ(550, 120, 45, '#c58f5a') + circ(250, 120, 22, '#e0b58a') + circ(550, 120, 22, '#e0b58a') + el(400, 440, 150, 140, '#c58f5a') + el(400, 470, 80, 80, '#e0b58a') + el(220, 430, 38, 90, '#c58f5a', 30) + el(580, 430, 38, 90, '#c58f5a', -30)
    + el(300, 570, 50, 28, '#c58f5a') + el(500, 570, 50, 28, '#c58f5a') + circ(400, 190, 105, '#c58f5a') + el(400, 225, 50, 36, '#e0b58a') + dot(355, 165, 10) + dot(445, 165, 10) + el(400, 212, 16, 11, INK) + Q('M400,223 L400,240 M375,250 Q400,265 425,250', 4))
put('teddy', teddy, (FU, 'g1/0/14'))
def face(fc, brows, eyes, mouth, extra=''): return circ(400, 300, 220, fc) + brows + eyes + mouth + extra
eyd = dot(320, 270, 20) + dot(480, 270, 20)
put('face_happy', face(YEL, '', eyd, Q('M270,350 Q400,500 530,350 Q400,390 270,350Z', 8) + P('M270,350 Q400,500 530,350 Q400,380 270,350Z', WHITE), el(250, 340, 28, 18, '#f4a6b8') + el(550, 340, 28, 18, '#f4a6b8')), (FU, 'g1/1/0;g2/0/0'))
put('face_sad', face('#f6d35a', Q('M270,215 L350,190 M530,215 L450,190', 9), dot(320, 270, 18) + dot(480, 270, 18), Q('M300,420 Q400,340 500,420', 9), P('M300,300 Q280,360 320,370 Q350,340 300,300Z', BLUE)), (FU, 'g1/1/1;g2/0/1'))
put('face_angry', face('#f08a5a', Q('M260,205 L360,250 M540,205 L440,250', 12), dot(330, 285, 18) + dot(470, 285, 18), Q('M300,420 L500,420', 12) + Q('M300,420 L300,400 M500,420 L500,400', 9)), (FU, 'g1/1/2;g2/0/2'))
put('face_scared', face('#f6d35a', Q('M270,180 Q320,150 370,185 M530,180 Q480,150 430,185', 8), circ(320, 265, 36, WHITE) + circ(480, 265, 36, WHITE) + dot(325, 270, 12) + dot(475, 270, 12),
    P('M360,380 Q400,340 440,380 Q440,450 400,455 Q360,450 360,380Z', INK), drop(595, 190, .8) + drop(205, 200, .6)), (FU, 'g1/1/3;g2/0/3'))
put('face_calm', face('#f6d35a', '', Q('M285,285 Q320,310 355,285 M445,285 Q480,310 515,285', 9), Q('M340,380 Q400,420 460,380', 8), el(255, 345, 28, 16, '#f4a6b8') + el(545, 345, 28, 16, '#f4a6b8')), (FU, 'g1/1/4;g2/0/4'))
put('face_excited', face(YEL, Q('M270,190 Q320,160 370,190 M530,190 Q480,160 430,190', 8), ''.join(poly([(x + 30 * math.cos(math.radians(a)), 265 + 30 * math.sin(math.radians(a))) for a in range(-90, 270, 36)][:10], '#e8593b') for x in (0,))[:0]
    + circ(320, 265, 24, INK) + circ(480, 265, 24, INK) + dot(328, 255, 8, WHITE) + dot(488, 255, 8, WHITE), P('M260,340 Q400,520 540,340Z', INK) + el(400, 440, 60, 28, '#e8593b')), (FU, 'g1/1/5;g2/0/5'))
put('face_tired', face('#f6d35a', '', Q('M285,280 L355,280 M445,280 L515,280', 10) + Q('M285,300 Q320,320 355,300 M445,300 Q480,320 515,300', 5), el(400, 410, 45, 55, INK) + el(400, 435, 28, 22, '#e8593b'), T(620, 120, 'z Z') + el(300, 235, 40, 12, '#c9a53a') * 0), (FU, 'g2/0/6'))
put('face_proud', face(YEL, '', Q('M285,285 Q320,250 355,285 M445,285 Q480,250 515,285', 9), Q('M290,350 Q400,440 510,350', 9), el(250, 340, 28, 18, '#f4a6b8') + el(550, 340, 28, 18, '#f4a6b8') + sun(400, 60, 20, 8)), (FU, 'g2/0/7'))

# ---------- hygiene
def thali(): return circ(400, 330, 230, STEEL) + circ(400, 330, 180, '#e8ecf2') + circ(300, 280, 50, '#f2d9a0') + circ(520, 270, 55, WHITE) + ''.join(circ(x, y, 6, '#d9d9d9') for x, y in ((500, 255), (540, 285), (510, 295), (535, 250))) + circ(330, 400, 42, '#f6c744') + circ(450, 410, 42, '#c4632f') + circ(400, 330, 30, '#8ccf5a') + Q('M270,250 Q300,230 330,260', 3, '#c98f4a')
put('thali', thali(), (YU, 'g1/0/0'), (SU, 'g1/0/9'))
put('toilet', R(250, 60, 300, 160, '#f2f4f8', 16) + R(520, 100, 50, 30, STEEL, 8) + P('M180,240 L620,240 Q620,420 480,470 L480,540 L320,540 L320,470 Q180,420 180,240Z', '#f2f4f8') + el(400, 255, 210, 38, '#bfe3f5'), (YU, 'g1/0/1'))
put('dustbin', P('M220,200 L580,200 L540,540 L260,540Z', '#4a8f6a') + ''.join(L(x, 240, x + (x - 400) * .12, 510, 6, '#2f6a4a') for x in (300, 360, 420, 480, 540)) + R(190, 150, 420, 52, '#3a7a5a', 14) + R(360, 110, 80, 44, '#3a7a5a', 14)
    + P('M290,200 L330,110 L370,200Z', '#e8ecf2') + circ(480, 170, 30, '#c58f5a') + P('M440,150 L520,100 L510,170Z', '#f2d9a0'), (YU, 'g1/0/7'))
put('market_basket', P('M130,260 Q130,520 250,540 L550,540 Q670,520 670,260Z', '#c58f5a') + ''.join(Q(f'M{x},265 L{x},540', 5, '#8a5f38') for x in range(190, 650, 60)) + Q('M130,360 L670,360 M140,450 L660,450', 5, '#8a5f38') + Q('M150,260 Q400,-30 650,260', 14, '#8a5f38')
    + circ(250, 230, 60, RED) + circ(370, 215, 55, '#e0434e') + el(500, 230, 50, 85, '#5a2a6a', 20) + el(590, 210, 28, 80, ORG, 25) + ''.join(el(x, 170, 28, 12, DGREEN, r) for x, r in ((250, 0), (370, 20), (450, -20))), (YU, 'g1/0/8'))
banana = lambda x, y, r: g(P('M-170,-30 Q-100,70 60,60 Q170,40 200,-50 Q210,-70 190,-80 Q150,-10 40,20 Q-90,30 -160,-50Z', '#f5df3a') + P('M-170,-30 L-185,-55 L-160,-60Z', '#6b4a2a') + P('M190,-80 L215,-95 L205,-65Z', '#6b4a2a') + Q('M-120,-10 Q-40,50 100,35', 4, '#c9aa1a'), x, y, 1, r)
put('bananas', banana(400, 190, 0) + banana(400, 300, 0) + banana(400, 410, 0), (YU, 'g1/0/9'))
book = (poly([(80, 180), (390, 220), (390, 520), (80, 470)], WHITE) + poly([(410, 220), (720, 180), (720, 470), (410, 520)], WHITE) + ''.join(L(120, 240 + k * 45, 360, 268 + k * 45, 6, '#b8c4d6') + L(440, 268 + k * 45, 680, 240 + k * 45, 6, '#b8c4d6') for k in range(5))
    + P('M400,210 L400,530', 'none') + L(400, 215, 400, 525, 6, '#c4632f'))
put('book', book, (YU, 'g1/0/10;g1/0/14'), (LU, 'g1/0/12'))
put('window', R(150, 60, 500, 480, SKY, 12) + L(400, 60, 400, 540, 10, '#8a5f38') + L(150, 300, 650, 300, 10, '#8a5f38') + cloud(280, 190, .6) + sun(540, 190, 40, 8) + R(120, 530, 560, 40, '#c58f5a', 8), (YU, 'g1/0/12'))
put('tap_wash', R(180, 70, 360, 60, STEEL, 20) + R(470, 70, 70, 130, STEEL, 12) + R(300, 40, 40, 40, RED, 8) + ''.join(L(500, 220 + k * 40, 500, 245 + k * 40, 7, BLUE) for k in range(3)) + R(350, 450, 200, 70, '#e8f4ff', 18) + R(380, 470, 140, 34, '#f4a6b8', 10)
    + ''.join(circ(x, y, r, '#eaf7ff') for x, y, r in ((260, 400, 30), (310, 340, 22), (210, 330, 18), (600, 430, 24), (650, 370, 18))) + glints(700, 150, .8) + glints(110, 220, .6), (YU, 'g1/0/13'))
put('bed', P('M100,330 L700,330 L700,500 L100,500Z', '#8ccf5a') + R(80, 250, 50, 290, '#8a5f38', 12) + R(670, 300, 50, 240, '#8a5f38', 12) + el(200, 310, 80, 36, WHITE) + P('M270,320 L690,320 L690,420 L270,420Z', '#4aa3df') + sun(600, 140, 45, 10), (YU, 'g1/0/15'))

# ---------- safe messages
put('drawing_page', P('M130,70 L670,90 L650,530 L110,510Z', WHITE) + sun(250, 190, 40, 10) + P('M300,440 L300,330 L400,270 L500,330 L500,440Z', YEL) + R(380, 370, 40, 70, RED, 4) + poly([(280, 335), (400, 250), (520, 335)], RED) + ''.join(L(x, 470, x + 20, 440, 4, GREEN) for x in range(160, 600, 40)), (SU, 'g1/0/0'))
put('park_gate', R(120, 180, 70, 360, '#8a5f38', 6) + R(610, 180, 70, 360, '#8a5f38', 6) + R(190, 260, 420, 28, '#c58f5a', 4) + R(190, 360, 420, 28, '#c58f5a', 4) + ''.join(R(x, 220, 30, 280, '#c58f5a', 4) for x in range(215, 600, 70)) + circ(90, 120, 90, DGREEN) + circ(710, 120, 90, GREEN) + ground(540, '#8ccf5a'), (SU, 'g1/0/2'))
put('camera', R(150, 180, 500, 320, '#5a5f70', 28) + R(280, 140, 140, 60, '#3a3f50', 10) + circ(400, 340, 110, STEEL) + circ(400, 340, 80, '#2f4a7a') + circ(400, 340, 40, '#4aa3df') + circ(375, 315, 14, WHITE) + R(530, 205, 80, 40, YEL, 8), (SU, 'g1/0/7'))
put('coins', ''.join(el(x, y, 100, 36, c) + el(x, y - 18, 100, 36, c) for x, y, c in ((300, 470, YEL),)) + ''.join(el(300, 470 - 22 * k, 100, 36, '#f6c744') + el(300, 460 - 22 * k, 100, 36, '#f0b020') for k in range(4)) + el(300, 370, 100, 36, '#f6d35a') + el(540, 500, 90, 32, '#f0b020') + el(540, 478, 90, 32, '#f6d35a') + circ(520, 200, 70, '#f6d35a') + T(520, 225, '$') + glints(650, 130, 1) + glints(160, 250, .8), (SU, 'g1/0/5'))
put('school_bag', R(240, 120, 320, 400, '#4a7fc0', 50) + R(280, 300, 240, 170, '#3a6aa8', 20) + L(300, 380, 500, 380, 6) + circ(400, 380, 14, YEL) + Q('M310,130 Q310,40 400,40 Q490,40 490,130', 18, '#2a4f88') + R(200, 340, 50, 130, '#e8593b', 14) + R(550, 340, 50, 130, '#e8593b', 14), (SU, 'g1/0/6'))

# ---------- how we know
def earth(cx, cy, r=170):
    return g(earth_base(0, 0), cx, cy, r / 170)
def earth_base(cx, cy, r=170):
    return circ(cx, cy, r, '#4aa3df') + P(f'M{cx - 90},{cy - 110} Q{cx - 30},{cy - 140} {cx + 20},{cy - 90} Q{cx + 40},{cy - 40} {cx - 20},{cy} Q{cx - 70},{cy + 20} {cx - 110},{cy - 30}Z', GREEN) + P(f'M{cx + 50},{cy + 10} Q{cx + 120},{cy - 20} {cx + 130},{cy + 50} Q{cx + 100},{cy + 120} {cx + 50},{cy + 90}Z', GREEN) + P(f'M{cx - 80},{cy + 70} Q{cx - 30},{cy + 60} {cx - 20},{cy + 120} Q{cx - 60},{cy + 150} {cx - 90},{cy + 110}Z', GREEN)
put('globe', earth(400, 300), (WU, 'g1/0/0'))
put('sun_earth', sun(210, 300, 110, 14) + earth(600, 300, 70), (WU, 'g1/0/1'))
put('clouds', R(0, 0, 800, 600, SKY, 0) + cloud(250, 200, 1.5) + cloud(560, 340, 1.2) + cloud(300, 450, .8), (WU, 'g1/0/4'))
put('earth_spin', earth(400, 310, 180) + L(400, 60, 400, 100, 8) + L(400, 520, 400, 560, 8) + curve('M180,120 Q400,10 620,120') , (WU, 'g1/0/8'))
put('haldi_soap', R(80, 380, 300, 150, '#f4a6b8', 40) + L(130, 420, 330, 420, 6, '#fbd0dc') + P('M410,420 Q570,440 730,420 Q700,520 570,530 Q440,520 410,420Z', '#c9a46a') + P('M440,430 Q570,120 700,430 Q570,470 440,430Z', '#e8a010') + Q('M520,340 Q570,300 610,340', 4, '#f6c744') + ''.join(circ(x, y, 12, WHITE) for x, y in ((120, 340), (230, 330), (350, 350), (170, 300))), (WU, 'g1/0/11'))

# ---------- colour
def mix(cols, res, big=None):
    b = ''
    if len(cols) == 3:
        b = circ(160, 300, 90, cols[0]) + circ(300, 300, 90, cols[1]) + circ(230, 220, 90, cols[2])
        b = ''.join(f'<circle cx="{x}" cy="{y}" r="90" fill="{c}" stroke="{INK}" stroke-width="4" style="mix-blend-mode:multiply"/>' for (x, y), c in zip(((200, 360), (330, 360), (265, 245)), cols))
        sx = 450
    else:
        r1, r2 = (big or (80, 80))
        b = circ(150, 300, r1, cols[0]) + L(270, 300, 330, 300, 12) + L(300, 270, 300, 330, 12) + circ(450 + r2 // 4, 300, r2, cols[1]); sx = 600
    if len(cols) == 3: b += L(480, 285, 560, 285, 12) + L(480, 330, 560, 330, 12)
    else: b += L(540 + r2 // 2, 285, 580 + r2 // 2, 285, 10) + L(540 + r2 // 2, 320, 580 + r2 // 2, 320, 10) if False else ''
    return b, sx
def mixpic(cols, res, big=None):
    if len(cols) == 3:
        b = ''.join(circ(x, y, 85, c) for (x, y), c in zip(((130, 370), (250, 370), (190, 265)), cols))
        return b + L(350, 295, 430, 295, 12) + L(350, 345, 430, 345, 12) + circ(580, 320, 130, res)
    r1, r2 = big or (85, 85)
    return circ(120, 320, r1, cols[0]) + L(240, 320, 300, 320, 12) + L(270, 290, 270, 350, 12) + circ(390, 320, r2, cols[1]) + L(490, 305, 550, 305, 12) + L(490, 340, 550, 340, 12) + circ(660, 320, 95, res)
YL, BL, RD, GN, OR, PUR = '#f6d33a', '#2f7fd0', '#e03a3a', '#4caf50', '#f28c28', '#8a4fb5'
for slug, cols, res, i, big in (('mix_yb', (YL, BL), GN, 0, None), ('mix_ry', (RD, YL), OR, 1, None), ('mix_rb', (RD, BL), PUR, 2, None), ('mix_ryb', (RD, YL, BL), '#4a2f1f', 3, None),
        ('mix_bg', (BL, GN), '#1fa69a', 4, None), ('mix_rg', (RD, GN), '#7a4a2a', 5, None), ('mix_ob', (OR, BL), '#8a6a4a', 6, None), ('mix_lots_y', (YL, BL), '#9fdc72', 7, (100, 45)),
        ('mix_lots_b', (BL, YL), '#1f6b3a', 8, (100, 45))):
    put(slug, mixpic(cols, res, big), (CU, f'g1/0/{i}'))
put('mix_water', circ(120, 320, 85, GN) + L(240, 320, 300, 320, 12) + L(270, 290, 270, 350, 12) + P('M330,140 L470,140 L450,500 L350,500Z', '#e6f6ff') + P('M336,200 L464,200 L452,495 L348,495Z', '#bfe3f5') + L(490, 305, 550, 305, 10) + L(490, 340, 550, 340, 10) + circ(660, 320, 95, '#c9eab5'), (CU, 'g1/0/9'))

# ---------- light sources
def torch(on=True):
    b = ''
    if on: b += poly([(520, 280), (790, 120), (790, 480), (520, 340)], '#fff3a8') + ''.join(L(540, 310, 770 , y, 4, YEL) for y in (170, 310, 450))
    b += R(100, 270, 330, 80, '#d93a3a', 14) + R(110, 280, 310, 20, '#ee6a6a', 8) + P('M430,250 L540,230 L540,390 L430,370Z', STEEL) + el(535, 310, 14, 80, '#fff3a8' if on else '#aab0bd') + R(190, 255, 40, 20, INK, 4)
    return b
put('torch_on', torch(True), (LU, 'g1/0/2;g2/0/0'))
put('torch_off', torch(False), (LU, 'g1/0/3;g2/0/1'))
def tube(on=True):
    b = ''
    if on: b += ''.join(L(150 + k * 125, 330, 150 + k * 125 + (k - 2.5) * 25, 480, 8, '#f6e04a') for k in range(6) if 150 + k * 125 + (k - 2.5) * 25 < 760)
    b += R(80, 215, 640, 30, '#6a6f80', 8) + R(100, 250, 600, 56, '#fffbe0' if on else '#b8bcc8', 28) + R(60, 245, 50, 66, '#6a6f80', 8) + R(690, 245, 50, 66, '#6a6f80', 8)
    return b
put('tube_on', tube(True), (LU, 'g1/0/4;g2/0/8'))
put('tube_off', tube(False), (LU, 'g2/0/7'))
put('lightning', cloud(400, 150, 1.8, '#6a7088') + bolt(400, 400, 1.9), (LU, 'g1/0/6'))
put('phone_on', R(240, 40, 320, 520, INK, 40) + R(265, 100, 270, 400, '#cdeaff', 14) + ''.join(L(150 + k * 30, 30 + k * 6, 100 + k * 8, 0, 1) for k in range(0)) + ''.join(R(285 + (k % 3) * 85, 120 + (k // 3) * 85, 65, 65, c, 14) for k, c in enumerate((RED, ORG, YEL, GREEN, BLUE, PUR, PINK, '#1fa69a', '#8a5f38')))
    + L(170, 150, 215, 150, 6, YEL) + L(170, 300, 215, 300, 6, YEL) + L(585, 150, 630, 150, 6, YEL) + L(585, 300, 630, 300, 6, YEL), (LU, 'g1/0/7'))
def flame(x, y, s=1): return g(P('M0,-110 C40,-50 60,-20 40,30 Q20,60 0,60 Q-20,60 -40,30 C-60,-20 -25,-50 0,-110Z', ORG) + P('M0,-50 C20,-20 30,0 20,30 Q0,50 -20,30 C-30,0 -10,-20 0,-50Z', '#f6e04a'), x, y, s)
put('campfire', ground(520, '#6a5030') + R(200, 470, 400, 50, '#6b4226', 22) + g(R(-200, -25, 400, 50, '#8a5f38', 22), 400, 480, 1, 25) + g(R(-200, -25, 400, 50, '#6b4226', 22), 400, 480, 1, -25) + flame(400, 420, 2) + flame(300, 450, 1) + flame(510, 450, 1.1), (LU, 'g1/0/8'))
def spoon_s(x, y, rot, col=STEEL, hl=True): return g(el(0, -70, 50, 75, col) + R(-11, -10, 22, 200, col, 11) + (el(-18, -90, 9, 34, WHITE) if hl else ''), x, y, 1, rot)
put('spoon_lying', spoon_s(400, 190, 62) + ground(500, '#e9d3a8')[:0], (LU, 'g1/0/9;g2/0/9'))
put('mirror', P('M170,80 L630,80 L630,520 L170,520Z', '#8a5f38') + R(200, 110, 400, 380, '#cdeaff', 6) + P('M230,480 L430,120 L500,120 L300,480Z', WHITE) + P('M450,480 L560,260 L560,300 L500,480Z', WHITE) + sun(520, 200, 0, 0) if False else
    R(150, 60, 500, 480, '#8a5f38', 16) + R(185, 95, 430, 410, '#cdeaff', 6) + P('M215,480 L425,120 L505,120 L295,480Z', WHITE) + P('M470,480 L580,250 L580,320 L520,480Z', WHITE), (LU, 'g1/0/10'), (MU, 'g2/0/5'))
put('bangle', ''.join(f'<ellipse cx="{400 + k * 18}" cy="{300 + k * 8}" rx="190" ry="190" fill="none" stroke="{INK}" stroke-width="42" opacity="1" transform="rotate({k * 3} 400 300)"/><ellipse cx="{400 + k * 18}" cy="{300 + k * 8}" rx="190" ry="190" fill="none" stroke="#f0b020" stroke-width="30"/>' for k in (-1, 0, 1)) + ''.join(Q(f'M{400 + 205 * math.cos(math.radians(a))},{300 + 205 * math.sin(math.radians(a))} l0,0', 3) for a in (0,)) + Q('M250,220 Q290,150 380,130', 6, '#fff3a8'), (LU, 'g1/0/11'))
put('candle_unlit', R(330, 250, 140, 270, '#fff3d8', 10) + L(400, 250, 400, 190, 8) + ''.join(P(f'M{x},255 Q{x + 15},320 {x + 30},255Z', '#fff3d8') for x in (340, 410)) + R(280, 500, 240, 40, '#c58f5a', 10) + el(400, 255, 70, 16, '#f2e2b8'), (LU, 'g1/0/13'))
put('glass_water', P('M270,120 L530,120 L490,520 L310,520Z', '#e6f6ff') + P('M281,230 L519,230 L489,515 L311,515Z', '#9fd4f2') + Q('M300,230 Q400,250 500,230', 5, WHITE) + L(300, 150, 320, 300, 8, WHITE), (LU, 'g1/0/14'))
put('diya', ground(500, '#e9d3a8') + P('M150,330 Q170,470 300,490 L500,490 Q630,470 650,330 Q400,380 150,330Z', '#d9763e') + el(400, 335, 250, 30, '#b8582a') + el(400, 335, 190, 16, '#6a3a1a') + Q('M400,335 L400,290', 8) + circ(400, 285, 8, INK) + Q('M400,270 C340,220 460,190 400,140 C350,100 440,70 400,40', 12, '#b8bcc8'), (LU, 'g2/0/3'))
put('night_earth', circ(400, 300, 190, '#4aa3df') + '<path d="M400,110 A190,190 0 0 0 400,490 A110,190 0 0 1 400,110Z" fill="#1f2a5a" stroke="none"/>'.replace('A110', 'A110') + circ(400, 300, 190, 'none') + sun(740, 300, 40, 10) + ''.join(poly([(x, y - 14), (x + 4, y - 4), (x + 14, y), (x + 4, y + 4), (x, y + 14), (x - 4, y + 4), (x - 14, y), (x - 4, y - 4)], YEL) for x, y in ((190, 240), (250, 360), (150, 410), (230, 150))), (LU, 'g2/0/5'))

# ---------- materials
put('tumbler', P('M250,100 L550,100 L500,520 L300,520Z', STEEL) + el(400, 100, 150, 24, '#e8ecf2') + L(290, 150, 330, 480, 12, WHITE) + R(300, 505, 200, 22, '#8f94a0', 8), (MU, 'g2/0'.replace('g2/0', 'g2/0/0')))
put('pillow', P('M120,170 Q400,90 680,170 Q720,300 680,430 Q400,510 120,430 Q80,300 120,170Z', '#f4a6b8') + Q('M120,170 Q200,300 120,430 M680,170 Q600,300 680,430', 5, '#c9707a') + Q('M250,260 Q400,230 550,260', 5, '#fbd0dc'), (MU, 'g2/0/1'))
put('coconut_shell', P('M120,300 Q400,60 680,300 Q640,500 400,520 Q160,500 120,300Z', '#6b4226') + ''.join(Q(f'M{x},{y} l{dx},{dy}', 4, '#3a2412') for x, y, dx, dy in ((220, 300, 30, 20), (300, 220, 25, 30), (420, 190, 10, 35), (520, 230, -20, 30), (580, 320, -30, 20), (300, 420, 30, -20), (420, 450, 0, -35), (530, 410, -30, -20), (400, 320, 20, 20))) + circ(400, 330, 8, '#3a2412'), (MU, 'g2/0/2'))
put('doormat', R(110, 190, 580, 250, '#c9a46a', 14) + ''.join(L(x, 190 if y else 190, x - 6, 175, 4, '#8a6a3a') for x, y in [(130 + k * 22, 1) for k in range(26)]) + ''.join(L(x, 440, x + 6, 455, 4, '#8a6a3a') for x in range(130, 680, 22)) + R(150, 230, 500, 170, '#a9794a', 6) + T(400, 335, 'Welcome'), (MU, 'g2/0/4'))
put('chappal', P('M270,60 Q400,20 480,100 Q560,250 520,430 Q500,540 380,545 Q270,540 250,430 Q220,250 270,60Z', '#4aa3df') + Q('M300,200 Q390,150 485,210', 24, '#e8593b') + Q('M390,175 L390,330', 24, '#e8593b'), (MU, 'g2/0/6'))
put('clay_pot', P('M330,100 L470,100 L480,170 Q640,260 600,400 Q560,530 400,540 Q240,530 200,400 Q160,260 320,170Z', '#d9763e') + el(400, 100, 85, 24, '#b8582a') + el(400, 100, 60, 14, '#6a3a1a') + Q('M240,320 Q400,360 560,320 M260,420 Q400,455 540,420', 5, '#a04a1a'), (MU, 'g2/0/7'))
put('towel', R(150, 140, 500, 330, '#4aa3df', 24) + ''.join(R(150, 190 + k * 80, 500, 26, WHITE, 0) for k in range(3)) + ''.join(L(x, 470, x + 4, 520, 5, '#4aa3df') for x in range(170, 640, 24)) + Q('M150,300 Q400,330 650,300', 5, '#2f7fb8') + Q('M150,420 Q400,450 650,420', 4, '#2f7fb8'), (MU, 'g2/0/8'))
put('foil', P('M130,330 L330,180 L430,260 L560,150 L690,300 L640,420 L180,430Z', '#e8ecf2') + ''.join(Q(f'M{a},{b} L{c},{d}', 5, WHITE) for a, b, c, d in ((330, 180, 300, 400), (430, 260, 420, 410), (560, 150, 540, 420), (240, 260, 200, 420))) + Q('M330,180 L430,260 L560,150', 4, '#8f94a0') + R(110, 440, 580, 80, '#d9b88a', 14) + L(110, 480, 690, 480, 4, '#a9794a') + el(110, 480, 18, 40, '#c9a46a') + el(690, 480, 18, 40, '#c9a46a'), (MU, 'g2/0/9'))
put('wooden_spoon', g(el(0, -80, 64, 100, '#c58f5a') + R(-14, 0, 28, 250, '#c58f5a', 14) + Q('M-34,-120 Q-20,-60 -30,-20 M20,-130 L20,-30', 4, '#8a5f38'), 400, 260, 1, 62), (MU, 'g2/0/10'))
put('bucket_water', P('M200,170 L600,170 L550,520 L250,520Z', '#4a8fd0') + el(400, 170, 200, 40, '#bfe3f5') + el(400, 175, 175, 28, '#4aa3df') + Q('M300,165 Q360,150 420,160', 5, WHITE) + Q('M210,170 Q400,-40 590,170', 12, STEEL), (MU, 'g2/0/11'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    json.dump(LOC, open(os.path.join(sys.argv[1], 'locs.json'), 'w'))
    print(len(D), 'drawn')

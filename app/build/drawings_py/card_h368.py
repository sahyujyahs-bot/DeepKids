"""Code-drawn card fronts for batch h368 (food safety, coin tosses, sensors, adaptations, fossils, early humans,
inheritance, ecology). python3 app/build/drawings_py/card_h368.py <out dir>   writes <slug>.svg; render with render_svg.js,
then put on cards with card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
CREAM = '#fff1c9'
out = {}
def put(k, body): out[k] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def table(y=470): return rect(40, y, 720, 40, '#c9a46a', 6)
def ground(y=480, f='#c9a46a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="140" fill="{f}"/>'
def wave(y, col='#4aa3df', n=0): return f'<path d="M0,{y} q50,-30 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 V600 H0Z" class="o" fill="{col}"/>'
def sun(x=700, y=100): return circ(x, y, 50, '#ffd84a')

# ---------- FOOD SAFETY ----------
def bowl(cx, cy, r, fill, rim='#e8e0d0'):
    return (f'<path class="o" d="M{cx-r},{cy} A{r},{r*.75} 0 0 0 {cx+r},{cy} Z" fill="{rim}"/>' + el(cx, cy, r, r * .22, fill)
            + rect(cx - r * .35, cy + r * .7, r * .7, 14, rim, 4))
def steam(cx, cy): return ''.join(f'<path d="M{cx+k},{cy} q-14,-22 0,-44 q14,-22 0,-44" fill="none" stroke="#9aa" stroke-width="6" stroke-linecap="round" opacity=".7"/>' for k in (-40, 0, 40))
def jar(cx, cy, w, h, fill, lid='#c0392b', glass='#eaf6fb'):
    return (rect(cx - w / 2, cy - h / 2, w, h, glass, 26) + rect(cx - w / 2 + 12, cy - h / 2 + 50, w - 24, h - 66, fill, 16)
            + rect(cx - w / 2 + 6, cy - h / 2 - 30, w - 12, 36, lid, 8))
def mango(x, y, s=1): return g(el(0, 0, 30, 20, '#f2b01e', 25) + el(10, -4, 8, 5, '#fbe08a', 25), x, y, s)
def tin(cx, cy, w=200, h=220, bulge=0, label='#e8593b'):
    b = f'<path class="o" d="M{cx-w/2},{cy-h/2} Q{cx},{cy-h/2-bulge} {cx+w/2},{cy-h/2} V{cy+h/2} Q{cx},{cy+h/2+bulge} {cx-w/2},{cy+h/2}Z" fill="#c9ced8"/>'
    b += rect(cx - w / 2, cy - h / 4, w, h / 2, label, 0) + el(cx, cy, 40, 26, '#8a4a2a') + el(cx - 12, cy - 6, 10, 6, '#b86a3a') + el(cx + 14, cy + 8, 10, 6, '#b86a3a')
    return b
put('sprouts', ground(430, '#d9c196') + bowl(400, 310, 190, '#9ccf5a', '#4aa3df')
    + ''.join(g(el(0, 0, 14, 9, '#8ab04a') + path('M10,0 q22,-8 30,6', 'none', 5, '#fff6e0'), 280 + (k * 47) % 220, 288 + (k * 29) % 36, 1, (k * 40) % 180) for k in range(11)))
put('tin_swollen', ground(430, '#d9c196') + tin(400, 290, 220, 240, 36) + path('M290,170 Q400,120 510,170', 'none', 4) + g(text(0, 0, '!', 't'), 400, 100, 2.4))
put('dal', ground(430, '#d9c196') + steam(400, 190) + bowl(400, 300, 170, '#e8b923', '#e8e0d0') + ''.join(circ(340 + k * 40, 296 + (k % 2) * 10, 6, '#f6d96a') for k in range(4)))
put('milk_pot', ground(430, '#d9c196') + path('M240,300 H560 V420 Q400,460 240,420Z', STEEL) + rect(220, 270, 360, 34, '#dfe3ea', 14) + circ(400, 258, 18, GREY) + path('M240,330 q-50,0 -50,30', 'none', 10) + path('M560,330 q50,0 50,30', 'none', 10))
put('spinach', ground(440, '#d9c196') + ''.join(g(el(0, -90, 70, 100, '#3f9a3c') + thin(0, -190, 0, 0, '#2c7a2a', 4) + rect(-8, 0, 16, 70, '#7ab648', 4), x, 420, 1, a) for x, a in ((280, -28), (340, -12), (400, 0), (460, 12), (520, 28))))
put('fish', wave(350, '#bfe3f5') + el(400, 320, 220, 110, '#8fa6c4') + poly([(590, 320), (720, 220), (720, 420)], '#8fa6c4') + poly([(380, 215), (440, 150), (480, 220)], '#6e87a8')
    + circ(250, 300, 20, '#fff') + dot(244, 300, 9) + path('M300,260 q-30,60 0,120', 'none', 5, '#e8593b') + ''.join(path(f'M{400+k*40},270 q15,45 0,100', 'none', 3, '#6e87a8') for k in range(4)))
put('milk_pouch', ground(470, '#d9c196') + path('M260,130 L540,130 L560,170 L560,440 Q400,470 240,440 L240,170Z', '#fff') + rect(260, 200, 280, 140, '#4aa3df', 6)
    + g(path('M0,-45 C25,-8 32,8 32,18 A32,32 0 0 1 -32,18 C-32,8 -25,-8 0,-45Z', '#fff'), 400, 270, 1.2) + thin(260, 130, 540, 130, INK, 5))
put('curd', ground(430, '#d9c196') + bowl(400, 300, 180, '#fffdf5', '#e8593b') + ''.join(path(f'M{330+k*40},296 q10,10 20,0', 'none', 3, '#d9d3c0') for k in range(3)))
put('tomatoes', ground(450, '#d9c196') + ''.join(circ(x, y, r, RED) + poly([(x - 20, y - r + 6), (x, y - r + 22), (x + 20, y - r + 6), (x + 6, y - r - 10), (x - 6, y - r - 10)], '#3f9a3c') for x, y, r in ((280, 340, 90), (520, 340, 95), (400, 250, 85))))
put('potatoes', ground(450, '#d9c196') + ''.join(el(x, y, 100, 70, '#c9a06a', a) + dot(x - 20, y - 10, 5, '#8a6a3a') + dot(x + 30, y + 14, 5, '#8a6a3a') for x, y, a in ((280, 340, -10), (510, 330, 12), (400, 240, 0))))
put('eggs', ground(450, '#d9c196') + rect(120, 300, 560, 120, '#c9ced8', 20) + ''.join(el(x, 300, 58, 78, '#fff8ea') for x in (210, 340, 470, 600)))
put('onions', ground(450, '#d9c196') + ''.join(g(path('M0,-110 q10,40 40,60 q60,50 0,130 q-40,40 -80,0 q-60,-80 0,-130 q30,-20 40,-60Z', '#d9964a') + thin(0, -100, 0, 60, '#a8641c', 3) + thin(-34, -40, -30, 40, '#a8641c', 3) + thin(34, -40, 30, 40, '#a8641c', 3), x, y, 1) for x, y in ((250, 330), (400, 340), (550, 330))))
put('atta', ground(460, '#d9c196') + rect(220, 160, 360, 300, '#eaf6fb', 24) + rect(230, 260, 340, 190, '#f1e0b8', 16) + rect(210, 110, 380, 60, '#4aa3df', 12) + thin(210, 140, 590, 140, INK, 3)
    + g(thin(0, 0, 0, 90, '#b8923a', 5) + ''.join(el(8 * (k % 2 * 2 - 1), -8 - k * 18, 8, 14, '#e8c15a', 20 * (k % 2 * 2 - 1)) for k in range(5)), 400, 380))
put('ghee', ground(470, '#d9c196') + jar(400, 300, 300, 320, '#f4c430', '#e8593b'))
put('pickle', ground(470, '#d9c196') + jar(400, 300, 300, 320, '#d9731a', '#e8593b') + rect(250, 160, 300, 38, '#f8e08a', 6) + ''.join(mango(310 + (k % 3) * 90, 280 + (k // 3) * 80) for k in range(6)))
put('rice_bin', ground(470, '#d9c196') + rect(220, 170, 360, 290, '#c9ced8', 20) + rect(205, 135, 390, 50, '#4aa3df', 10) + rect(250, 230, 300, 190, '#fffdf5', 10) + ''.join(el(280 + (k * 37) % 240, 250 + (k * 53) % 150, 12, 4, '#e8e0d0', (k * 40) % 180) for k in range(22)) + circ(400, 160, 14, GREY))
put('tin_beans', ground(470, '#d9c196') + tin(290, 310, 190, 230, 0, '#7ab648') + tin(510, 310, 190, 230, 0, '#7ab648'))
put('honey', ground(470, '#d9c196') + jar(380, 310, 300, 320, '#f2a81e', '#8a4a2a') + g(rect(-9, -120, 18, 150, '#c9a46a', 6) + ''.join(path(f'M-40,{20+k*20} h80', 'none', 5, '#8a4a2a') for k in range(4)) + el(0, 60, 42, 30, '#c9a46a'), 640, 330, 1, 25))

# ---------- COINS ----------
def coin(x, y, head):
    f, c = ('#f6c744', 'H') if head else ('#c9ced8', 'T')
    return circ(x, y, 80, f) + circ(x, y, 60, 'none') + g(text(0, 0, c, 't'), x, y + 16, 2.6)
for n in range(7):
    cs = ''.join(coin(150 + (k % 3) * 250, 150 + (k // 3) * 300, k < n) for k in range(6))
    put(f'coins{n}', cs)

# ---------- SENSORS ----------
put('push_button', ground(500, '#9ec777') + rect(360, 250, 80, 250, '#8a6a3a', 6) + rect(310, 150, 180, 140, STEEL, 16) + circ(400, 220, 52, RED) + circ(400, 210, 38, '#f2806a') + '')
put('doorway', rect(100, 70, 40, 450, '#8a6a3a', 4) + rect(660, 70, 40, 450, '#8a6a3a', 4) + rect(100, 40, 600, 40, '#8a6a3a', 4) + rect(140, 80, 520, 440, '#fff6e0', 0, 'fill-opacity=".1"')
    + rect(150, 270, 40, 70, STEEL, 6) + rect(610, 270, 40, 70, STEEL, 6) + thin(190, 305, 610, 305, RED, 8) + thin(190, 305, 610, 305, '#ff9a8a', 3) + dot(170, 305, 8, RED) + dot(630, 305, 8, '#4a4'))
put('fridge_sensor', rect(230, 40, 340, 520, '#eaf6fb', 24) + rect(250, 70, 300, 210, '#cfeaf5', 8) + thin(230, 300, 570, 300, INK, 5) + rect(250, 320, 300, 210, '#cfeaf5', 8) + thin(535, 90, 535, 250, INK, 8)
    + g(rect(-12, -80, 24, 130, '#fff', 12) + circ(0, 60, 24, RED) + rect(-6, -10, 12, 70, RED, 4), 400, 190, 1) + ''.join(path(f'M{330+k*30},350 l10,10 l-10,10 l10,10', 'none', 3, BLUE) for k in range(5)))
put('microphone', ground(520, '#9ec777') + path('M395,300 L415,300 L430,520 L380,520Z', '#4a4e60') + circ(405, 230, 85, '#aab0c0') + ''.join(thin(335 + k * 24, 180, 335 + k * 24, 280, '#7a8090', 4) for k in range(7)) + ''.join(path(f'M{520+k*35},{150+k*0} q40,80 0,160', 'none', 6, BLUE) for k in range(3)))

# ---------- ADAPTATIONS ----------
sp = ''
for (x, y) in [(400, 130), (400, 190), (400, 250), (400, 310), (400, 370), (400, 430), (270, 250), (270, 310), (520, 220), (520, 290)]:
    sp += thin(x - 22, y, x - 38, y - 8, INK, 3) + thin(x + 22, y, x + 38, y - 8, INK, 3)
put('cactus', ground(480, '#e8c98a') + sun() + path('M360,480 V120 Q400,80 440,120 V480Z', '#3f9a3c') + path('M360,330 H290 Q250,330 250,290 V210 Q250,185 275,185 Q300,185 300,210 V290 H360Z', '#3f9a3c') + path('M440,300 H510 Q550,300 550,260 V190 Q550,165 525,165 Q500,165 500,190 V260 H440Z', '#3f9a3c') + sp)
put('camel_foot', ground(420, '#f0d9a0') + rect(300, 100, 80, 160, '#d9a65a', 10) + path('M240,260 q-30,100 160,100 q190,0 160,-100 q-80,-40 -160,-40 q-80,0 -160,40Z', '#c9964a') + ''.join(thin(300 + k * 90, 290, 300 + k * 90, 340, '#8a6a3a', 4) for k in range(3))
    + ''.join(thin(40 + k * 40, 420 + (k % 2) * 8, 60 + k * 40, 430, '#c9a46a', 3) for k in range(18)) + thin(150, 520, 650, 520, INK, 4) + path('M250,420 q150,70 300,0', 'none', 5, INK, 'stroke-dasharray="10 8"'))
put('lotus_leaf', f'<rect width="800" height="600" fill="#6fb6d9"/>' + el(400, 330, 330, 170, '#3f9a3c') + path('M400,330 L640,290', 'none', 4) + path('M400,330 L560,420', 'none', 4) + path('M400,330 L220,420', 'none', 4) + path('M400,330 L180,280', 'none', 4) + path('M400,330 L400,170', 'none', 4)
    + path('M400,330 L470,185 A220,70 0 0 1 400,155Z', '#6fb6d9') + ''.join(path(f'M{70+k*160},500 q50,-20 100,0', 'none', 4, '#bfe3f5') for k in range(5)))
put('lotus_stalk', circ(400, 300, 230, '#7ab648') + circ(400, 300, 195, '#cfe8a8') + ''.join(circ(400 + 90 * math.cos(math.radians(60 * k)), 300 + 90 * math.sin(math.radians(60 * k)), 40, '#fff6e0') for k in range(6)) + circ(400, 300, 36, '#fff6e0')
    + ''.join(thin(400 + 150 * math.cos(math.radians(30 + 60 * k)), 300 + 150 * math.sin(math.radians(30 + 60 * k)), 400 + 190 * math.cos(math.radians(30 + 60 * k)), 300 + 190 * math.sin(math.radians(30 + 60 * k)), INK, 3) for k in range(6)))
put('deodar', ground(500, '#f4fbff') + ''.join(poly([(400, 80 + k * 105), (330 - k * 36 + 0, 220 + k * 105), (470 + k * 36, 220 + k * 105)], '#2f7a3a') + path(f'M{385-k*10},{120+k*105} q15,-20 30,0', 'none', 18, '#fff') for k in range(4)) + rect(380, 470, 40, 50, '#8a5a2a', 4)
    + ''.join(circ(80 + k * 90, 40 + (k * 61) % 100, 6, '#fff') for k in range(9)) + ''.join(dot(60 + (k * 97) % 700, 30 + (k * 43) % 300, 5, '#cfe8f5') for k in range(10)))
def tiger_face():
    b = poly([(230, 150), (190, 70), (290, 110)], ORG) + poly([(570, 150), (610, 70), (510, 110)], ORG) + circ(400, 300, 220, ORG)
    b += path('M300,220 q-70,-10 -90,40 q50,0 90,-10Z', INK, 0) + path('M500,220 q70,-10 90,40 q-50,0 -90,-10Z', INK, 0)
    b += el(400, 400, 130, 95, '#fff8ea') + ''.join(poly(p, INK) for p in ([(400, 90), (380, 160), (420, 160)], [(350, 105), (345, 170), (375, 160)], [(450, 105), (455, 170), (425, 160)]))
    b += el(310, 270, 38, 26, YEL) + el(490, 270, 38, 26, YEL) + el(310, 270, 9, 22, INK) + el(490, 270, 9, 22, INK)
    b += poly([(370, 340), (430, 340), (400, 375)], '#d9748a') + path('M400,375 v25 q-30,25 -50,0 M400,400 q30,25 50,0', 'none', 4)
    return b
put('tiger_eyes', f'<rect width="800" height="600" fill="#cfe8a8"/>' + tiger_face())
put('tiger_stripes', ground(430, '#cfe8a8') + ''.join(path(f'M{60+k*40},430 l8,-110 l10,110', '#7ab648', 3) for k in range(20)) + path('M130,330 q-60,-50 -40,-140', 'none', 18, ORG) + ''.join(thin(106 - k * 0, 260 + k * 0, 90, 255, INK, 1) for k in range(0))
    + rect(180, 380, 50, 100, ORG, 10) + rect(260, 380, 50, 100, ORG, 10) + rect(480, 380, 50, 100, ORG, 10) + rect(560, 380, 50, 100, ORG, 10) + el(400, 330, 240, 100, ORG)
    + ''.join(path(f'M{250+k*50},{245+abs(k-3)*3} l-10,{70+(k%2)*20}', 'none', 11, INK) for k in range(7)) + circ(660, 280, 75, ORG) + poly([(615, 225), (620, 180), (660, 215)], ORG) + el(690, 305, 38, 28, '#fff8ea') + dot(675, 265, 8) + dot(718, 295, 7, '#d9748a') + path('M650,215 l-5,25 M675,210 l-2,25', 'none', 6))
put('cobra', ground(500, '#e8c98a') + el(400, 470, 270, 70, '#8a7a3a') + el(400, 440, 190, 50, '#a8933f') + path('M400,440 Q400,300 400,260', 'none', 70, '#a8933f', 'stroke-linecap="round"') + path('M400,420 Q400,300 400,260', 'none', 52, '#c9b44f') + path('M310,170 Q400,110 490,170 Q470,300 400,330 Q330,300 310,170Z', '#a8933f') + path('M345,185 Q400,150 455,185 Q440,280 400,300 Q360,280 345,185Z', '#d9c85a')
    + circ(370, 175, 12, YEL) + circ(430, 175, 12, YEL) + dot(370, 175, 5) + dot(430, 175, 5) + path('M400,195 v60 M400,255 l-14,26 M400,255 l14,26', 'none', 4, RED))
def spider():
    b = ''.join(thin(0, 0, 70 * math.cos(math.radians(a)), 55 * math.sin(math.radians(a)) - 15, INK, 5) for a in (-155, -125, -55, -25, 25, 55, 125, 155)) 
    return b + el(0, 10, 36, 44, '#4a3a30') + circ(0, -38, 22, '#4a3a30') + dot(-8, -42, 5, '#fff') + dot(8, -42, 5, '#fff')
def web(cx, cy, R):
    b = ''.join(thin(cx, cy, cx + R * math.cos(math.radians(30 * k)), cy + R * math.sin(math.radians(30 * k)), '#8f8f98', 3) for k in range(12))
    for r in (R * .2, R * .38, R * .56, R * .76, R * .96): b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8f8f98" stroke-width="2.5"/>'
    return b
put('web', f'<rect width="800" height="600" fill="#cfe8a8"/>' + thin(60, 70, 190, 160, '#8a5a2a', 12) + web(400, 300, 260) + g(spider(), 400, 300, .9)
    + g(el(0, 0, 28, 14, '#4a3a30') + el(-8, -18, 22, 10, '#cfe0ff', 20) + el(8, -18, 22, 10, '#cfe0ff', -20), 560, 190, 1, -30) + ''.join(thin(560 + k * 4, 190, 520 + k * 8, 235, '#8f8f98', 3) for k in range(0)))
def star_shell():
    b = path('M-200,0 A200,150 0 0 1 200,0Z', '#f6c744') + path('M-200,0 q0,24 20,24 H180 q20,0 20,-24Z', '#d9a21c')
    for cx, cy in ((0, -75), (-110, -45), (110, -45), (-60, -10), (60, -10)):
        b += poly([(cx + (40 if k % 2 == 0 else 15) * math.cos(math.radians(60 * k)), cy + (40 if k % 2 == 0 else 15) * math.sin(math.radians(60 * k))) for k in range(12)] if False else [(cx + (38 if k % 2 == 0 else 14) * math.cos(math.radians(36 * k - 90)), cy + (38 if k % 2 == 0 else 14) * math.sin(math.radians(36 * k - 90))) for k in range(10)], '#4a3a30')
    return b
put('tortoise', ground(480, '#e8c98a') + g(star_shell(), 400, 400, 1.35) + el(645, 360, 42, 32, '#c9b27a') + dot(660, 352, 6) + rect(250, 410, 60, 70, '#c9b27a', 10) + rect(450, 410, 60, 70, '#c9b27a', 10))

# ---------- FOSSILS ----------
def stone_bg(): return '<rect width="800" height="600" fill="#cdbfa6"/>' + ''.join(f'<path d="M0,{100*k+60} q200,{-30+k*10} 400,0 t400,0" fill="none" stroke="#b5a589" stroke-width="3"/>' for k in range(6))
def trilobite():
    b = el(0, 0, 130, 210, '#8a7a62') + el(0, -150, 120, 70, '#7a6a52')
    for k in range(7): b += path(f'M{-120+k*4},{-70+k*30} q120,26 {240-k*8},0', 'none', 5, INK)
    b += thin(0, -80, 0, 200, INK, 4) + circ(-50, -150, 14, '#cdbfa6') + circ(50, -150, 14, '#cdbfa6')
    return b
put('trilobite', stone_bg() + g(trilobite(), 400, 310, 1.15))
def ammonite():
    pts = []
    for i in range(0, 721, 8):
        a = math.radians(i); r = 12 + i * .22
        pts.append((r * math.cos(a), r * math.sin(a)))
    b = path('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + ' Z', '#b5a082') 
    for i in range(30, 721, 30):
        a = math.radians(i); r = 12 + i * .22
        b += thin(r * math.cos(a), r * math.sin(a), (r - 30 - i * .04) * math.cos(a), (r - 30 - i * .04) * math.sin(a), INK, 3)
    return b + f'<path d="M{" L".join(f"{x:.0f},{y:.0f}" for x, y in pts[::2])}" fill="none" stroke="{INK}" stroke-width="5"/>'
put('ammonite', stone_bg() + g(ammonite(), 400, 300, 1.4))
def coral(x, y, s, col):
    return g(path('M0,0 V-120', 'none', 22, col) + path('M0,-60 L-60,-130', 'none', 18, col) + path('M0,-80 L55,-150', 'none', 18, col) + path('M-60,-130 L-70,-180', 'none', 14, col) + path('M55,-150 L75,-195', 'none', 14, col) + path('M0,-120 L-8,-185', 'none', 14, col), x, y, s)
put('reef', f'<rect width="800" height="600" fill="#6fb6d9"/>' + ground(500, '#e8d9a0') + coral(180, 520, 1.5, '#e8593b') + coral(400, 530, 1.7, '#f06aa0') + coral(620, 520, 1.5, '#f28c28')
    + g(el(0, 0, 80, 40, '#9aa3b5') + poly([(75, 0), (125, -35), (125, 35)], '#9aa3b5') + circ(-45, -8, 10, '#fff') + dot(-48, -8, 5) + ''.join(thin(-10 + k * 25, -30, -10 + k * 25, 30, '#6a7388', 4) for k in range(3)), 300, 170, 1, 0))

# ---------- EARLY HUMANS ----------
put('hand_axe', ground(470, '#c9b27a') + path('M400,90 Q560,260 480,420 Q400,500 320,420 Q240,260 400,90Z', '#9aa0a8') + path('M400,130 Q520,260 460,390 Q400,450 340,390 Q280,260 400,130Z', '#b8bec6') + ''.join(path(f'M{330+k*28},{200+(k%2)*50} l20,30', 'none', 3) for k in range(4)))
def flame(x, y, s, col): return g(path('M0,-150 C60,-80 70,-40 55,0 C40,30 -40,30 -55,0 C-70,-40 -50,-90 0,-150Z', col), x, y, s)
put('fire', f'<rect width="800" height="600" fill="#2b2f4a"/>' + ''.join(dot((k * 131) % 800, (k * 71) % 300, 3, '#fff6e0') for k in range(20)) + flame(400, 400, 2.2, '#e8593b') + flame(400, 400, 1.5, '#f28c28') + flame(400, 400, .8, '#f6d33a')
    + g(rect(-160, -20, 320, 44, '#8a5a2a', 22), 400, 450, 1, 15) + g(rect(-160, -20, 320, 44, '#6a4018', 22), 400, 450, 1, -15))
put('tablet', ground(480, '#c9a46a') + path('M180,120 H620 Q650,120 650,150 V430 Q650,470 620,470 H180 Q150,470 150,430 V150 Q150,120 180,120Z', '#b8845a') + ''.join(g(thin(0, 0, 40, 0, INK, 6) + thin(0, -14, 0, 14, INK, 6) + thin(18, -14, 18, 14, INK, 6) if (k + r) % 3 else thin(0, 0, 36, 14, INK, 6) + thin(0, 0, 36, -14, INK, 6), 205 + k * 90, 180 + r * 85) for r in range(3) for k in range(5)))
def bison(): return (path('M-120,0 Q-150,-80 -60,-100 Q20,-120 70,-60 Q120,-70 150,-30 Q160,10 120,20 Q100,60 70,70 L70,140 H40 L30,70 H-70 L-80,140 H-110 L-110,60 Q-130,40 -120,0Z', '#b8402a') + circ(125, -25, 5, '#f0d9a0') + path('M135,-48 q10,-25 25,-20', 'none', 5, '#f0d9a0'))
put('rock_art', '<rect width="800" height="600" fill="#9a8a78"/>' + ''.join(f'<path d="M0,{100*k+40} q200,{-30+k*10} 400,0 t400,0" fill="none" stroke="#857665" stroke-width="3"/>' for k in range(6)) + g(bison(), 400, 300, 1.9))
put('cave_marks', '<rect width="800" height="600" fill="#7a6a58"/>' + ''.join(f'<path d="M0,{100*k+40} q200,{-30+k*10} 400,0 t400,0" fill="none" stroke="#6a5a48" stroke-width="3"/>' for k in range(6)) + ''.join(thin(150 + k * 60, 160, 150 + k * 60, 300, '#c0392b', 14) for k in range(9)) + ''.join(circ(200 + k * 80, 420, 30, '#c0392b') for k in range(6)))
put('island', f'<rect width="800" height="600" fill="#bfe3f5"/>' + sun(110, 90) + wave(400) + path('M520,420 Q600,300 680,420Z', '#e8d9a0') + path('M600,350 q-10,-60 0,-90', 'none', 10, '#8a5a2a') + ''.join(path(f'M600,262 q{60*s},-30 {80*s},{20+k*10}', 'none', 8, '#3f9a3c') for s in (-1, 1) for k in range(2))
    + path('M80,470 Q120,520 280,480 L260,440 H110Z', '#8a5a2a') + path('M190,440 V300 L260,420Z', '#fff6e0') + path('M330,330 H430', 'none', 6, INK, 'stroke-dasharray="12 10" marker-end="url(#a)"'))
put('birch_glue', ground(480, '#d9c196') + path('M120,300 Q120,200 220,200 H340 V400 H220 Q120,400 120,300Z', '#fffdf5') + ''.join(thin(250 + k * 20, 210 + k % 2 * 0, 250 + k * 20, 230, INK, 5) for k in range(4)) + el(120, 300, 24, 100, '#e8e0d0') + ''.join(thin(130 + k * 0, 240 + k * 20, 160, 250 + k * 20, INK, 4) for k in range(0))
    + rect(430, 310, 280, 36, '#8a5a2a', 10) + path('M460,300 L560,328 L460,356 Z', '#9aa0a8') + el(450, 328, 22, 24, '#2b2420') + path('M330,290 q60,0 110,38', 'none', 6, '#2b2420', 'marker-end="url(#a)"'))

# ---------- CLOSEST COUSINS ----------
put('termite_twig', ground(500, '#9ec777') + path('M180,500 Q200,300 300,200 Q400,100 500,200 Q600,300 620,500Z', '#c9964a') + ''.join(el(300 + (k * 61) % 220, 240 + (k * 83) % 220, 12, 7, '#7a5a30') for k in range(7)) + path('M545,330 Q640,200 720,120', 'none', 9, '#6a4a28') + path('M545,330 l-14,10', 'none', 6, '#6a4a28')
    + ''.join(g(el(0, 0, 10, 5, '#e8e0d0') + dot(5, 0, 3), 300 + k * 60, 100 + (k % 2) * 30) for k in range(0)) + ''.join(g(el(0, 0, 16, 7, '#e8e0d0') + circ(10, 0, 5, '#e8e0d0'), 640 + k * 30, 90 + k * 22, 1, -30) for k in range(0)))
put('cook_pot', f'<rect width="800" height="600" fill="#2b2f4a"/>' + flame(400, 480, 2, '#e8593b') + flame(400, 480, 1.3, '#f28c28') + path('M240,200 H560 V360 Q400,420 240,360Z', '#4a4e60') + rect(220, 175, 360, 40, '#6a6e80', 14) + g(steam(0, 0), 400, 150, 1) + g(rect(-200, -20, 400, 40, '#8a5a2a', 18), 400, 500, 1, 8))

# ---------- INHERITANCE ----------
def bdrop(x, y, c, lab): return g(path('M0,-80 C50,-10 62,20 62,40 A62,62 0 0 1 -62,40 C-62,20 -50,-10 0,-80Z', '#d9302a'), x, y, 1) + g(text(0, 0, lab, 't'), x, y + 62, 2.2).replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
put('blood_groups', ''.join(bdrop(130 + k * 180, 280, 0, l) for k, l in enumerate(('A', 'B', 'AB', 'O'))))
put('sickle', rect(40, 120, 720, 360, '#c9393a', 30, 'fill-opacity=".25"') + ''.join(g(el(0, 0, 70, 70, '#d9302a') + el(0, 0, 28, 28, '#a82020'), x, y) for x, y in ((130, 220), (260, 340), (140, 400), (330, 190))) + ''.join(g(path('M-90,0 Q0,-90 90,0 Q0,-30 -90,0Z', '#d9302a'), x, y, 1, a) for x, y, a in ((560, 200, 0), (620, 330, 40), (500, 420, -30), (680, 440, 10)))
    + thin(400, 130, 400, 470, INK, 3))
put('glasses', ground(420, '#d9c196') + circ(280, 290, 100, '#cfeaf5') + circ(520, 290, 100, '#cfeaf5') + path('M380,270 q20,-20 40,0', 'none', 12) + path('M180,270 L90,230', 'none', 12) + path('M620,270 L710,230', 'none', 12)
    + path('M230,255 q20,-25 50,-25', 'none', 8, '#fff') + path('M470,255 q20,-25 50,-25', 'none', 8, '#fff'))
put('flamingo', f'<rect width="800" height="600" fill="#bfe3f5"/>' + wave(500) + path('M420,350 V510', 'none', 10, '#e8593b') + el(430, 270, 130, 90, '#f4879f', -10) + path('M330,260 q-90,-60 -50,-140 q30,-50 70,-30', 'none', 30, '#f4879f') + el(340, 80, 36, 28, '#f4879f') + path('M350,90 q30,0 30,35 q-30,10 -48,-8Z', '#2b2420') + circ(325, 72, 8, '#fff') + dot(325, 72, 4)
    + path('M510,230 q50,60 -20,90', 'none', 8, '#e8607f') + path('M380,350 q0,50 30,50', 'none', 8, '#e8593b'))
def ishihara():
    b = circ(400, 300, 260, '#fff6e0'); import random; rnd = random.Random(5)
    for _ in range(420):
        x, y = rnd.uniform(160, 640), rnd.uniform(60, 540); d = math.hypot(x - 400, y - 300)
        if d > 250: continue
        ring = 80 < d < 150 and rnd.random() < 2
        col = rnd.choice(['#d9732a', '#e89a4a', '#c9622a']) if ring else rnd.choice(['#8ab04a', '#6a9a3a', '#a8c868'])
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(9, 17):.0f}" fill="{col}"/>'
    return b
put('colour_blind', ishihara() + circ(400, 300, 262, 'none'))
put('tooth', f'<rect width="800" height="600" fill="#cfeaf5"/>' + path('M250,160 Q300,100 400,130 Q500,100 550,160 Q590,260 540,330 Q530,480 490,520 Q460,540 440,430 Q400,400 360,430 Q340,540 310,520 Q270,480 260,330 Q210,260 250,160Z', '#fffdf5') + el(400, 200, 55, 42, '#3a2a1a') + path('M360,230 q40,30 80,0', 'none', 4, '#3a2a1a'))
put('height', ground(520, '#c9a46a') + rect(140, 50, 80, 460, '#f6c744', 6) + ''.join(thin(140, 70 + k * 30, 140 + (60 if k % 5 == 0 else 35), 70 + k * 30, INK, 3) for k in range(15)) + path('M560,520 V120', 'none', 18, '#3f9a3c') + ''.join(el(560 + (60 if k % 2 else -60), 190 + k * 70, 60, 25, '#7ab648', (-25 if k % 2 else 25)) for k in range(4)) + circ(560, 100, 50, YEL) + circ(560, 100, 20, '#8a5a2a')
    + path('M260,100 H500', 'none', 4, INK, 'stroke-dasharray="10 8"'))

# ---------- ECOLOGY ----------
def paddy(x, y, s=1): return g(''.join(path(f'M{k*10},0 q{k*8},-60 {k*20},-110', 'none', 8, '#7ab648') for k in (-2, -1, 0, 1, 2)), x, y, s)
def weed(x, y, s=1): return g(thin(0, 0, 0, -80, '#2c7a2a', 8) + el(-30, -60, 36, 20, '#2f8a3a', 25) + el(30, -80, 36, 20, '#2f8a3a', -25) + el(0, -110, 30, 22, '#2f8a3a', 90), x, y, s)
put('paddy_weeds', f'<rect width="800" height="600" fill="#e8f4fb"/>' + sun(110, 90) + f'<rect class="o" x="-10" y="440" width="820" height="40" fill="#6fb6d9"/>' + ground(480, '#8a6a3a') + ''.join(paddy(80 + k * 80, 450, 1.5) for k in range(10)) + ''.join(weed(120 + k * 145, 450, 1.5) for k in range(5)))
put('methi_cup', ground(500, '#d9c196') + path('M230,260 H570 L530,490 H270Z', '#f0d9a0') + rect(250, 240, 300, 60, '#6a4a28', 8) + ''.join(g(thin(0, 0, 0, -90 - (k * 17) % 40, '#7ab648', 5) + el(-12, -92 - (k * 17) % 40, 14, 8, '#3f9a3c', 20) + el(12, -92 - (k * 17) % 40, 14, 8, '#3f9a3c', -20), 265 + k * 21, 260) for k in range(14)))
def rod(x, y, a): return g(rect(-26, -10, 52, 20, '#7ab648', 10), x, y, 1, a)
put('bacteria_curd', f'<rect width="800" height="600" fill="#fff6e0"/>' + g(el(0, 0, 90, 50, '#c9ced8') + rect(60, -12, 150, 24, '#c9ced8', 10), 130, 480, 1, -20) + el(120, 450, 80, 36, '#fffdf5', -20) + path('M180,420 L320,320', 'none', 4, INK, 'stroke-dasharray="8 8"') + circ(520, 250, 200, '#fffdf5')
    + ''.join(rod(430 + (k * 59) % 190, 170 + (k * 71) % 170, (k * 47) % 180) for k in range(9)) + ''.join(circ(480 + (k * 83) % 110, 190 + (k * 53) % 160, 8, '#e8e0d0') for k in range(5)))
def neem(x, y, s): return g(rect(-14, -70, 28, 110, '#8a5a2a', 4) + circ(0, -130, 90, '#4a9a3a') + circ(-70, -90, 60, '#3f8a30') + circ(70, -90, 60, '#3f8a30') + circ(-30, -170, 40, '#6aaa4a'), x, y, s)
put('neem_trees', ground(470, '#9ec777') + f'<rect width="800" height="470" fill="#bfe3f5"/>' + ground(470, '#9ec777') + neem(150, 470, .75) + neem(650, 470, .75) + neem(400, 520, 1) + neem(270, 500, .9) + neem(530, 500, .9))

def crescent(x, y, a, s=1): return g(path('M0,-150 Q90,-60 60,120 Q20,70 -10,-10 Q-30,-90 0,-150Z', '#f6d33a') + rect(-10, -168, 20, 26, '#6a8a2a', 5), x, y, s, a)
put('bananas', ground(470, '#d9c196') + ''.join(crescent(300 + k * 55, 400, -25 + k * 18, 1.6) for k in range(4)))
put('bread', ground(470, '#d9c196') + path('M140,420 V250 Q140,150 260,150 H540 Q660,150 660,250 V420Z', '#e0a95a') + path('M170,420 V260 Q170,190 260,190 H540 Q630,190 630,260 V420Z', '#f1d9a0') + ''.join(path(f'M{250+k*100},210 q20,40 0,70', 'none', 5, '#c98a3a') for k in range(4)))
put('salt', ground(470, '#d9c196') + jar(400, 300, 300, 320, '#ffffff', '#4aa3df') + ''.join(rect(335 + (k * 41) % 140, 245 + (k * 53) % 150, 14, 14, '#dfe9f2', 2) for k in range(16)))
put('duck_foot', ground(520, '#9a7a4a') + path('M400,50 V250', 'none', 26, ORG) + path('M400,250 L200,470 Q300,520 400,480 Q500,520 600,470Z', '#f6a24a') + path('M400,250 L400,480 M400,250 L200,470 M400,250 L600,470', 'none', 16, '#e8761a', 'stroke-linecap="round"'))
put('gills', f'<rect width="800" height="600" fill="#bfe3f5"/>' + el(380, 340, 250, 130, '#e8863b') + poly([(600, 340), (740, 240), (740, 440)], '#e8863b') + poly([(340, 220), (420, 150), (450, 225)], '#c8662b')
    + circ(200, 320, 22, '#fff') + dot(194, 320, 10) + ''.join(path(f'M{275+k*22},270 q-25,70 0,140', 'none', 8, RED) for k in range(3)) + ''.join(circ(110 - k * 10, 230 - k * 40, 10 + k * 3, '#eaf6fb') for k in range(3)))
def camel():
    b = rect(-130, 0, 36, 130, '#c9964a', 8) + rect(-80, 0, 36, 130, '#b8863a', 8) + rect(70, 0, 36, 130, '#b8863a', 8) + rect(120, 0, 36, 130, '#c9964a', 8)
    b += path('M-170,-20 q-10,-60 40,-70 H110 Q150,-60 150,-20 Q150,40 90,50 H-120 Q-170,50 -170,-20Z', '#d9a65a')
    b += path('M-70,-85 Q-40,-190 20,-175 Q70,-165 60,-85Z', '#d9a65a')
    b += path('M110,-60 Q150,-150 190,-190 L240,-170 Q200,-100 150,-20Z', '#d9a65a')
    b += el(238, -185, 42, 24, '#d9a65a', 15) + dot(228, -196, 6) + path('M-170,-30 q-30,30 -20,90', 'none', 7)
    return b
put('camel', ground(500, '#f0d9a0') + sun(120, 100) + g(camel(), 380, 330, 1.2))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

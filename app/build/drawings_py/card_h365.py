"""Card-front drawings for batch h365 (states of matter, molecules, waste, weather, cells, shadows, air layers).
python3 app/build/drawings_py/card_h365.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, STEEL, BROWN, WATER = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#c9ced8', '#a9794a', '#7cc4ee'
def put(k, body, bg=None): out[k] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='t'): return text(x, y, s, c)
def tw(col): return col

def tank(inner, level=210):
    body = rect(150, 90, 500, 430, '#eef8fd', 14)
    body += inner
    body += f'<rect x="153" y="{level}" width="494" height="{517-level}" fill="{WATER}" fill-opacity=".35"/>'
    body += thin(153, level, 647, level, '#2f7fb0', 4)
    body += f'<rect class="o n" x="150" y="90" width="500" height="430" rx="14"/>'
    return body
def shine(x, y): return thin(x, y, x + 20, y - 14, '#fff', 5)
def cube(cx, cy, s, top, left, right):
    return (poly([(cx, cy - s), (cx + s * .87, cy - s * .5), (cx, cy), (cx - s * .87, cy - s * .5)], top)
            + poly([(cx - s * .87, cy - s * .5), (cx, cy), (cx, cy + s), (cx - s * .87, cy + s * .5)], left)
            + poly([(cx + s * .87, cy - s * .5), (cx, cy), (cx, cy + s), (cx + s * .87, cy + s * .5)], right))
def sparkle(x, y, s=1, c='#fff'):
    return g(f'<path d="M0,-14 L3,-3 L14,0 L3,3 L0,14 L-3,3 L-14,0 L-3,-3Z" fill="{c}" stroke="{INK}" stroke-width="2"/>', x, y, s)
def jar(f, label_col='#fff', lid='#e8593b', x=300, y=170, w=200, h=300):
    b = rect(x - 10, y - 40, w + 20, 60, lid, 10) + rect(x, y, w, h, f, 34)
    b += rect(x + 30, y + 110, w - 60, 100, label_col, 8)
    return b + thin(x + 22, y + 40, x + 22, y + 150, '#fff', 6)
def ground(y=500, col='#c89b5a'): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{col}"/>' + thin(0, y, 800, y, INK, 4)
def cloudy(x, y, s=1, f='#fff'):
    return g(el(0, 0, 70, 30, f) + el(-45, 12, 40, 22, f) + el(45, 12, 40, 22, f) + el(0, -22, 40, 28, f), x, y, s)
def rays(cx, cy, r1, r2, n=12, col='#f6a21e', w=8):
    return ''.join(thin(cx + r1 * math.cos(2 * math.pi * k / n), cy + r1 * math.sin(2 * math.pi * k / n), cx + r2 * math.cos(2 * math.pi * k / n), cy + r2 * math.sin(2 * math.pi * k / n), col, w) for k in range(n))
def sun(cx, cy, r): return rays(cx, cy, r + 10, r + 40) + circ(cx, cy, r, '#ffd23f')

# ---------- floating and sinking ----------
put('wood', tank(rect(290, 175, 220, 80, '#c58b4e', 8) + ''.join(thin(310, 195 + k * 18, 490, 195 + k * 18, '#8b5a2b', 2) for k in range(4)), 215))
put('clay', tank(circ(400, 450, 55, '#c0663d') + ''.join(circ(380 + k * 22, 330 - k * 30, 7 + k, '#fff') for k in range(3)) + shine(370, 430)))
put('potato', tank(el(400, 460, 80, 52, '#c9a26a', -10) + dot(370, 450, 5) + dot(420, 470, 5) + dot(445, 440, 5) + ''.join(circ(360 + k * 30, 340 - k * 25, 7 + k, '#fff') for k in range(3))))
put('coconut', tank(circ(400, 215, 78, '#8b5a2b') + ''.join(thin(340 + k * 20, 160, 350 + k * 20, 200, '#5c3a1c', 3) for k in range(5)) + circ(400, 175, 10, '#5c3a1c'), 215))
put('brick', tank(rect(310, 410, 180, 90, '#c8553d', 6) + ''.join(rect(335 + k * 50, 435, 28, 40, '#8f3322', 4) for k in range(3)) + ''.join(circ(350 + k * 30, 340 - k * 25, 7 + k, '#fff') for k in range(3))))
put('brick_plain', rect(200, 200, 400, 200, '#c8553d', 10) + ''.join(rect(240 + k * 120, 260, 70, 80, '#8f3322', 6) for k in range(3)) + thin(220, 225, 560, 225, '#e88a70', 6))
put('coin', tank(circ(400, 470, 52, '#d3d7de') + circ(400, 470, 38, '#e6e9ee') + text(400, 483, '1', 't') + ''.join(circ(380 + k * 22, 350 - k * 30, 7 + k, '#fff') for k in range(3))))

# ---------- melting and solidifying ----------
def balloons():
    b = ''
    for x, y, c in ((300, 200, RED), (400, 150, YEL), (500, 210, BLUE)):
        b += path(f'M{x},{y+190} Q{400},{540} 400,{560}', 'none', 3)
        b += el(x, y, 78, 95, c) + poly([(x - 10, y + 94), (x + 10, y + 94), (x, y + 112)], c) + thin(x - 40, y - 45, x - 25, y - 70, '#fff', 8)
    return b + text(400, 170, 'He', 't')
put('helium', balloons())
put('sanitiser', rect(300, 220, 200, 300, '#9ad7f2', 36) + rect(375, 120, 50, 100, '#fff', 8) + rect(340, 90, 130, 36, '#fff', 14) + thin(470, 108, 520, 108, INK, 8)
    + rect(330, 330, 140, 100, '#fff', 10) + text(400, 392, 'gel', 't') + thin(325, 260, 325, 480, '#fff', 8))
put('mercury', rect(340, 90, 60, 390, '#fff', 30) + rect(358, 140, 24, 340, '#c8ccd6', 12) + circ(370, 500, 50, '#c8ccd6') + shine(345, 485)
    + ''.join(thin(410, 130 + k * 36, 440 if k % 2 == 0 else 428, 130 + k * 36, INK, 4) for k in range(10)))
put('seaice', f'<rect x="0" y="290" width="800" height="310" fill="{WATER}"/>' + poly([(250, 300), (330, 190), (400, 120), (470, 210), (560, 300)], '#fff') + poly([(250, 300), (560, 300), (600, 420), (500, 520), (320, 500), (220, 400)], '#d6eef8', ) + thin(230, 300, 580, 300, '#2f7fb0', 5)
    + ''.join(f'<path d="M{60+k*160},300 q20,-18 40,0 t40,0" fill="none" stroke="#2f7fb0" stroke-width="4"/>' for k in range(5)))
put('ice', cube(400, 260, 150, '#f2fbff', '#bfe3f5', '#9fd0ea') + sparkle(330, 190, 1.4) + sparkle(470, 320, 1))
put('coconutoil', jar('#fdf3d0', '#fff', '#8bbf4e') + text(400, 395, 'oil', 't') + el(640, 450, 80, 50, '#8b5a2b') + el(640, 450, 62, 36, '#fff'))
put('ghee', jar('#f2c14e', '#fff6e0', '#c9553d') + text(400, 395, 'ghee', 't'))
def candle(drips=False, flame=True):
    b = rect(340, 250, 120, 270, '#fff2c9', 10) + thin(400, 250, 400, 220, INK, 5)
    if flame: b += path('M400,100 C440,150 450,200 400,225 C350,200 360,150 400,100Z', '#f6a21e') + path('M400,150 C420,175 422,200 400,215 C380,200 382,175 400,150Z', '#ffe27a')
    if drips:
        for x, l in ((350, 110), (420, 150), (452, 70)): b += path(f'M{x},255 q0,{l} 14,{l} q14,0 14,-{l-30} q-14,-10 -28,-30Z', '#fff2c9')
    return b + rect(300, 515, 200, 25, '#c8ccd6', 8)
put('candle', candle(False)); put('waxdrip', candle(True))
put('sulphur', ''.join(poly([(x, y), (x + 60, y - 20), (x + 100, y + 20), (x + 80, y + 70), (x + 10, y + 60)], '#f2d83a') for x, y in ((220, 330), (360, 280), (460, 360), (330, 390), (290, 200 + 30))) )
put('battery', rect(180, 250, 440, 240, '#4b5563', 14) + rect(200, 215, 60, 40, '#c8ccd6', 6) + rect(540, 215, 60, 40, '#c8ccd6', 6) + text(230, 205, '+', 't') + text(570, 205, '-', 't') + rect(250, 320, 300, 90, '#f6c744', 8) + text(400, 378, 'Pb', 't'))
put('bucket', poly([(230, 200), (570, 200), (520, 520), (280, 520)], '#aeb7c2') + el(400, 200, 170, 28, '#c9ced8') + el(400, 202, 150, 18, '#6b7280')
    + '<path class="o n" d="M240,200 Q400,20 560,200"/>' + ''.join(thin(250 + k * 12, 300 + k * 0, 550 - k * 12, 300, '#6b7280', 3) for k in range(1)) + thin(262, 380, 538, 380, '#6b7280', 4) + thin(272, 450, 528, 450, '#6b7280', 4))
put('foil', rect(200, 150, 400, 160, '#d6dae2', 80) + el(210, 230, 40, 80, '#eef0f4') + el(210, 230, 14, 30, '#9aa1ad') + poly([(240, 300), (600, 300), (690, 470), (300, 520)], '#e6e9ee') + thin(330, 330, 380, 480, '#aab', 3) + thin(450, 330, 480, 440, '#aab', 3) + sparkle(560, 400))
put('glass', rect(200, 80, 400, 440, '#8b5a2b', 6) + rect(230, 110, 340, 380, '#d9f1fb', 4) + thin(400, 110, 400, 490, '#8b5a2b', 10) + thin(230, 300, 570, 300, '#8b5a2b', 10) + thin(260, 280, 330, 140, '#fff', 12) + thin(430, 280, 490, 150, '#fff', 12))
put('salt', ''.join(poly([(x - 120, 520), (x, 400 - dy), (x + 120, 520)], '#f4f4f4') for x, dy in ((330, 100),)) + el(400, 520, 220, 40, '#fff') + rect(470, 150, 130, 220, '#eaf6fb', 30) + rect(480, 120, 110, 40, '#c8ccd6', 12) + ''.join(dot(500 + k * 18, 135, 4) for k in range(4)) + ''.join(thin(250 + k * 25, 480 - (k % 2) * 8, 252 + k * 25, 470, '#aab', 3) for k in range(5)))
def bar(x, y, s=1): return poly([(x, y), (x + 200 * s, y), (x + 240 * s, y + 70 * s), (x - 40 * s, y + 70 * s)], '#f6c744') + poly([(x - 40 * s, y + 70 * s), (x + 240 * s, y + 70 * s), (x + 240 * s, y + 110 * s), (x - 40 * s, y + 110 * s)], '#d99a1c')
put('gold', bar(280, 330) + bar(160, 430, .8) + bar(400, 440, .8) + bar(300, 235, .8) + sparkle(560, 250, 1.5))
put('copper', ''.join(el(400, 150 + k * 55, 200, 38, 'none', 0, f'style="fill:none;stroke:#b85a24;stroke-width:14"') for k in range(6)) + ''.join(el(400, 150 + k * 55, 200, 38, 'none', 0, 'style="fill:none;stroke:#e0894a;stroke-width:6"') for k in range(6)))
put('sand', poly([(100, 520), (300, 330), (400, 280), (520, 340), (700, 520)], '#e8c984') + ''.join(dot(200 + (k * 71) % 400, 400 + (k * 37) % 100, 4, '#b8944a') for k in range(24)) + thin(60, 520, 740, 520, INK, 4))
put('bulb', circ(400, 230, 130, '#fff9d6') + rect(350, 340, 100, 50, '#c8ccd6', 8) + rect(360, 390, 80, 40, '#8f8f98', 8) + thin(370, 345, 370, 240, INK, 4) + thin(430, 345, 430, 240, INK, 4) + '<polyline class="o n" points="370,240 385,210 400,240 415,210 430,240" style="stroke:#f28c28;stroke-width:5"/>' + sparkle(340, 160, 1, '#fff'))
put('iron', rect(180, 230, 440, 80, '#6b7280', 8) + ''.join(poly([(240 + k * 70, 380), (252 + k * 70, 380), (252 + k * 70, 460), (246 + k * 70, 480), (240 + k * 70, 460)], '#aeb7c2') + rect(228 + k * 70, 365, 36, 16, '#aeb7c2', 4) for k in range(3)) + thin(200, 260, 560, 260, '#8f9aa8', 5))

# ---------- particles and states ----------
put('tadka', path('M170,330 Q400,640 630,330Z', '#3b3f4a') + rect(120, 310, 560, 30, '#2b2e38', 14) + rect(630, 300, 130, 24, '#2b2e38', 10) + ''.join(el(240 + k * 55, 345, 12, 7, c) for k, c in enumerate((RED, '#7a5a2a', YEL, RED, '#7a5a2a', '#fff', GREEN))) + ''.join(f'<path d="M{250+k*70},290 q-30,-40 0,-80 q30,-40 0,-80" fill="none" stroke="#8f8f98" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 12"/>' for k in range(4)))
put('balloon_sun', sun(150, 130, 60) + el(470, 290, 130, 160, RED) + poly([(458, 445), (482, 445), (470, 468)], RED) + path('M470,468 q-30,40 0,70 q30,30 0,50', 'none', 3) + thin(400, 200, 430, 160, '#fff', 10))
put('honeyjar', jar('#e8a317', '#fff6e0', '#8b5a2b') + text(400, 395, 'honey', 't') + rect(520, 140, 18, 190, '#c58b4e', 8) + path('M529,330 q-8,40 -2,70 q10,20 14,-10 q4,-40 -12,-60', '#e8a317'))
put('tyre', circ(400, 300, 230, '#2b2e38') + circ(400, 300, 190, CREAM) + circ(400, 300, 22, '#aeb7c2') + ''.join(thin(400, 300, 400 + 188 * math.cos(math.radians(k * 20)), 300 + 188 * math.sin(math.radians(k * 20)), '#8f9aa8', 3) for k in range(18)) + rect(392, 60, 16, 30, '#c8ccd6', 3))
put('football', circ(400, 300, 220, '#fff') + poly([(400, 215), (480, 270), (450, 365), (350, 365), (320, 270)], INK) + ''.join(thin(400 + 85 * math.sin(math.radians(a)), 300 - 85 * math.cos(math.radians(a)), 400 + 215 * math.sin(math.radians(a)), 300 - 215 * math.cos(math.radians(a)), INK, 5) for a in (0, 72, 144, 216, 288)))
put('pump', circ(560, 400, 130, '#fff') + poly([(560, 345), (610, 380), (592, 440), (528, 440), (510, 380)], INK) + rect(130, 330, 300, 60, '#4aa3df', 10) + rect(100, 345, 40, 30, '#c8ccd6', 4) + rect(190, 200, 30, 130, '#aeb7c2', 4) + rect(150, 175, 110, 28, INK, 8) + path('M430,360 Q480,330 450,300 Q420,280 520,300', 'none', 6))
put('ladle', rect(150, 300, 300, 220, '#aeb7c2', 20) + el(300, 305, 150, 26, '#7cc4ee') + ''.join(circ(230 + k * 60, 300 + (k % 2) * 8, 9, '#fff') for k in range(4)) + thin(560, 100, 330, 290, '#8f9aa8', 18) + thin(560, 100, 330, 290, '#d6dae2', 8) + circ(310, 305, 36, '#d6dae2') + ''.join(f'<path d="M{200+k*50},260 q-14,-24 0,-40 q14,-20 0,-40" fill="none" stroke="#8f8f98" stroke-width="5" stroke-linecap="round"/>' for k in range(4)))
put('crystal', cube(400, 260, 170, '#ffffff', '#d4dee8', '#b8c6d6') + sparkle(330, 170, 1.5) + sparkle(480, 330))
put('spoon', el(400, 200, 100, 140, STEEL, 0) + el(400, 200, 78, 112, '#e6e9ee') + rect(375, 320, 50, 230, STEEL, 24) + thin(350, 130, 372, 100, '#fff', 8))
put('sugar', ''.join(cube(x, y, 55, '#fff', '#e4e8ee', '#cfd5de') for x, y in ((300, 400), (400, 420), (500, 400), (350, 330), (450, 330), (400, 255))) + sparkle(560, 260, 1.4) + sparkle(250, 280))
put('stone', el(300, 400, 150, 90, '#8f8f98') + el(500, 420, 120, 70, '#aab0ba') + el(410, 300, 110, 70, '#767a86') + thin(240, 360, 290, 345, '#d0d4dc', 6) + thin(450, 270, 500, 262, '#b0b4bc', 6))
put('tumbler', poly([(250, 150), (550, 150), (510, 520), (290, 520)], '#e8f6fc') + poly([(258, 250), (542, 250), (508, 515), (292, 515)], WATER) + thin(258, 250, 542, 250, '#2f7fb0', 4) + thin(280, 190, 300, 420, '#fff', 10))
put('oilbottle', rect(330, 70, 140, 70, '#e8e0b0', 12) + poly([(340, 130), (460, 130), (520, 220), (520, 520), (280, 520), (280, 220)], '#f2c53a') + rect(300, 290, 200, 120, '#fff', 8) + text(400, 365, 'oil', 't') + thin(310, 250, 310, 480, '#fff', 8))
put('milk', poly([(260, 150), (540, 150), (500, 500), (300, 500)], '#fff') + poly([(266, 210), (534, 210), (498, 495), (302, 495)], '#fdfdfd') + thin(266, 210, 534, 210, '#aab', 4) + thin(290, 170, 310, 400, '#d9e8f2', 10) + rect(320, 360, 160, 60, '#bfe3f5', 8) + text(400, 402, 'milk', 's'))
put('coconutwater', circ(400, 330, 190, '#6aa84f') + circ(400, 330, 190, 'none') + ''.join(thin(300 + k * 40, 170, 300 + k * 40, 200, '#4c7a37', 4) for k in range(5)) + circ(400, 160, 35, '#e8dcb0') + thin(430, 160, 560, 20, '#e8593b', 14))
put('lightning', rect(0, 0, 800, 600, '#2e3a59', 0) + cloudy(400, 150, 2.4, '#8f9aaf') + poly([(430, 240), (330, 360), (400, 370), (330, 520), (500, 330), (420, 320), (480, 240)], '#ffe94a') + ''.join(thin(80 + k * 90, 480 + (k % 2) * 20, 70 + k * 90, 520 + (k % 2) * 20, '#7cc4ee', 4) for k in range(8)))
put('tubelight', rect(40, 150, 720, 50, '#8f8f98', 10) + rect(100, 215, 600, 50, '#fffbd0', 25) + rect(80, 215, 30, 50, '#c8ccd6', 6) + rect(690, 215, 30, 50, '#c8ccd6', 6) + ''.join(thin(200 + k * 110, 290, 190 + k * 110, 380, '#ffe27a', 6) for k in range(5)) + sparkle(400, 240, 1.6, '#fff'))
put('sun', sun(400, 300, 150) + circ(400, 300, 150, '#ffd23f') + el(345, 260, 22, 14, '#ffb020') + el(450, 340, 30, 18, '#ffb020') + el(460, 250, 14, 10, '#ffb020'))
put('neon', rect(60, 120, 680, 360, '#232640', 24) + text(400, 340, 'OPEN', 't').replace('class="t"', 'class="t" style="font-size:150px;fill:#ff3d7f;stroke:#ffd0e0;stroke-width:3px;paint-order:normal"'))
put('aurora', rect(0, 0, 800, 600, '#10182e', 0) + ''.join(circ((k * 137) % 800, (k * 71) % 300, 2 + k % 3, '#fff6e0') for k in range(30)) + '<path d="M0,330 C150,100 250,300 400,120 S650,240 800,100 L800,330 Z" fill="#4ade80" fill-opacity=".6"/><path d="M0,360 C150,200 300,330 450,200 S680,300 800,200 L800,360Z" fill="#a3e635" fill-opacity=".45"/>' + poly([(0, 600), (0, 470), (150, 400), (260, 480), (400, 380), (560, 490), (680, 410), (800, 480), (800, 600)], '#05080f'))
put('phone', rect(250, 60, 300, 480, '#2b2e38', 40) + rect(272, 110, 256, 380, '#4aa3df', 8) + circ(330, 200, 38, '#f6c744') + el(450, 280, 50, 36, '#fff') + el(380, 380, 90, 30, GREEN) + circ(400, 515, 14, '#8f8f98'))
put('flour', poly([(130, 120), (330, 120), (370, 300), (150, 340)], '#e4d5b5', ) + rect(160, 190, 150, 70, '#fff', 8) + text(235, 240, 'atta', 's') + poly([(350, 310), (370, 300), (400, 480), (380, 480)], '#fff') + poly([(300, 520), (400, 400), (500, 520)], '#fffdf5') + el(400, 520, 200, 24, '#fffdf5'))
put('radio', cloudy(150, 120, 1, '#fff') + poly([(0, 520), (200, 420), (350, 330), (480, 400), (800, 450), (800, 600), (0, 600)], '#7ab648') + poly([(330, 380), (350, 330), (370, 380)], '#eef') + rect(580, 400, 70, 60, '#e8593b', 6) + poly([(570, 400), (615, 360), (660, 400)], '#8b5a2b') + thin(180, 300, 180, 520, INK, 6) + poly([(150, 520), (180, 280), (210, 520)], 'none') + thin(180, 280, 150, 520, INK, 5) + thin(180, 280, 210, 520, INK, 5) + thin(162, 430, 198, 430, INK, 4) + ''.join(f'<path d="M{210+k*70},{300-k*40} q{25},{60+k*40} 0,{120+k*80}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>' for k in range(1, 5)))

# ---------- molecules ----------
def atom(x, y, r, c, s, tc=INK):
    return circ(x, y, r, c) + text(x, y + 10, s, 't').replace('class="t"', f'class="t" style="font-size:{r*.8:.0f}px;fill:{tc}"')
BOND = lambda x1, y1, x2, y2: thin(x1, y1, x2, y2, INK, 10)
HC, OC, CC, NC = '#f3f3f3', RED, '#6b7280', '#4a6fe0'
def mol(atoms, bonds): return ''.join(BOND(*b) for b in bonds) + ''.join(atom(*a) for a in atoms)
put('h2o', mol([(400, 260, 90, OC, 'O', '#fff'), (240, 400, 55, HC, 'H'), (560, 400, 55, HC, 'H')], [(400, 260, 240, 400), (400, 260, 560, 400)]))
put('co2', ''.join(thin(250, 300 + d, 550, 300 + d, INK, 8) for d in (-12, 12)) + mol([(400, 300, 70, CC, 'C', '#fff'), (200, 300, 80, OC, 'O', '#fff'), (600, 300, 80, OC, 'O', '#fff')], []))
put('ch4', mol([(400, 300, 80, CC, 'C', '#fff'), (400, 120, 50, HC, 'H'), (400, 480, 50, HC, 'H'), (210, 300, 50, HC, 'H'), (590, 300, 50, HC, 'H')], [(400, 300, 400, 120), (400, 300, 400, 480), (400, 300, 210, 300), (400, 300, 590, 300)]))
put('nh3', mol([(400, 230, 85, NC, 'N', '#fff'), (240, 420, 52, HC, 'H'), (400, 460, 52, HC, 'H'), (560, 420, 52, HC, 'H')], [(400, 230, 240, 420), (400, 230, 400, 460), (400, 230, 560, 420)]))
put('o2', ''.join(thin(300, 300 + d, 500, 300 + d, INK, 8) for d in (-12, 12)) + mol([(280, 300, 90, OC, 'O', '#fff'), (520, 300, 90, OC, 'O', '#fff')], []))
put('n2', ''.join(thin(300, 300 + d, 500, 300 + d, INK, 7) for d in (-20, 0, 20)) + mol([(280, 300, 90, NC, 'N', '#fff'), (520, 300, 90, NC, 'N', '#fff')], []))
put('o3', mol([(400, 200, 80, OC, 'O', '#fff'), (210, 400, 80, OC, 'O', '#fff'), (590, 400, 80, OC, 'O', '#fff')], [(400, 200, 210, 400), (400, 200, 590, 400)]))
cs = [(200, 300), (400, 300), (600, 300)]
hs = [(60, 300, 200, 300)] if False else []
put('c3h8', mol([(x, y, 55, CC, 'C', '#fff') for x, y in cs] + [(x, y, 34, HC, 'H') for x, y in ((80, 300), (130, 160), (130, 440), (400, 140), (400, 460), (720, 300), (670, 160), (670, 440))],
    [(200, 300, 400, 300), (400, 300, 600, 300), (200, 300, 80, 300), (200, 300, 130, 160), (200, 300, 130, 440), (400, 300, 400, 140), (400, 300, 400, 460), (600, 300, 720, 300), (600, 300, 670, 160), (600, 300, 670, 440)]))
pts = [(x, y) for y in (160, 300, 440) for x in (240, 400, 560)]
put('nacl', ''.join(BOND(x, y, x + 160, y) for x, y in pts if x < 560) + ''.join(BOND(x, y, x, y + 140) for x, y in pts if y < 440)
    + ''.join(atom(x, y, 48, '#b48cf0' if (i + (i // 3)) % 2 == 0 else '#6ccf6c', 'Na' if (i + (i // 3)) % 2 == 0 else 'Cl') for i, (x, y) in enumerate(pts)))

# ---------- waste ----------
put('giftwrap', rect(180, 240, 440, 280, '#e8593b', 10) + rect(370, 240, 60, 280, YEL, 0) + rect(160, 200, 480, 60, '#c9402a', 10) + rect(370, 200, 60, 60, YEL, 0) + el(330, 160, 70, 50, YEL, -20) + el(470, 160, 70, 50, YEL, 20) + circ(400, 175, 22, '#f2a516')
    + ''.join(circ(230 + k * 70, 330 + (k % 2) * 70, 10, '#ffd0c0') for k in range(5) if 230 + k * 70 < 340 or 230 + k * 70 > 460))
put('notebook', poly([(100, 140), (400, 170), (400, 520), (100, 490)], '#fff') + poly([(700, 140), (400, 170), (400, 520), (700, 490)], '#fff') + ''.join(thin(125, 210 + k * 50, 380, 225 + k * 50, '#8fb3d9', 3) for k in range(6)) + ''.join(thin(420, 225 + k * 50, 675, 210 + k * 50, '#8fb3d9', 3) for k in range(6)) + thin(130, 240, 330, 255, INK, 5) + thin(450, 255, 640, 240, INK, 5) + thin(130, 300, 280, 310, INK, 5) + thin(450, 305, 600, 292, INK, 5) + rect(600, 90, 24, 200, YEL, 6))
def book(x, y, w, h, c): return rect(x, y, w, h, c, 6) + rect(x + 14, y, 14, h, '#fff', 0) + rect(x + 40, y + 30, w - 70, 40, '#fff6e0', 6) + thin(x + 55, y + 50, x + w - 45, y + 50, INK, 5)
put('textbook', book(170, 170, 380, 300, BLUE).replace('width="14"', 'width="22"') + rect(555, 190, 30, 260, '#fff', 4) + thin(555, 230, 585, 230, '#ddd', 3) + thin(555, 280, 585, 280, '#ddd', 3))
def drop2(x, y): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{BLUE}"/>', x, y, 1.1)
put('bottle', rect(350, 70, 100, 50, '#2b2e38', 12) + rect(320, 115, 160, 40, '#8f9aa8', 10) + rect(300, 150, 200, 380, '#aeb7c2', 50) + thin(330, 200, 330, 480, '#fff', 10) + rect(330, 280, 140, 100, '#fff', 8) + drop2(400, 340))
put('potbucket', poly([(230, 300), (570, 300), (520, 540), (280, 540)], '#4aa3df') + el(400, 300, 170, 24, '#6bb8ec') + el(400, 305, 150, 14, '#7a4a2a') + path('M400,300 q0,-90 -10,-130', 'none', 8, 'stroke="#3c8a2a"') + el(350, 170, 50, 26, GREEN, -25) + el(440, 190, 50, 26, GREEN, 25) + circ(390, 130, 24, PINK)
    + '<polyline class="o n" points="330,300 350,360 320,420 360,480 340,540" style="stroke-width:5"/>')
put('kantha', ''.join(rect(120 + c * 140, 90 + r * 140, 140, 140, col, 0) for r in range(3) for c in range(4) for col in [['#e8593b', YEL, BLUE, GREEN, PINK, ORG, '#b48cf0', '#fff', '#6ccf6c', '#f4a6b8', '#4aa3df', YEL][r * 4 + c]]) + ''.join(f'<polyline fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8" points="{120+c*140+12},{90+r*140+12} {120+c*140+128},{90+r*140+12} {120+c*140+128},{90+r*140+128} {120+c*140+12},{90+r*140+128} {120+c*140+12},{90+r*140+12}"/>' for r in range(3) for c in range(4)))
put('envelope', rect(120, 180, 560, 360, '#fff', 8) + '<polyline class="o n" points="120,190 400,400 680,190"/>' + thin(120, 538, 320, 370, INK, 4) + thin(680, 538, 480, 370, INK, 4))
put('newspapers', ''.join(rect(180 + k * 8, 150 + k * 26 + 0, 440, 110, '#e6e2d4', 4) for k in range(5)) + rect(180, 350, 448, 110, '#f4f1e6', 4) + ''.join(thin(200, 372 + k * 20, 600, 372 + k * 20, '#8f8f98', 5) for k in range(4)) + rect(210, 360, 120, 8, INK, 2) + thin(260, 140, 260, 500, '#a9794a', 6) + thin(540, 140, 540, 500, '#a9794a', 6))

# ---------- natural events ----------
put('wires', ground(520, '#7ab648') + el(480, 560, 200, 28, '#7cc4ee') + rect(120, 80, 40, 450, '#8b5a2b', 4) + rect(60, 120, 160, 24, '#6b4a2a', 4) + ''.join(circ(x, 112, 12, '#d6dae2') for x in (80, 200)) + '<path class="o n" d="M80,112 Q180,200 240,300 Q300,420 400,540" style="stroke-width:6;stroke:#2b2e38"/>' + sparkle(400, 530, 1.8, '#ffe94a') + sparkle(330, 470, 1, '#ffe94a'))
put('phone112', rect(250, 60, 300, 480, '#2b2e38', 40) + rect(272, 110, 256, 380, '#fff', 8) + text(400, 330, '112', 't').replace('class="t"', 'class="t" style="font-size:110px;fill:#d9302a"') + circ(400, 515, 14, '#8f8f98') + rect(272, 110, 256, 50, '#d9302a', 8))
put('boiled', rect(150, 250, 380, 250, '#aeb7c2', 20) + rect(120, 240, 440, 28, '#8f9aa8', 12) + el(340, 262, 170, 20, '#7cc4ee') + ''.join(circ(250 + k * 50, 258 + (k % 2) * 6, 10, '#fff') for k in range(5)) + ''.join(f'<path d="M{250+k*70},220 q-18,-30 0,-60 q18,-30 0,-60" fill="none" stroke="#8f8f98" stroke-width="7" stroke-linecap="round"/>' for k in range(3)) + poly([(180, 540), (210, 500), (240, 540)], ORG) + poly([(300, 540), (330, 490), (360, 540)], ORG) + poly([(420, 540), (450, 500), (480, 540)], ORG) + thin(150, 540, 530, 540, INK, 5) + poly([(590, 330), (740, 330), (715, 500), (615, 500)], '#e8f6fc') + poly([(600, 380), (730, 380), (712, 495), (618, 495)], WATER))

# ---------- cells ----------
put('rbc', ''.join(el(x, y, 120, 105, '#d9302a', r) + el(x, y, 55, 40, '#a8201c', r) for x, y, r in ((260, 220, 0), (520, 190, 30), (400, 400, -20), (620, 420, 10), (170, 440, 20))))
put('bone', ''.join([g(path('M-260,-30 C-320,-60 -330,-120 -270,-130 C-250,-170 -190,-140 -190,-90 L190,-90 C190,-140 250,-170 270,-130 C330,-120 320,-60 260,-30 C320,0 330,60 270,70 C250,110 190,80 190,30 L-190,30 C-190,80 -250,110 -270,70 C-330,60 -320,0 -260,-30Z', '#f4ead0'), 400, 300, 1, -30), thin(210, 300, 330, 250, '#dccfae', 5)]))
put('liver', path('M110,260 C110,150 330,120 500,150 C640,170 700,260 690,330 C680,400 560,440 440,420 C340,440 200,420 150,350 C120,320 110,290 110,260Z', '#9a3b2c') + path('M440,160 C470,230 450,330 440,420', 'none', 5) + thin(220, 200, 290, 190, '#c06b55', 10))
put('heart', path('M400,520 C150,360 90,220 170,140 C250,70 360,110 400,190 C440,110 550,70 630,140 C710,220 650,360 400,520Z', '#d9302a') + thin(210, 190, 250, 160, '#fff', 12) + ''.join(thin(270 + k * 30, 300 + (k % 2) * 20, 300 + k * 30, 340 + (k % 2) * 20, '#a8201c', 5) for k in range(5)))
put('fatcell', circ(400, 300, 230, '#fff2b0') + circ(400, 300, 170, '#f6c744') + el(615, 300, 28, 60, '#b48cf0') + thin(310, 220, 360, 180, '#fff', 12))

# ---------- shadows ----------
def wall(shape): return rect(100, 70, 600, 460, '#eef0f4', 20) + shape + sun(110, 60, 0)[:0]
SH = '#3b3f5c'
put('sh_circle', wall(circ(400, 300, 150, SH)))
put('sh_triangle', wall(poly([(400, 130), (570, 470), (230, 470)], SH)))
put('sh_square', wall(rect(250, 150, 300, 300, SH, 0)))
put('sh_tall', wall(rect(330, 100, 140, 400, SH, 0)))
put('sh_long', wall(rect(130, 240, 540, 120, SH, 0)))

# ---------- air ----------
put('chennai', f'<rect width="800" height="600" fill="#bfe3f5"/>' + sun(650, 110, 50) + f'<rect y="300" width="800" height="150" fill="{WATER}"/>' + ''.join(f'<path d="M{20+k*120},350 q20,-16 40,0 t40,0" fill="none" stroke="#fff" stroke-width="5"/>' for k in range(7)) + '<path d="M0,440 Q400,400 800,450 L800,600 L0,600Z" fill="#f0d9a0" class="o"/>' + path('M180,540 Q200,380 250,260', 'none', 12) + ''.join(el(250 + dx, 255 + dy, 80, 18, GREEN, r) for dx, dy, r in ((-70, 20, -25), (70, 20, 25), (-40, -25, -55), (45, -25, 55))) + circ(240, 290, 16, '#8b5a2b'))
put('ooty', f'<rect width="800" height="600" fill="#cdeaf5"/>' + cloudy(620, 110, .9) + poly([(0, 420), (160, 190), (330, 330), (520, 170), (800, 400), (800, 600), (0, 600)], '#5fae4a') + poly([(0, 520), (200, 380), (420, 480), (640, 360), (800, 460), (800, 600), (0, 600)], '#3f8f3a') + ''.join(poly([(x, 430 + (k % 2) * 30), (x + 22, 360 + (k % 2) * 30), (x + 44, 430 + (k % 2) * 30)], '#1f6b2f') for k, x in enumerate(range(60, 760, 90))) + rect(330, 440, 60, 40, '#fff', 4) + poly([(322, 440), (360, 408), (398, 440)], '#e8593b'))
put('leh', f'<rect width="800" height="600" fill="#9fd3f0"/>' + poly([(0, 420), (140, 160), (250, 320), (400, 100), (560, 300), (680, 180), (800, 400), (800, 600), (0, 600)], '#b98a5a') + poly([(110, 215), (140, 160), (170, 220), (150, 235), (130, 225)], '#fff') + poly([(355, 180), (400, 100), (445, 190), (420, 205), (395, 190), (375, 205)], '#fff') + poly([(655, 215), (680, 180), (705, 220), (685, 232)], '#fff') + poly([(0, 520), (250, 470), (520, 520), (800, 480), (800, 600), (0, 600)], '#d8b27a') + ''.join(rect(230 + k * 90, 470 + (k % 2) * 25, 70, 45, '#fff', 3) + thin(230 + k * 90, 470 + (k % 2) * 25, 300 + k * 90, 470 + (k % 2) * 25, '#c9553d', 6) for k in range(4)))
put('everest', f'<rect width="800" height="600" fill="#aed8f2"/>' + poly([(60, 560), (330, 260), (400, 90), (480, 250), (780, 560)], '#6e7380') + poly([(400, 90), (330, 260), (370, 240), (400, 290), (440, 230), (480, 250), (445, 160)], '#fff') + thin(400, 90, 400, 30, INK, 5) + poly([(400, 30), (450, 45), (400, 60)], '#e8593b') + cloudy(160, 330, 1) + cloudy(660, 430, 1))
put('plane', f'<rect width="800" height="600" fill="#6fb8e8"/>' + cloudy(160, 500, 1.6) + cloudy(600, 520, 1.6) + el(400, 290, 270, 52, '#fff') + poly([(560, 280), (620, 150), (680, 150), (650, 270)], '#e8593b') + poly([(330, 300), (460, 300), (330, 450), (270, 450)], '#cfd5de') + poly([(300, 270), (420, 270), (320, 150), (270, 150)], '#cfd5de') + ''.join(circ(160 + k * 50, 285, 10, '#7cc4ee') for k in range(7)) + thin(120, 290, 640, 290, '#cfd5de', 4))
put('weather_balloon', f'<rect width="800" height="600" fill="#1d3b6e"/>' + ''.join(dot((k * 137) % 800, (k * 59) % 600, 2.5, '#fff6e0') for k in range(25)) + el(400, 220, 200, 130, '#f6e8c9') + thin(310, 150, 290, 120, '#fff', 8) + '<polyline fill="none" stroke="#fff" stroke-width="5" points="400,100 385,160 420,200 395,260"/>' + ''.join(thin(400 + 215 * math.cos(math.radians(a)), 220 + 145 * math.sin(math.radians(a)), 400 + 270 * math.cos(math.radians(a)), 220 + 185 * math.sin(math.radians(a)), '#ffe94a', 7) for a in (-150, -120, -30, 20, 160, 200)) + thin(400, 350, 400, 450, '#cfd5de', 4) + rect(350, 450, 100, 80, '#e8e0b0', 8) + thin(380, 500, 420, 500, INK, 4))
put('iss', f'<rect width="800" height="600" fill="#0e1630"/>' + ''.join(dot((k * 137) % 800, (k * 59) % 400, 2.5, '#fff6e0') for k in range(30)) + '<ellipse class="o" cx="400" cy="800" rx="700" ry="330" fill="#4aa3df"/><ellipse cx="300" cy="560" rx="90" ry="26" fill="#fff" opacity=".8"/>'
    + thin(130, 270, 670, 270, '#cfd5de', 14) + rect(100, 120, 120, 100, '#f6c744', 4) + rect(100, 320, 120, 100, '#f6c744', 4) + rect(580, 120, 120, 100, '#f6c744', 4) + rect(580, 320, 120, 100, '#f6c744', 4) + thin(160, 220, 160, 320, '#cfd5de', 8) + thin(640, 220, 640, 320, '#cfd5de', 8)
    + rect(290, 235, 220, 70, '#e6e9ee', 30) + rect(350, 200, 100, 140, '#cfd5de', 14) + circ(400, 270, 16, '#4aa3df') + rect(270, 250, 25, 40, '#8f9aa8', 4) + rect(505, 250, 25, 40, '#8f9aa8', 4))
put('exosphere', f'<rect width="800" height="600" fill="#0b1026"/>' + '<ellipse class="o" cx="400" cy="940" rx="760" ry="470" fill="#4aa3df"/><ellipse cx="400" cy="940" rx="720" ry="430" fill="none" stroke="#9fd3f0" stroke-width="14" opacity=".6"/>' + ''.join(dot(60 + (k * 163) % 700, 60 + (k * 97) % 260, 5, '#9fd3f0') for k in range(9)) + ''.join(dot((k * 211) % 800, 330 + (k * 41) % 90, 4, '#9fd3f0') for k in range(6)))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out))

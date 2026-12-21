"""Card-front pictures for science L5 motion, nothing-and-forever, planet-earth, plants, seeds, sky and sound units.
python3 app/build/drawings_py/card_h371.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

D = {}
def put(key, body): D[key] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def bgr(c, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{c}"/>'
GREEN, DG, YEL, BR, DB, RED, ORG, BLUE, WH, TAN, GOLD = '#6fbf4a', '#3f8f3a', '#f2c744', '#a9794a', '#6b4a3a', '#e8493b', '#f28c28', '#6fb0e0', '#ffffff', '#e6c98a', '#e0a830'

# ---- spinning: pegs hanging on a ruler
def pegs(n, d, name, label):
    px = 150 + d * 30
    b = rect(110, 190, 640, 26, '#f2d58a', 6)
    for c in range(0, 21, 2):
        x = 150 + c * 30
        if x <= 740: b += f'<line x1="{x}" y1="190" x2="{x}" y2="{200 if c % 4 else 208}" stroke="{INK}" stroke-width="2.5"/>'
    b += poly([(150, 216), (110, 300), (190, 300)], '#8aa0b8') + rect(80, 300, 140, 16, '#8aa0b8', 4)
    cols = 1 if n <= 6 else 2; rows = math.ceil(n / cols)
    b += f'<line x1="{px}" y1="216" x2="{px}" y2="240" stroke="{INK}" stroke-width="3"/>'
    k = 0
    for r in range(rows):
        for c in range(cols):
            if k >= n: break
            cx = px + (c - (cols - 1) / 2) * 28
            b += rect(cx - 12, 240 + r * 42, 24, 36, ['#e8493b', '#3f8fd0', '#f2c744', '#6fbf4a'][k % 4], 5) + f'<line x1="{cx}" y1="{244 + r * 42}" x2="{cx}" y2="{272 + r * 42}" stroke="{INK}" stroke-width="2"/>'
            k += 1
    b += f'<line x1="150" y1="170" x2="{px}" y2="170" class="o" marker-end="url(#a)" style="stroke-width:3"/>' + text((150 + px) / 2, 158, label, 's')
    b += text(150, 340, '', 's')
    put(name, b)
for n, d in [(1,8),(2,4),(4,2),(1,12),(2,6),(3,4),(1,16),(2,8),(4,4),(1,18),(2,9),(3,6),(2,10),(4,5),(5,4),(2,12),(3,8),(4,6),(3,10),(5,6),(6,5),(3,12),(4,9),(6,6),
             (8,1),(6,2),(8,2),(6,3),(10,2),(8,3),(10,3),(9,4)]:
    pegs(n, d, f'peg{n}_{d}', f'{d} cm')

# ---- pendulums
def pend(cm, label):
    L = 70 + 155 * math.log10(cm / 9)
    b = rect(250, 40, 300, 22, '#8a6a4a', 5) + circ(400, 62, 7, '#8aa0b8')
    b += f'<path d="M{400-L*.35:.0f},{62+L*.94:.0f} A{L:.0f},{L:.0f} 0 0 0 {400+L*.35:.0f},{62+L*.94:.0f}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="8 8"/>'
    b += f'<line x1="400" y1="62" x2="400" y2="{62+L:.0f}" stroke="{INK}" stroke-width="3"/>' + circ(400, 62 + L + 26, 26, '#e8493b')
    b += f'<line x1="470" y1="62" x2="470" y2="{62+L:.0f}" class="o" style="stroke-width:3" marker-start="url(#a)" marker-end="url(#a)"/>' + text(500, 62 + L / 2 + 8, label, 's', 'start')
    return b
for cm, lb in [(9,'9 cm'),(16,'16 cm'),(25,'25 cm'),(36,'36 cm'),(49,'49 cm'),(64,'64 cm'),(100,'1 m'),(144,'1.44 m'),(225,'2.25 m'),(400,'4 m'),(900,'9 m'),(2500,'25 m')]:
    put(f'pend{cm}', pend(cm, lb))

# ---- infinity
sack = path('M300,170 Q250,300 270,480 Q400,530 530,480 Q550,300 500,170 Z', '#e8d3a0') + rect(320, 140, 160, 46, '#e8d3a0', 14) + f'<line x1="330" y1="190" x2="470" y2="190" stroke="{INK}" stroke-width="5"/>'
sack += ''.join(el(330 + (k * 37) % 150, 280 + (k * 53) % 180, 7, 3.5, '#fff', k * 40) for k in range(14))
sack += ''.join(el(150 + k * 45, 530 + (k % 2) * 12, 9, 4, '#fff', k * 30) for k in range(12))
put('ricesack', bgr('#fff6e0') + sack)
lodge = rect(120, 120, 560, 380, '#f0c987', 10) + rect(120, 90, 560, 40, '#c4573b', 6)
for r in range(4):
    for c in range(10): lodge += rect(138 + c * 54, 150 + r * 88, 34, 62, '#8a5a3a', 4) + dot(163 + c * 54, 182 + r * 88, 3, '#f2c744')
put('lodge', lodge + bgr('#6b8f5a', 500, 100).replace('<rect', '<rect', 1))

# ---- crops
def ground(f='#a9794a', y=470): return f'<rect class="o" x="-10" y="{y}" width="820" height="140" fill="{f}"/>'
def stalk(x, y0, y1, w=6): return f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#3f8f3a" stroke-width="{w}" stroke-linecap="round"/>'
def blade(x, y, dx, dy, c=GREEN): return path(f'M{x},{y} Q{x+dx*.2},{y+dy*.6} {x+dx},{y+dy} Q{x+dx*.5},{y+dy*.3} {x+8},{y} Z', c)
def ear(cx, cy, n=7, c=TAN, aw=True):
    b = ''
    for i in range(n):
        y = cy + i * 24
        for s in (-1, 1):
            b += el(cx + s * 11, y, 8, 15, c, s * 25)
            if aw: b += f'<line x1="{cx+s*14}" y1="{y-8}" x2="{cx+s*30}" y2="{y-50}" stroke="{INK}" stroke-width="2"/>'
    return b + el(cx, cy - 18, 8, 15, c)
# rice
b = bgr('#cfe8f0', 440, 160) + ''.join(blade(330 + i * 35, 480, (i - 2) * 50, -330 + abs(i - 2) * 20, GREEN) for i in range(5))
b += path('M400,480 Q400,200 540,170 Q620,170 640,230', 'none', 6).replace('class="o"', 'class="o" stroke="#3f8f3a"')
b += ''.join(el(520 + k * 18, 175 + k * 10 + (k % 2) * 14, 7, 15, '#f2d36b', 40 + k * 8) for k in range(7))
put('rice', b + f'<path d="M0,470 L800,470" stroke="{INK}" stroke-width="4"/>')
# wheat
b = bgr('#fff6e0') + ground('#a9794a', 520)
for x, h in [(270, 200), (400, 150), (530, 210)]: b += stalk(x, 520, h + 80, 7) + ear(x, h, 5, GOLD)
put('wheat', b)
# cotton
b = bgr('#fff6e0') + ground('#7a5a3a', 530)
b += ''.join(stalk(400 + dx * .5, 530, 330, 8) for dx in (0,)) + f'<line x1="400" y1="480" x2="270" y2="330" stroke="#3f8f3a" stroke-width="7"/><line x1="400" y1="440" x2="540" y2="310" stroke="#3f8f3a" stroke-width="7"/>'
for x, y, s in [(400, 300, 1), (260, 320, 1), (540, 300, 1), (330, 400, .9), (470, 390, .9)]:
    b += poly([(x - 34*s, y + 8), (x - 40*s, y - 28*s), (x, y - 10), (x + 40*s, y - 28*s), (x + 34*s, y + 8)], '#8a5a3a').replace('class="o"', 'class="o"')
    b += ''.join(circ(x + dx*s, y + dy*s, 21*s, '#fff') for dx, dy in [(-18, -24), (18, -24), (0, -40), (0, -14)])
b += blade(400, 330, -120, -60, DG) + blade(400, 330, 130, -50, DG) + blade(400, 520, -150, -40) + blade(400, 520, 150, -40)
put('cotton', b)
# jowar
b = bgr('#fff6e0') + ground('#a9794a', 540) + stalk(400, 540, 200, 12) + blade(400, 480, -190, -100) + blade(400, 400, 190, -110) + blade(400, 330, -160, -60)
b += el(400, 160, 52, 82, '#c4573b') + ''.join(circ(400 + (k % 3 - 1) * 24, 100 + k * 9, 9, '#e8883b') for k in range(7))
put('jowar', b)
# bajra
b = bgr('#fff6e0') + ground('#d9b87a', 540) + stalk(400, 540, 230, 12) + blade(400, 490, -190, -90) + blade(400, 410, 180, -100)
b += el(400, 150, 40, 120, '#8a7a6a') + ''.join(circ(385 + (k % 2) * 28, 60 + k * 17, 11, '#a99a86') for k in range(10))
put('bajra', b)
# groundnut
b = bgr('#cfe6f5', 0, 330) + bgr('#fff6e0', 330, 270) + ground('#a9794a', 340).replace('height="140"', 'height="270"')
b += stalk(400, 340, 180, 7) + ''.join(el(400 + dx, 230 + dy, 36, 20, GREEN, r) for dx, dy, r in [(-44, 0, -20), (44, 0, 20), (-40, -50, 25), (40, -50, -25)])
b += circ(400, 170, 24, YEL) + circ(400, 170, 8, ORG)
b += f'<line x1="400" y1="340" x2="330" y2="420" stroke="{INK}" stroke-width="3"/><line x1="400" y1="340" x2="470" y2="440" stroke="{INK}" stroke-width="3"/>'
for x, y in [(330, 440), (470, 460), (400, 510)]: b += el(x, y, 20, 40, '#e8c892', 20) + circ(x - 3, y - 14, 15, '#e8c892').replace('class="o"', 'class="o" style="stroke-width:0"')
put('groundnut', b)
# mustard
b = bgr('#fff6e0') + ground('#a9794a', 540) + stalk(400, 540, 150, 8) + stalk(400, 360, 230, 6)
for x, y in [(400, 130), (360, 190), (440, 190), (330, 260), (470, 260), (380, 250), (420, 330), (350, 330), (450, 400)]:
    b += ''.join(el(x + dx, y + dy, 11, 15, '#f7d51d', 0) for dx, dy in [(-13, 0), (13, 0), (0, -13), (0, 13)]) + dot(x, y, 4, '#b8860b')
b += blade(400, 520, -150, -60) + blade(400, 480, 150, -60)
put('mustard', b)
# chana
b = bgr('#fff6e0') + ground('#a9794a', 540) + stalk(400, 540, 170, 7) + f'<line x1="400" y1="400" x2="280" y2="300" stroke="#3f8f3a" stroke-width="6"/><line x1="400" y1="360" x2="520" y2="260" stroke="#3f8f3a" stroke-width="6"/>'
for x, y in [(400, 150), (360, 210), (440, 230), (270, 290), (530, 250), (330, 350), (470, 330)]:
    b += ''.join(el(x + dx, y + dy, 11, 6, DG, a) for dx, dy, a in [(-20, 10, 20), (20, 10, -20), (-20, -8, -20), (20, -8, 20)])
for x, y in [(380, 260), (300, 330), (500, 310), (430, 420)]: b += el(x, y, 17, 24, '#9cc86a') + dot(x, y, 4, '#6a8f3a')
put('chana', b)
# peas
b = bgr('#fff6e0') + path('M130,400 Q400,230 670,340 Q400,330 130,400 Z', '#6fbf4a') + path('M130,400 Q400,500 670,340 Q400,380 130,400 Z', '#4f9f3a')
b += ''.join(circ(200 + k * 80, 395 - math.sin(k / 5.5 * 3) * 30 + 20, 33, '#9ed463') for k in range(6)) + g(leafg := '', 0, 0)
b += ''.join(circ(200 + k * 80 - 12, 380 - math.sin(k / 5.5 * 3) * 30 + 20, 8, '#d8f0b0').replace('class="o"', 'class="o" style="stroke-width:0"') for k in range(6))
put('peas', b)
# watermelon
b = bgr('#fff6e0') + circ(300, 330, 160, '#3f9f4a') + ''.join(path(f'M{300+s*20},{170+i*4} Q{300+s*90+s*i*4},330 {300+s*20},{490-i*4}', 'none', 7).replace('class="o"', 'class="o" stroke="#1f6f32"') for s in (-1, 1) for i in (0, 4))
b += path('M470,440 A130,130 0 0 0 740,440 Z', '#e8493b') + path('M485,440 A115,115 0 0 0 725,440 Z', '#f56f68').replace('class="o"', 'class="o" style="stroke-width:0"') + path('M470,440 A130,130 0 0 0 740,440', 'none', 12).replace('class="o"', 'class="o" stroke="#3f9f4a"')
b += ''.join(el(520 + k * 40, 465 + (k % 2) * 25, 5, 9, INK) for k in range(5))
put('watermelon', b)
# cucumber
b = bgr('#fff6e0') + el(330, 300, 220, 62, '#4f9f3a', -25) + ''.join(dot(230 + k * 38, 360 - k * 17 + (k % 2) * 14, 4, '#8fd070') for k in range(8))
b += circ(610, 400, 80, '#cfe8b0') + circ(610, 400, 62, '#e8f5c8') + ''.join(el(610 + 30 * math.cos(a), 400 + 30 * math.sin(a), 9, 14, '#fff6c8', a * 57) for a in [0, 1.25, 2.5, 3.75, 5])
b += path('M610,320 A80,80 0 0 1 610,480 A80,80 0 0 1 610,320', 'none', 10).replace('class="o"', 'class="o" stroke="#4f9f3a"')
put('cucumber', b)
# jute
b = bgr('#fff6e0') + ground('#7a8a6a', 540)
for x in (300, 400, 500): b += stalk(x, 540, 70, 9) + ''.join(blade(x, 140 + k * 70, (-1) ** k * 70, -50, GREEN) for k in range(6))
b += ''.join(f'<path d="M{620+k*8},{300+k*3} Q{660},{440} {640+k*5},{560}" fill="none" stroke="#d8b560" stroke-width="5"/>' for k in range(6)) + rect(615, 400, 90, 20, '#8a6a3a', 4)
put('jute', b)
# tea
b = bgr('#fff6e0') + f'<line x1="400" y1="560" x2="400" y2="360" stroke="#6b4a3a" stroke-width="8"/>'
b += el(400, 320, 60, 27, '#8fd070', -80).replace('rotate(-80', 'rotate(-90') + el(330, 330, 90, 40, DG, -40) + el(470, 330, 90, 40, DG, 40) + el(260, 440, 90, 40, DG, 25) + el(540, 440, 90, 40, DG, -25)
b += el(400, 210, 36, 80, '#b6e08a', 0)
put('tea', b)
# coffee
b = bgr('#fff6e0') + f'<path d="M80,420 Q400,300 720,360" fill="none" stroke="#6b4a3a" stroke-width="10"/>'
b += ''.join(el(150 + k * 130, 330 - (k % 2) * 40 + 20, 85, 36, '#2f7f3a', -10 + (k % 2) * 20) for k in range(5))
b += ''.join(circ(190 + k * 60, 410 - abs(k - 5) * 8, 20, RED) + dot(190 + k * 60, 392 - abs(k - 5) * 8, 4, '#a02a20') for k in range(10))
put('coffee', b)
# coconut
def palm(cx, base, top, lean=0, nuts=True, s=1, crown='fan'):
    b = path(f'M{cx-14*s},{base} Q{cx+lean*.5-6*s},{(base+top)/2} {cx+lean-8*s},{top} L{cx+lean+8*s},{top} Q{cx+lean*.5+6*s},{(base+top)/2} {cx+14*s},{base} Z', '#a9794a')
    for k in range(6): b += f'<line x1="{cx+lean*(1-k/6)*.0-12*s+lean*k/12}" y1="{base-(base-top)*k/6}" x2="{cx+12*s+lean*k/12}" y2="{base-(base-top)*k/6}" stroke="{INK}" stroke-width="2" opacity=".5"/>'
    tx = cx + lean
    for a in (-170, -140, -105, -75, -40, -10):
        r = math.radians(a); ex, ey = tx + 150 * s * math.cos(r), top + 110 * s * math.sin(r) + 70 * s * abs(math.cos(r))
        b += path(f'M{tx},{top} Q{tx+80*s*math.cos(r)},{top+80*s*math.sin(r)-30*s} {ex},{ey} Q{tx+70*s*math.cos(r)},{top+50*s*math.sin(r)} {tx},{top+8}', '#3f9f4a')
    if nuts: b += circ(tx - 12 * s, top + 22 * s, 16 * s, '#6bb04a') + circ(tx + 14 * s, top + 24 * s, 16 * s, '#6bb04a')
    return b
put('coconut', bgr('#fff6e0') + ground('#e6c98a', 540) + palm(400, 545, 170, 40))
# apple
put('apple', bgr('#fff6e0') + path('M400,190 C300,150 220,230 240,340 C260,470 340,520 400,490 C460,520 540,470 560,340 C580,230 500,150 400,190 Z', '#d63a30') + path('M400,190 Q395,150 420,110', 'none', 8) + el(470, 130, 55, 24, GREEN, -30) + el(320, 270, 18, 40, '#f07a70', 30).replace('class="o"', 'class="o" style="stroke-width:0"'))
# mango
put('mango', bgr('#fff6e0') + path('M250,300 C240,180 420,170 540,240 C640,300 600,450 480,470 C350,490 260,420 250,300 Z', '#f0a21f') + path('M250,300 C270,250 330,215 400,200 C340,250 300,300 280,360 Z', '#e8793b').replace('class="o"', 'class="o" style="stroke-width:0"') + path('M470,195 Q500,150 520,120', 'none', 7) + el(560, 125, 70, 26, DG, -25) + el(320, 270, 18, 48, '#f8d070', 40).replace('class="o"', 'class="o" style="stroke-width:0"'))
# marigold
b = bgr('#fff6e0')
for r, n, c in [(170, 14, '#e8761b'), (135, 12, '#f28c28'), (100, 10, '#f5a623'), (65, 8, '#f7c53a')]:
    b += ''.join(el(400 + (r - 35) * math.cos(a * 2 * math.pi / n), 300 + (r - 35) * math.sin(a * 2 * math.pi / n), 38 if r > 100 else 30, 24, c, a * 360 / n) for a in range(n))
put('marigold', b + circ(400, 300, 26, '#c4571b'))
# ragi
b = bgr('#fff6e0') + ground('#b8603a', 540) + stalk(400, 540, 330, 12) + blade(400, 500, -190, -100) + blade(400, 460, 190, -90)
for a in (-50, -25, 0, 25, 50): b += path(f'M400,330 Q{400+a*3},{200-abs(a)} {400+a*4.5},{110+abs(a)*1.5}', 'none', 22).replace('class="o"', 'class="o" stroke="#7a4a2a"') + path(f'M400,330 Q{400+a*3},{200-abs(a)} {400+a*4.5},{110+abs(a)*1.5}', 'none', 14).replace('class="o"', 'class="o" stroke="#a9693a"')
put('ragi', b)
# pepper
b = bgr('#fff6e0') + f'<path d="M80,160 Q400,110 720,200" fill="none" stroke="#6b4a3a" stroke-width="9"/>' + ''.join(el(150 + k * 150, 150 + k * 5 - 10, 75, 36, '#2f7f3a', 20 - k * 8) for k in range(5))
for x, cols in [(250, ['#6bb04a'] * 6), (440, ['#6bb04a'] * 3 + ['#e8493b'] * 3), (610, ['#e8493b'] * 6)]:
    b += f'<line x1="{x}" y1="150" x2="{x}" y2="190" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(x + (k % 2) * 14 - 7, 205 + k * 32, 16, c) for k, c in enumerate(cols))
put('pepper', b)

# ---- plants
def tree(cx, base, tw, th, can, cs, trunk='#8a5a3a', rx=1.0):
    return rect(cx - tw / 2, base - th, tw, th, trunk, 6) + ''.join(el(cx + dx * 80 * cs * rx, base - th + dy * 65 * cs, 80 * cs, 65 * cs, can) for dx, dy in [(-.7, 0), (.7, 0), (0, -.7), (-.3, .25), (.35, .25)])
def sprout(cx, base, h, c=GREEN): return stalk(cx, base, base - h, 7) + ''.join(el(cx + s * 40, base - h * (.9 - i * .2), 38, 17, c, -s * 25) for i in range(3) for s in (-1, 1))
put('moong', bgr('#fff6e0') + ground('#a9794a', 520) + sprout(400, 520, 280) + ''.join(el(400 + s * 60, 360 + i * 40, 11, 55, '#4f6f2a', s * 55) for i in range(2) for s in (-1, 1)))
put('mustardplant', bgr('#fff6e0') + ground('#a9794a', 520) + stalk(400, 520, 140, 8) + ''.join(el(400 + s * 60, 400 - i * 60, 50, 22, GREEN, -s * 20) for i in range(2) for s in (-1, 1)) + ''.join(circ(400 + dx, 120 + dy, 13, '#f7d51d') for dx, dy in [(0, 0), (-35, 25), (35, 25), (-60, 60), (60, 60), (0, 55)]))
b = bgr('#fff6e0') + ground('#a9794a', 520)
for i in range(5): b += blade(330 + i * 35, 520, (i - 2) * 55, -260 - abs(i - 2) * -10, GREEN)
put('paddyplant', b + path('M400,520 Q400,260 520,200 Q590,190 610,250', 'none', 6).replace('class="o"', 'class="o" stroke="#3f8f3a"') + ''.join(el(500 + k * 16, 200 + k * 10, 7, 14, '#f2d36b', 40 + k * 8) for k in range(6)))
b = bgr('#fff6e0') + ground('#7a8a4a', 540) + rect(375, 220, 50, 320, '#9ccf6a', 14)
for a in (-160, -120, -60, -20, 0): b += el(400 + 130 * math.cos(math.radians(a)), 200 + 70 * math.sin(math.radians(a)) + 30, 100, 30, '#4f9f3a', a + 20)
b += ''.join(el(445 + (k % 2) * 40, 310 + k * 22, 38, 12, '#e8d03a', 15) for k in range(4)) + el(450, 410, 14, 60, '#7a2a4a', 0)
put('banana', b)
b = bgr('#fff6e0') + ground('#a9794a', 340).replace('height="140"', 'height="270"') + path('M400,340 L340,350 Q400,520 460,350 Z', '#f28c28') + path('M340,350 Q400,560 460,350', 'none', 4)
for dx, a in [(-40, -20), (0, 0), (40, 20)]: b += el(400 + dx, 250, 22, 70, '#4f9f3a', a) + el(400 + dx * 1.4, 190, 14, 50, GREEN, a)
put('carrot', b)
b = bgr('#fff6e0') + ground('#a9794a', 540)
for x, h in [(280, 330), (350, 420), (420, 460), (490, 380), (560, 300), (620, 250)]:
    b += rect(x - 14, 540 - h, 28, h, '#9cc86a', 8) + ''.join(f'<line x1="{x-14}" y1="{540-k}" x2="{x+14}" y2="{540-k}" stroke="{INK}" stroke-width="3"/>' for k in range(60, h, 80)) + ''.join(el(x + s * 44, 560 - h + 80, 48, 12, DG, -s * 30 + 90 * 0) for s in (-1, 1))
put('bamboo', b)
def fanpalm(cx, base, top, s=1):
    b = path(f'M{cx-16},{base} Q{cx-6},{(base+top)/2} {cx-8},{top} L{cx+8},{top} Q{cx+6},{(base+top)/2} {cx+16},{base} Z', '#a9794a')
    for a in range(-170, 0, 22):
        r = math.radians(a); b += path(f'M{cx},{top} L{cx+120*s*math.cos(r-.12)},{top+90*s*math.sin(r-.12)+20} L{cx+120*s*math.cos(r+.12)},{top+90*s*math.sin(r+.12)+20} Z', '#3f9f4a')
    return b
put('talipot', bgr('#fff6e0') + ground('#e6c98a', 540) + fanpalm(400, 545, 250) + path('M400,250 Q400,100 400,40', 'none', 10) + ''.join(el(400 + s * 22, 85 + k * 22, 40, 10, '#f5e9b0', s * 30) for k in range(5) for s in (-1, 1)))
put('mango_tree', bgr('#fff6e0') + ground('#7aa04a', 540) + tree(400, 545, 56, 200, '#3f8f3a', 1.3) + ''.join(circ(300 + k * 55, 240 + (k % 3) * 35, 11, '#f0a21f') for k in range(4)))
b = bgr('#fff6e0') + ground('#7aa04a', 540) + tree(400, 545, 60, 160, '#3f8f3a', 1.5, rx=1.4)
for x in (230, 300, 500, 570): b += f'<line x1="{x}" y1="250" x2="{x}" y2="540" stroke="#8a5a3a" stroke-width="12" stroke-linecap="round"/>'
put('banyan', b)
b = bgr('#fff6e0') + ground('#e6c98a', 540) + path('M300,545 Q350,500 355,380 Q340,300 365,250 L435,250 Q460,300 445,380 Q450,500 500,545 Z', '#a98a6a')
for dx, dy, a in [(-60, 140, -40), (60, 130, 30), (0, 80, 0)]: b += f'<line x1="{400}" y1="{250}" x2="{400+dx*1.6}" y2="{dy}" stroke="#8a6a4a" stroke-width="14" stroke-linecap="round"/>' + ''.join(circ(400 + dx * 1.6 + k * 12, dy - 6 - (k % 2) * 8, 18, '#6fbf4a') for k in range(-2, 3))
put('baobab', b)
b = bgr('#fff6e0') + ground('#7aa04a', 540) + rect(375, 340, 50, 205, '#8a5a3a', 6)
b += ''.join(path(f'M{400+dx},{y} q-{18},-14 0,-36 q{18},{22} 0,{36} Z', '#6fbf4a') for dx, y in [(-90, 280), (-40, 230), (20, 210), (80, 250), (130, 300), (-130, 320), (60, 160), (-20, 160), (0, 120)])
put('peepal', bgr('#fff6e0') + ground('#7aa04a', 540) + tree(400, 545, 56, 220, '#5fae4a', 1.2) + ''.join(path(f'M{x},{y} q-14,-11 0,-28 q14,17 0,28 Z', '#8fd070') for x, y in [(300, 250), (360, 190), (440, 200), (500, 260), (400, 150), (330, 300), (470, 310)]))
put('sequoia', bgr('#fff6e0') + ground('#7aa04a', 540) + path('M340,545 Q360,470 365,200 L400,90 L435,200 Q440,470 460,545 Z', '#b0603a') + ''.join(f'<line x1="{372+k%2*8}" y1="{540-k*20}" x2="{372+k%2*8}" y2="{500-k*20}" stroke="{INK}" stroke-width="2" opacity=".5"/>' for k in range(10)) + ''.join(el(400, 150 + k * 50, 28 + k * 9, 15, DG) for k in range(6)) + f'<line x1="500" y1="540" x2="500" y2="300" stroke="{INK}" stroke-width="3" opacity=".0"/>')

# ---- other plant cards
door = rect(280, 80, 240, 440, '#b07a3a', 6) + ''.join(f'<line x1="{280+k*60}" y1="80" x2="{280+k*60}" y2="520" stroke="{INK}" stroke-width="3"/>' for k in (1, 2, 3)) + ''.join(rect(298, 110 + r * 190, 204, 150, '#c68f4a', 6) for r in range(2)) + circ(490, 320, 14, '#f2c744')
put('teakdoor', bgr('#fff6e0') + door)
b = bgr('#fff6e0') + circ(400, 300, 230, '#8a5a3a') + circ(400, 300, 208, '#e8c88a')
for r in range(180, 10, -25): b += f'<circle cx="{400+(180-r)*.05}" cy="300" r="{r}" fill="none" stroke="#a9794a" stroke-width="5"/>'
put('rings', b + circ(400, 300, 8, '#6b4a3a'))
cloth = path('M120,350 Q260,320 400,350 Q540,380 680,350 L680,520 Q540,550 400,520 Q260,490 120,520 Z', '#8fc6e8')
put('chana_wet', bgr('#fff6e0') + cloth + ''.join(el(220 + (k % 4) * 100 + (k // 4) * 30, 410 + (k // 4) * 45, 24, 19, '#c4873a', k * 25) + dot(213 + (k % 4) * 100 + (k // 4) * 30, 405 + (k // 4) * 45, 3, '#6b4a3a') for k in range(8)) + ''.join(f'<path d="M{150+k*110},{300} q-12,22 0,34 q12,-12 0,-34 Z" fill="#6fb0e0" stroke="{INK}" stroke-width="2.5"/>' for k in range(6)))
diya = path('M260,420 Q400,560 540,420 Q400,455 260,420 Z', '#c4573b') + path('M320,430 L480,430', 'none', 4)
flame = path('M400,420 Q350,340 400,260 Q450,340 400,420 Z', '#f7b02a') + path('M400,415 Q375,370 400,330 Q425,370 400,415 Z', '#fff2a0')
put('diwali', bgr('#1a1f4a') + ''.join(circ((k * 173) % 800, (k * 97) % 330 + 20, 2 + k % 2, '#fff6e0').replace('class="o"', '') for k in range(30)) + diya + flame + ''.join(el(150 + k * 130, 520, 40, 12, '#c4573b') for k in (0, 5)))
# earth warms
cont = path('M380,170 Q430,160 450,200 Q430,260 400,240 Z', '#4f9f3a') + path('M300,300 Q350,280 380,330 Q360,400 310,370 Z', '#4f9f3a') + path('M420,310 Q480,300 500,360 Q470,420 430,390 Z', '#4f9f3a')
th = rect(600, 180, 30, 260, '#fff', 12) + circ(615, 460, 32, RED) + rect(608, 260, 14, 190, RED, 4)
put('earthwarm', bgr('#fff6e0') + ''.join(f'<line x1="{140+k*8}" y1="{80+k*0}" x2="{250}" y2="{200}" stroke="{ORG}" stroke-width="0"/>' for k in range(0)) + circ(130, 110, 55, '#f7b02a') + ''.join(f'<line x1="{130+75*math.cos(a)}" y1="{110+75*math.sin(a)}" x2="{130+100*math.cos(a)}" y2="{110+100*math.sin(a)}" stroke="{ORG}" stroke-width="7" stroke-linecap="round"/>' for a in [k * .52 for k in range(12)]) + circ(400, 330, 160, '#6fb0e0') + cont + th)

# ---- stars
def starpic(m, name):
    r = 40 + 20 * math.sqrt(m)
    col = '#8fb8ff' if m >= 10 else '#b6d4ff' if m >= 5 else '#eef2ff' if m >= 3 else '#fff0a0' if m >= 1.5 else '#ffd84a' if m >= 1 else '#ffa63a' if m >= .5 else '#e8503a'
    rays = ''.join(f'<line x1="{400+(r+6)*math.cos(a)}" y1="{300+(r+6)*math.sin(a)}" x2="{400+(r+30)*math.cos(a)}" y2="{300+(r+30)*math.sin(a)}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    put(name, bgr('#1a1f4a') + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%560+10}" r="{1.5+k%3}" fill="#fff6e0"/>' for k in range(40)) + rays + circ(400, 300, r, col) + el(400 - r * .35, 300 - r * .35, r * .22, r * .12, '#fff', -40).replace('class="o"', 'class="o" style="stroke-width:0"'))
for nm, m in zip('ABCDEFGHIJKL', [20, 15, 10, 8, 5, 3, 2, 1.5, 1, .5, .3, .1]): starpic(m, f'star{nm}')

# ---- sound
amb = rect(130, 200, 420, 200, WH, 14) + path('M550,260 L680,260 Q720,270 730,330 L730,400 L550,400 Z', WH) + path('M580,280 L670,280 Q700,290 705,330 L580,330 Z', '#9fd3f0')
amb += rect(130, 330, 600, 28, '#e8493b', 0) + rect(300, 255, 36, 90, RED, 4).replace('height="90"', 'height="90"') + rect(273, 282, 90, 36, RED, 4) + circ(230, 420, 44, '#444') + circ(230, 420, 18, '#ccc') + circ(630, 420, 44, '#444') + circ(630, 420, 18, '#ccc') + rect(420, 168, 70, 32, '#4a7fe0', 8)
put('ambulance', bgr('#fff6e0') + amb + ''.join(f'<line x1="{400+k*40}" y1="130" x2="{385+k*50}" y2="150" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' for k in (-1, 0, 1)))
put('leaves', bgr('#fff6e0') + ''.join(el(200 + k * 130, 220 + (k % 2) * 140, 90, 38, [GREEN, DG, '#8fd070'][k % 3], -30 + k * 20) for k in range(5)) + ''.join(curve(f'M{150+k*180},{110+k*20} q40,-40 80,0') .replace(' marker-end="url(#a)"', '') for k in range(3)) + f'<path d="M80,560 Q400,400 720,560" fill="none" stroke="#6b4a3a" stroke-width="10"/>')
put('bedroom', bgr('#2a3260') + rect(60, 80, 220, 220, '#4a5a9a', 6) + path('M190,120 A62,62 0 1 0 250,230 A48,48 0 1 1 190,120 Z', '#f5e6a0') + rect(110, 340, 600, 140, '#c4573b', 12) + rect(110, 300, 180, 80, WH, 14) + rect(110, 420, 600, 100, '#e8c88a', 6) + rect(110, 490, 20, 50, '#6b4a3a', 2) + rect(690, 490, 20, 50, '#6b4a3a', 2) + text(560, 270, 'z z z', 't').replace('class="t"', 'class="t" style="fill:#fff6e0"'))
put('fridge', bgr('#fff6e0') + rect(280, 60, 240, 480, '#dfe8f0', 14) + f'<line x1="280" y1="230" x2="520" y2="230" stroke="{INK}" stroke-width="5"/>' + rect(490, 110, 10, 90, '#8aa0b8', 4) + rect(490, 260, 10, 140, '#8aa0b8', 4) + text(620, 340, '♪ ♪', 't') + text(170, 400, '♪', 't'))
fan = rect(380, 40, 40, 60, '#8aa0b8', 6) + circ(400, 330, 42, '#8aa0b8') + ''.join(el(400 + 125 * math.cos(math.radians(a)), 330 + 125 * math.sin(math.radians(a)), 100, 26, c, a) for a, c in [(0, '#3f8fd0'), (120, '#3f8fd0'), (240, '#3f8fd0')]) + f'<line x1="400" y1="100" x2="400" y2="290" stroke="{INK}" stroke-width="8"/>'
put('ceilingfan', bgr('#fff6e0') + f'<line x1="0" y1="40" x2="800" y2="40" stroke="{INK}" stroke-width="6"/>' + fan)
put('washer', bgr('#fff6e0') + rect(220, 70, 360, 460, '#dfe8f0', 16) + circ(400, 330, 130, '#8aa0b8') + circ(400, 330, 105, '#6fb0e0') + ''.join(el(360 + k * 40, 310 + (k % 2) * 40, 40, 22, c, k * 50) for k, c in enumerate(['#e8493b', '#f2c744', '#fff'])) + circ(300, 130, 16, '#e8493b') + circ(350, 130, 16, '#f2c744') + ''.join(f'<path d="M{150-k*0},{250+k*60} q-20,20 0,40 q-20,20 0,40" fill="none" stroke="{INK}" stroke-width="4"/>' for k in (0,)) + ''.join(f'<path d="M{660},{250+k*70} q18,20 0,40" fill="none" stroke="{INK}" stroke-width="4"/>' for k in (0, 1, 2)))
def car(x, y, c): return rect(x, y + 30, 200, 60, c, 12) + path(f'M{x+30},{y+30} L{x+60},{y} L{x+140},{y} L{x+170},{y+30} Z', '#9fd3f0') + circ(x + 50, y + 94, 24, '#444') + circ(x + 150, y + 94, 24, '#444')
put('road', bgr('#cfe0f0', 0, 260) + bgr('#6a6a72', 260, 340) + ''.join(f'<rect x="{k*180+20}" y="420" width="100" height="10" fill="#fff6e0"/>' for k in range(5)) + car(60, 290, RED) + car(480, 290, '#3f8fd0') + car(250, 450, '#f2c744') + rect(0, 250, 800, 24, '#c8c8d0', 0))
auto = path('M180,280 Q260,160 460,170 L600,170 L640,300 L640,430 L180,430 Z', '#f2c744') + rect(180, 360, 460, 70, '#222', 6) + path('M470,190 L600,190 L620,300 L470,300 Z', '#9fd3f0') + circ(260, 450, 42, '#444') + circ(260, 450, 16, '#ccc') + circ(560, 450, 42, '#444') + circ(560, 450, 16, '#ccc') + circ(190, 320, 18, '#fff')
put('auto', bgr('#fff6e0') + auto + ''.join(path(f'M{130-k*30},{300-k*30} q-25,{30+k*20} 0,{60+k*40}', 'none', 5) for k in (0, 1, 2)))
put('mixer', bgr('#fff6e0') + rect(250, 380, 300, 150, '#3f8fd0', 18) + circ(400, 450, 28, '#f2c744') + path('M290,380 L270,110 L530,110 L510,380 Z', '#dfeaf2') + rect(255, 90, 290, 30, '#4a4a55', 8) + ''.join(el(330 + k * 60, 300, 24, 16, ['#e8493b', '#f2c744', '#6fbf4a'][k % 3], k * 50) for k in range(3)) + ''.join(el(360 + k * 40, 220, 18, 14, ['#6fbf4a', '#e8493b'][k % 2], k * 30) for k in range(3)))
put('drill', bgr('#fff6e0') + rect(0, 440, 800, 160, '#7a7a82', 0) + f'<path d="M330,440 L300,500 L340,520 L320,590 M480,440 L520,500 L490,540" fill="none" stroke="{INK}" stroke-width="5"/>' + rect(350, 100, 100, 70, '#e8493b', 10) + rect(335, 70, 130, 40, '#4a4a55', 8) + rect(370, 170, 60, 200, '#8aa0b8', 6) + poly([(385, 370), (415, 370), (400, 440)], '#555') + ''.join(poly([(400 + 40 * k, 430), (430 + 50 * k, 400 - 10 * abs(k)), (415 + 40 * k, 440)], '#7a7a82') for k in (-3, 3)) + ''.join(f'<line x1="{400+k*80}" y1="{300-abs(k)*10}" x2="{400+k*120}" y2="{300-abs(k)*10}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for k in (-1, 1)))
b = bgr('#1a1f4a') + ''.join(poly([(400 + r * math.cos(a), 300 + r * math.sin(a)) for a, r in [(k * math.pi / 8, 190 if k % 2 == 0 else 80) for k in range(16)]], c) for c in ['#f7b02a'])
b += ''.join(poly([(400 + r * math.cos(a), 300 + r * math.sin(a)) for a, r in [(k * math.pi / 8 + .2, 110 if k % 2 == 0 else 40) for k in range(16)]], c) for c in ['#fff2a0'])
put('cracker', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

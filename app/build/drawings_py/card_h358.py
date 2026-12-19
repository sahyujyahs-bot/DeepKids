"""Card-front pictures, batch h358 (polymers, reaction energy, kingdoms, conductors, static, energy, food chains...).
python3 app/build/drawings_py/card_h358.py <out dir>   writes <slug>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK, leaf

out = {}
def put(k, body): out[k] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, w=3, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def ground(y=500, f='#d9c9a0'): return f'<rect class="o" x="40" y="{y}" width="720" height="40" rx="10" fill="{f}"/>'
def wave(y, w=3): return ''
def glass(cx, top, bot, wt, wb, fill='#bfe3f2', level=.7):
    d = f'M{cx-wt/2},{top} L{cx-wb/2},{bot} L{cx+wb/2},{bot} L{cx+wt/2},{top}'
    ly = top + (bot - top) * (1 - level); lw = wt / 2 - (wt - wb) / 2 * (ly - top) / (bot - top)
    return (f'<path d="M{cx-lw},{ly} L{cx-wb/2},{bot} L{cx+wb/2},{bot} L{cx+lw},{ly}Z" fill="{fill}"/>'
            f'<path class="o n" d="{d}" style="stroke-width:5"/>')
def star(cx, cy, r, f='#ffd23f', n=8):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n; rr = r if i % 2 == 0 else r * .5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, f)
def tree(cx, base, s=1, crown='#4f9a3f', trunk='#7a5230', kind='round'):
    b = poly([(-22, 0), (22, 0), (14, -170), (-14, -170)], trunk)
    if kind == 'round':
        b += circ(0, -230, 85, crown) + circ(-65, -190, 55, crown) + circ(65, -190, 55, crown) + circ(-20, -270, 50, '#5fb04b')
    return g(b, cx, base, s)
def cow_head_unused(): return ''

# ---------- polymers
def cotton():
    b = ground(520)
    b += line([(400, 520), (400, 330)], 8)
    for a in (-40, 0, 40):
        b += g(path('M0,0 C-30,-40 -30,-90 0,-110 C30,-90 30,-40 0,0Z', '#6f9c3d'), 400, 345, 1, a)
    for dx, dy in ((-55, 0), (0, -30), (55, 0)):
        b += circ(400 + dx, 280 + dy, 46, '#ffffff') + circ(400 + dx - 25, 270 + dy + 18, 30, '#ffffff') + circ(400 + dx + 25, 270 + dy + 18, 30, '#ffffff')
    b += rect(300, 330, 200, 30, '#6f9c3d', 12)
    b = ground(520) + line([(400, 520), (400, 340)], 8) + leaf(330, 440, 55, 22, -30) + leaf(470, 440, 55, 22, 30)
    b += rect(335, 330, 130, 26, '#6f9c3d', 12)
    for dx, dy in ((-60, -20), (0, -70), (60, -20)):
        x, y = 400 + dx, 280 + dy
        b += circ(x, y, 42, '#fff') + circ(x - 28, y + 22, 30, '#fff') + circ(x + 28, y + 22, 30, '#fff') + circ(x, y + 25, 32, '#fff')
    put('cotton', b)
def silk():
    b = ''
    b += f'<path d="M650,40 C560,120 330,60 260,260" fill="none" stroke="#e9c46a" stroke-width="6"/>'
    b += el(280, 320, 120, 160, '#fff9e8', 20)
    for k in range(-5, 6):
        b += f'<path d="M{190+k*8},{240+k*28} Q{300+k*8},{270+k*28} {380+k*8},{240+k*28}" fill="none" stroke="{INK}" stroke-width="2.5" opacity=".4"/>'
    b += f'<path d="M280,160 C340,100 480,130 560,70" class="o n" style="stroke:#e9c46a;stroke-width:6"/>'
    b += f'<path d="M520,420 C600,400 650,460 600,500 C560,530 500,500 520,440" fill="none" stroke="#e9c46a" stroke-width="6"/>'
    put('silk', b)
def sheep():
    b = ground(520, '#b9d98a')
    for x in (320, 370, 460, 510): b += rect(x - 9, 430, 18, 90, '#4a3b34', 6)
    for cx, cy, r in ((330, 380, 62), (400, 350, 70), (470, 380, 62), (440, 420, 60), (360, 425, 60), (400, 400, 70)): b += circ(cx, cy, r, '#fbf6ea')
    b += el(560, 360, 44, 52, '#4a3b34') + circ(525, 322, 24, '#fbf6ea')
    b += dot(570, 350, 5, '#fff') + dot(572, 350, 2.5)
    b += el(590, 335, 18, 10, '#4a3b34', -40)
    put('sheep', b)
def bag():
    b = path('M270,200 L530,200 L560,540 L240,540Z', '#f4f4f0')
    b += f'<path class="o n" d="M320,200 C310,90 380,90 380,200"/><path class="o n" d="M420,200 C420,90 490,90 480,200"/>'
    b += path('M330,330 q70,-50 140,0 q-70,50 -140,0', '#2a9d8f')
    b += f'<path d="M280,260 Q300,380 270,500" fill="none" stroke="{INK}" stroke-width="2.5" opacity=".35"/><path d="M520,260 Q500,380 530,500" fill="none" stroke="{INK}" stroke-width="2.5" opacity=".35"/>'
    put('bag', b)
def bottle():
    b = rect(372, 70, 56, 40, '#2a9d8f', 6)
    b += path('M378,110 L422,110 Q430,150 470,200 Q500,240 500,300 L500,520 Q500,545 470,545 L330,545 Q300,545 300,520 L300,300 Q300,240 330,200 Q370,150 378,110Z', '#cdeaf5')
    b += path('M300,330 L500,330 L500,420 L300,420Z', '#2a9d8f')
    b += f'<path d="M330,260 L330,500" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/>'
    put('bottle', b)
def salt():
    b = f'<path class="o" d="M220,320 L580,320 L540,460 Q400,500 260,460Z" fill="#c9d6df"/>'
    b += path('M210,300 L590,300 L580,330 L220,330Z', '#e8eef2')
    b += path('M350,300 Q400,180 450,300Z', '#fff')
    for x, y in ((340, 250), (400, 200), (450, 245), (370, 280), (430, 275)): b += rect(x - 12, y - 12, 24, 24, '#fff', 3)
    for x, y in ((300, 530), (360, 548), (450, 540), (520, 528)): b += rect(x - 9, y - 9, 18, 18, '#fff', 3)
    b += rect(410, 255, 24, 24, '#fff', 3) + rect(310, 210, 22, 22, '#fff', 3)
    b = path('M180,300 L620,300 Q600,470 520,500 L280,500 Q200,470 180,300Z', '#8ecae6')
    b += path('M180,300 Q400,350 620,300 Q400,250 180,300Z', '#e8eef2')
    b += path('M260,305 Q400,70 540,305 Q400,340 260,305Z', '#fff')
    for x, y in ((330, 250), (400, 170), (470, 250), (400, 260), (360, 210), (440, 210)): b += rect(x - 14, y - 14, 28, 28, '#f1f6f8', 4)
    put('salt', b)
def sugar():
    b = ''
    for x, y, r in ((300, 380, 15), (360, 300, 25), (440, 360, 30), (500, 280, 18), (560, 420, 22), (260, 270, 20), (400, 450, 20), (470, 460, 14), (330, 200, 14)):
        b += g(f'<rect class="o" x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" rx="4" fill="#fff"/><polyline fill="none" stroke="{INK}" stroke-width="2.5" points="{-r},{-r*.3} {r*.3},{-r*.3} {r*.3},{r}"/><line x1="{r*.3}" y1="{-r*.3}" x2="{r}" y2="{-r}" stroke="{INK}" stroke-width="2.5"/>', x, y, 1.6, (x * 7) % 40 - 20)
    put('sugar', b)
def rice():
    b = path('M180,480 Q400,160 620,480Z', '#f6f0dc')
    import random; rnd = random.Random(3)
    for _ in range(70):
        x = rnd.uniform(240, 560); yb = 480 - 2.1 * (180 - abs(x - 400) * 0.9) * 0.95
        y = rnd.uniform(max(250, 460 - 1.05 * (220 - abs(x - 400))), 475)
        if y > 250 + abs(x - 400) * 1.4: b += el(x, y, 15, 5.5, '#fffdf5', rnd.uniform(-60, 60)).replace('stroke-width:4', '')
    b += path('M150,470 L650,470 L650,500 Q400,520 150,500Z', '#c58b4a')
    put('rice', b)
def notebook():
    b = poly([(210, 90), (590, 90), (590, 520), (210, 520)], '#fffdf2')
    for k in range(10): b += thin(240, 170 + k * 34, 560, 170 + k * 34, 3, '#9fb8d8')
    b += thin(285, 90, 285, 520, 3, '#e07a7a')
    for k in range(7): b += circ(210, 130 + k * 60, 10, '#e9c46a')
    b += text(420, 140, 'Notes', 't')
    put('notebook', b)
def latex():
    b = ground(530, '#a5c97a')
    b += poly([(350, 530), (450, 530), (430, 90), (370, 90)], '#8a6a4a')
    b += path('M330,90 Q400,40 470,90 Q400,120 330,90Z', '#4f9a3f')
    b += f'<path d="M400,300 L360,330" class="o n"/>'
    b += path('M390,300 L410,300 Q412,360 410,385 Q400,400 390,385Z', '#fff')
    b += path('M392,385 Q400,430 408,385Z', '#fffdf8')
    b += rect(335, 410, 130, 70, '#d9c9a0', 10) + el(400, 415, 62, 14, '#fffdf8')
    put('latex', b)
def handle():
    b = rect(130, 270, 250, 80, '#9aa5b1', 10) + rect(120, 320, 270, 60, '#cfd6dd', 10) + rect(380, 255, 40, 120, '#9aa5b1', 6)
    b += path('M420,285 L650,285 Q690,285 690,330 Q690,375 650,375 L420,375Z', '#2b2b30')
    b += f'<path d="M450,305 L640,305" stroke="#6b6b75" stroke-width="7" stroke-linecap="round"/>'
    put('handle', b)
def rope():
    b = ''
    for k in range(9):
        x = 150 + k * 63
        b += poly([(x, 210), (x + 60, 190), (x + 90, 390), (x + 30, 410)], '#f4f1e8' if k % 2 == 0 else '#e5e1d2')
    b += f'<path class="o n" d="M120,200 Q400,170 690,200"/><path class="o n" d="M120,400 Q400,430 690,400"/>'
    put('rope', b)
def water():
    b = glass(400, 150, 500, 270, 200, '#8ecae6', .75)
    b += f'<path d="M290,190 L320,460" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
    b += ''.join(circ(x, y, 7, '#e6f4fa') for x, y in ((380, 400), (430, 350), (400, 280)))
    put('water', b)
def katori():
    b = f'<path class="o" d="M200,300 Q200,490 400,500 Q600,490 600,300Z" fill="#c9d1d8"/>' + el(400, 300, 200, 36, '#e6ebef')
    b += el(400, 305, 170, 24, '#9aa5b1')
    b += f'<path d="M235,360 Q250,440 330,470" stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none"/>'
    put('katori', b)
def web():
    b = ''
    cx, cy = 400, 300
    for k in range(10):
        a = k * math.pi / 5; b += thin(cx, cy, cx + 280 * math.cos(a), cy + 250 * math.sin(a), 4)
    for r in (50, 100, 150, 200, 250):
        pts = [(cx + r * 1.1 * math.cos(k * math.pi / 5), cy + r * .98 * math.sin(k * math.pi / 5)) for k in range(11)]
        b += f'<polyline fill="none" stroke="{INK}" stroke-width="3" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}"/>'
    for s in (-1, 1):
        for k in range(4): b += line([(cx, cy), (cx + s * 60, cy + 10 + k * 20), (cx + s * 90, cy + k * 25 + 40)], 3) if False else ''
    b += el(cx + 70, cy - 60, 24, 18, '#5a3a2a') + circ(cx + 100, cy - 70, 12, '#5a3a2a')
    for s in (-1, 1):
        for k in range(4): b += line([(cx + 66, cy - 60), (cx + 66 + s * 50 - 10, cy - 60 - 40 + k * 22), (cx + 66 + s * 80, cy - 60 - 20 + k * 30)], 3)
    put('web', b)
def thermocol():
    b = poly([(200, 250), (560, 250), (620, 190), (260, 190)], '#fff') + poly([(200, 250), (560, 250), (560, 480), (200, 480)], '#f2f2f2') + poly([(560, 250), (620, 190), (620, 420), (560, 480)], '#e2e2e2')
    for x in range(220, 540, 34):
        for y in range(270, 470, 34): b += circ(x + (y // 34 % 2) * 14, y, 6, '#d8d8d8').replace('class="o"', 'class="o" style="stroke-width:1.5"')
    put('thermocol', b)
def shirt():
    b = poly([(300, 120), (360, 140), (440, 140), (500, 120), (620, 220), (570, 290), (520, 250), (520, 520), (280, 520), (280, 250), (230, 290), (180, 220)], '#4f86c6')
    b += path('M360,140 Q400,200 440,140', '#fff6e0')
    for k in range(5): b += thin(300, 300 + k * 40, 500, 300 + k * 40, 3, '#3b6aa3')
    put('shirt', b)
def oil():
    b = path('M340,150 L460,150 L475,200 Q540,250 540,330 L540,500 Q540,540 500,540 L300,540 Q260,540 260,500 L260,330 Q260,250 325,200Z', '#e8a428')
    b += rect(345, 90, 110, 70, '#c9d1d8', 8) + rect(360, 70, 80, 30, '#2a9d8f', 8)
    b += rect(280, 340, 240, 100, '#fff6e0', 6) + text(400, 405, 'OIL', 't')
    b += f'<path d="M290,240 L290,500" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/>'
    put('oil', b)
def dna():
    b = ''
    for i in range(11):
        y = 70 + i * 46; x1 = 400 + 120 * math.sin(i * .65); x2 = 400 - 120 * math.sin(i * .65)
        b += thin(x1, y, x2, y, 7, ['#e76f51', '#2a9d8f', '#e9c46a', '#8e6bbf'][i % 4])
    for sgn, col in ((1, '#3a7bd5'), (-1, '#d94f70')):
        pts = [(400 + sgn * 120 * math.sin(t * .65 / 46 * 46 / 46 * (1) if False else (70 + t * 4 - 70) / 46 * .65), 70 + t * 4) for t in range(0, 121)]
        pts = [(400 + sgn * 120 * math.sin((y - 70) / 46 * .65), y) for y in range(70, 530, 4)]
        b += f'<polyline fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" points="{" ".join(f"{x:.0f},{y}" for x,y in pts)}"/><polyline fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round" points="{" ".join(f"{x:.0f},{y}" for x,y in pts)}"/>'
    put('dna', b)
def coir():
    b = ''
    for k in range(8):
        x = 150 + k * 66
        b += poly([(x, 220), (x + 62, 200), (x + 90, 380), (x + 28, 400)], '#a8774a' if k % 2 else '#8a5e36')
    for k in range(25): b += thin(140 + k * 22, 200 + (k % 3) * 8, 150 + k * 22 + (k % 4) * 3, 150 + (k % 5) * 6, 3, '#a8774a') if k % 2 == 0 else thin(140 + k * 22, 410, 150 + k * 22, 450 + (k % 4) * 8, 3, '#8a5e36')
    put('coir', b)
def pan():
    b = rect(520, 280, 240, 50, '#2b2b30', 20) + el(340, 310, 250, 130, '#3a3a42')
    b += el(340, 290, 240, 110, '#55565f') + el(340, 280, 190, 80, '#6a6b75')
    b += f'<path d="M200,260 Q300,220 400,250" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".5"/>'
    b += egg_fried(340, 285)
    put('pan', b)
def egg_fried(x, y): return el(x, y, 90, 45, '#fff') + circ(x + 5, y - 3, 28, '#f6b93b')
def ring():
    b = el(400, 340, 140, 150, '#e9b824') + el(400, 340, 95, 105, '#fff6e0')
    b += poly([(345, 200), (455, 200), (480, 160), (320, 160)], '#e9b824') + poly([(370, 160), (430, 160), (450, 100), (350, 100)], '#8ecae6')
    b += poly([(370, 160), (400, 100), (430, 160)], '#cfeaf6')
    b += f'<path d="M290,330 Q290,440 360,470" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".6"/>'
    put('ring', b)

# ---------- reaction energy
def gate():
    b = ''
    for x in range(160, 660, 70): b += rect(x, 110, 30, 400, '#8a8f98', 6)
    b += rect(130, 160, 540, 30, '#7a7f88', 6) + rect(130, 430, 540, 30, '#7a7f88', 6)
    for x, y, r in ((190, 250, 25), (400, 340, 30), (540, 200, 22), (260, 400, 28), (610, 440, 24), (330, 140, 18)): b += circ(x, y, r, '#c2602a')
    for x in range(120, 700, 50): b += f'<line x1="{x}" y1="40" x2="{x-30}" y2="110" stroke="#5aa6d8" stroke-width="5" stroke-linecap="round"/>'
    put('gate', b)
def candle():
    b = rect(340, 280, 120, 250, '#fff2c9', 8) + el(400, 282, 60, 14, '#fff8e0')
    b += thin(400, 280, 400, 240, 6)
    b += path('M400,110 C350,170 350,230 400,240 C450,230 450,170 400,110Z', '#f6a21e') + path('M400,160 C375,200 380,230 400,235 C420,230 425,200 400,160Z', '#ffe27a')
    b += path('M360,330 Q360,380 345,420', 'none', 6).replace('class="o"', 'class="o" stroke="#f1dfa6"')
    put('candle', b)
def dam():
    b = poly([(60, 520), (60, 200), (740, 200), (740, 520)], '#7ab6e0') if False else ''
    b = rect(60, 330, 250, 170, '#7ab6e0', 4)
    b += poly([(300, 150), (460, 150), (560, 500), (300, 500)], '#b9bcc2')
    for y in range(200, 480, 60): b += thin(304 + (y - 150) * .25, y, 470 + (y - 150) * .27, y, 3)
    b += rect(560, 460, 180, 40, '#7ab6e0', 4)
    b += poly([(300, 150), (460, 150), (470, 130), (300, 130)], '#9a9da4')
    for k in range(4): b += f'<path d="M{90+k*50},380 q10,-12 20,0 q10,12 20,0" fill="none" stroke="#fff" stroke-width="4"/>'
    b += rect(40, 500, 720, 40, '#8a6a4a', 8)
    put('dam', b)
def compost():
    b = ground(520, '#8a6a4a')
    b += path('M170,520 Q400,150 630,520Z', '#6b4a2b')
    peel = [('#f28c28', 300, 400, 20), ('#e5c02b', 440, 380, -30), ('#5fae4a', 360, 330, 60), ('#f28c28', 500, 450, 10), ('#8bc34a', 320, 470, 0), ('#e5c02b', 410, 450, 40), ('#5fae4a', 400, 270, 10)]
    for f, x, y, a in peel: b += el(x, y, 34, 12, f, a)
    for x in (330, 400, 470):
        b += f'<path d="M{x},230 q-14,-30 0,-60 q14,-30 0,-60" fill="none" stroke="#e76f51" stroke-width="6" stroke-linecap="round"/>'
    put('compost', b)
def icetray():
    b = poly([(130, 340), (670, 340), (610, 500), (190, 500)], '#8ecae6')
    for i in range(5):
        x = 175 + i * 105
        b += poly([(x, 335), (x + 85, 335), (x + 75, 385), (x + 10, 385)], '#e9f7fd')
    b += poly([(130, 340), (670, 340), (680, 320), (140, 320)], '#bfe3f2')
    b += rect(360, 150, 100, 100, '#e9f7fd', 14) + f'<path d="M375,170 L390,235" stroke="#8ecae6" stroke-width="7" stroke-linecap="round"/>'
    put('icetray', b)
def powder_glass():
    b = glass(400, 150, 500, 280, 210, '#bfe3f2', .72)
    b += path('M310,360 Q400,330 490,360 L480,490 L320,490Z', '#fff').replace('class="o"', 'class="o" style="stroke-width:2"')
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' for x, y in ((350, 300), (400, 270), (450, 310), (420, 230)))
    put('powder_glass', b)
def tea():
    b = path('M230,260 L570,260 Q570,470 480,500 L320,500 Q230,470 230,260Z', '#fff') + path('M570,300 Q680,290 660,380 Q640,430 560,420', 'none', 14)
    b += el(400, 265, 170, 30, '#b9722f') + el(400, 262, 130, 16, '#c98a42')
    b += rect(250, 510, 300, 24, '#e6e2d6', 10)
    b += g(f'<rect class="o" x="-22" y="-22" width="44" height="44" rx="5" fill="#fff"/>', 360, 200, 1.1, 20)
    b += f'<path d="M340,160 q-20,-40 0,-70 M420,170 q-20,-40 0,-70" fill="none" stroke="#bbb" stroke-width="6" stroke-linecap="round"/>'
    put('tea', b)
def glowstick():
    b = f'<g transform="rotate(-20 400 300)">' + rect(160, 260, 480, 80, '#9be84f', 36) + rect(190, 275, 420, 50, '#d8ff8a', 24) + '</g>'
    for a in (-60, -20, 20, 60): b += g(thin(0, -60, 0, -100, 6, '#9be84f'), 400, 260, 1, a + 180)
    put('glowstick', b)
def firefly():
    b = f'<rect width="800" height="600" fill="#1f2a5a"/>'
    b += star(110, 90, 10, '#fff6e0', 4) + star(650, 110, 8, '#fff6e0', 4) + star(700, 330, 7, '#fff6e0', 4) + star(150, 450, 9, '#fff6e0', 4)
    b += circ(450, 340, 100, '#ffe97a').replace('class="o"', 'class="o" opacity=".35" stroke="none"')
    b += el(380, 270, 70, 34, '#e8e8ee', -30) + el(380, 290, 70, 34, '#e8e8ee', 30)
    b += el(400, 330, 70, 40, '#3a3a40') + el(465, 350, 55, 36, '#ffe97a') + circ(330, 330, 28, '#e0623a')
    for x in (370, 400, 430): b += thin(x, 365, x - 8, 410, 5)
    b += dot(318, 324, 5, '#fff')
    out['firefly'] = wrap(b)
def torch_bulb():
    b = rect(110, 330, 190, 120, '#9aa5b1', 10) + rect(300, 365, 22, 50, '#7a838d', 4) + text(205, 405, 'CELL', 't')
    b += circ(580, 220, 90, '#ffe97a') + rect(550, 300, 60, 60, '#9aa5b1', 6)
    for a in range(0, 360, 45): b += thin(580 + 105 * math.cos(math.radians(a)), 220 + 105 * math.sin(math.radians(a)), 580 + 135 * math.cos(math.radians(a)), 220 + 135 * math.sin(math.radians(a)), 6, '#f6a21e')
    b += f'<path d="M580,300 L550,240 L580,200 L610,240 L580,300" fill="none" stroke="{INK}" stroke-width="4"/>'
    b += f'<polyline class="o n" points="322,390 450,390 450,500 580,500 580,360"/><polyline class="o n" points="110,390 70,390 70,550 640,550 640,360 610,360"/>'
    put('torch_bulb', b)
def tawa():
    b = el(400, 380, 330, 100, '#3a3a42') + el(400, 350, 320, 90, '#55565f')
    b += path('M240,350 Q300,270 420,270 Q540,280 570,350 Q500,420 400,420 Q290,420 240,350Z', '#e9b04a')
    b += f'<path d="M280,350 Q400,300 520,350" fill="none" stroke="#b97d22" stroke-width="5"/>'
    b += rect(690, 330, 90, 36, '#2b2b30', 14)
    for x in (300, 400, 500): b += f'<path d="M{x},230 q-14,-30 0,-60 q14,-30 0,-60" fill="none" stroke="#e76f51" stroke-width="6" stroke-linecap="round"/>'
    put('tawa', b)

# ---------- animals / plants
def crow():
    b = ground(520, '#b9d98a') + thin(60, 440, 740, 440, 8, '#4a4a4a')
    b += poly([(250, 300), (130, 380), (150, 420), (290, 360)], '#1e2030') + el(400, 340, 135, 70, '#2b2f45', -12)
    b += el(330, 330, 80, 45, '#8a8ea0', -12)
    b += circ(520, 270, 55, '#1e2030') + poly([(560, 260), (660, 290), (560, 305)], '#3a3a42') + dot(530, 260, 8, '#fff') + dot(533, 260, 4)
    b += thin(410, 400, 410, 440, 6) + thin(450, 400, 450, 440, 6)
    put('crow', b)
def sparrows():
    b = thin(60, 420, 740, 420, 8, '#6b4a2b')
    for x, y, s in ((200, 400, 1), (400, 395, 1.1), (590, 400, 1)):
        bird = el(0, 0, 60, 38, '#a8774a', -10) + el(-10, 6, 36, 20, '#e8dcc0') + circ(52, -28, 28, '#8a5e36') + poly([(76, -32), (100, -26), (76, -20)], '#e9b824') + dot(58, -34, 5) + poly([(-55, -8), (-100, 10), (-60, 10)], '#6b4a2b') + thin(-5, 36, -5, 60, 5) + thin(15, 36, 15, 60, 5) + el(-8, -8, 40, 18, '#6b4a2b', 10)
        b += g(bird, x, y - 40, s)
    put('sparrows', b)
def neem():
    b = ground(520, '#b9d98a') + poly([(380, 520), (420, 520), (415, 300), (385, 300)], '#7a5230')
    for cx, cy, r in ((400, 200, 90), (320, 250, 70), (480, 250, 70), (400, 280, 60), (350, 160, 60), (450, 160, 60)): b += circ(cx, cy, r, '#4f9a3f')
    for x, y in ((340, 200), (420, 170), (470, 250), (380, 270), (310, 260)): b += leaf(x, y, 22, 8, 20 + x % 50, '#7fcb5e')
    put('neem', b)
def earthworm():
    b = ground(250, '#7a5230').replace('y="250"', 'y="250"')
    b = rect(40, 250, 720, 300, '#8a5e36', 14) + rect(40, 230, 720, 40, '#5fae4a', 14)
    b += f'<path d="M150,420 C250,330 300,500 400,420 C500,340 560,480 640,400" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/><path d="M150,420 C250,330 300,500 400,420 C500,340 560,480 640,400" fill="none" stroke="#e58a8a" stroke-width="34" stroke-linecap="round"/>'
    b += f'<path d="M520,380 C540,360 560,430 580,400" fill="none" stroke="#f3b1b1" stroke-width="30"/>'
    b += dot(640, 395, 4)
    for x, y in ((220, 500), (330, 330), (560, 520), (700, 450)): b += circ(x, y, 12, '#a88060')
    put('earthworm', b)
def tiger():
    b = ground(520, '#b9d98a')
    b += rect(240, 400, 36, 120, '#f2a23a', 12) + rect(470, 400, 36, 120, '#f2a23a', 12) + rect(280, 410, 36, 110, '#f2a23a', 12) + rect(430, 410, 36, 110, '#f2a23a', 12)
    b += f'<path class="o n" d="M240,380 C150,350 120,300 100,250" style="stroke-width:26"/><path d="M240,380 C150,350 120,300 100,250" fill="none" stroke="#f2a23a" stroke-width="18" stroke-linecap="round"/>'
    b += el(380, 370, 160, 80, '#f2a23a') + el(380, 430, 120, 30, '#fff6e0')
    for x in (300, 350, 400, 450): b += f'<path d="M{x},300 Q{x-10},340 {x},370" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    b += circ(560, 320, 70, '#f2a23a') + circ(520, 262, 20, '#f2a23a') + circ(600, 262, 20, '#f2a23a') + el(580, 350, 40, 28, '#fff6e0')
    b += dot(540, 310, 8) + dot(590, 310, 8) + poly([(565, 335), (585, 335), (575, 348)], '#e56b6f')
    for x in (520, 560, 610): b += thin(x, 258, x + 6, 280, 6)
    put('tiger', b)
def mosquito():
    b = ''
    b += el(300, 220, 100, 36, '#dfe9f2', -25) + el(330, 180, 90, 30, '#dfe9f2', -50)
    b += el(420, 300, 90, 38, '#4a3b34', 15) + el(340, 270, 48, 36, '#4a3b34') + circ(290, 262, 30, '#4a3b34')
    b += thin(264, 275, 190, 360, 6) + dot(280, 255, 5, '#fff')
    for x in (350, 400, 450): b += thin(x, 320, x - 30, 410, 4) + thin(x - 30, 410, x - 50, 480, 4)
    for x in (400, 440, 480): b += thin(x, 280, x + 10, 300, 3, '#fff')
    b += thin(300, 235, 270, 190, 4)
    put('mosquito', b)
def pond_mosq_group(): pass
def earth():
    b = circ(400, 300, 230, '#3a7bd5')
    b += path('M260,200 Q330,120 400,170 Q440,230 380,260 Q330,310 290,280 Q240,250 260,200Z', '#5fae4a')
    b += path('M470,320 Q560,290 600,350 Q590,430 520,470 Q470,420 470,320Z', '#5fae4a')
    b += path('M330,380 Q380,370 390,430 Q360,490 320,450Z', '#5fae4a')
    b += f'<path d="M200,380 Q300,330 360,350" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/><path d="M450,140 Q540,120 590,180" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>'
    put('earth', b)
def tulsi():
    b = ground(520, '#b9d98a') + poly([(310, 330), (490, 330), (460, 520), (340, 520)], '#c2602a') + rect(295, 310, 210, 40, '#d27a3e', 8)
    b += rect(295, 310, 210, 40, '#d27a3e', 8)
    b += line([(400, 320), (400, 150)], 7) + line([(400, 270), (330, 230)], 6) + line([(400, 240), (470, 200)], 6)
    for x, y, a in ((330, 225, -30), (470, 195, 30), (370, 170, -40), (430, 150, 40), (400, 120, 0), (340, 290, -50), (460, 285, 50), (400, 205, 0)):
        b += leaf(x, y, 40, 17, a, '#4fae4a')
    b += rect(392, 90, 16, 40, '#8e6bbf', 5)
    put('tulsi', b)
def tulsi_row():
    b = ground(520, '#b9d98a')
    for cx in (200, 400, 600):
        b += line([(cx, 520), (cx, 300)], 7) + line([(cx, 440), (cx - 60, 400)], 6) + line([(cx, 400), (cx + 60, 370)], 6)
        for x, y, a in ((cx - 60, 395, -30), (cx + 60, 365, 30), (cx - 25, 310, -40), (cx + 30, 290, 40), (cx, 265, 0), (cx - 30, 360, -10), (cx + 30, 420, 20)):
            b += leaf(x, y, 38, 16, a, '#4fae4a')
        b += rect(cx - 8, 230, 16, 40, '#8e6bbf', 5)
    put('tulsi_row', b)
def banyan():
    b = ground(520, '#b9d98a')
    for cx, cy, r in ((400, 190, 130), (260, 230, 100), (540, 230, 100), (340, 140, 90), (470, 130, 90)): b += circ(cx, cy, r, '#3f8a3b')
    b += poly([(370, 520), (430, 520), (420, 300), (380, 300)], '#7a5230')
    for x in (230, 290, 520, 580, 340, 460): b += thin(x, 280, x + (3 if x < 400 else -3), 520, 9, '#7a5230')
    put('banyan', b)
def mango():
    b = ground(520, '#b9d98a') + poly([(380, 520), (420, 520), (415, 320), (385, 320)], '#7a5230')
    for cx, cy, r in ((400, 220, 110), (300, 270, 80), (500, 270, 80), (350, 160, 70), (450, 160, 70)): b += circ(cx, cy, r, '#3f8a3b')
    for x, y in ((340, 240), (440, 200), (500, 290), (310, 320), (400, 310)):
        b += line([(x, y - 30), (x, y - 10)], 3) + el(x, y + 10, 18, 26, '#f2b134', 10)
    b += el(360, 130, 20, 10, '#c0392b', -30) + el(450, 120, 20, 10, '#c0392b', 30)
    put('mango', b)
def mushroom():
    b = ground(520, '#8a6a4a') + poly([(350, 520), (450, 520), (435, 300), (365, 300)], '#f4efe2')
    b += path('M170,320 Q170,130 400,130 Q630,130 630,320 Q400,360 170,320Z', '#f4efe2')
    b += f'<path d="M200,300 Q400,340 600,300" fill="none" stroke="{INK}" stroke-width="3" opacity=".4"/>' + el(310, 220, 50, 22, '#fff', -20).replace('class="o"', 'class="o" style="stroke-width:0"')
    b += thin(390, 330, 375, 440, 3) + thin(410, 330, 425, 440, 3)
    put('mushroom', b)
def mould():
    b = poly([(180, 480), (180, 250), (230, 150), (570, 150), (620, 250), (620, 480)], '#e3b66d')
    b += poly([(215, 465), (215, 255), (255, 175), (545, 175), (585, 255), (585, 465)], '#f5dfae')
    for x, y, r in ((320, 290, 55), (470, 360, 65), (400, 220, 35), (520, 250, 28), (300, 400, 28)):
        b += circ(x, y, r, '#7fa86a')
        for k in range(10):
            a = k * .63; b += thin(x + r * .6 * math.cos(a), y + r * .6 * math.sin(a), x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a), 4, '#cfe3c0')
        b += circ(x, y, r * .5, '#3f6a3a')
    put('mould', b)
def cow():
    b = ground(520, '#b9d98a')
    for x in (250, 300, 470, 520): b += rect(x - 14, 420, 30, 100, '#f4efe2', 8)
    b += el(390, 370, 190, 85, '#f4efe2') + el(330, 350, 60, 40, '#6b4a3a') + el(450, 400, 50, 30, '#6b4a3a')
    b += f'<path class="o n" d="M205,330 C170,360 170,420 190,470" style="stroke-width:7"/>'
    b += el(590, 310, 66, 56, '#f4efe2', 15) + el(620, 340, 40, 34, '#f2b8b8') + dot(610, 340, 5) + dot(635, 340, 5)
    b += el(560, 255, 28, 14, '#f4efe2', -30) + poly([(580, 270), (570, 220), (600, 245)], '#e8e0cf') + dot(590, 295, 7) + dot(593, 295, 3, '#fff')
    b += el(515, 330, 24, 12, '#6b4a3a', 40)
    put('cow', b)
def bee():
    b = el(300, 210, 90, 50, '#dfe9f2', -35) + el(380, 190, 90, 50, '#dfe9f2', -10)
    b += el(430, 320, 110, 70, '#f2b134')
    for x in (400, 450, 500): b += f'<path d="M{x},255 Q{x+15},320 {x},385" fill="none" stroke="{INK}" stroke-width="22"/>'
    b += el(430, 320, 110, 70, 'none').replace('fill="none"', 'fill="none"') + el(310, 320, 55, 48, '#f2b134') + circ(255, 305, 28, '#3a3a40') + dot(245, 298, 6, '#fff')
    b += thin(300, 360, 270, 430, 5) + thin(340, 370, 330, 440, 5) + thin(380, 380, 400, 450, 5) + thin(255, 280, 230, 240, 4) + poly([(540, 320), (590, 330), (540, 340)], '#3a3a40')
    b += circ(300, 450, 14, '#f6c744')
    put('bee', b)
def anemone():
    b = rect(130, 480, 540, 70, '#7a7f88', 20) + rect(160, 440, 480, 60, '#9aa5b1', 20)
    b += rect(340, 300, 120, 150, '#e56b8f', 20)
    for k in range(13):
        a = -165 + k * 28; x = 400 + 200 * math.sin(math.radians(a)) * .75; y = 330 - 170 * abs(math.cos(math.radians(a))) * .9 - 20
        b += thin(400 + 40 * math.sin(math.radians(a)), 320, x, y, 22, INK) + thin(400 + 40 * math.sin(math.radians(a)), 320, x, y, 15, '#f28cb0')
        b += circ(x, y, 7, '#fff')
    b += el(400, 330, 70, 22, '#c84b73')
    put('anemone', b)
def lotus():
    b = f'<rect width="800" height="600" fill="#fff6e0"/>' + rect(40, 400, 720, 150, '#7ab6e0', 14)
    b += el(210, 420, 120, 30, '#4f9a3f') + el(620, 440, 110, 28, '#3f8a3b')
    b += line([(400, 410), (400, 300)], 8)
    for a, f in ((-70, '#f5a0b8'), (70, '#f5a0b8'), (-40, '#f27a9a'), (40, '#f27a9a'), (0, '#f9b8c8')):
        b += g(path('M0,0 C-45,-40 -40,-110 0,-150 C40,-110 45,-40 0,0Z', f), 400, 320, 1, a)
    b += el(400, 310, 55, 18, '#e9b824')
    put('lotus', b)
def fish():
    b = rect(40, 60, 720, 480, '#bfe3f2', 24)
    b += poly([(580, 300), (700, 220), (680, 300), (700, 380)], '#c9822b') + poly([(350, 160), (460, 110), (480, 190)], '#c9822b') + poly([(400, 400), (440, 470), (480, 395)], '#c9822b')
    b += el(400, 300, 220, 105, '#d9a24a')
    for r in range(4):
        for c in range(7): b += f'<path d="M{250+c*50+(r%2)*22},{250+r*32} q12,14 0,28" fill="none" stroke="#b97d22" stroke-width="3"/>'
    b += el(285, 300, 50, 22, '#e1b160', 0).replace('class="o"', 'class="o" opacity="0"')
    b += circ(235, 280, 17, '#fff') + dot(232, 280, 8) + f'<path d="M290,220 Q310,300 290,380" fill="none" stroke="{INK}" stroke-width="5"/>' + f'<path d="M200,320 Q220,330 240,320" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    put('fish', b)
def frog():
    b = rect(40, 440, 720, 100, '#7ab6e0', 14) + ellipse_lily()
    b += el(400, 350, 130, 85, '#5fae4a') + el(400, 420, 90, 30, '#cfe8a8')
    b += path('M300,400 Q240,460 210,500 L290,500 Q320,470 340,440Z', '#4f9a3f') + path('M500,400 Q560,460 590,500 L510,500 Q480,470 460,440Z', '#4f9a3f')
    b += circ(340, 270, 36, '#5fae4a') + circ(460, 270, 36, '#5fae4a') + circ(340, 268, 22, '#fff') + circ(460, 268, 22, '#fff') + dot(342, 268, 11) + dot(458, 268, 11)
    b += f'<path d="M345,350 Q400,390 455,350" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    put('frog', b)
def ellipse_lily(): return el(400, 500, 300, 40, '#4f9a3f')
def parakeet():
    b = thin(60, 480, 740, 480, 9, '#6b4a2b')
    b += poly([(360, 340), (260, 540), (310, 560), (410, 380)], '#3fae6a') + el(400, 330, 90, 130, '#5fcf7a', -8) + el(425, 340, 55, 90, '#c7f0a8', -8)
    b += el(375, 330, 45, 95, '#3fae6a', -12)
    b += circ(450, 180, 70, '#5fcf7a') + path('M495,170 Q560,170 550,230 Q520,215 500,215Z', '#e53d3d') + dot(465, 165, 11, '#fff') + dot(468, 165, 6)
    b += thin(420, 450, 420, 485, 6) + thin(375, 445, 375, 485, 6)
    b += f'<path d="M395,240 Q440,270 500,240" fill="none" stroke="#e9548a" stroke-width="7" stroke-linecap="round"/>'
    put('parakeet', b)
def peepal():
    b = ''
    b += line([(400, 560), (400, 470)], 8)
    b += path('M400,470 C250,450 220,300 330,200 C370,160 395,120 400,40 C410,120 430,160 470,200 C580,300 550,450 400,470Z', '#4fae4a')
    b += f'<path d="M400,470 L400,100 M400,400 L320,320 M400,400 L480,320 M400,320 L340,250 M400,320 L460,250" fill="none" stroke="#2f7a2f" stroke-width="5" stroke-linecap="round"/>'
    put('peepal', b)
def spider():
    b = thin(400, 0, 400, 150, 3)
    for sgn in (-1, 1):
        for k in range(4):
            y = 300 + (k - 1.5) * 30
            b += line([(400 + sgn * 40, y), (400 + sgn * 140, y - 80 + k * 10), (400 + sgn * 220, y + 80 + k * 30)], 6)
    b += el(400, 400, 70, 85, '#5a3a2a') + circ(400, 285, 42, '#5a3a2a') + dot(386, 275, 7, '#fff') + dot(414, 275, 7, '#fff')
    b += f'<path d="M400,350 L400,460" stroke="#e9b824" stroke-width="10" stroke-linecap="round"/>'
    put('spider', b)
def vulture():
    b = ground(520, '#d9c9a0')
    b += el(250, 450, 160, 50, '#f4efe2') + el(250, 460, 130, 20, '#d9d2c0') + thin(130, 480, 100, 520, 8) + thin(180, 490, 170, 520, 8) + thin(310, 480, 330, 520, 8) + thin(370, 470, 410, 520, 8)
    b += el(250, 440, 150, 45, '#f4efe2').replace('fill="#f4efe2"', 'fill="#f4efe2"')
    b += el(560, 380, 100, 90, '#5a4a3a') + poly([(480, 340), (360, 310), (390, 400), (500, 420)], '#3d3128')
    b += thin(560, 440, 560, 520, 12, '#8a6a4a') + thin(600, 440, 620, 520, 12, '#8a6a4a')
    b += thin(590, 300, 590, 230, 24, '#e5a0a0') + circ(590, 200, 34, '#e5a0a0') + path('M570,190 Q520,200 520,230 Q550,225 575,215Z', '#e9b824') + dot(590, 192, 7)
    b += el(570, 330, 40, 18, '#fff6e0', 0)
    put('vulture', b)
def termite():
    b = rect(130, 100, 540, 440, '#a8774a', 6)
    for y in range(120, 540, 40): b += thin(140, y, 660, y, 2, '#8a5e36')
    b += f'<path d="M170,480 Q300,420 400,460 Q520,500 640,420" fill="none" stroke="#5a3a2a" stroke-width="30" stroke-linecap="round" opacity=".5"/>'
    b += el(330, 270, 60, 34, '#f0d9a8') + circ(250, 270, 28, '#e9c46a') + el(410, 270, 40, 30, '#f0d9a8') + dot(240, 262, 5)
    for x in (310, 340, 380): b += thin(x, 295, x - 6, 335, 5)
    b += thin(235, 245, 205, 215, 4) + thin(260, 245, 270, 210, 4)
    put('termite', b)
def glassbottle():
    b = ground(520, '#6b4a2b') + f'<path d="M0,0" />'
    b += g(path('M-18,-170 L18,-170 L18,-110 Q55,-70 55,-10 L55,100 Q55,120 35,120 L-35,120 Q-55,120 -55,100 L-55,-10 Q-55,-70 -18,-110Z', '#7ec8a9') + f'<path d="M-35,-20 L-35,90" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>', 400, 380, 1.3, 70)
    for x in (170, 260, 600): b += poly([(x, 520), (x + 40, 450), (x + 80, 520)], '#4f9a3f')
    put('glassbottle', b)
def stycup():
    b = ground(520, '#f1dfa6')
    b += g(poly([(-90, -90), (90, -90), (65, 90), (-65, 90)], '#fff') + el(0, -90, 90, 18, '#f4f4f0') + f'<path d="M-80,-40 L70,-30" stroke="#d8d8d8" stroke-width="6"/>', 400, 400, 1.2, 65)
    b += f'<path d="M60,540 Q200,520 400,545 Q600,520 760,540" fill="none" stroke="#7ab6e0" stroke-width="8"/>'
    put('stycup', b)

# ---------- circuits / conductors
def cell_bulb():
    b = rect(130, 330, 220, 110, '#9aa5b1', 12) + rect(350, 360, 24, 50, '#7a838d', 4) + text(240, 400, 'CELL', 't')
    b += circ(580, 240, 100, '#ffe97a') + rect(545, 330, 70, 60, '#9aa5b1', 6)
    b += f'<path d="M580,330 L550,270 L580,230 L610,270 L580,330" fill="none" stroke="{INK}" stroke-width="4"/>'
    b += f'<polyline class="o n" points="374,385 580,385 580,420 430,500 240,500 130,500 90,500 90,385 130,385"/>'
    put('cell_bulb', b)
def steel_spoon():
    b = g(el(0, 0, 70, 105, '#d6dce2') + el(-12, -10, 28, 60, '#f1f4f6') + poly([(-14, 100), (14, 100), (22, 330), (-22, 330)], '#c3cad2'), 400, 140, 1, -20)
    put('steel_spoon', b)
def wood_spoon():
    b = g(el(0, 0, 70, 105, '#c58b4a') + poly([(-14, 100), (14, 100), (22, 330), (-22, 330)], '#b57a3a') + f'<path d="M-30,-20 Q0,-50 30,-20" fill="none" stroke="#8a5e36" stroke-width="3"/>', 400, 140, 1, -20)
    put('wood_spoon', b)
def foil():
    b = poly([(150, 400), (400, 240), (650, 400), (400, 520)], '#dfe5ea')
    b += poly([(150, 400), (400, 520), (400, 560), (150, 440)], '#aeb7c0') + poly([(400, 520), (650, 400), (650, 440), (400, 560)], '#c3cad2')
    b += rect(250, 120, 300, 130, '#e56b4a', 6) + text(400, 195, 'FOIL', 't')
    b += poly([(250, 250), (300, 220), (500, 220), (550, 250)], '#dfe5ea')
    put('foil', b)
def coin():
    b = circ(400, 300, 190, '#d9dce0') + circ(400, 300, 150, '#e8eaed').replace('class="o"', 'class="o" style="stroke-width:3"')
    b += text(400, 330, '5', 't').replace('class="t"', 'class="t" style="font-size:150px"') 
    b += star(400, 210, 28, '#9aa5b1', 6) if False else ''
    put('coin', b)
def seawater():
    b = path('M230,200 L570,200 L540,520 L260,520Z', '#8ecae6')
    b += el(400, 205, 170, 28, '#cfeaf6') + path('M230,200 Q400,150 570,200', 'none') + f'<path class="o n" d="M230,200 Q150,100 400,120 Q650,100 570,200" style="stroke-width:6"/>'
    for k in range(5): b += f'<path d="M{255+k*5},{300+k*40} q20,-14 40,0 q20,14 40,0 q20,-14 40,0 q20,14 40,0 q20,-14 40,0" fill="none" stroke="#fff" stroke-width="4"/>'
    b += text(400, 480, 'SEA', 't')
    put('seawater', b)
def bangle():
    b = ''
    for k, dx in enumerate((-30, 0, 30)):
        b += el(400 + dx, 320, 170, 190, 'none').replace('fill="none"', 'fill="none" stroke="#e9b824"').replace('stroke-width', 'data-x') if False else ''
    for dx in (-36, 0, 36):
        b += f'<ellipse cx="{400+dx}" cy="320" rx="150" ry="170" fill="none" stroke="{INK}" stroke-width="40"/><ellipse cx="{400+dx}" cy="320" rx="150" ry="170" fill="none" stroke="#e9b824" stroke-width="30"/>'
        b += f'<path d="M{250+dx},280 Q{255+dx},220 {300+dx},180" stroke="#fff3b0" stroke-width="8" fill="none" stroke-linecap="round"/>'
    put('bangle', b)
def plug():
    b = rect(250, 260, 300, 200, '#2b2b30', 24) + rect(320, 140, 36, 130, '#d9a441', 6) + rect(444, 140, 36, 130, '#d9a441', 6)
    b += rect(320, 140, 36, 130, '#d9a441', 6).replace('fill="#d9a441"', 'fill="#d9a441"')
    b += circ(400, 340, 22, '#55565f') + path('M350,460 L450,460 L450,560 L350,560Z', '#2b2b30')
    b += circ(338, 150, 5, '#fff3b0') if False else ''
    put('plug', b)
def nail():
    b = g(poly([(-8, -230), (8, -230), (8, 200), (0, 250), (-8, 200)], '#9aa5b1') + el(0, -240, 50, 14, '#b4bcc4') + f'<path d="M-3,-220 L-3,180" stroke="#dfe5ea" stroke-width="5"/>', 400, 300, 1, 60)
    put('nail', b)
def wirecoat():
    b = f'<polyline fill="none" stroke="{INK}" stroke-width="86" stroke-linecap="round" stroke-linejoin="round" points="130,420 330,420 470,200 680,200"/>'
    b += f'<polyline fill="none" stroke="#e56b4a" stroke-width="76" stroke-linecap="round" stroke-linejoin="round" points="130,420 330,420 470,200 680,200"/>'
    b += rect(80, 385, 120, 70, '#d7863a', 30) if False else ''
    b += f'<circle cx="700" cy="200" r="22" fill="#d7863a" stroke="{INK}" stroke-width="4"/>' 
    b += f'<circle cx="100" cy="420" r="22" fill="#d7863a" stroke="{INK}" stroke-width="4"/>'
    put('wirecoat', b)
def marble():
    b = circ(400, 300, 190, '#cfeaf6').replace('class="o"', 'class="o" opacity=".9"')
    b += f'<path d="M290,260 C340,150 480,180 450,300 C420,420 340,340 290,260Z" fill="#f2b134" stroke="{INK}" stroke-width="3"/><path d="M400,420 C470,380 520,340 480,260 C560,320 540,430 400,420Z" fill="#e56b6f"/>'
    b += f'<path d="M270,230 Q300,160 360,140" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    put('marble', b)
def towel():
    b = rect(180, 130, 440, 330, '#f4f4f0', 10) + rect(180, 130, 440, 60, '#4f86c6', 4) + rect(180, 410, 440, 50, '#4f86c6', 4)
    for x in range(200, 600, 20): b += thin(x, 460, x, 505, 3) + thin(x, 130, x, 95, 3)
    for y in range(220, 400, 40): b += thin(200, y, 600, y, 2, '#d8d8d0')
    put('towel', b)
def insulator():
    b = rect(380, 40, 40, 120, '#8a8f98', 4)
    for k in range(4): b += el(400, 190 + k * 70, 130 - k * 8, 34, '#c2602a' if False else '#e9e2d0')
    b = rect(370, 30, 60, 90, '#7a7f88', 4) + rect(100, 540, 600, 30, '#7a7f88', 4)
    for k in range(5): b += el(400, 160 + k * 70, 120 - k * 6, 36, '#f4efe2' if k % 2 == 0 else '#e0d9c8')
    b += rect(380, 500, 40, 50, '#7a7f88', 4) + thin(150, 40, 650, 40, 8)
    b += f'<path d="M40,60 Q400,100 760,60" fill="none" stroke="{INK}" stroke-width="7"/>'
    put('insulator', b)
def switch():
    b = rect(250, 110, 300, 380, '#f4f4f0', 24) + rect(300, 160, 200, 280, '#e0e0da', 16) + rect(350, 210, 100, 100, '#fff', 12) + rect(350, 310, 100, 90, '#d6d6d0', 12)
    b += circ(275, 135, 7, '#9aa5b1') + circ(525, 465, 7, '#9aa5b1')
    put('switch', b)
def wax():
    b = poly([(180, 440), (620, 440), (560, 330), (240, 330)], '#fff2c9') + poly([(180, 440), (620, 440), (620, 510), (180, 510)], '#f1dfa6')
    b += poly([(280, 330), (520, 330), (500, 250), (300, 250)], '#fff8e0') + f'<path d="M230,440 q30,40 20,70 M420,440 q-10,40 10,70" fill="none" stroke="{INK}" stroke-width="3" opacity=".3"/>'
    b += g(path('M0,0 q-50,-30 -80,-5 q-30,25 0,40 q40,25 80,-35Z', '#fff2c9'), 400, 200, 1, 0) if False else ''
    put('wax', b)
def branch():
    b = f'<path class="o n" d="M100,480 C250,400 400,420 560,270 L700,120" style="stroke-width:44"/><path d="M100,480 C250,400 400,420 560,270 L700,120" fill="none" stroke="#8a5e36" stroke-width="36" stroke-linecap="round"/>'
    b += f'<path class="o n" d="M420,395 L500,500" style="stroke-width:26"/><path d="M420,395 L500,500" fill="none" stroke="#8a5e36" stroke-width="18" stroke-linecap="round"/>'
    for x, y, a in ((600, 240, -40), (640, 160, 20), (540, 330, -70), (380, 420, 70), (510, 500, 100), (680, 200, 60)): b += leaf(x, y, 50, 22, a, '#4fae4a')
    put('branch', b)
def chip():
    b = rect(240, 190, 320, 220, '#2b2b30', 14)
    for k in range(6):
        x = 270 + k * 50; b += rect(x, 140, 22, 55, '#c3cad2', 3) + rect(x, 405, 22, 55, '#c3cad2', 3)
    for k in range(4):
        y = 215 + k * 48; b += rect(190, y, 55, 22, '#c3cad2', 3) + rect(555, y, 55, 22, '#c3cad2', 3)
    b += circ(275, 225, 8, '#55565f') + text(400, 320, 'Si', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#fff;stroke:#2b2b30"')
    put('chip', b)
def tapwater():
    b = glass(400, 150, 500, 280, 210, '#bfe3f2', .72)
    b += f'<path d="M290,200 L320,460" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
    b += rect(340, 40, 20, 50, '#9aa5b1', 4) + rect(340, 80, 90, 20, '#9aa5b1', 6) + f'<path d="M415,100 L415,140" stroke="#5aa6d8" stroke-width="10" stroke-linecap="round"/>'
    put('tapwater', b)

# ---------- static / materials
def wool():
    b = circ(400, 310, 180, '#e5c8a0')
    for k in range(7):
        b += f'<path d="M{240+k*14},{190+k*40} Q400,{250+k*30} {560-k*14},{190+k*40}" fill="none" stroke="#b98f60" stroke-width="5"/>'
    b += f'<path d="M560,420 Q650,470 640,540 Q560,570 480,540" class="o n" style="stroke:#e5c8a0;stroke-width:14"/>'
    put('wool', b)
def log():
    b = f'<path d="M180,230 L560,230 L560,430 L180,430Z" fill="#a8774a" stroke="{INK}" stroke-width="4"/>' + el(180, 330, 60, 100, '#d9a46a') + el(560, 330, 60, 100, '#a8774a')
    for r in (20, 45, 70): b += f'<ellipse cx="180" cy="330" rx="{r*.6}" ry="{r}" fill="none" stroke="#8a5e36" stroke-width="3"/>'
    for y in (270, 330, 390): b += thin(250, y, 520, y + 6, 3, '#8a5e36')
    put('log', b)
def balloon():
    b = f'<path class="o n" d="M400,470 Q380,520 410,560 Q430,590 400,600" />' + path('M400,80 C250,80 220,260 280,360 C330,430 400,450 400,450 C400,450 470,430 520,360 C580,260 550,80 400,80Z', '#e5484d')
    b += poly([(385, 462), (415, 462), (400, 440)], '#c0392b') + f'<path d="M300,170 Q320,130 370,115" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    put('balloon', b)
def ruler():
    b = g(rect(-340, -55, 680, 110, '#cfeaf6', 8) + ''.join(thin(-310 + k * 31, -55, -310 + k * 31, -55 + (35 if k % 5 == 0 else 20), 3) for k in range(21)) + text(0, 30, 'cm', 's'), 400, 300, 1, -15)
    put('ruler', b)
def pipe():
    b = rect(100, 250, 600, 120, '#cfd6dd', 20) + rect(100, 230, 40, 160, '#bfc7ce', 8) + rect(660, 230, 40, 160, '#bfc7ce', 8)
    b += f'<path d="M160,285 L640,285" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    b += rect(330, 230, 140, 160, '#9fb8d8', 10) if False else ''
    put('pipe', b)

# ---------- energy
def fan():
    b = rect(380, 20, 40, 190, '#8a8f98', 6) + circ(400, 330, 50, '#7a7f88')
    for a in (0, 120, 240):
        b += g(el(0, -110, 38, 100, '#c58b4a'), 400, 330, 1, a)
    b += circ(400, 330, 34, '#9aa5b1')
    put('fan', b)
def charger():
    b = rect(250, 120, 200, 200, '#f4f4f0', 22) + rect(300, 320, 40, 30, '#c3cad2', 4) + rect(360, 320, 40, 30, '#c3cad2', 4)
    b += f'<path d="M370,350 L370,420 Q370,480 440,480 L600,480" fill="none" stroke="{INK}" stroke-width="14"/><path d="M370,350 L370,420 Q370,480 440,480 L600,480" fill="none" stroke="#f4f4f0" stroke-width="7"/>'
    b += text(350, 230, '10 W', 't')
    b += rect(560, 430, 120, 100, '#2b2b30', 14) + rect(580, 445, 80, 70, '#4f86c6', 6)
    put('charger', b)
def tv():
    b = rect(120, 100, 560, 340, '#2b2b30', 14) + rect(145, 125, 510, 290, '#4f86c6', 6) + poly([(145, 360), (300, 240), (400, 330), (500, 200), (655, 360), (655, 415), (145, 415)], '#5fae4a')
    b += circ(560, 190, 30, '#ffe27a') + rect(330, 440, 140, 30, '#55565f', 4) + rect(260, 470, 280, 24, '#55565f', 6)
    put('tv', b)
def pump():
    b = rect(130, 330, 340, 170, '#2a73c0', 22) + circ(300, 330, 90, '#2a73c0') + rect(150, 495, 300, 24, '#55565f', 4)
    b += rect(470, 360, 180, 50, '#9aa5b1', 8) + rect(630, 300, 50, 110, '#9aa5b1', 8)
    b += thin(180, 340, 180, 480, 8, '#1a4f8a') + thin(220, 340, 220, 480, 8, '#1a4f8a') + circ(300, 330, 40, '#f4f4f0') + circ(300, 330, 14, '#9aa5b1')
    b += f'<path d="M655,300 L655,200 L560,200" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M655,300 L655,200 L560,200" fill="none" stroke="#7ab6e0" stroke-width="12" stroke-linecap="round"/>'
    for x in (530, 480): b += f'<path d="M{x},230 q-10,25 0,45" stroke="#5aa6d8" stroke-width="8" fill="none" stroke-linecap="round"/>'
    put('pump', b)
def laptop():
    b = rect(190, 120, 420, 270, '#55565f', 14) + rect(212, 142, 376, 226, '#4f86c6', 4) + poly([(120, 400), (680, 400), (720, 470), (80, 470)], '#9aa5b1')
    b += rect(340, 440, 120, 14, '#7a838d', 4) + star(400, 255, 40, '#ffe27a', 5)
    put('laptop', b)

# ---------- food chains
def paddy():
    b = ground(530, '#7ab6e0')
    b += rect(40, 480, 720, 60, '#a88060', 10)
    for x in (260, 400, 540):
        b += f'<path d="M{x},480 C{x-10},350 {x+30},250 {x+90},180" fill="none" stroke="#4f9a3f" stroke-width="14" stroke-linecap="round"/><path d="M{x},480 C{x+10},380 {x-30},260 {x-90},200" fill="none" stroke="#5fae4a" stroke-width="12" stroke-linecap="round"/>'
        b += f'<path d="M{x+90},180 q10,50 -10,90" fill="none" stroke="{INK}" stroke-width="5"/>'
        for k in range(5): b += el(x + 88 - k * 4, 180 + k * 14, 8, 14, '#e9c46a', 20)
    put('paddy', b)
def grasshopper():
    b = ground(520, '#b9d98a') + leaf(260, 500, 120, 24, -20)
    b += line([(250, 430), (240, 500)], 6) + line([(300, 440), (310, 500)], 6)
    b += poly([(500, 380), (580, 280), (630, 440), (560, 500), (520, 460)], '#7bbf4e') if False else ''
    b += line([(520, 420), (580, 300), (640, 460)], 14) + line([(520, 420), (580, 300), (640, 460)], 6, 'stroke="#5a9a3a"')
    b += el(380, 390, 140, 40, '#7bbf4e', -5) + el(310, 360, 90, 16, '#cfe8a8', -8) + el(250, 400, 70, 50, '#7bbf4e') + circ(190, 380, 38, '#7bbf4e') + dot(176, 370, 8) + dot(174, 370, 3, '#fff')
    b += line([(180, 345), (150, 280), (110, 250)], 4)
    b += line([(330, 420), (310, 520)], 6) + line([(380, 420), (400, 520)], 6)
    put('grasshopper', b)
def frog2(): pass
def algae():
    b = rect(40, 100, 720, 440, '#bfe3f2', 24)
    for x, y in ((180, 200), (360, 160), (560, 220), (260, 360), (470, 330), (620, 420), (150, 470)):
        b += circ(x, y, 34, '#4fae4a') + circ(x, y, 14, '#2f7a2f') + dot(x - 12, y - 10, 3, '#cfe8a8')
        b += circ(x + 55, y + 45, 22, '#6fc45a') + circ(x + 55, y + 45, 8, '#2f7a2f')
    put('algae', b)
def sardine():
    b = rect(40, 100, 720, 440, '#8ecae6', 24)
    b += poly([(600, 300), (700, 240), (690, 300), (700, 360)], '#8aa0b8') + poly([(340, 215), (390, 190), (420, 225)], '#5f7a96')
    b += el(380, 300, 230, 70, '#c3cfdc') + el(380, 250, 230, 22, '#4f6f90').replace('rx="230"', 'rx="215"') + el(360, 335, 180, 22, '#eef2f6')
    b += circ(225, 285, 14, '#fff') + dot(222, 285, 7) + f'<path d="M270,240 Q285,300 270,360" fill="none" stroke="{INK}" stroke-width="5"/>'
    put('sardine', b)
def seerfish():
    b = rect(40, 100, 720, 440, '#8ecae6', 24)
    b += poly([(610, 300), (730, 190), (700, 300), (730, 410)], '#6b7f92') + poly([(300, 190), (380, 150), (440, 200), (500, 160), (520, 205)], '#6b7f92')
    b += el(380, 300, 250, 85, '#a5b4c3') + el(380, 252, 250, 30, '#566b80').replace('rx="250"', 'rx="235"')
    for k in range(7): b += f'<path d="M{250+k*40},{275 + (k%2)*12} l14,28" stroke="#3f5368" stroke-width="5" stroke-linecap="round"/>'
    b += circ(190, 290, 15, '#fff') + dot(187, 290, 8) + f'<path d="M240,240 Q255,300 240,360" fill="none" stroke="{INK}" stroke-width="5"/>'
    put('seerfish', b)
def chital():
    b = ground(520, '#b9d98a')
    for x in (250, 300, 470, 520): b += rect(x - 9, 410, 18, 110, '#a8774a', 6)
    b += el(390, 370, 170, 70, '#c58b4a') + el(380, 420, 120, 22, '#fff6e0')
    for x, y in ((320, 340), (380, 320), (440, 345), (350, 380), (420, 380), (480, 380), (290, 370)): b += dot(x, y, 6, '#fff6e0')
    b += poly([(490, 330), (540, 220), (580, 235), (530, 355)], '#c58b4a') + el(580, 215, 50, 30, '#c58b4a', -15) + poly([(600, 205), (640, 215), (610, 235)], '#6b4a3a')
    b += dot(570, 205, 6) + el(535, 190, 12, 22, '#c58b4a', -20)
    b += f'<path d="M560,190 L550,120 M555,150 L520,115 M552,140 L590,100" class="o n" style="stroke-width:8"/>'
    put('chital', b)
def dungbeetle():
    b = ground(520, '#d9c9a0') + circ(480, 420, 90, '#6b4a2b')
    for x, y in ((450, 380), (500, 440), (470, 470)): b += dot(x, y, 6, '#8a6a4a')
    b += el(250, 440, 80, 56, '#2b2b30') + circ(170, 430, 30, '#2b2b30') + dot(160, 420, 5, '#fff')
    b += line([(240, 485), (310, 440), (350, 400)], 7) + line([(210, 485), (190, 540)], 6) + line([(270, 490), (280, 545)], 6)
    b += line([(180, 405), (150, 370)], 4)
    put('dungbeetle', b)
def tadpole():
    b = rect(40, 100, 720, 440, '#bfe3f2', 24)
    b += f'<path class="o n" d="M500,300 Q620,260 700,320 Q620,360 500,320" style="stroke-width:5"/>' + path('M500,290 Q620,240 710,310 Q620,370 500,330Z', '#4a5a3a')
    b += el(380, 310, 150, 100, '#4a5a3a') + circ(280, 270, 18, '#fff') + dot(278, 270, 8)
    b += f'<path d="M260,350 Q290,375 330,360" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    for x, y in ((150, 180), (200, 450), (600, 450)): b += circ(x, y, 10, '#e6f4fa')
    put('tadpole', b)
def heron():
    b = rect(40, 440, 720, 100, '#7ab6e0', 14)
    b += thin(400, 330, 380, 450, 10, '#e5a54a') + thin(440, 330, 450, 450, 10, '#e5a54a')
    b += el(430, 280, 110, 60, '#f4efe2', -10) + poly([(330, 290), (230, 250), (320, 330)], '#a8774a') + el(440, 270, 90, 36, '#e0d3b5', -10)
    b += f'<path class="o n" d="M510,240 C560,190 520,130 560,100" style="stroke-width:26"/><path d="M510,240 C560,190 520,130 560,100" fill="none" stroke="#f4efe2" stroke-width="18" stroke-linecap="round"/>'
    b += circ(570, 90, 28, '#f4efe2') + poly([(595, 80), (700, 100), (595, 110)], '#e9b824') + dot(574, 82, 6, '#fff') + dot(576, 82, 3)
    b += f'<path d="M545,70 Q510,60 490,90" fill="none" stroke="{INK}" stroke-width="5"/>'
    put('heron', b)
def crab():
    b = f'<rect width="800" height="600" fill="#26324f"/>' + poly([(60, 600), (200, 480), (330, 540), (480, 470), (640, 540), (760, 500), (760, 600)], '#3b3a4a')
    b += poly([(300, 600), (330, 440), (350, 600)], '#8a6a8a') + poly([(480, 600), (510, 400), (540, 600)], '#8a6a8a')
    for sgn in (-1, 1):
        for k in range(3): b += line([(400 + sgn * 70, 340 + k * 22), (400 + sgn * 150, 330 + k * 40), (400 + sgn * 170, 410 + k * 30)], 7)
    b += el(400, 320, 100, 70, '#f3efe6') + circ(400, 320, 3, '#f3efe6')
    for sgn in (-1, 1):
        b += line([(400 + sgn * 90, 290), (400 + sgn * 150, 230)], 10) + el(400 + sgn * 170, 205, 36, 28, '#f3efe6', sgn * 30) + poly([(400 + sgn * 190, 200), (400 + sgn * 215, 175), (400 + sgn * 205, 215)], '#f3efe6')
    b += dot(375, 275, 8, '#fff') + dot(425, 275, 8, '#fff')
    put('crab', b)
def aphid():
    b = f'<path class="o n" d="M400,590 L400,120" style="stroke-width:16"/><path d="M400,590 L400,120" fill="none" stroke="#5fae4a" stroke-width="10"/>' + leaf(300, 190, 90, 32, -25, '#4fae4a') + leaf(500, 260, 90, 32, 25, '#4fae4a')
    for x, y, a in ((385, 300, 0), (415, 360, 0), (385, 420, 0), (415, 250, 0)):
        b += el(x + (22 if x > 400 else -22), y, 22, 30, '#9be84f', 0) + dot(x + (22 if x > 400 else -22), y - 14, 3) + thin(x + (22 if x > 400 else -22), y + 20, x + (22 if x > 400 else -22) + (14 if x > 400 else -14), y + 40, 3)
    b = b.replace('', '')
    b += el(570, 360, 24, 32, '#9be84f') + circ(570, 330, 10, '#7bbf4e') + dot(574, 328, 3)
    put('aphid', b)
def ladybird():
    b = leaf(400, 500, 300, 60, 0, '#4fae4a') + ''
    b += circ(400, 250, 40, '#2b2b30')
    b += circ(400, 340, 130, '#e5484d') + thin(400, 210, 400, 470, 5)
    for x, y in ((345, 300), (455, 300), (350, 380), (450, 380), (400, 440)): b += dot(x, y, 20, '#2b2b30')
    b = b.replace('<circle class="o" cx="400" cy="250"', '<circle class="o" cx="400" cy="215"')
    b += dot(385, 205, 7, '#fff') + dot(415, 205, 7, '#fff') + thin(385, 185, 360, 150, 4) + thin(415, 185, 440, 150, 4)
    for sgn in (-1, 1):
        for k in range(3): b += thin(400 + sgn * 120, 300 + k * 40, 400 + sgn * 170, 320 + k * 50, 6)
    put('ladybird', b)

for _f in list(globals().values()):
    pass
CALL = [cotton, silk, sheep, bag, bottle, salt, sugar, rice, notebook,    water, katori, web, thermocol, shirt, oil, dna,  pan, ring,
        gate, candle, dam, compost, icetray, powder_glass, tea, glowstick, firefly, torch_bulb, tawa,
        crow, sparrows, neem, earthworm, tiger, mosquito, earth, tulsi, tulsi_row, banyan, mango, mushroom, mould, cow, bee, anemone, lotus, fish, frog, parakeet, peepal, spider,
         termite, glassbottle, stycup, cell_bulb, steel_spoon, wood_spoon,  coin, seawater, bangle, plug, nail, wirecoat, marble, towel, insulator, switch,  branch, chip, tapwater,
        wool, log, balloon, ruler, pipe, fan, charger, tv,  laptop, paddy, grasshopper, algae, sardine, seerfish, chital, dungbeetle, tadpole, heron, crab, aphid, ladybird]
for f in CALL: f()
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out))

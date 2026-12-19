"""Code-drawn pictures for the fronts of printable cards (air, insects, basic needs, acids and bases, bonds, changes).
python3 app/build/drawings_py/card_h340.py <out dir>   writes <slug>.svg; render with render_svg.js, then add with card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, curve, INK, leaf, egg_soil, caterpillar, pupa, cocoon, hopper

out, FRONT = {}, {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(slug, front, body): out[slug] = wrap(body); FRONT[slug] = front
def R(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def P(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def T(x, y, s): return text(x, y, s, 't')
def sun(x, y, r=45):
    return ''.join(thin([(x + math.cos(a) * (r + 12), y + math.sin(a) * (r + 12)), (x + math.cos(a) * (r + 40), y + math.sin(a) * (r + 40))], INK, 5) for a in [i * math.pi / 4 for i in range(8)]) + circ(x, y, r, YEL)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def table(y=470): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#e9d3a8"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def bubbles(pts, r=9): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r * s}" fill="#ffffff" fill-opacity=".8" stroke="{INK}" stroke-width="2.5"/>' for x, y, s in pts)
def glass(cx, by, h=280, wt=190, wb=140, liq=SKY, lv=.72, top_extra=''):
    w = lambda y: wb + (wt - wb) * (by - y) / h
    ly = by - h * lv
    body = poly([(cx - wt / 2, by - h), (cx + wt / 2, by - h), (cx + wb / 2, by), (cx - wb / 2, by)], '#eef8fc')
    body += poly([(cx - w(ly) / 2, ly), (cx + w(ly) / 2, ly), (cx + wb / 2, by), (cx - wb / 2, by)], liq)
    body += poly([(cx - wt / 2, by - h), (cx + wt / 2, by - h), (cx + wb / 2, by), (cx - wb / 2, by)], 'none')
    return body + thin([(cx - wt / 2 + 18, by - h + 25), (cx - wb / 2 + 14, by - 40)], '#ffffff', 7) + top_extra
def bowl(cx, cy, rx=150, ry=95, f='#d9e6f2', fill=None, ff='#fff'):
    b = f'<path class="o" d="M{cx-rx},{cy} A{rx},{ry} 0 0 0 {cx+rx},{cy} Z" fill="{f}"/>'
    if fill: b = el(cx, cy, rx, 24, ff) + b + el(cx, cy, rx, 24, fill)
    return b
def bowl_full(cx, cy, rx, ry, inner, f='#d9e6f2'):
    return f'<path class="o" d="M{cx-rx},{cy} A{rx},{ry} 0 0 0 {cx+rx},{cy} Z" fill="{f}"/>' + el(cx, cy, rx, 26, f) + el(cx, cy, rx - 12, 18, inner, 0, 'style="stroke-width:2.5"')
def bottle(cx, by, h=300, w=120, liq=SKY, cap=BLUE, lv=.7, neck=40):
    b = P(f'M{cx-neck/2},{by-h} L{cx-neck/2},{by-h+55} Q{cx-w/2},{by-h+90} {cx-w/2},{by-h+130} L{cx-w/2},{by-12} Q{cx-w/2},{by} {cx-w/2+12},{by} L{cx+w/2-12},{by} Q{cx+w/2},{by} {cx+w/2},{by-12} L{cx+w/2},{by-h+130} Q{cx+w/2},{by-h+90} {cx+neck/2},{by-h+55} L{cx+neck/2},{by-h} Z', '#eef8fc')
    ly = by - (h - 120) * lv
    b += P(f'M{cx-w/2},{ly} L{cx+w/2},{ly} L{cx+w/2},{by-12} Q{cx+w/2},{by} {cx+w/2-12},{by} L{cx-w/2+12},{by} Q{cx-w/2},{by} {cx-w/2},{by-12} Z', liq)
    return b + R(cx - neck / 2 - 6, by - h - 22, neck + 12, 30, cap, 6)

# ---------- AIR ----------
U = 'sci.air.air-around-us.L3'
sw = poly([(340, 130), (460, 130), (490, 160), (490, 470), (310, 470), (310, 160)], '#c8553d')
sw += poly([(310, 165), (190, 410), (245, 440), (330, 300)], '#c8553d') + poly([(490, 165), (610, 410), (555, 440), (470, 300)], '#c8553d')
sw += ''.join(thin([(x, y), (x + 8, y + 14), (x, y + 28)], '#8f2f20', 3) for x in range(335, 480, 22) for y in (330, 380, 430))
sw += R(310, 450, 180, 28, '#a8402a', 6) + el(400, 135, 55, 26, '#a8402a')
for k in range(6): sw += thin([(330 + k * 30, 452), (330 + k * 30, 476)], '#6e2a1c', 3)
put('sweater', 'A woollen sweater', sw)
def idli(cx, cy, s=1, holes=False):
    b = g(P('M-80,0 Q-80,-75 0,-75 Q80,-75 80,0 Q0,28 -80,0Z', '#fbf3e0') + el(0, 0, 80, 18, '#fbf3e0'), cx, cy, s)
    if holes: b += ''.join(dot(cx + dx * s, cy + dy * s, 4.5 * s) for dx, dy in ((-35, -25), (0, -40), (30, -22), (-10, -12), (45, -5), (-50, -5)))
    return b
plate = lambda cx, cy, r=250: el(cx, cy, r, r * .42, '#dfe7ee') + el(cx, cy, r * .78, r * .3, '#f6f9fb')
put('idli', 'A fluffy idli', plate(400, 400, 280) + idli(400, 380, 1.9, True) + ''.join(thin([(400 + dx, 280 + dy), (400 + dx, 290 + dy)], '#c9b88e', 2) for dx, dy in ()))
put('water_glass', 'A glass of water', glass(400, 520, 360, 240, 180, SKY, .8) + bubbles([(350, 300, 1.2), (440, 340, 1), (390, 410, 1.4), (445, 450, .8), (360, 480, .9), (420, 260, .8)]))
sp = el(0, -110, 60, 85, STEEL) + el(0, -118, 38, 60, '#e9edf2') + P('M-14,-30 L14,-30 L22,150 Q0,165 -22,150 Z', STEEL)
put('spoon', 'A steel spoon', table(430) + g(sp, 400, 330, 1.45, 35))
put('marble', 'A glass marble', circ(400, 300, 190, '#4aa3df') + P('M260,330 Q330,230 400,300 Q470,370 540,260', 'none', 12).replace('class="o"', 'class="o n"').replace('style="stroke-width:12"', 'style="stroke-width:12;stroke:#f6c744"') + P('M270,380 Q350,420 420,400', 'none', 10).replace('style="stroke-width:10"', 'style="stroke-width:10;stroke:#e8593b"').replace('class="o"', 'class="o n"') + el(330, 215, 55, 28, '#ffffff', -35, 'fill-opacity=".8" style="stroke-width:0"'))
brick = poly([(150, 260), (560, 260), (650, 190), (240, 190)], '#d9825b') + poly([(150, 260), (560, 260), (560, 440), (150, 440)], '#c4623d') + poly([(560, 260), (650, 190), (650, 370), (560, 440)], '#a84c2c')
brick += ''.join(dot(x, y, 5, '#7a3118') for x, y in ((260, 225), (400, 215), (520, 232), (330, 238))) + ''.join(el(x, y, 28, 14, '#a84c2c') for x, y in ((330, 350),)) + ''.join(dot(x, y, 5, '#7a3118') for x, y in ((230, 310), (300, 400), (420, 330), (480, 390)))
put('brick', 'A brick', brick)
pil = P('M170,170 Q400,120 630,170 Q665,300 630,430 Q400,490 170,430 Q135,300 170,170Z', '#f0f4ff')
pil += ''.join(thin(p, '#9aa8d0', 4) for p in ([(170, 170), (230, 215)], [(630, 170), (570, 215)], [(170, 430), (230, 385)], [(630, 430), (570, 385)], [(300, 300), (380, 260), (480, 320)], [(330, 370), (440, 350)]))
put('pillow', 'A pillow', pil)
tyre = circ(400, 300, 230, '#2b2d3a') + circ(400, 300, 170, '#f1f1f1') + circ(400, 300, 150, '#d6dbe3')
tyre += ''.join(thin([(400, 300), (400 + 150 * math.cos(a), 300 + 150 * math.sin(a))], '#7d8593', 3) for a in [i * math.pi / 12 for i in range(24)]) + circ(400, 300, 28, STEEL) + circ(400, 300, 10, '#7d8593')
tyre += R(398, 62, 14, 40, '#7d8593', 4) + ''.join(thin([(400 + 205 * math.cos(a), 300 + 205 * math.sin(a)), (400 + 228 * math.cos(a), 300 + 228 * math.sin(a))], '#555a6a', 6) for a in [i * math.pi / 14 for i in range(28)])
put('tyre', 'A cycle tyre', tyre)
def root(x, h, w=22): return R(x, 380 - h, w, h + 30, '#7a5230', 10)
mg = '<rect width="800" height="600" fill="#cfeaf6"/>' + R(60, 250, 90, 30, '#5fae4a', 14) + R(95, 280, 22, 150, '#7a5230', 6) + el(105, 250, 100, 55, '#5fae4a')
mg += ''.join(root(x, h) for x, h in ((230, 120), (290, 150), (350, 100), (410, 160), (470, 130), (530, 110), (590, 150), (650, 100))) 
mg += '<rect x="0" y="400" width="800" height="200" fill="#7bc4e6" fill-opacity=".85"/><line x1="0" y1="400" x2="800" y2="400" stroke="#1f2440" stroke-width="4"/><path d="M0,470 L800,470 L800,600 L0,600Z" fill="#8a6a45" stroke="#1f2440" stroke-width="4"/>'
mg += ''.join(thin([(x, 470), (x - 10, 520)], '#5a3d22', 7) for x in (260, 320, 380, 440, 500, 560, 620))
put('mangrove', 'A mangrove breathing root', mg)
put('balloon', 'A balloon', thin([(400, 470), (420, 520), (380, 560), (400, 590)], INK, 4) + el(400, 260, 150, 195, RED) + poly([(400, 450), (380, 480), (420, 480)], '#c3412a') + el(340, 190, 30, 55, '#ff9a86', 25, 'style="stroke-width:0"'))
chips = P('M220,130 Q250,100 280,130 Q310,100 340,130 Q370,100 400,130 Q430,100 460,130 Q490,100 520,130 Q550,100 580,130 Q610,200 590,300 Q620,400 580,470 Q550,500 520,470 Q490,500 460,470 Q430,500 400,470 Q370,500 340,470 Q310,500 280,470 Q250,500 220,470 Q190,400 210,300 Q180,200 220,130Z', '#f6c744')
chips += el(400, 300, 130, 90, RED) + text(400, 315, 'CHIPS', 't') + ''.join(circ(x, y, 24, '#f2b81e') for x, y in ((470, 205), (310, 205)))
put('chips_packet', 'A packet of chips', chips)
mt = poly([(150, 260), (560, 260), (650, 190), (240, 190)], '#dbe7f7') + poly([(150, 260), (560, 260), (560, 400), (150, 400)], '#7da7d9') + poly([(560, 260), (650, 190), (650, 330), (560, 400)], '#5a86bd')
mt += ''.join(dot(x, y, 6, '#4c6d9a') for x, y in ((290, 215), (400, 225), (510, 215), (350, 240), (460, 205))) + thin([(150, 310), (560, 310)], '#dbe7f7', 5) + thin([(560, 310), (650, 240)], '#dbe7f7', 5)
put('mattress', 'A mattress', mt)
put('coconut', 'A coconut, before you shake it', circ(400, 300, 230, '#6b4528') + circ(400, 300, 190, '#fdfaf0') + P('M210,300 A190,190 0 0 0 590,300 Z', '#bfe3f5') + thin([(210, 300), (590, 300)], INK, 4) + ''.join(thin([(400 + 205 * math.cos(a), 300 + 205 * math.sin(a)), (400 + 235 * math.cos(a) + 5, 300 + 235 * math.sin(a))], '#4a2e18', 4) for a in [i * math.pi / 10 for i in range(20)]) + text(400, 245, 'air', 's') + text(400, 380, 'water', 's'))
put('stone', 'A stone', poly([(190, 380), (230, 250), (340, 180), (480, 170), (590, 250), (620, 380), (520, 450), (300, 460)], '#8f9199') + poly([(340, 180), (480, 170), (440, 260), (350, 270)], '#b5b7bf') + thin([(440, 260), (470, 340), (440, 400)], INK, 4) + thin([(300, 330), (350, 380)], INK, 4))

# ---------- animals ----------
put('tadpole', 'Tadpole', '<rect width="800" height="600" fill="#bfe3f5"/>' + P('M200,300 Q290,250 380,280 Q470,330 640,260 Q540,330 470,350 Q350,380 200,300Z', '#3a3f3a') + el(300, 300, 100, 62, '#3a3f3a', -5) + circ(280, 275, 14, '#fff') + dot(278, 275, 6) + bubbles([(150, 180, 1), (130, 130, 1.4), (680, 450, 1.2), (700, 120, .9)]))
leech = ''.join(el(220 + i * 38 + (0), 330 + 40 * math.sin(i * .5), 36 - abs(i - 7) * 1.5 if i < 14 else 20, 30 - abs(i - 7) * 1.2, '#4a3a2a' if i % 2 else '#6b5238', 20 * math.cos(i * .5)) for i in range(14))
leech += circ(190, 335, 22, '#4a3a2a') + dot(184, 328, 4, '#fff') + thin([(215, 345), (240, 360)], INK, 3)
put('leech', 'Leech', '<rect width="800" height="600" fill="#cfeaf6"/>' + leaf(560, 450, 220, 60, -8) + g(leech, 0, 0, 1.05) + el(240, 335, 16, 14, '#4a3a2a'))

# ---------- insects ----------
def on_leaf(body, y=430): return leaf(400, y, 330, 90, 0) + body
def mothw(cx, cy, s, c='#f4efe0', ac='#e8dcc0'):
    b = el(cx - 70 * s, cy - 20 * s, 85 * s, 50 * s, c, -20) + el(cx + 70 * s, cy - 20 * s, 85 * s, 50 * s, c, 20) + el(cx - 45 * s, cy + 45 * s, 55 * s, 35 * s, c, 25) + el(cx + 45 * s, cy + 45 * s, 55 * s, 35 * s, c, -25)
    b += el(cx, cy + 10 * s, 20 * s, 70 * s, ac) + circ(cx, cy - 62 * s, 16 * s, ac)
    for sg in (-1, 1):
        b += line([(cx + sg * 6 * s, cy - 74 * s), (cx + sg * 40 * s, cy - 135 * s)], 4)
        for k in range(6): b += line([(cx + sg * (8 + k * 6) * s, cy - (80 + k * 9) * s), (cx + sg * (22 + k * 6) * s, cy - (74 + k * 9) * s)], 2.5)
    return b
put('silk_egg', 'Silk moth: egg', leaf(400, 330, 330, 190, -5, '#6ab04a') + ''.join(el(300 + (i * 53) % 200 + (i % 2) * 20, 270 + (i * 37) % 120, 12, 9, '#f7e9a8', i * 25) for i in range(14)))
put('silk_worm', 'Silk moth: silkworm', on_leaf(g(caterpillar(0, 0, 1, '#f4efe0', '#e8dcc0'), 380, 300, 2.1)) + ''.join(el(150 + i * 18, 400 + (i % 2) * 8, 12, 9, '#4a8a3a') for i in range(0)))
put('silk_cocoon', 'Silk moth: pupa in a cocoon', thin([(400, 0), (400, 130)], INK, 3) + el(400, 320, 140, 195, '#fffdf5', 15) + ''.join(P(f'M{290+k*5},{200+k*50} Q400,{240+k*50} {510-k*5},{200+k*50}', 'none', 3).replace('class="o"', 'class="o n" opacity=".4"') for k in range(4)))
put('silk_moth', 'Silk moth: adult moth', mothw(400, 310, 1.8))
def eggs_up(cx, cy, n=6, f='#f6c744'):
    return ''.join(el(cx + (i - n / 2) * 24, cy + (i % 2) * 8, 11, 26, f) for i in range(n))
aphid = lambda x, y, s=1: el(x, y, 20 * s, 14 * s, '#8fd35a') + circ(x + 18 * s, y - 2 * s, 8 * s, '#8fd35a') + ''.join(line([(x + k * 9 * s, y + 10 * s), (x + k * 11 * s, y + 24 * s)], 2.5) for k in (-1, 0, 1))
put('lady_egg', 'Ladybird: egg', on_leaf(eggs_up(400, 345, 7) + aphid(190, 420, 1.3) + aphid(600, 400, 1.3) + aphid(250, 470, 1.1) + aphid(560, 470, 1.1)))
def larva(cx, cy, s=1):
    b = ''
    for i in range(7): b += el(cx - 60 * s + i * 22 * s, cy, (22 - abs(i - 2) * 2.2) * s, (17 - i * .8) * s, '#3b3f4a') + dot(cx - 60 * s + i * 22 * s, cy - 6 * s, 4 * s, ORG)
    for i in range(3): b += line([(cx - 55 * s + i * 22 * s, cy + 12 * s), (cx - 60 * s + i * 22 * s, cy + 32 * s)], 4)
    return b + circ(cx - 85 * s, cy - 2 * s, 14 * s, '#2a2d36')
put('lady_larva', 'Ladybird: larva', on_leaf(g(larva(0, 0), 400, 290, 2.4) + aphid(200, 450, 1.2)))
lp = el(400, 330, 90, 130, '#e8743b', 8)
lp += ''.join(dot(400 + dx, 330 + dy, 14, INK) for dx, dy in ((-30, -50), (35, -30), (-35, 20), (30, 50), (0, 85)))
put('lady_pupa', 'Ladybird: pupa', leaf(400, 300, 330, 200, 0, '#6ab04a') + lp)
def ladybird(cx, cy, s=1):
    b = ''.join(line([(cx + sg * 60 * s, cy + k * 45 * s), (cx + sg * 115 * s, cy + (k * 60 + 15) * s)], 5) for sg in (-1, 1) for k in (-1, 0, 1))
    b += circ(cx, cy - 105 * s, 38 * s, INK) + el(cx, cy + 10 * s, 105 * s, 118 * s, '#e03b2f') + line([(cx, cy - 105 * s), (cx, cy + 128 * s)], 5)
    b += ''.join(dot(cx + dx * s, cy + dy * s, 17 * s) for dx, dy in ((-55, -25), (55, -25), (-60, 40), (60, 40), (-30, 85), (30, 85)))
    return b + el(cx - 15 * s, cy - 118 * s, 9 * s, 12 * s, '#fff', 0, 'style="stroke-width:0"') + el(cx + 15 * s, cy - 118 * s, 9 * s, 12 * s, '#fff', 0, 'style="stroke-width:0"')
put('lady_adult', 'Ladybird: adult', leaf(400, 300, 330, 200, 0, '#6ab04a') + ladybird(400, 330, 1.35))
water = lambda y=330: f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="#8fd0ee"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
put('mosq_egg', 'Mosquito: egg', '<rect width="800" height="600" fill="#e9f6fb"/>' + water(300) + ''.join(el(250 + (i * 31) % 300 + (i // 8) * 6, 300 + (i // 8) * 18 - 2, 8, 22, '#3b3f4a', 90) if False else el(260 + (i % 9) * 32, 300 + (i // 9) * 20, 10, 24, '#3b3f4a', 0) for i in range(18)) + text(400, 480, 'on still water', 's'))
wr = ''.join(circ(0, -70 + i * 17, 13 - abs(i - 3) * .6 if i > 3 else 18, '#7a6a55') for i in range(10)) + circ(0, 105, 26, '#5a4a38') + P('M-6,-80 L-6,-200 L6,-200 L6,-80Z', '#7a6a55') + dot(-10, 105, 4, '#fff') + ''.join(thin([(sg * 14, 110), (sg * 40, 135)], INK, 3) for sg in (-1, 1))
put('mosq_wriggler', 'Mosquito: wriggler', '<rect width="800" height="600" fill="#e9f6fb"/>' + water(180) + g(wr, 400, 330, 1.2, 10) + text(600, 130, 'air', 's') + thin([(560, 140), (420, 175)], INK, 2))
pp = P('M-40,-60 Q-90,-20 -60,50 Q-30,110 40,100 Q80,95 90,50', 'none', 36).replace('class="o"', 'class="o n"').replace('style="stroke-width:36"', 'style="stroke-width:38;stroke:#1f2440"')
mp = P('M-30,-60 Q-80,-20 -55,45 Q-30,105 40,95 Q75,90 85,50', 'none').replace('class="o"', 'class="o n"') 
pupa_m = el(-20, -10, 62, 70, '#8a6f56') + P('M25,35 Q70,75 105,60 Q120,50 115,35 Q85,55 50,20Z', '#8a6f56') + dot(-30, -30, 8, INK) + ''.join(P(f'M{x},-70 L{x-6},-110 L{x+14},-110 Z', '#b09878') for x in (-35, 5))
put('mosq_pupa', 'Mosquito: pupa', '<rect width="800" height="600" fill="#8fd0ee"/>' + '<rect width="800" height="150" fill="#e9f6fb"/><line x1="0" y1="150" x2="800" y2="150" stroke="#1f2440" stroke-width="4"/>' + g(pupa_m, 400, 340, 2.2))
def mosq(cx, cy, s=1):
    b = ''.join(line([(cx + 10 * s, cy + 8 * s), (cx + sg * 50 * s + 10 * s, cy + 70 * s), (cx + sg * 110 * s, cy + 130 * s + k * 18 * s)], 4) for sg in (-1, 1) for k in (-1, 1)) if False else ''
    for k in range(3):
        b += line([(cx - 20 * s + k * 22 * s, cy + 15 * s), (cx - 70 * s + k * 40 * s, cy + 75 * s), (cx - 90 * s + k * 70 * s, cy + 140 * s)], 4)
    b += el(cx - 30 * s, cy - 55 * s, 22 * s, 75 * s, '#e9f1f8', -50) + el(cx + 15 * s, cy - 70 * s, 22 * s, 75 * s, '#e9f1f8', -80)
    b += el(cx + 20 * s, cy, 85 * s, 22 * s, '#5a4a40', 12) + el(cx - 50 * s, cy - 10 * s, 36 * s, 26 * s, '#6b5a50') + circ(cx + 120 * s, cy + 25 * s, 18 * s, '#5a4a40')
    b += line([(cx + 135 * s, cy + 30 * s), (cx + 200 * s, cy + 55 * s)], 3) + line([(cx + 122 * s, cy + 10 * s), (cx + 150 * s, cy - 30 * s)], 3)
    return b + ''.join(thin([(cx - 10 * s + k * 15 * s, cy + 10 * s), (cx - 10 * s + k * 15 * s, cy + 22 * s)], '#fff', 3) for k in range(5))
put('mosq_adult', 'Mosquito: adult', g(mosq(0, 0, 1.25), 330, 280, 1))
def dung_ball(cx, cy, r, cut=True):
    b = circ(cx, cy, r, '#6b4a2a') + ''.join(dot(cx + math.cos(k) * r * .7, cy + math.sin(k) * r * .7, 7, '#52371e') for k in range(0, 7))
    return b
def cutball(inner):
    return circ(400, 310, 215, '#6b4a2a') + circ(400, 310, 100, '#c9a574') + inner + ''.join(dot(400 + math.cos(k * 1.1) * 165, 310 + math.sin(k * 1.1) * 165, 8, '#52371e') for k in range(6))
put('dung_egg', 'Dung beetle: egg', cutball(el(400, 310, 20, 30, '#fff1c9', 20)))
grub = P('M330,260 Q300,340 380,390 Q470,420 490,330 Q490,280 440,270', 'none').replace('class="o"', 'class="o n"').replace('<path class="o n"', '<path class="o n" style="stroke-width:56;stroke:#1f2440"') 
grub = ''.join(circ(400 + 70 * math.cos(a), 320 + 70 * math.sin(a), 30 - i, '#f1e3c2') for i, a in enumerate([2.6 + i * .55 for i in range(9)])) + circ(442, 252, 24, '#d9a96a') + dot(448, 250, 5)
put('dung_grub', 'Dung beetle: grub', cutball(grub))
put('dung_pupa', 'Dung beetle: pupa', cutball(g(pupa(0, 0, 1.1).replace('#8b5a2b', '#e0c8a0'), 400, 310, 1, 20)))
db = el(0, 0, 105, 62, '#2a2d36') + el(-95, -5, 38, 35, '#2a2d36') + P('M-125,-20 L-150,-45 L-125,-40Z', '#2a2d36') + thin([(-20, -40), (80, -10)], '#4a4f60', 3) + dot(-105, -12, 5, '#fff')
db += thin([(70, 40), (125, 70), (140, 20)], INK, 8) + thin([(30, 45), (70, 95), (110, 95)], INK, 6) + thin([(-50, 45), (-40, 90), (-10, 100)], INK, 6)
put('dung_adult', 'Dung beetle: adult', table(450) + dung_ball(560, 340, 115) + g(db, 280, 360, 1.15) + '')
hp = lambda a: g(hopper(a), 400, 300, 2.3)
put('hopper_egg', 'Grasshopper: egg', f'<path class="o" d="M0,330 L800,330 L800,600 L0,600Z" fill="#a9794a"/>' + R(250, 380, 300, 70, '#d9c08a', 35) + ''.join(el(290 + i * 38, 415 + (i % 2) * 8, 13, 24, '#fff1c9', 80) for i in range(7)) + ''.join(dot(x, y, 6, '#7a5230') for x, y in ((120, 450), (680, 400), (150, 540), (640, 520), (400, 520))) + leaf(400, 200, 4, 0) if False else f'<path class="o" d="M0,330 L800,330 L800,600 L0,600Z" fill="#a9794a"/>' + R(240, 380, 320, 80, '#d9c08a', 40) + ''.join(el(285 + i * 38, 420 + (i % 2) * 10, 24, 12, '#fff1c9', 20) for i in range(7)) + ''.join(dot(x, y, 6, '#7a5230') for x, y in ((120, 450), (680, 400), (150, 540), (640, 520), (400, 540))))
put('hopper_nymph', 'Grasshopper: nymph', leaf(400, 520, 330, 70, 0) + hp('buds'))
put('hopper_adult', 'Grasshopper: adult', leaf(400, 520, 330, 70, 0) + hp('full'))
put('dragon_egg', 'Dragonfly: egg', '<rect width="800" height="600" fill="#8fd0ee"/><rect width="800" height="130" fill="#e9f6fb"/><line x1="0" y1="130" x2="800" y2="130" stroke="#1f2440" stroke-width="4"/>' + R(380, 130, 24, 470, '#5fae4a', 8) + leaf(280, 330, 100, 30, 15) + leaf(520, 280, 100, 30, -15) + ''.join(circ(430 + (i % 3) * 22, 440 + (i // 3) * 22, 11, '#f7e9a8') for i in range(9)))
def nymph(cx, cy, s=1):
    b = ''.join(line([(cx + k * 30 * s, cy + 10 * s), (cx + k * 45 * s - 25 * s, cy + 60 * s), (cx + k * 60 * s - 55 * s, cy + 72 * s)], 6) for k in (-1, 0, 1))
    b += ''.join(line([(cx + k * 30 * s, cy - 10 * s), (cx + k * 45 * s - 25 * s, cy - 60 * s), (cx + k * 60 * s - 55 * s, cy - 72 * s)], 6) for k in (-1, 0, 1))
    b += el(cx + 40 * s, cy, 110 * s, 34 * s, '#7a6a3a') + el(cx - 30 * s, cy - 6 * s, 40 * s, 30 * s, '#8a7a45', 0) + circ(cx - 85 * s, cy, 26 * s, '#6b5a30')
    b += circ(cx - 95 * s, cy - 14 * s, 11 * s, '#f6c744') + circ(cx - 95 * s, cy + 14 * s, 11 * s, '#f6c744') + el(cx - 10 * s, cy - 24 * s, 28 * s, 8 * s, '#a89860', -15)
    return b + ''.join(thin([(cx + (60 + k * 20) * s, cy - 12 * s), (cx + (60 + k * 20) * s, cy + 12 * s)], INK, 2.5) for k in range(3))
put('dragon_nymph', 'Dragonfly: nymph', '<rect width="800" height="600" fill="#8fd0ee"/>' + bubbles([(150, 130, 1.3), (180, 80, 1), (650, 160, 1.2), (690, 100, .8), (600, 500, 1)]) + R(80, 500, 640, 100, '#8a6a45', 6) + g(nymph(0, 0, 1.5), 370, 360, 1))
def dragonfly(cx, cy, s=1, rot=0):
    b = ''.join(el(cx + k * 8 * s, cy - 60 * s, 110 * s, 22 * s, '#d9ecf5', 0 + k * 8) if False else '' for k in (-1, 1))
    for sg in (-1, 1):
        b += el(cx + sg * 100 * s, cy - 8 * s, 110 * s, 24 * s, '#dff0f8', sg * -12) + el(cx + sg * 90 * s, cy + 24 * s, 95 * s, 22 * s, '#dff0f8', sg * 12)
    b += el(cx, cy + 90 * s, 14 * s, 150 * s, '#2a7fb8') + ''.join(thin([(cx - 14 * s, cy + (20 + i * 28) * s), (cx + 14 * s, cy + (20 + i * 28) * s)], INK, 3) for i in range(5))
    b += el(cx, cy - 12 * s, 24 * s, 32 * s, '#1f6a9a') + circ(cx, cy - 55 * s, 30 * s, '#2a7fb8') + circ(cx - 24 * s, cy - 58 * s, 16 * s, '#6bd0a0') + circ(cx + 24 * s, cy - 58 * s, 16 * s, '#6bd0a0')
    return b
put('dragon_adult', 'Dragonfly: adult', '<rect width="800" height="600" fill="#e9f6fb"/>' + R(388, 150, 24, 450, '#5fae4a', 8) + g(dragonfly(0, 0, 1.25), 400, 190, 1, 0) + '')
def cock(cx, cy, s=1, body='#7a4a2a', wings=True, pale=False):
    b = ''.join(line([(cx + k * 35 * s, cy + sg * 20 * s), (cx + k * 60 * s - 30 * s, cy + sg * 85 * s), (cx + k * 85 * s - 70 * s, cy + sg * 110 * s)], 6) for k in (-1, 0, 1) for sg in (-1, 1))
    b += ''.join(P(f'M{cx-135*s},{cy-sg*10*s} Q{cx-220*s},{cy-sg*70*s} {cx-250*s},{cy-sg*50*s}', 'none').replace('class="o"', 'class="o n"') for sg in (-1, 1))
    b += el(cx + 30 * s, cy, 115 * s, 58 * s, body) + el(cx - 70 * s, cy, 45 * s, 42 * s, '#a8723e' if not pale else '#d9b88a') + el(cx - 125 * s, cy, 24 * s, 20 * s, body)
    if wings: b += el(cx + 50 * s, cy - 4 * s, 105 * s, 44 * s, '#9a6a3e') + thin([(cx - 40 * s, cy - 4 * s), (cx + 140 * s, cy - 4 * s)], INK, 2.5)
    return b + dot(cx - 135 * s, cy - 6 * s, 4 * s)
put('roach_case', 'Cockroach: egg case', '<rect width="800" height="600" fill="#fff6e0"/>' + P('M220,400 Q200,250 330,200 Q500,150 590,260 Q640,360 520,430 Q380,490 220,400Z', '#7a4a2a') + ''.join(thin([(280 + i * 40, 215 + abs(i - 3) * 10 + 30), (270 + i * 45 + 20, 420 - abs(i - 3) * 8)], '#4a2a14', 3) for i in range(0, 7)) + thin([(235, 360), (560, 300)], '#4a2a14', 4))
put('roach_nymph', 'Cockroach: nymph', g(cock(0, 0, 1, '#b08a5a', False, True), 430, 300, 1.55))
put('roach_adult', 'Cockroach: adult', g(cock(0, 0, 1), 430, 300, 1.55))
def cricket(cx, cy, s=1, wings=True):
    b = ''.join(P(f'M{cx-120*s},{cy-25*s} Q{cx-220*s},{cy-120*s} {cx-300*s},{cy-60*s}', 'none').replace('class="o"', 'class="o n"') for _ in (0,)) + ''.join(P(f'M{cx-120*s},{cy-15*s} Q{cx-230*s},{cy-60*s} {cx-300*s},{cy-130*s}', 'none').replace('class="o"', 'class="o n"') for _ in (0,))
    b += line([(cx + 30 * s, cy + 30 * s), (cx + 100 * s, cy - 30 * s), (cx + 150 * s, cy + 90 * s)], 12) + line([(cx - 30 * s, cy + 35 * s), (cx - 50 * s, cy + 85 * s), (cx - 60 * s, cy + 100 * s)], 6) + line([(cx - 70 * s, cy + 30 * s), (cx - 110 * s, cy + 80 * s)], 6)
    b += el(cx + 20 * s, cy, 120 * s, 52 * s, '#3b2a1a') + circ(cx - 95 * s, cy - 8 * s, 40 * s, '#4a3626') + dot(cx - 112 * s, cy - 18 * s, 6 * s, '#fff')
    if wings: b += el(cx + 40 * s, cy - 6 * s, 105 * s, 38 * s, '#5a4430') + thin([(cx - 50 * s, cy - 6 * s), (cx + 140 * s, cy - 6 * s)], '#2a1c10', 2.5)
    else: b += el(cx + 10 * s, cy - 28 * s, 24 * s, 12 * s, '#7a6444')
    return b + line([(cx + 130 * s, cy + 10 * s), (cx + 190 * s, cy + 5 * s)], 4) + line([(cx + 130 * s, cy + 20 * s), (cx + 185 * s, cy + 40 * s)], 4)
put('cricket_egg', 'Cricket: egg', '<rect width="800" height="600" fill="#fff6e0"/>' + R(120, 150, 560, 300, '#5fae4a', 40) + R(150, 195, 500, 210, '#cfe8a8', 28) + ''.join(el(210 + i * 62, 300 + (i % 2) * 28 - 14, 12, 38, '#f7e9a8', 15 + i * 3) for i in range(7)))
put('cricket_nymph', 'Cricket: nymph', g(cricket(0, 0, 1, False), 450, 330, 1.2))
put('cricket_adult', 'Cricket: adult', g(cricket(0, 0, 1, True), 450, 330, 1.2))
curry = ''.join(leaf(400 + dx, 300 + dy, 140, 55, r, '#4a9a3a') for dx, dy, r in ((-60, -120, -30), (60, 100, 30), (-50, 120, 20), (110, -110, 25)))
put('caterpillar_curry', 'A caterpillar eats holes in a curry-leaf plant.', '<rect width="800" height="600" fill="#e9f6fb"/>' + thin([(400, 600), (400, 120)], '#7a5230', 14) + curry + ''.join(circ(x, y, 18, '#e9f6fb') for x, y in ((510, 150), (330, 450), (590, 250))) + g(caterpillar(0, 0, 1, '#6fbf4a', '#e8743b'), 400, 300, 1.4, -15))
door = R(180, 60, 440, 520, '#a9794a', 6) + R(220, 100, 360, 440, '#c4935e', 4) + ''.join(thin([(250 + i * 30, 105), (250 + i * 30, 535)], '#8a5f30', 2) for i in range(11))
door += ''.join(P(f'M{x},{y} q18,-16 36,0 q18,16 0,30 q-18,16 -36,0 q-18,-14 0,-30Z', '#3b2a1a') for x, y in ((250, 180), (380, 320), (460, 160), (300, 440)))
def termite(x, y, s=1): return el(x, y, 20 * s, 11 * s, '#f1e3c2') + circ(x - 22 * s, y, 9 * s, '#d9b88a') + ''.join(thin([(x + k * 8 * s, y + 8 * s), (x + k * 10 * s - 5, y + 22 * s)], INK, 2) for k in (-1, 0, 1))
put('termites_door', 'Termites chew the wooden frame of a door.', door + termite(540, 250, 2) + termite(300, 330, 2) + termite(500, 440, 2) + termite(340, 240, 1.5))
wasp = ''.join(el(cx, 0, 30, 20, '#dff0f8', rot) for cx, rot in ())
wsp = el(-36, -50, 16, 52, '#dff0f8', -30) + el(10, -52, 16, 52, '#dff0f8', 20) + el(0, 0, 70, 38, YEL) + ''.join(P(f'M{x},-30 Q{x+10},0 {x},30', 'none', 14).replace('class="o"', 'class="o n"').replace('stroke-width:14', 'stroke-width:14;stroke:#1f2440') for x in (-25, 15)) + el(-75, 0, 28, 26, YEL) + dot(-85, -6, 5) + P('M70,0 L110,6 L70,12Z', INK) + thin([(-92, -22), (-115, -50)], INK, 3)
put('wasp_picnic', 'A wasp hovers over a picnic.', '<rect width="800" height="600" fill="#e9f6fb"/>' + poly([(60, 560), (740, 560), (700, 400), (100, 400)], '#e8593b') + ''.join(poly([(100 + i * 85, 400), (160 + i * 85, 400), (150 + i * 85, 560), (80 + i * 85, 560)], '#fff') for i in range(1, 8, 2)) + el(400, 470, 150, 40, '#dfe7ee') + el(340, 450, 50, 28, '#e8c07a') + circ(450, 450, 28, RED) + circ(490, 460, 22, ORG) + g(wsp, 400, 200, 1.7, -8))

# ---------- basic needs ----------
put('water_bottle', 'Bottle of drinking water', bottle(400, 560, 480, 190, SKY, BLUE, .75, 70) + R(215, 270, 170, 0, '#fff', 0).replace('width="170"', 'width="0"') + R(305, 330, 190, 110, '#fff', 8) + text(400, 395, 'WATER', 't'))
can = R(240, 170, 320, 380, '#7cc4ee', 28) + R(290, 110, 220, 70, '#4a8fc4', 20) + R(350, 70, 100, 50, '#2f6fa0', 10) + P('M560,260 Q650,260 650,340 Q650,420 560,420', 'none', 20) + el(400, 360, 110, 80, '#fff') + text(400, 372, '20 L', 't')
put('water_can', 'Big can of drinking water', can)
def rice_bowl(cx, cy, mound, f, bf):
    return bowl_full(cx, cy, 160, 110, mound, bf) + el(cx, cy - 12, 120, 40, f) + ''.join(el(cx + dx, cy - 18 + dy, 12, 5, '#fff', 20) if f == '#fff' else dot(cx + dx, cy - 18 + dy, 3, '#c9a24a') for dx, dy in ((-50, 0), (0, 5), (50, -2), (-20, 12), (30, 14)))
put('rice_dal', 'Rice and dal', table(500) + bowl_full(240, 360, 170, 120, '#fffdf5') + el(240, 340, 130, 44, '#fffdf5', 0, 'style="stroke-width:3"') + ''.join(el(240 + dx, 335 + dy, 16, 6, '#e8e0cc', 20) for dx, dy in ((-60, 0), (0, 8), (55, 0), (-25, -12), (25, -12))) + bowl_full(560, 360, 170, 120, '#f2b81e') + ''.join(circ(520 + (i * 37) % 90, 345 + (i * 23) % 30, 5, '#d9951a') for i in range(8)))
banana = lambda f='#f6d84a': P('M-150,0 Q-120,120 40,110 Q120,100 170,20 Q120,70 30,60 Q-80,50 -110,-30Z', f)
put('banana_nuts', 'Bananas and groundnuts', table(470) + g(banana(), 330, 290, 1.5, -10) + g(banana(), 360, 330, 1.5, -20) + ''.join(el(520 + (i * 41) % 150, 440 + (i * 17) % 50 + (i % 3) * 8, 26, 18, '#d9b074', 20 * i) + thin([(520 + (i * 41) % 150, 440 + (i * 17) % 50 + (i % 3) * 8 - 10), (520 + (i * 41) % 150, 440 + (i * 17) % 50 + (i % 3) * 8 + 10)], '#a07840', 2) for i in range(7)))
put('idli_chutney', 'Idli and chutney', plate(400, 400, 330) + idli(300, 400, 1.2) + idli(420, 360, 1.2) + idli(480, 430, 1.2) + bowl_full(640, 300, 90, 60, '#6ab04a', '#fff'))
shirt = poly([(330, 130), (470, 130), (500, 150), (500, 480), (300, 480), (300, 150)], '#ffffff') + poly([(300, 150), (180, 330), (235, 360), (310, 250)], '#ffffff') + poly([(500, 150), (620, 330), (565, 360), (490, 250)], '#ffffff')
shirt += poly([(330, 130), (400, 215), (470, 130), (440, 120), (400, 160), (360, 120)], '#dfe7ee') + thin([(400, 215), (400, 470)], INK, 3) + ''.join(dot(415, y, 6, '#4aa3df') for y in (260, 330, 400)) + R(430, 270, 55, 60, '#dce8f5', 4)
put('cotton_shirt', 'Cotton shirt', shirt)
put('shawl', 'Woollen shawl', poly([(180, 170), (620, 140), (650, 400), (160, 430)], '#7b4fa0') + ''.join(poly([(180 + k * 40, 170 - k * 2 + 10), (200 + k * 40, 160 - k * 2 + 10), (200 + k * 40, 210)], '#f6c744') if False else '' for k in range(0)) + ''.join(thin([(172 + i * 30, 425 - i * 0.2 + 4), (170 + i * 30, 475)], '#7b4fa0', 6) for i in range(0, 16)) + ''.join(poly([(170, 220 + i * 70), (645 - 0, 205 + i * 70 + 4), (648, 235 + i * 70 + 4), (168, 250 + i * 70)], '#f6c744') for i in range(0, 3)))
put('soap', 'Soap', R(190, 270, 420, 200, '#f4a6b8', 40) + el(400, 300, 170, 40, '#f9c9d6') + R(280, 320, 240, 80, '#fff', 12) + text(400, 375, 'SOAP', 't') + bubbles([(230, 190, 3), (320, 150, 2), (560, 200, 3.4), (480, 130, 2), (640, 280, 2)], 14))
fb = bottle(400, 550, 440, 200, SKY, GREEN, .85, 80) + R(340, 210, 120, 200, '#8f8f98', 14) + ''.join(thin([(350, 235 + i * 40), (450, 235 + i * 40)], '#d9dde6', 5) for i in range(4)) + R(375, 150, 50, 60, '#8f8f98', 8)
put('filter_bottle', 'Water filter bottle', fb)
torch = R(300, 230, 220, 140, '#e8593b', 22) + poly([(520, 200), (620, 150), (620, 450), (520, 400)], '#555a6a') + el(620, 300, 28, 150, '#fff2a8') + poly([(650, 300), (790, 190), (790, 410)], '#fff2a8').replace('class="o"', 'class="o" opacity=".55"') + R(210, 255, 100, 90, '#333', 14) + R(380, 270, 40, 60, '#f6c744', 10)
put('torch', 'Torch', torch)
put('first_aid', 'First-aid box', R(130, 170, 540, 360, '#fff', 26) + P('M310,170 L310,120 L490,120 L490,170', 'none', 14) + poly([(360, 270), (440, 270), (440, 330), (500, 330), (500, 410), (440, 410), (440, 470), (360, 470), (360, 410), (300, 410), (300, 330), (360, 330)], RED) + thin([(130, 460), (670, 460)], INK, 0))
pot = R(180, 250, 440, 270, '#c9ced8', 40) + el(400, 250, 220, 40, '#c9ced8') + R(110, 290, 85, 36, '#555a6a', 14) + R(605, 290, 85, 36, '#555a6a', 14) + el(400, 245, 190, 28, '#2b2d3a') + el(300, 380, 14, 90, '#fff', 0, 'fill-opacity=".5" style="stroke-width:0"')
put('pot', 'Cooking pot', pot + thin([(310, 190), (320, 130)], INK, 4) + thin([(400, 190), (410, 120)], INK, 4) + thin([(490, 190), (480, 140)], INK, 4))
phone = R(270, 70, 260, 470, '#2b2d3a', 40) + R(290, 120, 220, 370, '#7cc4ee', 8) + circ(400, 515, 14, '#8f8f98') + R(370, 90, 60, 10, '#555a6a', 5) + circ(400, 270, 50, '#fff') + P('M370,290 L400,240 L430,290Z', '#f6c744')
put('phone', 'Mobile phone', phone)
game = R(110, 190, 580, 240, '#4a6fd0', 70) + R(150, 250, 40, 110, '#1f2440', 6) + R(115, 285, 110, 40, '#1f2440', 6) + circ(580, 270, 30, RED) + circ(630, 330, 30, YEL) + circ(530, 330, 30, GREEN) + R(340, 270, 120, 70, '#2f4a9a', 10) + R(345, 275, 110, 60, '#a8e0b8', 4)
put('video_game', 'Video game', game)
choc = R(190, 130, 420, 330, '#6b3a1e', 16) + ''.join(thin([(190 + i * 105, 130), (190 + i * 105, 460)], '#3f2210', 5) for i in range(1, 4)) + ''.join(thin([(190, 130 + j * 110), (610, 130 + j * 110)], '#3f2210', 5) for j in (1, 2)) + poly([(190, 380), (610, 380), (610, 520), (190, 520)], '#e8593b') + poly([(190, 380), (610, 380), (610, 400), (190, 400)], '#f4a6b8') + text(400, 470, 'CHOC', 't')
put('chocolates', 'Chocolates', choc)
bat = R(380, 60, 100, 300, '#e8c07a', 22) + R(400, 340, 60, 190, '#a9794a', 14) + ''.join(thin([(405, 370 + i * 30), (455, 370 + i * 30)], '#2b2d3a', 6) for i in range(5)) + thin([(430, 80), (430, 340)], '#c4935e', 4)
put('cricket_bat', 'Cricket bat', g(g(bat, -430, -295), 330, 300, .9, 25) + circ(610, 470, 55, RED) + thin([(560, 455), (660, 485)], '#fff', 5) + thin([(575, 430), (590, 500)], '#fff', 3))
def comic(x, y, w, h, col, t, rot=0):
    return g(R(0, 0, w, h, col, 6) + R(14, 14, w - 28, h * .45, '#fff6e0', 4) + text(w / 2, h * .38, t, 't') + R(14, h - 55, w - 28, 40, '#f6c744', 4), x, y, 1, rot)
put('comics', 'Comic books', comic(140, 120, 260, 360, '#e8593b', 'POW!', -6) + comic(360, 100, 260, 380, '#4a8fc4', 'ZAP!', 4) + comic(250, 190, 260, 340, '#7ab648', 'WOW!', 0))
bear = circ(250, 220, 70, '#a9794a') + circ(550, 220, 70, '#a9794a') + circ(250, 220, 36, '#d9a96a') + circ(550, 220, 36, '#d9a96a') + circ(400, 290, 200, '#a9794a') + circ(400, 340, 85, '#e0b684') + dot(330, 250, 14) + dot(470, 250, 14) + P('M385,310 L415,310 L400,334Z', INK) + thin([(400, 334), (400, 360), (370, 375)], INK, 4) + thin([(400, 360), (430, 375)], INK, 4)
put('teddy', 'Teddy bear', bear)
sg = P('M100,230 Q400,190 700,230', 'none', 14) + P('M110,230 Q110,430 230,430 Q330,430 340,300 Q340,250 340,240 Z', '#2b2d3a') + P('M460,240 Q460,300 470,300 Q490,430 570,430 Q690,430 690,230Z', '#2b2d3a') + P('M340,270 Q400,240 460,270', 'none', 14) + thin([(150, 270), (190, 340)], '#fff', 6) + thin([(520, 270), (560, 340)], '#fff', 6)
put('sunglasses', 'Sunglasses', sg + thin([(100, 230), (60, 190)], INK, 12) + thin([(700, 230), (740, 190)], INK, 12))

# ---------- acids and bases ----------
UA = 'sci.chemistry.acids-and-bases.L3'
put('vinegar', 'Vinegar', bottle(400, 560, 470, 170, '#d9a25a', '#8a4a2a', .8, 60) + R(310, 340, 180, 120, '#fff', 8) + text(400, 415, 'VINEGAR', 's'))
put('tamarind_water', 'Tamarind water', glass(330, 520, 330, 220, 170, '#8a4a2a', .8) + ''.join(g(P('M0,0 Q40,-30 90,0 Q40,30 0,0Z', '#a9794a') + thin([(10, 0), (80, 0)], '#7a5230', 3), x, y, 1, r) for x, y, r in ((560, 440, -15), (600, 490, 10), (540, 510, -5))))
put('curd', 'Curd', table(520) + bowl_full(400, 360, 250, 170, '#fffdf5', '#c9a574') + ''.join(el(300 + k * 55, 345 + (k % 2) * 12, 22, 10, '#f1ead8') for k in range(4)))
put('buttermilk', 'Buttermilk', glass(400, 540, 360, 220, 170, '#f6f0dc', .85) + leaf(480, 160, 70, 24, -30, '#4a9a3a') + leaf(330, 150, 70, 24, 30, '#4a9a3a') + el(400, 300, 6, 6, '#fff', 0, 'style="stroke-width:0"'))
put('tomato_juice', 'Tomato juice', glass(320, 530, 340, 220, 170, '#d93a2a', .85) + circ(580, 450, 85, RED) + P('M545,375 L580,395 L615,375 L595,405 L605,420 L580,405 L555,420 L565,405Z', '#4a9a3a'))
put('detergent_water', 'Detergent powder in water', glass(300, 530, 320, 220, 170, '#bfe3f5', .8) + bubbles([(230, 215, 1.8), (280, 190, 1.2), (340, 210, 2), (375, 180, 1.2), (250, 160, 1)], 14) + R(520, 330, 190, 230, '#4a8fc4', 14) + R(535, 380, 160, 100, '#fff', 8) + text(615, 445, 'POWDER', 's').replace('font', 'font') + g(P('M0,0 L70,-10 L50,30Z', STEEL), 540, 300, 1))
put('cooking_soda', 'Cooking soda in water', glass(300, 530, 320, 220, 170, '#e0eef5', .8) + bubbles([(270, 330, 1), (330, 380, .8), (300, 440, 1.2), (350, 300, .8)]) + P('M480,520 Q560,400 640,520Z', '#fff') + thin([(560, 380), (640, 330)], STEEL, 10))
put('washing_soda', 'Washing soda in water', glass(300, 530, 320, 220, 170, '#d4e6ee', .8) + bubbles([(250, 340, 1), (350, 420, 1.2)]) + ''.join(poly([(480 + i * 38, 520), (500 + i * 38, 450 - (i % 2) * 20), (525 + i * 38, 520)], '#f4f9fc') for i in range(4)) + text(560, 570, 'crystals', 's'))
put('chuna', 'Chuna (lime paste)', bowl_full(400, 360, 230, 150, '#fff', '#c9ced8') + el(400, 345, 150, 30, '#fff') + g(poly([(0, -50), (60, 40), (-60, 40)], YEL) + text(0, 30, '!', 't'), 640, 150, 1.3))
tc = P('M300,560 L300,260 Q300,240 320,230 L400,190 Q480,150 540,120 L560,160 Q500,200 470,250 L470,560 Z', '#3a7fc4') + R(255, 300, 255, 200, '#fff', 10) + R(530, 100, 60, 70, '#e8593b', 12)
put('toilet_cleaner', 'Toilet cleaner', tc.replace('M300,560', 'M300,560') + g(poly([(0, -50), (60, 40), (-60, 40)], YEL) + text(0, 30, '!', 't'), 650, 440, 1.3))
put('plain_water', 'Plain water', glass(400, 540, 380, 250, 190, SKY, .85) + drop(640, 170, 1.6) + drop(150, 400, 1.2))
sugar = ''.join(poly([(480 + (i % 4) * 42, 540 - (i // 4) * 38), (516 + (i % 4) * 42, 540 - (i // 4) * 38), (516 + (i % 4) * 42, 505 - (i // 4) * 38), (480 + (i % 4) * 42, 505 - (i // 4) * 38)], '#fff') for i in range(0, 8))
put('sugar_water', 'Sugar water', glass(280, 540, 340, 230, 180, '#e6f2f8', .85) + sugar.replace('480', '480') + ''.join(poly([(x - 18, y), (x + 18, y), (x + 18, y - 35), (x - 18, y - 35)], '#fff') for x, y in ((520, 545), (570, 545), (620, 545), (545, 508), (595, 508))))
shaker = R(520, 260, 130, 250, '#e9f1f8', 30) + R(535, 220, 100, 50, '#c9ced8', 14) + ''.join(dot(560 + k * 22, 245, 4) for k in (-1, 0, 1)) + ''.join(dot(560 + (k % 3) * 28, 330 + (k // 3) * 24, 4, '#8f8f98') for k in range(0))
put('salt_water', 'Salt water', glass(290, 540, 340, 230, 180, '#dcebf3', .85) + shaker + ''.join(dot(x, y, 5, '#fff') for x, y in ((560, 540), (600, 548), (530, 550), (640, 540))) + P('M520,545 Q585,500 650,545Z', '#fff'))
put('milk', 'Milk', glass(280, 540, 340, 230, 180, '#fffdf5', .85) + bottle(590, 545, 330, 140, '#fffdf5', '#4a8fc4', .75, 56))
bucket = poly([(480, 380), (680, 380), (650, 550), (510, 550)], '#8f8f98') + el(580, 380, 100, 20, '#4a8fc4') + thin([(480, 375), (530, 320), (630, 320), (680, 375)], INK, 4)
put('rainwater', 'Rainwater', '<rect width="800" height="600" fill="#e9f6fb"/>' + cloud_ if False else '<rect width="800" height="600" fill="#e9f6fb"/>' + g(el(0, 0, 130, 55, '#c9d2dc') + el(-95, 22, 70, 38, '#c9d2dc') + el(100, 25, 75, 38, '#c9d2dc') + el(0, -42, 80, 50, '#c9d2dc'), 300, 150, 1) + ''.join(thin([(190 + i * 38, 250 + (i % 2) * 30), (178 + i * 38, 310 + (i % 2) * 30)], BLUE, 7) for i in range(7)) + ''.join(thin([(190 + i * 38, 380 + (i % 3) * 40), (180 + i * 38, 430 + (i % 3) * 40)], BLUE, 7) for i in range(5)) + bucket.replace('480', '480'))

# ---------- bonds ----------
def atom(x, y, k):
    r, c = {'H': (34, '#ffffff'), 'O': (52, '#e8593b'), 'C': (54, '#555a6a'), 'N': (52, '#4a8fc4')}[k]
    return circ(x, y, r, c) + f'<text class="t" x="{x}" y="{y+9}" text-anchor="middle" style="font-size:28px;{"fill:#fff;stroke:none;" if k in "CNO" else ""}">{k}</text>'
def bond(x1, y1, x2, y2, n=1):
    dx, dy = y2 - y1, x1 - x2; L = math.hypot(dx, dy) or 1; dx, dy = dx / L * 9, dy / L * 9
    offs = {1: [0], 2: [-1, 1], 3: [-1.6, 0, 1.6]}[n]
    return ''.join(thin([(x1 + dx * o, y1 + dy * o), (x2 + dx * o, y2 + dy * o)], INK, 9) for o in offs)
def mol(atoms, bonds): return '<rect width="800" height="600" fill="#fff6e0"/>' + ''.join(bond(*atoms[a][:2], *atoms[b][:2], n) for a, b, n in bonds) + ''.join(atom(*a) for a in atoms)
put('water_mol', 'Water', mol([(400, 250, 'O'), (270, 400, 'H'), (530, 400, 'H')], [(0, 1, 1), (0, 2, 1)]))
put('h2_mol', 'Hydrogen gas', mol([(300, 300, 'H'), (500, 300, 'H')], [(0, 1, 1)]))
put('o2_mol', 'Oxygen gas', mol([(290, 300, 'O'), (510, 300, 'O')], [(0, 1, 2)]))
put('co2_mol', 'Carbon dioxide', mol([(400, 300, 'C'), (180, 300, 'O'), (620, 300, 'O')], [(0, 1, 2), (0, 2, 2)]))
put('methane_mol', 'Methane, the gas in biogas', mol([(400, 300, 'C'), (400, 130, 'H'), (400, 470, 'H'), (230, 300, 'H'), (570, 300, 'H')], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]))
put('ammonia_mol', 'Ammonia', mol([(400, 240, 'N'), (400, 480, 'H'), (230, 380, 'H'), (570, 380, 'H')], [(0, 1, 1), (0, 2, 1), (0, 3, 1)]))
put('n2_mol', 'Nitrogen gas', mol([(290, 300, 'N'), (510, 300, 'N')], [(0, 1, 3)]))
put('h2o2_mol', 'Hydrogen peroxide', mol([(120, 400, 'H'), (290, 270, 'O'), (510, 270, 'O'), (680, 400, 'H')], [(0, 1, 1), (1, 2, 1), (2, 3, 1)]))

# ---------- changes ----------
put('sugar_tea', 'Sugar dissolves in tea', '<rect width="800" height="600" fill="#fff6e0"/>' + el(400, 500, 280, 40, '#dfe7ee') + P('M220,230 L580,230 Q580,470 400,470 Q220,470 220,230Z', '#fff') + el(400, 232, 180, 30, '#b8743c') + P('M580,270 Q690,270 690,350 Q690,430 560,420', 'none', 18) + ''.join(poly([(330 + k * 8, 190 + k * 3), (370 + k * 8, 190 + k * 3), (370 + k * 8, 150 + k * 3), (330 + k * 8, 150 + k * 3)], '#fff') for k in (0,)) + ''.join(thin([(330 + k * 40, 120), (320 + k * 40, 90)], '#c9ced8', 6) for k in range(3)) + dot(0, 0, 0))
put('ghee_pan', 'Ghee melts in a hot pan', '<rect width="800" height="600" fill="#fff6e0"/>' + el(380, 340, 270, 110, '#2b2d3a') + el(380, 320, 230, 78, '#555a6a') + R(600, 320, 180, 36, '#2b2d3a', 14) + el(380, 320, 120, 38, '#f6d84a') + el(320, 305, 28, 12, '#fff2a8') + ''.join(thin([(250 + k * 90, 190), (240 + k * 90, 150)], '#c9ced8', 6) for k in range(4)) + poly([(80, 560), (600, 560), (560, 470), (120, 470)], '#e8593b').replace('#e8593b', '#d9a25a') if False else '<rect width="800" height="600" fill="#fff6e0"/>' + el(380, 340, 270, 110, '#2b2d3a') + el(380, 320, 230, 78, '#555a6a') + R(600, 320, 180, 36, '#2b2d3a', 14) + el(380, 320, 120, 38, '#f6d84a') + el(330, 308, 28, 12, '#fff2a8') + ''.join(thin([(250 + k * 90, 210), (240 + k * 90, 170)], '#c9ced8', 6) for k in range(4)) + ''.join(P(f'M{x},520 Q{x+25},470 {x+50},520 Q{x+25},500 {x},520Z', ORG) for x in (260, 340, 420)))
put('steam_lid', 'Steam turns to drops on a lid', '<rect width="800" height="600" fill="#fff6e0"/>' + el(400, 470, 280, 70, '#8f8f98') + R(120, 380, 560, 90, '#c9ced8', 20) + g(el(0, 0, 250, 40, '#e0e5ee') + P('M-250,0 Q0,-130 250,0Z', '#e0e5ee') + circ(0, -78, 16, '#555a6a'), 400, 330, 1, -12) + ''.join(drop(250 + k * 90, 270 + (k % 2) * 30, .7) for k in range(5)) + ''.join(thin([(300 + k * 70, 270), (290 + k * 70, 230)], '#c9ced8', 6) for k in range(0)))
put('wet_clothes', 'Wet clothes dry on the line', '<rect width="800" height="600" fill="#e9f6fb"/>' + R(60, 150, 16, 440, '#7a5230', 6) + R(724, 150, 16, 440, '#7a5230', 6) + thin([(68, 175), (400, 215), (732, 175)], INK, 5) + ''.join(poly(p, c) for p, c in (([(130, 205), (340, 212), (330, 420), (150, 430)], '#f6c744'), ([(430, 213), (640, 205), (650, 410), (450, 420)], '#4a8fc4'))) + ''.join(R(x, 192, 18, 34, '#e8593b', 4) for x in (210, 520)) + ''.join(drop(x, y, .6) for x, y in ((190, 470), (260, 520), (540, 480), (580, 530))) + sun(670, 80, 36))
put('butter_sun', 'Butter goes soft in the sun', '<rect width="800" height="600" fill="#e9f6fb"/>' + sun(640, 120, 60) + table(480) + poly([(180, 470), (420, 470), (440, 430), (200, 430)], '#f9e49a') + P('M180,470 L420,470 Q470,480 480,510 Q430,520 380,505 L180,495Z', '#f6d84a') + poly([(180, 300), (420, 300), (420, 470), (180, 470)], '#f6d84a') + poly([(180, 300), (420, 300), (440, 260), (200, 260)], '#fdeaa0') + poly([(420, 300), (440, 260), (440, 430), (420, 470)], '#e8c13a') + drop(300, 490, .7, '#f6d84a'))
put('sugar_brown', 'Sugar turns brown on a hot spoon', '<rect width="800" height="600" fill="#fff6e0"/>' + g(P('M-30,-30 L30,-30 L30,-380 L-30,-380Z', STEEL) if False else '', 0, 0) + g(el(0, 0, 90, 60, STEEL) + el(0, -4, 70, 44, '#8a4a2a') + P('M-16,40 L16,40 L22,330 L-22,330Z', STEEL), 400, 220, 1.2, 25) + ''.join(P(f'M{x},560 Q{x+30},470 {x+55},560 Q{x+30},530 {x},560Z', ORG) for x in (320, 380, 440, 500)) + ''.join(P(f'M{x},560 Q{x+14},520 {x+26},560Z', YEL) for x in (330, 390, 450, 510)) + ''.join(thin([(380 + k * 40, 150), (370 + k * 40, 100)], '#c9ced8', 5) for k in range(3)))
agar = thin([(400, 560), (400, 220)], '#7a5230', 12) + R(392, 220, 16, 40, '#4a3a2a', 4) + dot(400, 215, 8, RED) + ''.join(el(400 + (k % 2) * 6, 540 - k * 10, 60 - k * 8, 14, '#c9ced8') for k in range(0)) + el(400, 570, 90, 20, '#c9ced8')
put('agarbatti', 'An agarbatti burns to ash', '<rect width="800" height="600" fill="#fff6e0"/>' + thin([(400, 570), (400, 260)], '#7a5230', 12) + R(388, 255, 24, 80, '#c9ced8', 8) + dot(400, 250, 9, RED) + P('M400,235 Q360,180 400,140 Q440,100 400,50', 'none', 5).replace('class="o"', 'class="o n"').replace('stroke-width:5', 'stroke-width:5;stroke:#8f8f98') + P('M400,235 Q440,190 410,150 Q380,115 420,70', 'none', 5).replace('class="o"', 'class="o n"').replace('stroke-width:5', 'stroke-width:5;stroke:#c9ced8') + el(400, 570, 160, 24, '#a9794a') + ''.join(el(330 + k * 35, 560 + (k % 2) * 6, 14, 6, '#c9ced8') for k in range(4)))
put('curd_set', 'Milk sets into curd overnight', '<rect width="800" height="600" fill="#1f2a5a"/>' + ''.join(dot((k * 137) % 800, (k * 59) % 250, 3, '#fff6e0') for k in range(25)) + circ(640, 120, 55, '#f6e6a8') + circ(660, 105, 48, '#1f2a5a') + bowl_full(380, 380, 230, 150, '#fffdf5', '#d9e6f2').replace('#d9e6f2', '#d9e6f2') + el(380, 360, 150, 28, '#f1ead8') + ''.join(el(300 + k * 55, 365 + (k % 2) * 10, 20, 8, '#e8dcb8') for k in range(4)))
dosa = el(400, 350, 290, 190, '#2b2d3a') + el(400, 330, 240, 140, '#555a6a') + el(400, 325, 210, 112, '#e0a640') + ''.join(circ(260 + (k * 47) % 280, 290 + (k * 31) % 70, 8, '#b87a24') for k in range(10)) + R(570, 400, 200, 36, '#7a5230', 14) + g(R(0, 0, 60, 14, STEEL, 4) + R(60, 3, 130, 8, '#7a5230', 4), 330, 230, 1, -25)
put('dosa', 'Dosa batter turns golden on the tava', '<rect width="800" height="600" fill="#fff6e0"/>' + dosa.replace('400, 325, 210, 112', '400, 325, 210, 112'))
batt = R(80, 360, 200, 120, '#f6c744', 14) + R(260, 395, 30, 50, '#8f8f98', 4) + text(180, 440, 'BATTERY', 's')
put('battery_water', 'A battery splits water into bubbles', '<rect width="800" height="600" fill="#fff6e0"/>' + batt + glass(580, 540, 330, 280, 240, SKY, .72) + thin([(280, 400), (320, 300), (540, 300), (540, 480)], '#e8593b', 5) + thin([(80, 400), (60, 260), (620, 240), (620, 480)], INK, 5) + R(530, 470, 20, 70, '#8f8f98', 3) + R(610, 470, 20, 70, '#8f8f98', 3) + bubbles([(540, 440, 1), (545, 390, .8), (535, 340, 1), (620, 430, 1), (615, 380, 1.1), (625, 330, .8)]))
bn_g = banana('#7ab648'); bn_y = banana('#f6d84a')
put('banana_ripen', 'A green banana turns yellow and sweet', '<rect width="800" height="600" fill="#fff6e0"/>' + g(bn_g, 190, 300, .95, -10) + g(bn_y, 600, 300, .95, -10) + curve('M330 300 L470 300') + thin([(330, 300), (470, 300)], '#fff6e0', 0))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

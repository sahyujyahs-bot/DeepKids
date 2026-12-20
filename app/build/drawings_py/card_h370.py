"""Card-front pictures for science L5 units (energy currency to speed).
python3 app/build/drawings_py/card_h370.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK, leaf
from card_h357 import P, R, L, Q, table, flame, drop, steam, glass, bowl, bottle, spark, bubble, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN, GOLD, TAN, MILK, WATER
from card_h364 import bg, stars, ground, heap, katori, jar, cloud, plane, tree, arcs

D = {}
def put(key, body): D[key] = wrap(body)
NAVY, GLOW, LGREEN = '#14213d', '#b8f56b', '#9ed27a'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def halo(x, y, r, col, n=4): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*(1+k*.45)}" fill="{col}" opacity="{.28-k*.06:.2f}"/>' for k in range(n))
def tin(x, y, w, h, f='#c9ced8', lab=None):
    b = R(x - w / 2, y, w, h, f, 10) + el(x, y, w / 2, 22, '#e4e8ef') + L(x - w / 2 + 14, y + 30, x - w / 2 + 14, y + h - 14, 6, '#ffffffaa')
    return b + (R(x - w / 2 + 6, y + h * .3, w - 12, h * .4, lab, 4) if lab else '')
def hexa(cx, cy, r, f):
    return P('M' + ' L'.join(f'{cx + r * math.cos(math.radians(60 * k + 30)):.0f},{cy + r * math.sin(math.radians(60 * k + 30)):.0f}' for k in range(6)) + 'Z', f)
def wheel(x, y, r): return circ(x, y, r, '#3b3d4a') + circ(x, y, r * .45, STEEL)

# ================= enzymes =================
put('pineapple_tin', table(470) + tin(300, 280, 230, 190, '#d8dce4', '#f6c744') + ''.join(f'<g transform="translate({x} {y})">' + circ(0, 0, 62, YEL) + circ(0, 0, 22, '#f8e9b0') + '</g>' for x, y in ((560, 400), (590, 300)))
    + L(200, 320, 400, 320, 5, '#c8693a') + P('M270,160 q30,-60 60,0 q-30,-20 -60,0Z', GREEN) + R(470, 215, 40, 12, '#c8693a', 4) * 0)
put('egg_white_pan', table(520) + el(380, 400, 270, 90, '#6b6f7a') + el(380, 380, 245, 70, '#4a4d57') + P('M250,380 Q230,330 300,320 Q360,290 440,320 Q540,330 510,390 Q480,440 380,430 Q280,440 250,380Z', WHITE) + R(630, 385, 150, 28, '#7a4a2a', 12) + flame(300, 520, .5) + flame(380, 520, .6) + flame(460, 520, .5) + steam(330, 280, 2, 70))

# ================= molecules of life =================
put('potato', table(480) + el(400, 360, 210, 140, '#c9a063', -8) + ''.join(el(x, y, 18, 9, '#8e6a3a', r) for x, y, r in ((300, 320, 20), (440, 300, -10), (500, 390, 30), (350, 420, 0), (420, 370, -30))) + ''.join(dot(x, y, 4, '#6b4226') for x, y in ((330, 350), (470, 340), (390, 300), (440, 420))))
put('cotton_shirt', bg('#dff0f7') + P('M250,150 L330,120 Q400,170 470,120 L550,150 L620,260 L545,290 L520,250 L520,500 L280,500 L280,250 L255,290 L180,260Z', '#7fb6e0') + P('M330,120 Q400,185 470,120 L440,112 Q400,140 360,112Z', '#a8d0ec') + ''.join(circ(x, 330 + y, 6, '#fff') for x in (340, 400, 460) for y in (0, 60, 120)) * 0
    + g(''.join(circ(x, y, 26, WHITE) for x, y in ((-24, 0), (24, 0), (0, -26), (0, 22))) + P('M-22,28 L22,28 L14,60 L-14,60Z', GREEN), 650, 480, 1))
put('sugarcane', bg('#e9f2d6') + ground(480, '#c9b27a') + ''.join(g(R(-18, -230, 36, 460, c, 12) + ''.join(L(-18, k * 90 - 120, 18, k * 90 - 120, 5) for k in range(4)), x, 300, 1, r) for x, r, c in ((150, -12, '#7a9a3a'), (230, 6, '#8e7a3a'), (310, 14, '#7a9a3a')))
    + P('M140,80 q-20,-60 -90,-70 q40,20 50,70Z', GREEN) + glass(560, 250, 190, 230, '#d9e87a', .8) + steam(0, 0, 0))
put('milk_glass', bg('#dff0f7') + table(480) + glass(300, 250, 190, 230, MILK, .8) + P('M520,300 L650,300 L640,470 Q585,490 530,470Z', WHITE) + P('M520,300 Q585,240 650,300Z', '#e4e8ef') + R(600, 270, 30, 32, '#4aa3df', 8) + P('M650,330 q60,10 40,70 q-20,20 -40,0', 'none', 'style="stroke-width:6"'))
put('blood_drop', bg('#fff6e0') + g(P('M0,-170 C70,-60 110,0 110,60 A110,110 0 0 1 -110,60 C-110,0 -70,-60 0,-170Z', '#d8302f') + el(-45, 50, 18, 36, '#ffffff88', 20), 400, 300, 1.2)
    + ''.join(hexa(x, y, 26, '#fff') for x, y in ((140, 490), (200, 520), (260, 490), (650, 140), (590, 110))) )
put('ghee', table(490) + jar(400, 190, 260, 290, '#f3c63f', '#b8573a', .8, '#f1f6f8') + el(400, 250, 100, 14, '#fbe58a'))
put('coconut_oil', table(490) + bottle(260, 210, 150, 270, '#eaf6fb', '#7a4a2a', '#f4f0e0', .75) + g(circ(0, 0, 130, '#6b4226') + circ(0, 0, 100, WHITE) + circ(0, 0, 40, '#eaf6fb'), 560, 380, .9) + g(circ(0, 0, 110, '#6b4226') + circ(0, -5, 82, '#8e6240'), 640, 250, .5))
put('lotus_leaf', bg('#cfe8f0') + el(400, 340, 340, 210, '#4ea53f') + ''.join(Q(f'M400,340 L{400+330*math.cos(a):.0f},{340+200*math.sin(a):.0f}', 3, '#2f6e2c') for a in [k * math.pi / 5 for k in range(10)]) + circ(400, 340, 14, '#2f6e2c')
    + ''.join(drop(x, y, s) for x, y, s in ((250, 300, 1.1), (520, 250, 1), (560, 400, 1.3), (340, 440, .9), (430, 200, .8))) + Q('M330,340 q30,-20 50,10', 4, '#ffffff'))
put('honeycomb', bg('#f6d372') + ''.join(hexa(x + (45 if r % 2 else 0), 90 + r * 78, 44, '#f0a92a' if (r + c) % 4 else '#fbd96a') for r in range(7) for c, x in enumerate(range(60, 800, 90))) + g(el(0, 0, 40, 26, YEL) + L(-10, -24, -10, 24, 8) + L(10, -24, 10, 24, 8) + el(-10, -34, 22, 12, '#dff0f7', -20) + el(12, -34, 22, 12, '#dff0f7', 20), 400, 300, 1.8))
def membrane(y, n, f='#f6c744'):
    b = ''
    for k in range(n):
        x = 60 + k * (680 / (n - 1))
        b += L(x - 8, y + 20, x - 8, y + 80, 4) + L(x + 8, y + 20, x + 8, y + 80, 4) + circ(x, y, 22, f)
        b += L(x - 8, y + 200 - 80, x - 8, y + 200 - 20, 4) + L(x + 8, y + 200 - 80, x + 8, y + 200 - 20, 4) + circ(x, y + 200, 22, f)
    return b
put('cell_skin', bg('#cfe8f0') + R(0, 220, 800, 160, '#fbe9b0', 0) * 0 + membrane(180, 8, '#f08a5d') * 0 + ''.join(L(x, 245, x, 295, 4) + L(x + 16, 245, x + 16, 295, 4) + circ(x + 8, 225, 22, '#f08a5d') + L(x, 305, x, 355, 4) + L(x + 16, 305, x + 16, 355, 4) + circ(x + 8, 375, 22, '#f08a5d') for x in range(60, 760, 56)) + text(400, 130, 'inside', 's') + text(400, 530, 'outside', 's'))
put('red_blood_cell', bg('#f7d4cf') + ''.join(g(el(0, 0, 110, 110, '#d8302f') + el(0, 0, 56, 56, '#b32224') + circ(-45, -50, 12, '#ffffff66'), x, y, s) for x, y, s in ((250, 230, 1), (520, 190, .75), (560, 400, 1.1), (210, 450, .7), (390, 360, .5))))
def antibody(x, y, s=1, col='#6a8fe0'):
    return g(tube('M0,0 L0,120', 26, col) + tube('M0,0 L-90,-90', 26, col) + tube('M0,0 L90,-90', 26, col), x, y, s)
put('antibody', bg('#fff6e0') + antibody(400, 340, 1.7) + circ(280, 130, 40, RED) + circ(520, 130, 40, RED) + ''.join(L(280 + 40 * math.cos(a), 130 + 40 * math.sin(a), 280 + 56 * math.cos(a), 130 + 56 * math.sin(a), 5) + L(520 + 40 * math.cos(a), 130 + 40 * math.sin(a), 520 + 56 * math.cos(a), 130 + 56 * math.sin(a), 5) for a in [k * math.pi / 4 for k in range(8)]))
put('silk_cocoon', bg('#f3e6c8') + ground(480, '#c9b27a') + ''.join(g(el(0, 0, 90, 130, '#fffdf5') + ''.join(f'<path d="M-80,{k*30} Q0,{k*30+22} 80,{k*30}" fill="none" stroke="#1f2440" stroke-width="2" opacity=".4"/>' for k in range(-3, 4)), x, y, 1, r) for x, y, r in ((250, 330, -20), (440, 350, 15), (590, 360, 40)))
    + Q('M650,150 Q540,90 450,200 Q380,290 300,250', 6, '#fffdf5') + leaf(160, 130, 70, 30, -20) + leaf(220, 190, 60, 26, 10))
def helix(x0, x1, y, amp, n, c1, c2, rungs=True):
    pts1 = [(x0 + (x1 - x0) * k / 60, y + amp * math.sin(k / 60 * n * math.pi * 2)) for k in range(61)]
    pts2 = [(a, 2 * y - b) for a, b in pts1]
    b = ''
    if rungs:
        for k in range(0, 61, 2):
            b += L(round(pts1[k][0]), round(pts1[k][1]), round(pts2[k][0]), round(pts2[k][1]), 5, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'][(k // 2) % 4])
    b += Q('M' + ' L'.join(f'{a:.0f},{c:.0f}' for a, c in pts1), 12, c1) + Q('M' + ' L'.join(f'{a:.0f},{c:.0f}' for a, c in pts2), 12, c2)
    return b
put('dna', bg('#fff6e0') + helix(60, 740, 300, 130, 1.5, '#6a8fe0', '#e86a9b'))
put('rna_copy', bg('#fff6e0') + ''.join(L(120 + 120 * k, 320 - (-1) ** k * 0 + (-60 if k % 2 == 0 else 60) * 0, 120 + 120 * k, 380, 5) + circ(120 + 120 * k, 392, 16, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#e8593b'][k]) for k in range(5)) * 0
    + Q('M70,250 Q150,170 230,250 T390,250 T550,250 T730,250', 14, '#f08a5d') + ''.join(circ(110 + 90 * k, 335, 20, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#e8593b', '#4aa3df', '#f6c744'][k % 7]) + L(110 + 90 * k, 280, 110 + 90 * k, 315, 5) for k in range(8)))
put('ribosome', bg('#f7ecd0') + el(400, 410, 230, 110, '#c9a0dc') + el(400, 235, 160, 90, '#e4c4ee') + Q('M30,330 Q200,360 330,325 Q400,300 480,325 Q620,360 770,320', 12, '#f08a5d') + ''.join(circ(150 + 90 * k, 150 - (k % 2) * 10, 22, c) for k, c in enumerate(['#6fb94a', '#f6c744', '#4aa3df', '#e8593b'])) * 0
    + ''.join(circ(x, y, 24, c) for x, y, c in ((470, 150, '#6fb94a'), (550, 120, '#f6c744'), (630, 100, '#4aa3df'))) + Q('M470,150 Q520,150 550,120 Q600,110 630,100', 6))

# ================= lasers =================
put('laser_steel', bg('#2b3158') + P('M60,400 L640,400 L740,330 L160,330Z', '#aeb6c4') + P('M60,400 L640,400 L640,450 L60,450Z', '#8f98a8') + P('M640,400 L740,330 L740,380 L640,450Z', '#7a8394') + Q('M330,365 L470,365', 8, '#1f2440') + Q('M400,60 L400,365', 22, '#e8593b') + Q('M400,60 L400,365', 8, '#ffd6cf')
    + ''.join(spark(400 + dx, 350 + dy, .6, YEL) for dx, dy in ((-70, -20), (60, -40), (110, 10), (-40, 30))) + P('M370,40 L430,40 L420,100 L380,100Z', '#6b6f7a'))
put('laser_fibre', bg('#dff0f7') + Q('M0,420 C200,420 250,160 420,200 S650,420 800,200', 70, '#c8d4e0') + Q('M0,420 C200,420 250,160 420,200 S650,420 800,200', 40, '#eaf6fb') + Q('M0,420 C200,420 250,160 420,200 S650,420 800,200', 12, '#f6c744') + ''.join(spark(x, y, .5, '#fff3c4') for x, y in ((160, 400), (330, 210), (540, 320), (700, 250))) + text(400, 540, 'glass fibre', 's'))
put('laser_chip', bg('#2b3158') + R(180, 130, 440, 340, '#2f7d4a', 14) + R(260, 205, 280, 190, '#1f2440', 8) + ''.join(L(x, 215, x, 385, 3, '#6fe0a0') for x in range(275, 530, 14)) + ''.join(L(270, y, 530, y, 3, '#6fe0a0') for y in range(220, 385, 14)) + ''.join(R(150, y, 40, 16, '#c9ced8', 3) + R(610, y, 40, 16, '#c9ced8', 3) for y in range(170, 440, 46)) + Q('M400,20 L400,200', 16, '#9a5cf0') + Q('M400,20 L400,200', 5, '#e4d0ff'))

# ================= living light =================
put('highlighter', bg('#f3e6c8') + R(140, 130, 520, 400, WHITE, 6) + ''.join(L(180, y, 620, y, 4, '#9aa3b2') for y in (200, 250, 360, 410, 460)) + R(170, 285, 440, 52, '#f6ef3c', 8, 'style="stroke:none;opacity:.9"') + L(180, 311, 600, 311, 4, '#9aa3b2') + g(R(-30, -150, 60, 260, '#f6ef3c', 10) + R(-30, -150, 60, 70, '#4aa3df', 10) + P('M-30,110 L30,110 L16,160 L-16,160Z', '#f6ef3c'), 640, 270, 1, 55))
put('safety_jacket', bg('#1f2440') + P('M300,100 Q400,170 500,100 L620,170 L560,290 L520,260 L520,520 L280,520 L280,260 L240,290 L180,170Z', '#ff8a1e') + P('M300,100 Q400,170 500,100 L470,95 Q400,140 330,95Z', '#c85f00') + R(280, 340, 240, 36, '#e8eef2', 0) + R(280, 420, 240, 36, '#e8eef2', 0) + L(400, 150, 400, 520, 4) + ''.join(spark(x, y, .55, '#fff3c4') for x, y in ((110, 330), (700, 400), (650, 90))))
def coral(x, y, s, col):
    b = ''
    for dx, ex, ey in ((-60, -110, -190), (0, 10, -230), (60, 100, -180), (-20, -60, -120), (30, 70, -110)):
        b += tube(f'M{dx*.4},0 Q{dx},{ey*.5} {ex},{ey}', 30, col) + circ(ex, ey, 20, col)
    return g(b, x, y, s)
put('leaf_glow', bg(NAVY) + halo(400, 300, 160, '#ff4a3a', 4) + el(400, 300, 220, 120, '#3f7d35', -20) + Q('M230,390 Q400,300 570,210', 6, '#2f5a2a') + el(400, 300, 150, 60, '#b43030', -20) * 0 + ''.join(Q(f'M{300+k*40},{350-k*22} l{30},{-40}', 3, '#2f5a2a') for k in range(5)) + Q('M230,390 L180,430', 8, '#2f5a2a'))
def star5(x, y, r, f):
    pts = [(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5)) for k in range(10)]
    return poly(pts, f)
put('glow_star', bg('#0e1330') + ''.join(halo(x, y, r * .8, GLOW, 3) + star5(x, y, r, GLOW) for x, y, r in ((220, 200, 70), (500, 150, 50), (600, 360, 80), (300, 430, 45), (140, 400, 30))) + ''.join(dot((k * 131) % 800, (k * 79) % 600, 2, '#1f2a5a') for k in range(30)))
put('glow_stairs', bg('#0e1330') + P('M60,520 L60,430 L220,430 L220,340 L380,340 L380,250 L540,250 L540,160 L740,160 L740,520Z', '#2a2f55') + ''.join(R(x, y, 160, 14, GLOW, 4) for x, y in ((60, 424), (220, 334), (380, 244), (540, 154))) + ''.join(halo(x + 80, y + 7, 30, GLOW, 2) for x, y in ((60, 424), (220, 334), (380, 244), (540, 154))))
put('glow_watch', bg('#2b3158') + R(330, 20, 140, 110, '#3b3d4a', 20) + R(330, 470, 140, 110, '#3b3d4a', 20) + circ(400, 300, 190, '#6b6f7a') + circ(400, 300, 160, '#0e1330') + halo(400, 300, 100, GLOW, 2) * 0
    + ''.join(circ(400 + 130 * math.sin(k * math.pi / 6), 300 - 130 * math.cos(k * math.pi / 6), 12, GLOW) for k in range(12)) + g(R(-8, -110, 16, 120, GLOW, 6) + R(-8, 0, 0, 0, GLOW), 400, 300, 1, 30) + g(R(-6, -140, 12, 150, GLOW, 6), 400, 300, 1, -60) + circ(400, 300, 14, GLOW))
put('firefly', bg(NAVY) + halo(430, 330, 70, '#e6ff5a', 4) + el(300, 250, 70, 24, '#dff0f7', -40) + el(360, 235, 70, 24, '#dff0f7', -20) + el(420, 320, 100, 50, '#4a3a2a', 10) + el(520, 345, 80, 46, '#e6ff5a', 10) + circ(325, 300, 38, '#3a2e22') + dot(312, 294, 5, '#fff') + Q('M300,275 L270,230', 5) + Q('M310,270 L300,215', 5) + ''.join(Q(f'M{x},{y} l{dx},60', 5) for x, y, dx in ((380, 360, -20), (420, 370, 0), (470, 375, 20))) + ''.join(dot((k * 137) % 800, (k * 89) % 300, 3, '#ffffffaa') for k in range(12)))
put('glow_mushroom', bg('#0b1a14') + ground(470, '#14281c') + halo(400, 330, 120, '#7affc0', 4) + R(360, 330, 80, 150, '#d8f5e4', 20) + P('M240,340 Q250,170 400,160 Q550,170 560,340 Q400,380 240,340Z', '#7affc0') + ''.join(circ(x, y, r, '#d8fff0') for x, y, r in ((340, 250, 20), (440, 220, 16), (480, 290, 14), (390, 300, 10))) + halo(190, 440, 40, '#7affc0', 3) + g(R(-15, 0, 30, 60, '#d8f5e4', 10) + P('M-60,5 Q-50,-60 0,-65 Q50,-60 60,5Z', '#7affc0'), 190, 440, .8) * 0)
put('sea_sparkle', bg('#0a1e44') + ''.join(Q(f'M0,{y} q100,-40 200,0 t200,0 t200,0 t200,0', 6, '#2f5fd0') for y in (200, 300, 400, 500)) + ''.join(spark(x, y, s, '#7af5ff') for x, y, s in ((120, 180, .5), (260, 300, .7), (420, 220, .9), (560, 340, .6), (680, 190, .8), (330, 450, .6), (610, 470, .9), (150, 420, .5), (480, 520, .4))) + ''.join(dot((k * 97) % 800, 150 + (k * 61) % 400, 3, '#7af5ff') for k in range(30)))
put('jellyfish', bg('#0a1e44') + halo(400, 230, 150, '#7affb0', 3) + P('M200,260 Q200,70 400,70 Q600,70 600,260 Q500,300 400,280 Q300,300 200,260Z', '#9affc8') + ''.join(Q(f'M{x},{275 + (x % 20)} q-20,70 10,130 t-10,140', 8, '#7affb0') for x in range(260, 560, 50)) + ''.join(Q(f'M{x},{80} q{(x-400)*.3},{60} {(x-400)*.1},{150}', 4, '#e4fff0') for x in range(270, 540, 60)) * 0 + ''.join(circ(x, y, 12, '#d8fff0') for x, y in ((340, 170), (460, 150), (400, 210))))
put('dragonfish', bg('#050b1e') + halo(215, 400, 40, RED, 3) + P('M150,300 Q330,170 560,280 Q680,300 740,240 Q720,300 740,360 Q680,310 560,330 Q330,430 150,330Z', '#2d3350') + P('M150,300 Q110,300 100,330 L150,330Z', '#2d3350') + L(185, 322, 215, 322, 5, '#fff') * 0 + L(155, 335, 190, 335, 5, '#e8e8e8') + ''.join(L(160 + k * 14, 337, 162 + k * 14, 352, 4, '#fff') for k in range(4)) + circ(205, 290, 16, '#e4e8ef') + dot(207, 290, 8) + Q('M160,340 Q170,400 215,400', 4, '#8f98aa') + circ(215, 400, 14, RED) + ''.join(circ(250 + k * 50, 345, 5, '#7af5ff') for k in range(8)))
put('octopus', bg('#cfe8f0') + ''.join(tube(f'M{x},{330} Q{x+dx},{440} {x+dx*1.8},{480} T{x+dx*2.2},{540}', 34, '#e86a5a') for x, dx in ((300, -90), (340, -50), (380, -20), (420, 20), (460, 50), (500, 80), (540, 100), (260, -120))) + el(400, 230, 150, 150, '#e86a5a') + el(400, 340, 140, 40, '#e86a5a') + circ(340, 250, 28, WHITE) + circ(460, 250, 28, WHITE) + dot(344, 255, 12) + dot(456, 255, 12) + ''.join(circ(x, y, 7, '#f4a6b8') for x, y in ((345, 130), (400, 110), (450, 135), (370, 170))))

# ================= germs =================
put('flu_thermometer', bg('#f7d4cf') + R(350, 60, 100, 380, '#fff', 50) + circ(400, 470, 80, '#fff') + circ(400, 470, 56, '#d8302f') + R(382, 140, 36, 330, '#d8302f', 18) + ''.join(L(450 - (0 if k % 2 else 24), 130 + k * 28, 450, 130 + k * 28, 4) for k in range(10)) + ''.join(drop(x, y, .7, '#4aa3df') for x, y in ((250, 180), (190, 320), (570, 220))) + text(400, 580, '40 C', 's') * 0)
put('cold_tissue', bg('#dff0f7') + R(200, 320, 400, 200, '#4aa3df', 18) + P('M300,330 Q330,150 380,260 Q400,140 440,250 Q480,160 500,330Z', WHITE) + R(260, 470, 280, 18, '#eaf6fb', 6, 'style="opacity:0"') + ''.join(drop(x, y, .7, '#bfe3f5') for x, y in ((600, 220), (650, 300), (630, 150), (170, 220))) + text(400, 430, 'TISSUE', 't'))
def mosquito(x, y, s=1, stripe=True):
    b = ''.join(Q(f'M{dx},0 q{a},{b_},{a*1.6},{c}', 5) for dx, a, b_, c in ((-20, -60, 20, 110), (0, -10, 40, 120), (20, 50, 30, 110), (-40, -90, -10, 70))) + Q('M-20,10 q-60,20 -90,100', 5)
    b += el(0, 0, 90, 28, '#4a3a2a', -8) + el(90, -25, 30, 24, '#4a3a2a') + Q('M115,-20 L185,20', 6) + el(-20, -50, 70, 20, '#dff0f7', -40) + el(10, -55, 70, 18, '#dff0f7', -20)
    if stripe: b += ''.join(L(-60 + k * 30, -18 + k * 2, -60 + k * 30, 20, 7, WHITE) for k in range(4))
    return g(b + dot(100, -32, 5, '#fff'), x, y, s)
put('mosquito', bg('#f3e6c8') + mosquito(360, 270, 1.5) + ''.join(drop(x, y, .6, '#e8593b') for x, y in ((650, 450), (150, 480))) * 0)
put('inhaler', bg('#dff0f7') + P('M300,240 L460,240 L460,500 Q460,520 440,520 L320,520 Q300,520 300,500Z', '#4aa3df') + R(250, 440, 260, 130, '#e4e8ef', 30) * 0 + P('M270,430 L560,430 L560,520 L270,520Z', '#4aa3df', 'style="opacity:0"') + R(420, 410, 260, 100, '#4aa3df', 30) + R(300, 140, 160, 110, '#e8593b', 14) + ''.join(circ(x, y, r, '#ffffffdd') for x, y, r in ((700, 380, 14), (730, 340, 20), (690, 320, 10), (740, 410, 10))) + R(300, 270, 160, 90, WHITE, 6))
put('blood_tube', bg('#f3e6c8') + table(500) + ''.join(g(R(-45, -190, 90, 380, '#eaf6fb', 40) + P('M-39,20 L39,20 L39,150 Q39,184 0,184 Q-39,184 -39,150Z', '#a52024') + R(-52, -200, 104, 30, c, 8), x, 300, 1, r) for x, r, c in ((280, -8, '#e8593b'), (420, 4, '#7a4ac2'), (550, 12, '#f6c744'))) )
put('tick_forest', bg('#cfe8d0') + ground(470, '#6fb94a') + tree(130, 280, 1.2) + tree(660, 300, 1.4) + tree(380, 250, 1) + circ(570, 130, 110, '#fff6e0') + g(el(0, 0, 40, 32, '#7a4a2a') + el(0, -26, 20, 16, '#3b2a1e') + ''.join(L(s * 18, y, s * 70, y + dy, 5) for s in (-1, 1) for y, dy in ((-10, -22), (0, -4), (10, 14), (18, 30))), 570, 130, 1.2))
put('well_sewage', bg('#cfe4f0') + ground(380, '#9ed27a') + el(400, 380, 190, 60, '#9a9aa6') + R(210, 300, 380, 90, '#b4b4bd', 0) + P('M210,380 Q400,450 590,380 L590,330 L210,330Z', '#b4b4bd') + el(400, 330, 190, 55, '#a0a0aa') + el(400, 335, 160, 38, '#7a5230') + ''.join(L(x, 330, x, 390, 3) for x in (260, 330, 400, 470, 540)) * 0
    + R(240, 160, 14, 160, '#8b5a2b', 4) + R(546, 160, 14, 160, '#8b5a2b', 4) + P('M225,170 L400,110 L575,170Z', '#c8693a') + P('M0,490 q100,-30 200,0 t200,0 t200,0 t200,0 L800,600 L0,600Z', '#8e6a3a') + Q('M0,530 q100,-30 200,0 t200,0 t200,0 t200,0', 4, '#6b4226'))

# ================= helpful microbes: keeping food =================
put('papad', table(470) + ''.join(g(circ(0, 0, 120, '#e8cf9c') + ''.join(dot(int(80 * math.cos(a)), int(70 * math.sin(a)), 4, '#8e6a3a') for a in [k * 1.1 for k in range(9)]), x, y, 1) for x, y in ((470, 330), (390, 300), (310, 280))) )
put('pickle_jar', table(490) + jar(400, 190, 280, 300, '#d9622b', '#c82020', .8, '#eaf6fb') + ''.join(R(330 + (k * 47) % 130, 270 + (k * 61) % 160, 40, 30, '#f6c744', 8) for k in range(8)) + R(330, 250, 140, 8, '#f3c63f', 3) * 0)
put('jam_jar', table(490) + jar(400, 190, 280, 300, '#a52035', '#e2a63b', .9, '#eaf6fb') + R(330, 300, 140, 100, '#f8efd8', 8) + circ(400, 350, 28, '#a52035'))
put('honey', table(490) + jar(400, 190, 280, 300, '#f0a92a', '#6b4226', .85, '#eaf6fb') + g(el(0, 0, 40, 26, YEL) + L(-10, -24, -10, 24, 8) + L(10, -24, 10, 24, 8) + el(-10, -34, 22, 12, '#dff0f7', -20) + el(12, -34, 22, 12, '#dff0f7', 20), 640, 260, 1.2) + g(R(-8, -150, 16, 220, '#8b5a2b', 6) + el(0, 80, 28, 36, '#8b5a2b'), 560, 360, 1, 15) * 0)
def fish(x, y, s=1, rot=0, f='#c9a063'):
    return g(el(0, 0, 100, 36, f) + P('M90,0 L140,-34 L140,34Z', f) + circ(-66, -6, 7, WHITE) + dot(-66, -6, 3) + Q('M-30,-14 Q0,0 -30,14', 3) + ''.join(L(k * 20 - 10, -34, k * 20, -50, 4) for k in range(3)), x, y, s, rot)
put('dried_fish', bg('#cfe4f0') + ground(430, '#e8cf9c') + L(80, 90, 720, 90, 6, '#6b4226') + ''.join(L(x, 90, x, 120, 4) + fish(x, 210, .8, 90, '#b58a4a') for x in (220, 400, 580)) * 1 + fish(400, 520, .9, 0, '#b58a4a') * 0 + R(0, 430, 800, 20, '#e8cf9c', 0) * 0)
put('curd_bowl', table(480) + katori(400, 300, 380, 170, WHITE) * 0 + bowl(400, 300, 400, 180, '#e86a5a') + el(400, 300, 200, 36, MILK) + el(400, 296, 150, 18, '#fffdf5') + g(R(-8, -90, 16, 130, STEEL, 6) + el(0, 60, 28, 20, STEEL), 560, 210, 1, 25) + ''.join(spark(x, y, .4, '#bfe3f5') for x, y in ((130, 160), (680, 120), (100, 330))))
put('uht_carton', bg('#dff0f7') + table(500) + P('M280,180 L520,180 L520,500 L280,500Z', WHITE) + P('M280,180 L340,100 L460,100 L520,180Z', '#e4e8ef') + P('M340,100 L460,100 L440,70 L360,70Z', '#bfe3f5') + R(280, 260, 240, 130, '#4aa3df', 0) + g(glass(0, 0, 80, 100, MILK, .8), 400, 280, 1) * 0 + circ(400, 325, 40, WHITE) + P('M400,300 L385,350 L415,350Z', '#4aa3df', 'style="opacity:0"') + text(400, 340, 'MILK', 's'))
put('milk_packet', bg('#dff0f7') + table(500) + P('M270,170 Q280,150 300,160 L500,160 Q520,150 530,170 L545,480 Q400,520 255,480Z', WHITE) + P('M270,170 L530,170 L532,200 L268,200Z', '#bfe3f5') + R(262, 300, 276, 110, '#4aa3df', 0) * 0 + P('M262,300 Q400,330 540,300 L545,400 Q400,430 258,400Z', '#4aa3df') + text(400, 380, 'MILK', 't') + steam(0, 0, 0))
put('raisins', table(470) + heap(400, 470, 560, 230, '#6b3a2a', '#8e5a3a', 0) + ''.join(el(250 + (k * 53) % 300, 400 + (k * 31) % 60 - (k % 4) * 30, 34, 20, '#5a2e22' if k % 2 else '#7a4430', (k * 37) % 180) for k in range(22)) + g(circ(0, 0, 40, '#8ac04a') + circ(-14, -14, 10, '#ffffff77'), 640, 130, 1) + g(circ(0, 0, 40, '#8ac04a') + circ(-14, -14, 10, '#ffffff77'), 700, 170, 1))
put('amla_murabba', table(490) + bowl(400, 280, 420, 200, '#e2a63b') + el(400, 280, 210, 36, '#f3c63f') + ''.join(g(circ(0, 0, 38, '#b7c872') + ''.join(Q(f'M0,0 L{34*math.cos(a):.0f},{34*math.sin(a):.0f}', 2.5) for a in [k * math.pi / 3 for k in range(6)]), x, y) for x, y in ((320, 275), (400, 262), (480, 278), (360, 295), (445, 298))))
put('lemon_pickle', table(490) + jar(400, 190, 280, 300, '#e8d070', '#c82020', .85, '#eaf6fb') + ''.join(g(el(0, 0, 38, 28, '#f6e24a') + L(-30, 0, 30, 0, 3) + L(0, -22, 0, 22, 3), 330 + (k * 47) % 140, 280 + (k * 53) % 140, 1, k * 40) for k in range(7)))
put('frozen_peas', bg('#d6ecf8') + P('M240,150 Q400,110 560,150 L580,500 Q400,540 220,500Z', '#e4f0f8') + ''.join(circ(260 + (k * 67) % 280, 260 + (k * 43) % 220, 24, GREEN) + dot(255 + (k * 67) % 280, 253 + (k * 43) % 220, 6, '#ffffff99') for k in range(18)) + ''.join(g(Q('M0,-30 L0,30 M-26,-15 L26,15 M-26,15 L26,-15', 6, '#4aa3df'), x, y, 1) for x, y in ((110, 180), (690, 250), (130, 430), (680, 450))))
put('rice_dabba', table(490) + R(190, 250, 420, 240, STEEL, 20) + el(400, 250, 210, 40, '#e4e8ef') + el(400, 245, 190, 30, '#fffdf5') + ''.join(el(300 + (k * 29) % 200, 240 + (k * 13) % 14, 12, 4, '#e8cf9c', k * 20) for k in range(14)) + R(190, 330, 420, 14, '#ffffff66', 0, 'style="stroke:none"') + g(R(-170, -22, 340, 44, STEEL, 16), 640, 130, 1, -12) * 0)
put('tomato_sauce', table(500) + bottle(400, 190, 200, 310, '#eaf6fb', '#e8593b', '#c82020', .85) + R(335, 330, 130, 100, '#f8efd8', 6) + circ(400, 380, 30, '#c82020') + L(400, 345, 408, 332, 5, DGREEN))
put('milk_powder', table(490) + tin(300, 230, 240, 260, '#4aa3df', WHITE) + heap(560, 490, 280, 130, MILK, WHITE, 10, 5) + g(el(0, 0, 50, 40, STEEL) + R(-8, -10, 160, 20, STEEL, 8), 600, 380, .8, -20) * 0 + g(R(-40, -26, 80, 52, STEEL, 20) + R(30, -10, 100, 20, STEEL, 8), 590, 340, 1, -20))
put('kokum', table(490) + bowl(400, 300, 440, 170, '#8e6a3a') + ''.join(g(P('M-50,0 Q0,-60 50,0 Q0,40 -50,0Z', '#4a1a3a') + Q('M-40,0 Q0,-30 40,0', 3, '#8a4a6a'), 270 + k * 62, 300 + (k % 2) * 14, 1, -20 + k * 12) for k in range(6)) + g(circ(0, 0, 50, '#6a2a5a') + Q('M-10,-48 q10,-22 22,0', 5, DGREEN), 640, 160, 1) + g(circ(0, 0, 50, '#6a2a5a'), 130, 190, .8))
put('idli_batter', table(480) + bowl(400, 250, 420, 220, '#e86a5a') + el(400, 250, 210, 40, MILK) + ''.join(bubble(300 + (k * 53) % 200, 240 + (k * 17) % 18, 8 + k % 3 * 3) for k in range(10)) + g(R(-8, -110, 16, 170, STEEL, 6) + el(0, 70, 34, 24, STEEL), 600, 150, 1, 20) + ''.join(bubble(x, y, 18) for x, y in ((250, 150), (280, 100), (230, 60))))
put('onions_vinegar', table(490) + jar(400, 190, 280, 300, '#f6e0ec', '#c8693a', .88, '#eaf6fb') + ''.join(g(Q('M-50,0 a50,30 0 1,0 100,0 a50,30 0 1,0 -100,0', 8, '#c8508a') + Q('M-28,0 a28,16 0 1,0 56,0 a28,16 0 1,0 -56,0', 6, '#e8a0c8'), 400 + (k % 2) * 30 - 15, 290 + k * 34, .8) for k in range(5)))
put('biscuits', table(490) + P('M170,180 L560,170 L580,490 L180,500Z', '#4aa3df') + P('M170,180 Q370,230 560,170 L545,150 Q370,200 185,160Z', '#bfe3f5') + circ(375, 340, 80, '#f0c07a') + ''.join(dot(375 + dx, 340 + dy, 4, '#c8803a') for dx, dy in ((-30, -20), (20, -30), (30, 20), (-20, 30), (0, 0))) + ''.join(g(circ(0, 0, 55, '#e2a85a') + ''.join(dot(dx, dy, 4, '#a8702a') for dx, dy in ((-20, -10), (15, -20), (20, 15), (-10, 20))), x, y) for x, y in ((650, 420), (700, 300))))

# ================= viruses: seven steps =================
def virus(x, y, r=46, rot=0, coat='#7a6ad8'):
    b = ''.join(L(x + r * math.cos(a), y + r * math.sin(a), x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a), 5) + circ(round(x + (r + 28) * math.cos(a)), round(y + (r + 28) * math.sin(a)), 8, '#f6c744') for a in [rot + k * math.pi / 5 for k in range(10)])
    return b + circ(x, y, r, coat) + Q(f'M{x-20},{y} q10,-20 20,0 t20,0', 5, '#fff')
def cellbase(y=330, recept=True):
    b = P(f'M-20,{y} Q400,{y-40} 820,{y} L820,620 L-20,620Z', '#f9d3dc') + Q(f'M-20,{y} Q400,{y-40} 820,{y}', 10, '#e86a8a')
    if recept: b += ''.join(g(Q('M0,0 L0,-26 M0,-26 L-12,-40 M0,-26 L12,-40', 6, '#e86a8a'), x, round(y - 40 * math.sin(math.pi * (x + 20) / 840) + 4), 1) for x in range(80, 760, 90))
    return b
def genome(x, y, col='#d8302f', s=1): return g(Q('M-40,0 q10,-30 20,0 t20,0 t20,0 t20,0', 7, col), x, y, s)
BGV = '#f3e6c8'
put('virus_attach', bg(BGV) + cellbase(380) + virus(400, 285, 56, .3) + Q('M400,305 L400,332', 4, INK) * 0)
put('virus_enter', bg(BGV) + cellbase(380) * 0 + P('M-20,360 Q250,345 330,370 Q400,470 470,370 Q550,345 820,360 L820,620 L-20,620Z', '#f9d3dc') + Q('M-20,360 Q250,345 330,370 Q400,470 470,370 Q550,345 820,360', 10, '#e86a8a') + circ(400, 395, 56, '#7a6ad8') + Q('M380,395 q10,-20 20,0 t20,0', 5, '#fff') + ''.join(L(400 + 56 * math.cos(a), 395 + 56 * math.sin(a), 400 + 80 * math.cos(a), 395 + 80 * math.sin(a), 5) + circ(round(400 + 84 * math.cos(a)), round(395 + 84 * math.sin(a)), 8, YEL) for a in [k * math.pi / 5 + math.pi for k in range(6)] ))
def shard(x, y, rot, col='#7a6ad8'): return g(P('M-28,-12 Q0,-30 28,-12 L22,10 Q0,22 -22,10Z', col), x, y, 1, rot)
put('virus_uncoat', bg(BGV) + cellbase(250, False) * 0 + P('M-20,120 Q400,80 820,120 L820,620 L-20,620Z', '#f9d3dc') + Q('M-20,120 Q400,80 820,120', 10, '#e86a8a') + ''.join(shard(400 + 130 * math.cos(a), 360 + 100 * math.sin(a), math.degrees(a) + 90) for a in [k * math.pi / 3 + .3 for k in range(6)]) + genome(400, 360, s=2.2))
def ribo(x, y, s=1): return g(el(0, 12, 26, 14, '#c9a0dc') + el(0, -8, 20, 12, '#e4c4ee'), x, y, s)
put('virus_read', bg(BGV) + P('M-20,90 Q400,50 820,90 L820,620 L-20,620Z', '#f9d3dc') + Q('M-20,90 Q400,50 820,90', 10, '#e86a8a') + genome(150, 250, s=2) + Q('M230,250 Q300,230 340,300', 6, '#d8302f') + ribo(360, 330, 1.6) + ribo(520, 400, 1.6) + ribo(260, 460, 1.4)
    + ''.join(circ(x, y, 15, c) for x, y, c in ((430, 285, '#6fb94a'), (470, 270, '#f6c744'), (520, 340, '#4aa3df'), (600, 330, '#6fb94a'))) + Q('M430,285 L470,270 L520,340', 4) )
put('virus_copy', bg(BGV) + P('M-20,90 Q400,50 820,90 L820,620 L-20,620Z', '#f9d3dc') + Q('M-20,90 Q400,50 820,90', 10, '#e86a8a') + genome(190, 250, s=1.6) + genome(190, 330, s=1.6) + arrow(300, 250, 390, 250) * 0 + ''.join(genome(x, y, '#d8302f', 1.5) for x, y in ((450, 200), (620, 230), (500, 320), (660, 340), (240, 450), (400, 440), (560, 460), (680, 470))) + ''.join(arrow(x, 295, x, 305) for x in ()))
def partcap(x, y, r, frac, rot=0):
    return circ(x, y, r, '#f9d3dc') * 0 + P(f'M{x},{y} L{x+r*math.cos(rot)},{y+r*math.sin(rot)} A{r},{r} 0 {1 if frac>.5 else 0},1 {x+r*math.cos(rot+2*math.pi*frac):.0f},{y+r*math.sin(rot+2*math.pi*frac):.0f}Z', '#7a6ad8')
put('virus_assemble', bg(BGV) + P('M-20,90 Q400,50 820,90 L820,620 L-20,620Z', '#f9d3dc') + Q('M-20,90 Q400,50 820,90', 10, '#e86a8a') + ''.join(circ(x, y, 56, '#fdf1f4') + genome(x, y, s=.9) + partcap(x, y, 56, f, 0) for x, y, f in ((200, 280, .2), (400, 350, .55), (600, 280, .95))) * 0
    + ''.join(circ(x, y, 56, '#fdf1f4') + genome(x, y, s=1) for x, y in ((200, 330), (400, 400))) + circ(600, 330, 56, '#7a6ad8') + genome(600, 330, '#fff', 1) + P('M200,330 m-56,0 a56,56 0 0 1 56,-56 L200,330Z', '#7a6ad8') + P('M400,400 m-56,0 a56,56 0 0 1 112,0 Z', '#7a6ad8') + ''.join(shard(x, y, r) for x, y, r in ((120, 200, 20), (300, 210, -30), (480, 250, 50))))
put('virus_leave', bg(BGV) + P('M120,260 Q60,140 250,130 Q400,60 560,130 Q760,150 700,300 Q760,450 560,500 Q400,580 240,500 Q70,470 120,260Z', '#f9d3dc') + Q('M120,260 Q60,140 250,130 Q400,60 560,130 Q760,150 700,300', 10, '#e86a8a') + Q('M700,300 Q760,450 560,500 Q400,580 240,500 Q70,470 120,260', 10, '#e86a8a', ) + Q('M690,230 L740,210 M700,300 L760,300', 8, BGV) * 0
    + ''.join(circ(x, y, 34, '#7a6ad8') + Q(f'M{x-14},{y} q7,-12 14,0 t14,0', 4, '#fff') for x, y in ((300, 280), (430, 330), (350, 400))) + ''.join(circ(x, y, 34, '#7a6ad8') + Q(f'M{x-14},{y} q7,-12 14,0 t14,0', 4, '#fff') for x, y in ((770, 120), (780, 480), (60, 80))) * 0 + ''.join(arrow(x1, y1, x2, y2) for x1, y1, x2, y2 in ((600, 300, 700, 250), (590, 360, 700, 440), (200, 200, 120, 120))))

# ================= brain =================
def brain(cx, cy, s=1, outer='#e59ab0', inner='#f6c9d4'):
    b = P('M-190,20 Q-220,-80 -130,-120 Q-60,-190 40,-150 Q140,-170 190,-90 Q230,-20 170,50 Q150,110 60,100 Q30,115 10,100 Q-60,120 -110,90 Q-190,80 -190,20Z', outer)
    b += P('M-150,20 Q-170,-60 -110,-90 Q-50,-140 40,-110 Q120,-125 150,-70 Q180,-20 130,30 Q110,70 50,65 Q-30,80 -90,60 Q-150,60 -150,20Z', inner)
    b += ''.join(Q(d, 5, '#b86a82') for d in ('M-110,-60 q40,-30 70,0 t60,10', 'M-130,0 q50,-20 70,20 t70,0', 'M40,-70 q40,20 80,0', 'M-60,40 q40,-10 70,10 t60,-10', 'M60,0 q30,-20 60,10'))
    return g(b, cx, cy, s)
put('cortex', bg('#dff0f7') + brain(400, 290, 1.7) + Q('M232,240 Q232,100 400,100', 6, '#fff') * 0)
def skull(x, y, s=1):
    b = P('M-170,-20 Q-170,-170 0,-175 Q170,-170 170,-20 Q165,40 110,70 L110,130 L-110,130 L-110,70 Q-165,40 -170,-20Z', '#f3ead4') + el(-70, -10, 44, 52, '#2b2b36') + el(70, -10, 44, 52, '#2b2b36') + P('M0,30 L-22,80 L22,80Z', '#2b2b36')
    b += ''.join(R(-100 + k * 40, 98, 34, 50, '#f3ead4', 6) for k in range(6)) + Q('M-150,-80 Q0,-130 150,-80', 4, '#bfb69a')
    return g(b, x, y, s)
put('skull', bg('#dff0f7') + skull(400, 290, 1.3))
put('csf', bg('#dff0f7') + P('M110,330 Q80,60 400,60 Q720,60 690,330 Q680,500 400,520 Q120,500 110,330Z', '#bfe3f5') + brain(400, 290, 1.25) + ''.join(drop(x, y, .6, '#7fc4ee') for x, y in ((170, 420), (630, 420), (200, 150), (610, 160))))

# ================= speed =================
put('continent', bg('#bfe3f5') + circ(400, 300, 250, BLUE) + P('M260,200 Q330,130 440,170 Q500,230 460,300 Q400,360 330,330 Q240,290 260,200Z', GREEN) + P('M480,380 Q560,340 610,400 Q580,470 500,450Z', GREEN) + Q('M610,330 Q680,300 720,250', 8, RED) + g(P('M0,0 L-26,-14 L-26,14Z', RED), 724, 248, 1, -40) + Q('M300,160 L330,330', 5, '#8e6a3a') * 0)
put('bamboo', bg('#e0f0f7') + ground(500, '#9ed27a') + ''.join(g(R(-22, -420, 44, 440, c, 10) + ''.join(R(-26, -400 + k * 90, 52, 14, '#3f7d35', 4) for k in range(5)) + leaf(40, -380, 60, 20, -30) + leaf(-40, -240, 60, 20, 210), x, 500, 1) for x, c in ((200, '#6fb94a'), (330, '#7bc652'), (470, '#6fb94a'))) + g(R(-18, -150, 36, 170, '#a8d86a', 10) + ''.join(R(-22, -130 + k * 60, 44, 12, '#6fa83a', 4) for k in range(3)) + P('M-18,-150 Q0,-200 18,-150Z', '#a8d86a'), 600, 500, 1) + L(660, 260, 660, 480, 4) * 0)
put('snail', bg('#dff0f7') + ground(450, '#9ed27a') + el(400, 428, 270, 28, '#d4b27a') + P('M600,425 Q660,425 660,360 Q660,315 650,285 L655,240 L638,238 L628,290 L600,245 L588,252 L610,320 Q612,395 560,425Z', '#d4b27a') + dot(642, 242, 7, INK)
    + circ(330, 320, 130, '#a9794a') + Q('M330,320 a20,20 0 0 1 40,0 a40,40 0 0 1 -80,0 a65,65 0 0 1 130,0 a90,90 0 0 1 -180,0', 7, '#6b4226'))
put('bicycle', bg('#dff0f7') + ground(470, '#cfd2d8') + circ(240, 380, 110, '#fff') * 0 + f'<circle cx="240" cy="390" r="95" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="560" cy="390" r="95" fill="none" stroke="{INK}" stroke-width="12"/>' + ''.join(L(240, 390, 240 + 90 * math.cos(a), 390 + 90 * math.sin(a), 2) + L(560, 390, 560 + 90 * math.cos(a), 390 + 90 * math.sin(a), 2) for a in [k * math.pi / 6 for k in range(12)]) + Q('M240,390 L330,260 L470,260 L560,390 M330,260 L400,390 L240,390 M470,260 L400,390', 12, '#e8593b') + Q('M470,260 L490,200 L540,200 M330,260 L320,225 M290,225 L360,225', 10, INK) + circ(400, 390, 26, STEEL))
put('bus', bg('#dff0f7') + ground(480, '#8f8f98') + R(80, 170, 640, 280, '#f6c744', 24) + R(80, 330, 640, 40, '#e8593b', 0) + ''.join(R(120 + k * 110, 210, 90, 90, SKY, 10) for k in range(4)) + R(570, 210, 120, 190, SKY, 10) + wheel(220, 460, 56) + wheel(570, 460, 56) + circ(710, 400, 14, YEL) + R(100, 150, 560, 30, '#e8593b', 8) * 0)
put('jet', bg('#8fd0f0') + cloud(180, 140, 1.1) + cloud(650, 480, 1.2) + plane(400, 300, 1.2, -8) + ''.join(Q(f'M{40 + k * 30},{440 - k * 10} l180,-20', 6, '#ffffffaa') for k in range(3)) * 0)
put('sound_bell', bg('#fff6e0') + P('M260,440 Q260,200 400,160 Q540,200 540,440Z', '#e2a63b') + R(240, 435, 320, 36, '#e2a63b', 10) + circ(400, 490, 32, '#8b5a2b') + circ(400, 150, 18, '#8b5a2b') + L(400, 168, 400, 190, 8) + ''.join(Q(f'M{x},{280 + dy} q{s * 30},-40 0,-80 M{x + s * 30},{300 + dy} q{s * 40},-60 0,-120', 7, '#4aa3df') for x, s, dy in ((130, -1, 40), (670, 1, 40))))
put('light_sun_earth', bg(NAVY) + stars(30) + circ(120, 300, 150, YEL) + circ(120, 300, 175, ORG) * 0 + ''.join(L(120 + 160 * math.cos(a), 300 + 160 * math.sin(a), 120 + 200 * math.cos(a), 300 + 200 * math.sin(a), 8, YEL) for a in [k * math.pi / 7 - 1.1 for k in range(9)]) + Q('M290,300 L610,300', 14, '#fff3c4') + Q('M290,300 L610,300', 5, YEL) + circ(680, 300, 60, BLUE) + P('M650,270 Q690,255 710,285 Q690,330 655,310Z', GREEN) + arrow(560, 255, 640, 255) * 0)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items():
        open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

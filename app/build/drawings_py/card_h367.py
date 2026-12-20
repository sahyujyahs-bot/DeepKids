"""Card-front pictures for science L5 changes, chemistry, day-night-seasons and ecology units (kitchen science,
reversible changes, metals and colours, reaction energy, rhythms of nature, seasons, biodiversity, decomposers).
python3 app/build/drawings_py/card_h367.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, butterfly, leaf, INK
import card_h357 as H
from card_h357 import P, R, L, Q, table, flame, drop, steam, bowl, glass, pan, spark, bubble, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN, GOLD, TAN, MILK, WATER

D = {}
def put(key, body): D[key] = wrap(body)
for _k in ('batter_risen', 'boil_pan', 'candle', 'diya_wax', 'egg_boiled', 'ice_melt', 'ice_tray', 'lpg_stove', 'matchstick', 'rust_gate',
           'wet_cloth', 'butter_melted', 'curd'):
    D[_k] = H.D[_k]
def bgr(c, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{c}"/>'
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%420+10}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def cloud(x, y, s=1, f='#fff'):
    return g(el(0, 0, 90, 38, f) + el(-60, 14, 50, 28, f) + el(60, 14, 50, 28, f) + el(0, -28, 52, 36, f), x, y, s)
def rain(x0, x1, y0, y1, n=14):
    return ''.join(L(x0 + (x1 - x0) * k / n + (k % 3) * 9, y0 + (k * 37) % 50, x0 + (x1 - x0) * k / n - 12 + (k % 3) * 9, y0 + 36 + (k * 37) % 50, 6, '#4a8fc9') for k in range(n + 1))
def jar(x, y, w, h, liq, lev=.8, lid='#c0392b', items=''):
    b = R(x - w / 2, y, w, h, '#eef6fa', 28) + R(x - w / 2 + 6, y + h * (1 - lev), w - 12, h * lev - 6, liq, 22) + items
    return b + R(x - w / 2 + 10, y - 34, w - 20, 44, lid, 8) + L(x - w / 2 + 22, y + 40, x - w / 2 + 22, y + h - 40, 7, '#ffffffaa')
def fish(x, y, s=1, col='#b8a07a', rot=0, eye=True):
    b = P('M-90,0 Q-30,-45 50,-8 L95,-40 L95,40 L50,8 Q-30,45 -90,0Z', col) + Q('M-60,0 Q-70,-6 -60,-14', 4)
    b += P('M-10,-30 Q10,-60 30,-22Z', col) + L(-40, -22, -40, 22, 3) + L(-10, -24, -10, 24, 3) + L(20, -16, 20, 16, 3)
    return g(b + (circ(-68, -6, 7, WHITE) + dot(-68, -6, 3) if eye else ''), x, y, s, rot)
def chilli(x, y, rot, s=1, col=RED):
    return g(P('M-80,0 Q-30,-22 40,-4 Q80,6 100,40 Q60,24 20,24 Q-40,24 -80,0Z', col) + P('M-84,-4 L-100,-14 L-104,6 L-84,10Z', DGREEN) + L(-104, -4, -122, -18, 6, DGREEN), x, y, s, rot)
def gem(cx, cy, r, col, light, dark):
    pts = [(-r, -.3 * r), (-.55 * r, -.8 * r), (.55 * r, -.8 * r), (r, -.3 * r), (0, .95 * r)]
    b = poly([(cx + a, cy + c) for a, c in pts], col)
    b += poly([(cx + a, cy + c) for a, c in ((-.55 * r, -.8 * r), (.55 * r, -.8 * r), (.3 * r, -.3 * r), (-.3 * r, -.3 * r))], light)
    b += poly([(cx + a, cy + c) for a, c in ((-r, -.3 * r), (-.3 * r, -.3 * r), (0, .95 * r))], dark)
    b += poly([(cx + a, cy + c) for a, c in ((r, -.3 * r), (.3 * r, -.3 * r), (0, .95 * r))], dark)
    return b + L(cx - .55 * r, cy - .8 * r, cx - .3 * r, cy - .3 * r, 3) + L(cx + .55 * r, cy - .8 * r, cx + .3 * r, cy - .3 * r, 3)
def bird(col, belly, wing, beak=YEL, x=400, y=300, s=1):
    b = L(-30, 55, -30, 120, 6, ORG) + L(20, 55, 20, 120, 6, ORG) + L(-60, 120, 0, 120, 6, ORG) + L(-10, 120, 50, 120, 6, ORG)
    b += P('M-90,-10 L-210,-50 L-200,10 L-210,40 L-80,30Z', col) + el(0, 0, 110, 65, col, -10) + el(20, 20, 70, 36, belly, -10)
    b += circ(105, -50, 44, col) + P('M140,-60 L200,-40 L140,-30Z', beak) + circ(115, -56, 9, WHITE) + dot(115, -56, 4) + el(-30, 0, 70, 34, wing, 10)
    return g(b, x, y, s)
def petals(cx, cy, n, r, pr, col, rot=0, centre=YEL, cr=18):
    b = ''.join(el(cx + r * math.cos(math.radians(rot + 360 * k / n)), cy + r * math.sin(math.radians(rot + 360 * k / n)), pr, pr * .55, col, rot + 360 * k / n) for k in range(n))
    return b + circ(cx, cy, cr, centre)
def palm(x, y, s=1):
    b = P('M-14,0 Q-30,-150 0,-300 L20,-296 Q-4,-150 22,0Z', '#a9794a')
    for a in (-160, -120, -60, -20, 20, 160):
        ra = math.radians(a)
        b += P(f'M0,-300 Q{140*math.cos(ra)*.6:.0f},{-300+140*math.sin(ra)*.6-60:.0f} {150*math.cos(ra):.0f},{-300+110*math.sin(ra)+20:.0f} Q{80*math.cos(ra):.0f},{-300+40*math.sin(ra):.0f} 0,-296Z', '#3f9a3a')
    return g(b + circ(2, -296, 14, '#7a4a2a'), x, y, s)
def blades(x0, x1, y, n, h, col='#4f9a3a', col2='#7ab648'):
    return ''.join(P(f'M{x0+(x1-x0)*k/n:.0f},{y} Q{x0+(x1-x0)*k/n+((k*13)%30-15):.0f},{y-h*.6:.0f} {x0+(x1-x0)*k/n+((k*7)%40-20):.0f},{y-h+(k*11)%40:.0f} Q{x0+(x1-x0)*k/n+14:.0f},{y-h*.5:.0f} {x0+(x1-x0)*k/n+16:.0f},{y}Z', col if k % 2 else col2) for k in range(n))
def pile(cx, y, w, h, col, spots, n=60, sz=9):
    b = P(f'M{cx-w/2},{y} Q{cx-w/4},{y-h*1.4} {cx},{y-h} Q{cx+w/4},{y-h*1.4} {cx+w/2},{y} Z', col)
    return b + ''.join(dot(cx + ((k * 53) % int(w * .7)) - w * .35, y - 8 - ((k * 29) % int(h * .8)), 3, spots) for k in range(n))

# ---------- kitchen science ----------
put('papad', bgr('#bfe3f5', 0, 330) + bgr('#c8a06a', 330, 270) + L(0, 330, 800, 330, 4) + g(circ(0, 0, 40, YEL) + ''.join(L(52 * math.cos(a * .785), 52 * math.sin(a * .785), 74 * math.cos(a * .785), 74 * math.sin(a * .785), 6, ORG) for a in range(8)), 680, 100)
    + el(300, 460, 190, 70, '#f3e2b3') + ''.join(dot(240 + k * 37 % 130, 440 + k * 23 % 40, 4, '#6b4226') for k in range(12))
    + el(490, 420, 170, 62, '#f7ebc4') + ''.join(dot(430 + k * 41 % 130, 400 + k * 19 % 36, 4, '#6b4226') for k in range(10)))
put('karuvadu', bgr('#e8cf9c') + L(40, 120, 760, 120, 8, '#7a4a2a') + ''.join(L(x, 120, x, y - 10, 4) for x, y in ((180, 230), (400, 290), (620, 230)))
    + fish(180, 300, .75, '#b8a07a', 90) + fish(400, 360, .9, '#c4ab82', 90) + fish(620, 300, .75, '#b8a07a', 90))
put('jam_jar', R(0, 480, 800, 120, '#d9b27c', 0) + L(0, 480, 800, 480, 4) + jar(400, 190, 260, 290, '#b8203a', .9, '#e2a63b') + R(300, 300, 200, 110, '#fff6e0', 10) + circ(400, 355, 34, '#b8203a') + Q('M400,325 q10,-20 24,-14', 5, DGREEN))
put('honey_jar', R(0, 480, 800, 120, '#d9b27c', 0) + L(0, 480, 800, 480, 4) + jar(400, 190, 260, 290, '#e8a317', .92, '#8a5a2b')
    + poly([(400 + 40 * math.cos(math.radians(60 * k + 30)), 350 + 40 * math.sin(math.radians(60 * k + 30))) for k in range(6)], '#fff3c4'))
put('raisins', table(460) + bowl(400, 300, 380, 160, '#fff3c4') + ''.join(el(250 + (k * 67) % 300, 290 - (k * 31) % 50 - (k % 2) * 8, 24, 14, '#5a2a4a' if k % 3 else '#7a3a5a', (k * 40) % 180) for k in range(24)))
put('red_chillies', bgr('#c8a06a') + L(0, 80, 800, 80, 4) + chilli(230, 200, -10, 1.2) + chilli(520, 190, 15, 1.2) + chilli(300, 330, 170, 1.2, '#b8302a') + chilli(560, 340, -160, 1.2, '#c8402a') + chilli(380, 470, 8, 1.2, '#b8302a'))
put('dal_tin', table(470) + R(260, 220, 280, 250, STEEL, 16) + el(400, 220, 140, 26, '#e4e8ef') + R(300, 300, 200, 100, '#fff6e0', 8) + text(400, 365, 'DAL', 't') + L(280, 250, 280, 440, 8, '#ffffffaa')
    + pile(630, 470, 160, 70, '#e8a82a', '#b5801a', 40) + el(130, 440, 70, 22, STEEL) + P('M70,440 Q130,520 190,440Z', STEEL))
put('jaggery', table(470) + poly([(250, 330), (450, 330), (450, 460), (250, 460)], '#b5651d') + poly([(250, 330), (330, 260), (530, 260), (450, 330)], '#d98a3a') + poly([(450, 330), (530, 260), (530, 390), (450, 460)], '#8a4a14')
    + ''.join(dot(260 + k * 29 % 180, 350 + k * 41 % 100, 4, '#8a4a14') for k in range(9)))
put('pickle_onion', R(0, 480, 800, 120, '#d9b27c', 0) + L(0, 480, 800, 480, 4) + jar(400, 170, 280, 310, '#f0e6d8', .9, '#8a5a2b', ''.join(circ(330 + (k % 3) * 70, 260 + (k // 3) * 75, 32, '#c0508a' if k % 2 else '#d878a8') for k in range(6))))
put('pickle_green', R(0, 480, 800, 120, '#d9b27c', 0) + L(0, 480, 800, 480, 4) + jar(400, 170, 280, 310, '#f0e6d8', .9, '#8a5a2b', ''.join(g(P('M-60,0 Q0,-16 50,0 Q60,4 66,18 Q30,10 0,10 Q-30,10 -60,0Z', '#4fae3a') + L(-62, -4, -76, -12, 5, DGREEN), 400, 240 + k * 55, .9, -8 + k * 6) for k in range(4))))
put('pickle_lime', R(0, 480, 800, 120, '#d9b27c', 0) + L(0, 480, 800, 480, 4) + jar(400, 170, 280, 310, '#e8c44a', .9, '#8a5a2b', ''.join(el(340 + (k % 2) * 110, 260 + (k // 2) * 70, 48, 34, '#8ac03a' if k % 2 else '#a8d048', k * 20) for k in range(4)) + ''.join(dot(380 + k * 23 % 90, 250 + k * 31 % 130, 4, '#ffffffbb') for k in range(8))))
put('milk_packet', table(480) + P('M240,130 Q400,100 560,130 L560,200 Q580,300 560,420 L560,450 Q400,480 240,450 L240,420 Q220,300 240,200Z', '#e8f4fb')
    + R(240, 130, 320, 24, '#bfe3f5', 4) + R(240, 430, 320, 24, '#bfe3f5', 4) + text(400, 290, 'MILK', 't') + drop(400, 360, 1.5, BLUE))
put('frozen_peas', bgr('#dff1fa') + P('M230,120 Q400,90 570,120 L570,160 Q590,300 570,440 L570,470 Q400,500 230,470 L230,440 Q210,300 230,160Z', '#4a8fd0') + R(230, 120, 340, 26, '#2f6aa8', 4)
    + ''.join(circ(330 + (k % 4) * 46, 290 + (k // 4) * 52 - (k % 2) * 10, 22, '#6fb94a') for k in range(12)) + text(400, 230, 'PEAS', 't') + spark(640, 170, 1.4, WHITE) + spark(150, 400, 1.1, WHITE))
put('sardine_tin', table(460) + el(400, 330, 280, 140, STEEL) + el(400, 322, 250, 116, '#e8c44a') + ''.join(fish(300 + k * 90, 300 + k * 6, .38, '#9fb4c8', 100, False) for k in range(3)) + ''.join(fish(345 + k * 90, 360 - k * 4, .38, '#b8c8d8', -100, False) for k in range(3)) + circ(640, 330, 22, GOLD))
put('fish_ice', bgr('#dff1fa') + ''.join(R(60 + (k * 97) % 560 + (k % 3) * 20, 330 + (k // 6) * 70 + (k % 2) * 30, 120, 90, '#e4f4fc', 14) for k in range(14)) + fish(400, 280, 1.3, '#8fa6bc', 0) + spark(650, 120, 1.3, '#4aa3df'))
put('sambar_bowl', table(470) + bowl(400, 290, 420, 180, '#c8693a') + el(400, 292, 208, 30, '#c8802a') + ''.join(circ(300 + (k * 61) % 200, 292 + (k % 2) * 6, 14, c) for k, c in enumerate(('#f28c28', '#6fb94a', '#e8c44a', '#a8452a', '#f28c28', '#6fb94a'))) + spark(640, 160, 1.5, '#4aa3df'))
# ---------- reversible ----------
put('rubber_band', table(470) + R(180, 230, 30, 150, '#8f8f98', 6) + R(590, 230, 30, 150, '#8f8f98', 6) + el(400, 305, 225, 30, 'none', 0, 'style="stroke:#e8593b;stroke-width:14"')
    + el(400, 305, 225, 30, 'none', 0, 'style="stroke:#1f2440;stroke-width:3;stroke-opacity:.0"') + L(195, 290, 605, 290, 3, '#f4b09c'))
put('smashed_glass', table(430) + ''.join(poly([(x, y), (x + 70 * s, y + 20), (x + 20 * s, y + 70)], '#bfe3f5') for x, y, s in ((200, 400, 1), (320, 430, -1), (420, 410, 1), (540, 440, -1), (300, 480, 1)))
    + P('M280,300 L330,380 L360,300 L400,390 L440,300 L470,380 L520,300 L500,430 L300,430Z', '#bfe3f5') + L(330, 330, 335, 400, 5, '#ffffffaa') + spark(560, 330, 1, WHITE) + spark(220, 330, 1, WHITE))
put('chulha', bgr('#e8cf9c') + P('M170,470 L170,250 Q170,200 260,200 L540,200 Q630,200 630,250 L630,470Z', '#a9794a') + P('M260,470 L260,340 Q400,260 540,340 L540,470Z', '#2b2d3a')
    + L(300, 440, 500, 400, 30, '#6b4226') + L(300, 400, 500, 440, 30, '#7a4a2a') + flame(360, 410, 1.2) + flame(440, 400, 1.4) + flame(400, 380, 1.1) + steam(330, 170, 3, 70))
D['chulha_log'] = D.pop('chulha')
put('rusty_nail', table(470) + g(R(-8, -170, 16, 330, '#8f8f98', 3) + P('M-8,160 L8,160 L0,200Z', '#8f8f98') + R(-36, -190, 72, 22, '#8f8f98', 6)
    + ''.join(el(0, -110 + k * 55, 14 - k % 2 * 3, 22, '#b5601a') for k in range(5)) + ''.join(el(-14, -60 + k * 70, 12, 18, '#8a4a14') for k in range(3)), 400, 290, 1.1, 70))
put('egg_fry', table(480) + pan(400, 380, 380, 90) + P('M250,360 Q300,330 360,350 Q420,320 480,350 Q550,340 540,390 Q480,420 400,408 Q320,425 260,400Z', WHITE) + circ(400, 372, 40, '#f6b01c') + L(380, 360, 392, 352, 5, '#fff3c4'))
put('clay_diya', table(470) + P('M210,330 Q240,450 400,450 Q560,450 590,330 Q500,350 400,350 Q300,350 210,330Z', '#c8693a') + P('M560,340 Q640,320 690,300 Q660,350 580,380Z', '#c8693a') + el(400, 330, 190, 34, '#a8532a') + el(400, 334, 120, 14, '#8a3e1e')
    + L(250, 380, 300, 420, 6, '#e08a5a'))

# ---------- metals and colours ----------
put('ruby', bgr('#fff0f0') + gem(400, 300, 190, '#d7192f', '#f0707a', '#a50f22'))
put('emerald', bgr('#eef8ee') + gem(400, 300, 190, '#1fa05a', '#74d49a', '#12733f'))
put('sapphire', bgr('#eef2fc') + gem(400, 300, 190, '#2f5fc8', '#8aa8ec', '#1f3f98'))
put('blood_drop', bgr('#fff0f0') + g(P('M0,-170 C70,-70 110,-10 110,50 A110,110 0 0 1 -110,50 C-110,-10 -70,-70 0,-170Z', '#c8102e') + Q('M-60,40 Q-62,80 -30,100', 10, '#ffffff88'), 400, 320, 1.4))
put('mango_leaf', bgr('#eef8e6') + g(P('M-300,0 Q-100,-110 300,-6 Q-100,110 -300,0Z', '#3f9a3a') + L(-300, 0, 300, -6, 8, '#a8d878') + ''.join(L(-200 + k * 70, -2, -150 + k * 70, s * 60, 4, '#a8d878') for k in range(6) for s in (-1, 1)) + L(-300, 0, -340, 14, 10, '#7a4a2a'), 400, 300, 1.2, -12))
put('turmeric', table(450) + ''.join(g(P('M-90,0 Q-70,-24 70,-18 Q100,-10 96,12 Q70,26 -70,22Q-90,18 -90,0Z', '#e89a1a') + L(-30, -16, -30, 20, 3) + L(20, -16, 20, 20, 3), x, y, 1, r) for x, y, r in ((250, 380, -15), (480, 400, 10), (360, 320, 25)))
    + pile(620, 450, 220, 110, '#f2b01e', '#c8861a', 30))
put('beetroot', bgr('#fff0f4') + ''.join(leaf(300 + k * 26, 205, 26, 75, k * 22, '#3f9a3a') for k in range(-1, 2)) + circ(300, 400, 120, '#8a1a4a') + L(300, 520, 300, 560, 6) + circ(550, 400, 120, '#8a1a4a')
    + circ(550, 400, 100, '#c8286a') + circ(550, 400, 70, '#8a1a4a') + circ(550, 400, 40, '#c8286a') + circ(550, 400, 12, '#8a1a4a'))
put('jeans', bgr('#eef4fc') + P('M230,120 L570,120 L610,520 L440,520 L400,260 L360,520 L190,520Z', '#2f5fc8') + R(230, 100, 340, 40, '#2a4fa8', 4) + L(400, 140, 400, 260, 5) + P('M250,170 L330,170 L330,240 L290,262 L250,240Z', '#4a7fe0') + P('M550,170 L470,170 L470,240 L510,262 L550,240Z', '#4a7fe0')
    + ''.join(L(x, y1, x2, y2, 3, '#f6c744') for x, y1, x2, y2 in ((255, 520, 232, 140), (545, 520, 568, 140))) + circ(400, 160, 10, GOLD))
put('bromine', bgr('#fff0e8') + P('M350,110 L450,110 L450,230 L600,480 Q620,520 570,520 L230,520 Q180,520 200,480 L350,230Z', '#eef6fa') + P('M262,400 L538,400 L600,480 Q620,520 570,520 L230,520 Q180,520 200,480Z', '#7a2a14')
    + ''.join(circ(380 + k * 22, 330 - (k % 3) * 40, 22 + k % 2 * 6, '#c8502a88') for k in range(4)) + R(335, 80, 130, 36, '#8a5a2b', 6) + text(400, 480, 'Br', 't'))
# ---------- reaction energy ----------
put('camphor', table(440) + el(400, 420, 250, 56, '#c8a032') + el(400, 410, 220, 44, '#e2c04a') + poly([(370, 400), (430, 400), (430, 350), (370, 350)], WHITE) + flame(400, 320, 1.6) + spark(280, 250, 1, YEL) + spark(520, 230, 1, YEL))
put('soda_vinegar', table(470) + glass(400, 190, 220, 280, '#f0e6d8', .6) + ''.join(bubble(330 + (k * 37) % 150, 250 + (k * 53) % 150, 10 + k % 3 * 4) for k in range(9)) + pile(620, 470, 150, 70, WHITE, '#c9ced8', 20) + el(580, 455, 50, 14, STEEL))
# ---------- day and night ----------
put('squirrel', bgr('#bfe3f5') + R(0, 430, 800, 170, '#c8a06a', 0) + L(0, 430, 800, 430, 5)
    + g(P('M-200,10 Q-330,-60 -260,-170 Q-160,-230 -120,-90 Q-170,-60 -130,-10Z', '#8a6a4a') + el(0, 0, 150, 80, '#8a6a4a') + ''.join(L(-40 + k * 55, -70, -20 + k * 55, 66, 8, '#f3e0c0') for k in range(3))
        + el(40, 50, 100, 36, '#f3e0c0') + circ(150, -30, 52, '#8a6a4a') + circ(168, -34, 9, WHITE) + dot(172, -34, 4) + dot(202, -16, 6) + P('M125,-72 L140,-110 L160,-70Z', '#8a6a4a')
        + el(110, 70, 36, 22, '#8a6a4a') + el(-70, 80, 40, 20, '#8a6a4a'), 400, 340, .9))
put('honeybee', bgr('#fff6c8') + petals(400, 440, 8, 90, 60, '#e8593b', 0, '#f6c744', 40) + g(el(0, 0, 100, 60, '#f6c744') + ''.join(R(-40 + k * 40, -56, 20, 112, INK, 2) for k in range(2)) + circ(105, 0, 40, '#3a3a3a') + dot(120, -10, 7, WHITE)
    + el(-20, -90, 70, 36, '#e8f4fb', -30) + el(30, -92, 60, 30, '#e8f4fb', -10) + L(130, -30, 160, -80, 5), 400, 230, 1.2, -10))
put('butterfly', bgr('#fff0d8') + petals(400, 470, 6, 80, 60, '#e87fb0', 0, YEL, 34) + butterfly(400, 260, 2.4))
put('lotus', bgr('#bfe3f5') + R(0, 350, 800, 250, '#4a8fd0', 0) + L(0, 350, 800, 350, 4) + el(180, 420, 120, 36, '#4f9a3a') + el(640, 470, 130, 40, '#4f9a3a') + L(400, 330, 400, 460, 10, DGREEN)
    + ''.join(el(400 + 70 * math.sin(math.radians(a)), 300 - 20 * abs(math.cos(math.radians(a))), 40, 100, '#f4a6b8', a) for a in (-60, 60, -30, 30)) + el(400, 270, 40, 100, '#f8c4d0') + el(400, 340, 160, 22, '#f4a6b8'))
put('rooster', bgr('#ffd9a0') + R(0, 470, 800, 130, '#8fc26a', 0) + bird('#c8502a', '#e8a82a', '#8a2a1a', '#f6c744', 380, 330, 1.2) + circ(560, 206, 16, RED) + circ(540, 200, 14, RED) + circ(520, 200, 12, RED) + circ(565, 262, 16, RED))
put('crow', bgr('#ffe0b8') + L(0, 450, 800, 450, 14, '#7a4a2a') + bird('#2b2d3a', '#3a3d4a', '#1f2230', '#4a4d57', 400, 320, 1.15))
put('robin', bgr('#ffd9a0') + P('M0,480 L800,480 L800,600 L0,600Z', '#b5651d') + L(0, 480, 800, 480, 5) + bird('#2b2d3a', '#2b2d3a', '#ffffff', '#4a4d57', 400, 330, 1.15) + el(430, 345, 60, 22, WHITE, 10))
put('boats', bgr('#ffd9a0', 0, 360) + R(0, 360, 800, 240, '#4a8fd0', 0) + L(0, 360, 800, 360, 4) + circ(580, 360, 80, ORG)
    + g(P('M-170,0 L170,0 L120,70 L-120,70Z', '#c8502a') + L(0, 0, 0, -180, 8, '#7a4a2a') + P('M6,-170 L120,-20 L6,-20Z', '#fff6e0') + R(-60, -40, 50, 40, '#f6c744', 4), 280, 400, 1.1)
    + Q('M40,500 q40,-26 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 6, '#bfe3f5') + Q('M0,550 q40,-26 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 6, '#8ac4ee'))
put('bats', bgr('#2a2450') + stars(30) + circ(640, 120, 50, '#fff3c4') + ''.join(g(el(0, 0, 40, 26, '#4a3a2a') + circ(44, -6, 20, '#4a3a2a') + P('M36,-20 L40,-40 L50,-20Z', '#4a3a2a') + P('M-10,-10 Q-80,-130 -200,-80 Q-150,-60 -140,-30 Q-100,-60 -70,-20 Q-50,-30 -10,10Z', '#6a5a4a') + P('M10,-10 Q60,-110 160,-90 Q130,-60 120,-30 Q90,-50 60,-10Z', '#6a5a4a') + dot(54, -8, 4, '#fff6e0'), x, y, s, r) for x, y, s, r in ((300, 330, 1.4, -8), (560, 450, .8, 10), (180, 160, .7, 6))))
put('mosquito', bgr('#fff0e8') + g(''.join(L(-10, 8, -60 - k * 14, 60 + k * 30, 5) + L(-60 - k * 14, 60 + k * 30, -90 - k * 14, 130 + k * 22, 5) for k in range(3)) + ''.join(L(10, 8, 60 + k * 14, 60 + k * 30, 5) + L(60 + k * 14, 60 + k * 30, 100 + k * 14, 130 + k * 22, 5) for k in range(3))
    + el(-10, -40, 110, 28, '#d8e8f4', -35) + el(20, -50, 90, 24, '#d8e8f4', -10) + el(0, 0, 130, 36, '#5a4a3a') + el(120, -4, 36, 28, '#5a4a3a') + L(150, 4, 230, 60, 6) + circ(130, -10, 7, WHITE) + dot(132, -10, 3) + L(-120, 0, -130, 20, 3) + ''.join(L(-80 + k * 30, -34, -80 + k * 30, 34, 4, '#d8c8b8') for k in range(4)), 380, 280, 1.4))
put('pavalamalli', bgr('#2a2450') + stars(26) + P('M0,420 Q400,260 800,420 L800,600 L0,600Z', '#1f1a3c') + ''.join(leaf(120 + k * 160, 160 + (k % 2) * 40, 54, 22, 20 + k * 25, '#3f7a3a') for k in range(5))
    + ''.join(petals(180 + (k % 3) * 230, 330 + (k // 3) * 150, 5, 55, 46, WHITE, 20 * k, '#f28c28', 22) for k in range(6)))
put('moth', bgr('#e8e4f8') + petals(400, 440, 6, 90, 70, WHITE, 0, '#f6c744', 36) + g(P('M0,0 Q-80,-120 -200,-70 Q-180,0 -120,30 Q-60,30 0,0Z', '#a89070') + P('M0,0 Q80,-120 200,-70 Q180,0 120,30 Q60,30 0,0Z', '#a89070') + el(0, 4, 18, 46, '#6a4a2a') + L(0, -40, -40, -90, 5) + L(0, -40, 40, -90, 5)
    + dot(-100, -40, 14, '#6a4a2a') + dot(100, -40, 14, '#6a4a2a'), 400, 300, 1.2))
put('owlet', bgr('#2a2450') + stars(26) + circ(640, 110, 50, '#fff3c4') + L(0, 480, 800, 460, 18, '#6b4226') + g(el(0, 60, 130, 170, '#8a6a4a') + el(0, 100, 80, 110, '#f3e0c0') + ''.join(dot(-80 + (k % 4) * 52, 50 + (k // 4) * 60, 7, WHITE) for k in range(8))
    + circ(0, -60, 100, '#8a6a4a') + circ(-45, -60, 38, '#fff3c4') + circ(45, -60, 38, '#fff3c4') + circ(-45, -60, 20, INK) + circ(45, -60, 20, INK) + P('M-14,-46 L14,-46 L0,-18Z', '#f6a01c')
    + P('M-90,-130 L-60,-90 L-100,-90Z', '#8a6a4a') + P('M90,-130 L60,-90 L100,-90Z', '#8a6a4a'), 400, 270, 1.05))
put('gecko', bgr('#e8d8b8') + circ(660, 110, 70, '#fff3c4') + g(P('M-260,10 Q-340,40 -380,100 Q-300,60 -240,30Z', '#b89a70') + el(0, 0, 200, 60, '#b89a70') + circ(210, -6, 52, '#b89a70') + circ(222, -22, 12, '#f6c744') + dot(224, -22, 5)
    + ''.join(L(x, y, x + dx, y + dy, 14, '#b89a70') + ''.join(circ(x + dx + 12 * j, y + dy + 8, 8, '#b89a70') for j in (-1, 0, 1)) for x, y, dx, dy in ((-120, 40, -40, 90), (130, 40, 50, 90), (-120, -40, -40, -90), (130, -40, 50, -90)))
    + ''.join(dot(-120 + k * 44, -10 + (k % 2) * 20, 8, '#8a7048') for k in range(7)), 420, 330, .85))

put('jasmine', bgr('#2a2450') + stars(30) + ''.join(leaf(100 + k * 130, 140 + (k % 2) * 60, 50, 22, 30 + k * 20, '#3f7a3a') for k in range(6))
    + ''.join(petals(190 + (k % 3) * 210, 300 + (k // 3) * 170, 8, 42, 38, '#fffbe8', 22 * k, '#fff3c4', 20) for k in range(6)))
put('four_oclock', bgr('#e8f4e0') + ''.join(leaf(130 + k * 180, 520, 70, 28, -20 + k * 22, '#3f9a3a') for k in range(4)) + L(400, 330, 400, 560, 10, DGREEN) + g(P('M-40,150 L-110,-60 Q0,-140 110,-60 L40,150Z', '#c8208a') + el(0, -60, 110, 36, '#e060b0') + el(0, -60, 50, 16, '#f6c744'), 400, 260, 1.4))
# ---------- seasons ----------
put('monsoon_palms', bgr('#9fb4c8') + cloud(250, 130, 1.4, '#6a7a8e') + cloud(560, 110, 1.3, '#5a6a7e') + rain(120, 680, 210, 440, 22) + bgr('#8fc26a', 490, 110) + L(0, 490, 800, 490, 4) + palm(200, 500, .8) + palm(600, 500, 1))
put('mango_blossom', bgr('#bfe3f5') + L(0, 300, 800, 220, 24, '#6b4226') + ''.join(leaf(100 + k * 110, 200 + (k % 2) * 100, 62, 22, -20 + k * 15, '#3f7a3a') for k in range(7))
    + ''.join(L(240 + k * 150, 280 - k * 12, 240 + k * 150, 400, 5, '#8a5a2b') + ''.join(circ(240 + k * 150 + dx, 410 + dy, 11, '#f6e08a') for dx, dy in ((0, 0), (-16, 26), (16, 26), (0, 52), (-28, 56), (28, 58), (-10, 84), (12, 84))) for k in range(3)))
put('river_rain', bgr('#9fb4c8') + cloud(220, 120, 1.3, '#6a7a8e') + cloud(580, 100, 1.3, '#5a6a7e') + rain(100, 700, 190, 360, 20) + bgr('#8fc26a', 380, 220) + P('M0,540 Q200,430 400,470 Q600,510 800,420 L800,600 L0,600Z', '#4a8fd0') + Q('M60,540 q40,-18 80,0 t80,0 t80,0', 5, '#bfe3f5') + Q('M440,520 q40,-18 80,0 t80,0 t80,0', 5, '#bfe3f5'))
put('dew_grass', bgr('#ffe3b8') + circ(650, 150, 80, '#fff3c4') + blades(20, 780, 560, 28, 300) + ''.join(circ(60 + (k * 71) % 700, 340 + (k * 53) % 200, 11, '#d8f0fb') + dot(56 + (k * 71) % 700, 336 + (k * 53) % 200, 3, WHITE) for k in range(14)))
put('wildflowers', bgr('#d8efff', 0, 260) + bgr('#8fc26a', 260, 340) + L(0, 260, 800, 260, 4) + ''.join(L(60 + k * 85, 360 + (k * 37) % 120, 60 + k * 85, 560, 6, DGREEN) + petals(60 + k * 85, 340 + (k * 37) % 120, 6, 30, 24, ['#e8593b', '#f6c744', '#c8208a', WHITE, '#a070e0'][k % 5], 0, YEL if k % 5 != 1 else ORG, 14) for k in range(9)))
put('nile_flood', bgr('#ffe3b8', 0, 280) + circ(620, 120, 70, '#f6c744') + R(0, 280, 800, 320, '#4a8fd0', 0) + L(0, 280, 800, 280, 4) + palm(150, 330, .55) + palm(650, 350, .5) + P('M280,300 L400,170 L520,300Z', '#e8cf9c')
    + Q('M40,400 q40,-18 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 5, '#bfe3f5') + Q('M0,490 q40,-18 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 5, '#bfe3f5'))
put('hot_sun', bgr('#ffe0a0') + g(''.join(L(130 * math.cos(a * .5236), 130 * math.sin(a * .5236), 200 * math.cos(a * .5236), 200 * math.sin(a * .5236), 12, ORG) for a in range(12)) + circ(0, 0, 110, '#f6c744') + circ(0, 0, 80, '#f8d870'), 400, 210) + R(0, 450, 800, 150, '#c8a06a', 0)
    + L(0, 450, 800, 450, 5) + ''.join(Q(f'M{x},470 l30,40 l-20,30 l40,40', 5, '#8a6a4a') for x in (120, 420, 650)) + ''.join(Q(f'M{x},440 q-20,-25 0,-50 q20,-25 0,-50', 5, '#e8593b88') for x in (200, 400, 600)))
# ---------- cycles and decomposers ----------

put('newspaper', table(470) + P('M180,120 L600,100 L610,200 L590,260 L610,330 L170,360 L190,260 L170,200Z', '#f0ece0') + ''.join(L(210, 150 + k * 28, 570, 140 + k * 28, 5, '#9a9aa0') for k in range(6)) + R(210, 130, 360, 24, '#c8c8d0', 2)
    + P('M630,310 L720,300 L730,420 L650,430Z', '#f0ece0') + ''.join(L(650, 330 + k * 24, 705, 325 + k * 24, 4, '#9a9aa0') for k in range(3)))
put('egg_tray', bgr('#e8cf9c') + P('M150,160 L650,160 L690,440 L110,440Z', '#b8a07a') + ''.join(el(210 + (k % 3) * 190, 240 + (k // 3) * 120, 66, 44, '#8a7048') + el(210 + (k % 3) * 190, 248 + (k // 3) * 120, 54, 34, '#a08860') for k in range(6)))

put('sawdust', bgr('#e8d8b8') + pile(400, 470, 560, 230, '#e8c890', '#b5801a', 110) + g(P('M-120,0 L120,0 L100,40 L-100,40Z', STEEL) + ''.join(P(f'M{-110+k*20},40 l10,16 l10,-16Z', '#8f8f98') for k in range(11)) + R(110, -10, 70, 50, '#8a5a2b', 10), 190, 170, 1, -8))
put('paddy_straw', bgr('#fff0c8') + ''.join(L(250 + k * 14, 520, 300 + k * 10 + (k % 3) * 8, 150 - (k % 4) * 12, 7, '#e8c440') for k in range(16)) + R(260, 330, 200, 30, '#8a5a2b', 8) + ''.join(el(300 + k * 10 + (k % 3) * 8, 125 - (k % 4) * 12, 8, 30, '#f2d870', 8) for k in range(16)) + R(255, 328, 210, 34, '#8a5a2b', 8))

put('garland', bgr('#ffe0b8') + ''.join(petals(110 + k * 41, 200 + 140 * math.sin(k * math.pi / 14) , 10, 20, 16, ['#f28c28', '#f6a01c'][k % 2], k * 17, '#c8602a', 9) for k in range(15)) + Q('M110,200 Q400,420 690,200', 3))

put('coffee_powder', table(470) + P('M250,200 L550,200 L460,420 L340,420Z', '#fff6e0') + el(400, 200, 150, 22, '#6b4226') + R(330, 420, 140, 50, '#8f8f98', 8) + pile(400, 200, 260, 60, '#4a2a14', '#2a1408', 30) + P('M300,260 L500,260', 'none'))

put('oily_curry', table(470) + bowl(400, 290, 440, 190, '#f2f2f2') + el(400, 292, 218, 32, '#d86a1a') + ''.join(el(300 + (k * 47) % 200, 292 + (k % 2) * 6, 22 - k % 3 * 5, 8, '#f6c744aa') for k in range(8)) + chilli(520, 285, 5, .35))

put('battery', table(470) + ''.join(g(R(-50, -150, 100, 300, '#2a2450', 14) + R(-18, -178, 36, 30, STEEL, 4) + R(-50, -50, 100, 100, '#f6c744', 2) + text(0, 24, '+', 't') + L(-50, 100, 50, 100, 6, '#e8593b'), x, 300, 1, r) for x, r in ((290, -8), (500, 8))))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

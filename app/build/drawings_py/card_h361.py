"""Code-drawn pictures for card fronts (science L4 units: molecules of life, light, magnets, paper, materials).
python3 app/build/drawings_py/card_h361.py <out dir>   writes <slug>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, CRM = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#fff6e0'
D = {}
def R(x, y, w, h, f, r=6, e=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def P(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def th(x1, y1, x2, y2, c=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def bg(f, body): return f'<rect width="800" height="600" fill="{f}"/>' + body
def rnd(k): return (math.sin(k * 12.9898 + 78.233) * 43758.5453) % 1
def glow(pts, f, op=.55): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" opacity="{op}"/>'
def grain(x, y, rx, ry, f, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="#1f2440" stroke-width="2" transform="rotate({rot} {x} {y})"/>'
def heap(col, dc, n=60, base=470, top=190, gr=(9, 6)):
    b = P(f'M130,{base} Q400,{2 * top - base} 670,{base} Z', col)
    for k in range(n):
        x = 160 + rnd(k) * 480; ym = base - (base - top) * (1 - ((x - 400) / 270) ** 2) * 0.95
        y = ym + 18 + rnd(k + 71) * max(5, base - ym - 36)
        b += grain(round(x), round(y), gr[0], gr[1], dc, int(rnd(k + 5) * 180))
    return b
def glass(x, y, w, h, f, top=None):
    t = top if top is not None else w
    return P(f'M{x},{y} L{x + w},{y} L{x + w - (w - t) / 2 - 0},{y + h} L{x + (w - t) / 2},{y + h} Z', f)
def sun(x, y, r, n=12):
    b = ''.join(th(x + math.cos(i * 6.283 / n) * (r + 14), y + math.sin(i * 6.283 / n) * (r + 14), x + math.cos(i * 6.283 / n) * (r + 44), y + math.sin(i * 6.283 / n) * (r + 44), INK, 6) for i in range(n))
    return b + circ(x, y, r, YEL)
def flame(x, y, s=1): return g(P('M0,-60 C30,-20 30,10 0,25 C-30,10 -30,-20 0,-60Z', ORG) + P('M0,-25 C14,-5 14,10 0,20 C-14,10 -14,-5 0,-25Z', YEL), x, y, s)
def moon(x, y, r): return circ(x, y, r, '#f1ecd6') + circ(x - r * .3, y - r * .2, r * .18, '#d8d2b8') + circ(x + r * .35, y + r * .25, r * .24, '#d8d2b8') + circ(x + r * .1, y - r * .5, r * .12, '#d8d2b8')
def stars(n=25): return ''.join(dot(int(rnd(k) * 780) + 10, int(rnd(k + 9) * 560) + 10, 2 + k % 3, CRM) for k in range(n))
def leaf(x, y, s=1, rot=0, f=GREEN): return g(P('M-150,0 Q-60,-120 150,0 Q-60,120 -150,0Z', f) + th(-150, 0, 140, 0, INK, 4) + th(-40, 0, 20, -40) + th(-40, 0, 20, 40) + th(30, 0, 80, -25) + th(30, 0, 80, 25), x, y, s, rot)
def brick(x, y, w, h, c='#c9573b'):
    b = ''
    for r in range(h // 50):
        for c_ in range(-1, w // 100 + 1):
            ox = 50 if r % 2 else 0
            xx = x + c_ * 100 + ox
            if xx >= x - 1 and xx + 100 <= x + w + 1: b += R(xx, y + r * 50, 100, 50, c, 3)
    return b
def magnet_u(x, y, s=1, rot=0):
    return g(P('M-80,-90 L-80,40 A80,80 0 0 0 80,40 L80,-90 L40,-90 L40,40 A40,40 0 0 1 -40,40 L-40,-90 Z', RED) + R(-80, -90, 40, 40, STEEL, 2) + R(40, -90, 40, 40, STEEL, 2), x, y, s, rot)

# ---------------- how we know ----------------
D['pencil_shadow'] = bg('#cfeaf7', sun(130, 110, 45) + R(0, 440, 800, 160, '#e9d9a8', 0) + th(0, 440, 800, 440) + P('M330,330 L350,330 L350,450 L330,450Z', '#8a6a3a') + poly([(330, 330), (350, 330), (340, 295)], '#f1c27d')
    + poly([(350, 450), (370, 450), (640, 470), (620, 490)], '#5b5b6b') + R(300, 440, 80, 30, '#c9a27a', 14))
D['salt_ice'] = bg(CRM, R(60, 430, 300, 26, STEEL, 10) + R(440, 430, 300, 26, STEEL, 10) + R(110, 280, 200, 150, '#d8f1fb', 22) + R(500, 330, 190, 100, '#d8f1fb', 22) + th(135, 300, 135, 380, '#fff', 10) + th(525, 350, 525, 405, '#fff', 8)
    + ''.join(dot(525 + k * 24, 322 - (k % 2) * 6, 6, '#fff') for k in range(6)) + ''.join(dot(540 + k * 30, 306, 5, '#fff') for k in range(3)) + P('M440,456 Q580,520 740,456 Q700,500 580,505 Q480,500 440,456Z', '#bfe3f5'))
D['towel_water'] = bg(CRM, glass(260, 280, 280, 260, '#bfe3f5', 220) + glass(272, 380, 256, 150, '#e8593b', 206).replace('class="o"', 'class="o" fill-opacity=".6"')
    + R(375, 90, 50, 340, '#fff', 4) + R(375, 280, 50, 150, '#f4a6b8', 2) + ''.join(th(380, 270 - k * 14, 420, 270 - k * 14, '#e8a8b8', 2) for k in range(3)))
D['moon_day'] = bg('#8fd0f0', sun(130, 110, 45) + '<ellipse cx="520" cy="440" rx="200" ry="40" fill="#fff" opacity=".7"/>' + moon(520, 250, 90) + R(0, 500, 800, 100, '#7ab648', 0) + th(0, 500, 800, 500))
D['sugar_glasses'] = bg(CRM, glass(100, 230, 250, 300, '#ffd9a8', 200) + glass(450, 230, 250, 300, '#bfe3f5', 200) + R(160, 120, 20, 180, STEEL, 6) + R(540, 120, 20, 180, STEEL, 6)
    + ''.join(circ(190 + k * 40, 480 - (k % 2) * 20, 9, '#fff') for k in range(4)) + ''.join(circ(500 + k * 40, 500 - (k % 2) * 8, 9, '#fff') for k in range(4))
    + ''.join(f'<path d="M{230 + k * 30},200 q-12,-24 4,-44" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' for k in range(3)))

# ---------------- molecules of life ----------------
def bowl(col, cy=380): return P(f'M140,{cy} H660 Q650,{cy + 150} 400,{cy + 175} Q150,{cy + 150} 140,{cy} Z', col)
D['rice'] = bg(CRM, bowl(RED) + P('M160,385 Q400,170 640,385 Z', '#fffdf5') + ''.join(grain(int(230 + rnd(k) * 340), int(300 + rnd(k + 3) * 70), 11, 4, '#e8e0c8', int(rnd(k + 9) * 180)) for k in range(34)))
D['atta'] = bg(CRM, heap('#f1e0b5', '#e6cf98', 40, 470, 220, (8, 4)) + g(th(0, 0, 0, -130, '#8a6a3a', 5) + ''.join(el(-14 * ((k % 2) * 2 - 1), -40 - k * 18, 8, 15, '#e0b250', 25 * ((k % 2) * 2 - 1)) for k in range(5)), 560, 220, 1.2) + R(120, 468, 560, 24, STEEL, 10))
D['potato'] = bg(CRM, P('M130,330 Q140,180 330,170 Q560,150 660,260 Q700,400 540,450 Q330,500 180,430 Q120,390 130,330Z', '#c89a5b') + P('M180,330 Q190,230 340,215 Q540,200 620,280 Q650,380 520,410 Q340,450 215,400 Q170,370 180,330Z', '#f7e9b8') + ''.join(dot(260 + k * 70, 300 + (k % 3) * 40, 4, '#e0cf90') for k in range(5)) + ''.join(f'<path d="M{300 + k * 150},140 q-18,-30 4,-60 q18,-30 -2,-50" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>' for k in range(2)))
D['sago'] = bg(CRM, bowl('#4aa3df') + ''.join(circ(int(190 + (k % 9) * 52 + (k // 9 % 2) * 26), 380 - (k // 9) * 36 + 0 if k < 27 else 280, 22, '#fffdf5') for k in range(27)) + ''.join(circ(int(230 + (k % 7) * 52 + 26), 270, 22, '#fffdf5') for k in range(6)) + ''.join(circ(int(300 + k * 52), 238, 22, '#fffdf5') for k in range(3)))
def banana(x, y, rot, f='#7ab648', tip='#4a7a2a'):
    return g(P('M-150,20 Q0,150 150,-60 Q160,-90 140,-92 Q0,60 -140,-30 Z', f) + circ(-146, -4, 10, tip) + circ(146, -76, 9, tip), x, y, 1, rot)
D['green_banana'] = bg(CRM, banana(400, 230, 0) + banana(400, 320, 0) + banana(400, 410, 0))
D['ragi'] = bg(CRM, heap('#a05a3c', '#7a3d28', 90, 470, 200, (6, 5)) + g(''.join(th(0, 0, 0, -120, '#6a4a2a', 5) + th(0, -60, -35, -120, '#6a4a2a', 5) + th(0, -60, 35, -120, '#6a4a2a', 5) + ''.join(circ(dx, -125 + k * 3, 9, '#a05a3c') for k, dx in enumerate((-35, 0, 35))) for _ in [0]), 590, 220, 1))
D['dal'] = bg(CRM, bowl('#e8593b') + P('M160,385 Q400,170 640,385 Z', '#f0c030') + ''.join(grain(int(230 + rnd(k) * 340), int(300 + rnd(k + 3) * 70), 13, 10, '#e6a820', int(rnd(k + 9) * 180)) for k in range(30)))
D['besan'] = bg(CRM, bowl('#4aa3df') + P('M160,385 Q400,150 640,385 Z', '#f6dc8a') + th(260, 330, 540, 330, '#e8c35a', 3))
D['ghee'] = bg(CRM, R(260, 230, 280, 280, '#f6c744', 40) + R(240, 170, 320, 70, '#c9573b', 14) + R(290, 270, 220, 22, '#ffe98a', 8) + th(300, 350, 300, 470, '#fff', 8))
D['coconut_oil'] = bg(CRM, glass(290, 240, 220, 300, '#f6e8a0', 200) + R(350, 140, 100, 70, '#fff', 8) + R(340, 195, 120, 50, '#4aa3df', 8) + g(circ(0, 0, 55, BROWN) + circ(0, 0, 38, '#fff'), 620, 470, 1) + th(330, 300, 330, 500, '#fff', 8))
def nutpod(x, y, rot): return g(el(-26, 0, 38, 28, '#d9a566') + el(26, 0, 38, 28, '#d9a566') + ''.join(dot(-30 + (k % 3) * 20, -10 + (k // 3) * 14, 2.5, '#a8743a') for k in range(6)) + ''.join(dot(10 + (k % 3) * 20, -10 + (k // 3) * 14, 2.5, '#a8743a') for k in range(6)), x, y, 1.3, rot)
D['groundnut'] = bg(CRM, nutpod(280, 250, -20) + nutpod(520, 330, 25) + nutpod(300, 440, 10) + el(560, 190, 22, 28, '#e8a0a0', 20) + el(470, 480, 22, 28, '#e8a0a0', -30))
D['sesame'] = bg(CRM, heap('#e8d9a0', '#fff6e0', 120, 470, 230, (7, 4)) + R(120, 468, 560, 24, '#8a6a3a', 10))
def cashew(x, y, rot): return g(P('M-70,30 Q-90,-40 -20,-60 Q50,-70 70,-20 Q60,0 40,-10 Q10,-30 -20,-10 Q-30,20 0,40 Q-40,60 -70,30Z', '#f1d8a0'), x, y, 1.4, rot)
D['cashew'] = bg(CRM, cashew(300, 280, 0) + cashew(500, 330, 160) + cashew(380, 460, 30))
D['coconut'] = bg(CRM, circ(400, 300, 190, BROWN) + circ(400, 300, 150, '#fffdf5') + circ(400, 300, 70, '#e6f1f5') + ''.join(th(400 + math.cos(k) * 160, 300 + math.sin(k) * 160, 400 + math.cos(k) * 190, 300 + math.sin(k) * 190, '#6a4a2a', 3) for k in [0.3 * j for j in range(21)]))
D['butter'] = bg(CRM, el(400, 440, 290, 60, '#fff') + poly([(220, 330), (580, 330), (620, 250), (260, 250)], '#fff3b0') + R(220, 330, 360, 100, '#f7e07a', 6) + poly([(580, 330), (620, 250), (620, 345), (580, 430)], '#e0c850') + th(250, 360, 540, 360, '#fff', 6))
D['soya_chunks'] = bg(CRM, bowl('#c9573b') + ''.join(g(P('M-40,-20 Q-30,-50 20,-40 Q50,-30 40,10 Q20,40 -30,30 Z', '#c89a5b') + dot(-10, -5, 4, '#a07a40') + dot(15, 10, 4, '#a07a40'), 220 + (k % 4) * 120 + (k // 4 % 2) * 40, 260 + (k // 4) * 60, 1.1, k * 40) for k in range(11)))
D['egg_white'] = bg(CRM, el(400, 400, 290, 90, '#fff') + P('M200,400 Q220,300 330,310 Q400,230 480,320 Q600,300 600,400 Q500,470 400,450 Q280,470 200,400Z', '#f4f8fb') + g(P('M-60,0 Q-70,-70 0,-90 Q70,-70 60,0 L40,-20 L20,10 L0,-20 L-20,10 L-40,-20Z', '#f3e6c8'), 640, 250, 0.9, 20) + g(P('M-60,0 Q-70,-70 0,-90 Q70,-70 60,0 Z', '#f3e6c8'), 160, 250, 0.9, -20))
D['soya_bean'] = bg(CRM, g(P('M-230,0 Q-40,-90 230,0 Q40,90 -230,0Z', '#9bc95a') + ''.join(circ(-110 + k * 110, 0, 38, '#e3d9a0') for k in range(3)), 400, 220, 1, -8) + ''.join(circ(int(220 + k * 90), 430 + (k % 2) * 40, 32, '#e3d9a0') for k in range(5)))
D['tofu'] = bg(CRM, el(400, 440, 300, 80, '#4aa3df') + ''.join(g(poly([(-90, -30), (90, -30), (130, -90), (-50, -90)], '#fffdf5') + R(-90, -30, 180, 90, '#f8f1dc', 6) + poly([(90, -30), (130, -90), (130, -10), (90, 60)], '#e8dfc4'), x, y, 0.7) for x, y in ((280, 400), (520, 400), (400, 300))))
D['boiled_egg'] = bg(CRM, el(400, 330, 160, 220, '#fffdf5') + circ(400, 340, 85, '#f6c744') + circ(380, 320, 20, '#fde58a') + ''.join(th(500 + k * 20, 170, 500 + k * 20, 170, INK, 1) for k in range(1)))
D['milk_glass'] = bg(CRM, glass(260, 130, 280, 400, '#ffffff', 210) + glass(268, 220, 264, 300, '#f4f8fb', 206).replace('stroke-linejoin', 'x') + el(400, 220, 135, 14, '#fff') + th(310, 260, 330, 450, '#dfe9ef', 12))
D['milk_powder'] = bg(CRM, R(110, 270, 260, 260, '#4aa3df', 20) + R(110, 240, 260, 50, '#f6c744', 10) + P('M430,500 Q560,300 690,500Z', '#fff') + R(420, 495, 280, 20, STEEL, 8) + g(el(0, 0, 36, 18, STEEL) + R(30, -6, 120, 12, STEEL, 6), 560, 270, 1, -25))

# ---------------- light and colour ----------------
def dots_rgb(x, y, cols, n=3):
    return ''.join(circ(x + i * 36, y + j * 36, 12, cols[(i + j) % 3]) for i in range(n) for j in range(n))
D['phone_white'] = bg(CRM, R(80, 90, 240, 420, INK, 30) + R(98, 120, 204, 360, '#fff', 14) + circ(400, 360, 150, '#fff') + dots_rgb(310, 280, ['#e53935', '#43a047', '#1e88e5']) + dots_rgb(310, 280, ['#e53935', '#43a047', '#1e88e5']) + th(320, 330, 330, 340))
D['phone_yellow'] = bg(CRM, R(80, 90, 240, 420, INK, 30) + R(98, 120, 204, 360, '#ffe03a', 14) + circ(500, 300, 160, '#fff6e0') + ''.join(circ(430 + i * 50, 230 + j * 50, 18, ['#e53935', '#43a047', '#555'][(i + j) % 3]) for i in range(3) for j in range(3)))
D['paint_mix'] = bg(CRM, circ(220, 220, 90, '#ffe03a') + circ(400, 190, 90, '#2f6fd0') + P('M170,380 Q400,310 640,400 Q700,500 500,540 Q300,570 190,500 Q120,450 170,380Z', '#3a9a3a') + th(250, 460, 450, 440, '#2f7a2a', 6) + g(R(0, -10, 150, 20, BROWN, 8), 560, 200, 1, 55))

# ---------------- lasers and light sources ----------------
def lamp_shade(x, y, s=1): return g(R(-6, -300, 12, 100, INK, 2) + poly([(-60, -200), (60, -200), (100, -140), (-100, -140)], '#f6a54a') + el(0, -135, 50, 12, '#fff2a8'), x, y, s)
D['room_lamp'] = bg('#f5e6c8', '<polygon points="400,160 40,540 760,540" fill="#fff2a8" opacity=".6"/>' + R(0, 500, 800, 100, '#c9a27a', 0) + th(0, 500, 800, 500) + lamp_shade(400, 380))
D['moon_laser'] = bg('#1f2440', stars() + moon(600, 170, 100) + circ(130, 470, 110, BLUE) + el(100, 430, 40, 28, GREEN, -20) + el(170, 500, 30, 36, GREEN, 20) + th(200, 400, 505, 215, '#ff3b3b', 8) + th(200, 400, 505, 215, '#ffd0d0', 2))
D['disc'] = bg(CRM, circ(260, 300, 200, '#dfe9ef') + circ(260, 300, 190, '#c0e0f0') + '<path d="M260,300 L260,110 A190,190 0 0 1 420,200Z" fill="#f4a6b8" opacity=".6"/><path d="M260,300 L420,400 A190,190 0 0 1 260,490Z" fill="#b8e0a0" opacity=".6"/>' + circ(260, 300, 50, CRM) + circ(260, 300, 18, '#c9ced8') + circ(590, 400, 130, '#fff')
    + ''.join(el(520 + (k % 4) * 40, 350 + (k // 4) * 50 + (k % 3) * 8, 14, 7, '#555') for k in range(8)) + th(400, 300, 520, 340, INK, 4))
D['night_torch'] = bg('#26294a', stars(14) + glow([(250, 330), (800, 120), (800, 600), (250, 360)], '#fff2a8') + poly([(0, 600), (260, 380), (800, 380), (800, 600)], '#4a4a60') + g(R(-80, -22, 150, 44, '#e8593b', 10) + R(60, -34, 40, 68, '#555', 6) + R(-30, -10, 24, 20, YEL, 4), 160, 345, 1, -6))
D['steel_cut'] = bg(CRM, poly([(60, 330), (740, 330), (780, 420), (20, 420)], '#aab2c2') + R(20, 420, 760, 40, STEEL, 4) + th(400, 330, 400, 90, '#ff3b3b', 10) + th(400, 330, 400, 90, '#ffd0d0', 3) + R(340, 40, 120, 60, '#555', 8) + th(400, 330, 700, 330, '#333', 8)
    + ''.join(th(400, 330, 400 + math.cos(a) * 70, 330 - abs(math.sin(a)) * 70, YEL, 4) for a in (0.4, 0.9, 1.5, 2.2, 2.8)) + circ(400, 330, 12, '#fff'))
D['prism'] = bg('#26294a', poly([(300, 480), (500, 480), (400, 190)], '#cfeaf7') + th(40, 400, 340, 360, '#fff', 8) + ''.join(th(470, 370, 780, 280 + i * 40, c, 8) for i, c in enumerate(('#e53935', '#f28c28', '#ffe03a', '#43a047', '#1e88e5', '#8e44ad'))))
D['printer'] = bg(CRM, R(170, 250, 460, 190, '#dfe9ef', 20) + R(170, 400, 460, 80, STEEL, 12) + R(260, 130, 280, 150, '#fff', 4) + R(240, 440, 320, 30, '#fff', 4) + ''.join(th(285, 160 + k * 24, 515, 160 + k * 24, GREY, 5) for k in range(4)) + circ(570, 330, 14, GREEN) + R(210, 300, 220, 14, INK, 6))
D['kitchen_lamp'] = bg('#f5e6c8', R(60, 80, 680, 70, '#c9a27a', 6) + glow([(250, 150), (550, 150), (650, 460), (150, 460)], '#fff2a8', .6) + R(300, 150, 200, 24, '#555', 6) + R(0, 500, 800, 100, '#7a8aa0', 0) + th(0, 500, 800, 500) + R(280, 340, 240, 150, STEEL, 12) + R(260, 330, 280, 24, '#8f98a8', 8) + R(530, 360, 90, 16, INK, 6)
    + ''.join(f'<path d="M{330 + k * 60},310 q-14,-28 4,-50" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>' for k in range(3)))

# ---------------- living light ----------------
D['candle'] = bg('#26294a', '<circle cx="400" cy="250" r="150" fill="#fff2a8" opacity=".25"/>' + R(340, 300, 120, 240, '#fff3d6', 10) + th(400, 300, 400, 270, INK, 5) + flame(400, 270, 2.2))
D['firefly'] = bg('#1c2a3a', '<circle cx="470" cy="330" r="140" fill="#d8ff6a" opacity=".3"/><circle cx="470" cy="330" r="80" fill="#e8ff90" opacity=".5"/>' + g(el(-20, -40, 60, 24, '#fff', -35).replace('fill="#fff"', 'fill="#cfe8f5" fill-opacity=".8"') + el(10, -50, 60, 22, '#cfe8f5', 25) + el(0, 0, 90, 38, '#3a2a2a') + el(55, 6, 45, 32, '#d8ff6a') + circ(-100, 0, 26, '#3a2a2a'), 400, 340, 1.1) + ''.join(dot(int(rnd(k) * 780), 420 + int(rnd(k + 4) * 160), 1) + th(int(rnd(k) * 780), 560, int(rnd(k) * 780), 600, GREEN, 4) for k in range(8)))
D['moon_night'] = bg('#1f2440', stars(35) + moon(400, 300, 170))
D['bulb'] = bg(CRM, circ(400, 260, 150, '#fffbe0') + R(340, 390, 120, 40, STEEL, 8) + R(350, 430, 100, 30, '#8f98a8', 8) + R(370, 460, 60, 24, INK, 6) + f'<path d="M360,390 L360,300 L380,250 L400,300 L420,250 L440,300 L440,390" fill="none" stroke="{ORG}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(th(400 + math.cos(a) * 190, 260 + math.sin(a) * 190, 400 + math.cos(a) * 230, 260 + math.sin(a) * 230, YEL, 6) for a in [3.6 + 0.3 * k for k in range(8)]))
D['scorpion_uv'] = bg('#2b1a4a', glow([(60, 40), (760, 320), (760, 560), (60, 160)], '#b06bff', .15) + g(
    ''.join(th(sx * 20, y, sx * 90, y + 30, '#39e0b0', 7) for sx in (-1, 1) for y in (-20, 10, 40, 70)) + f'<path d="M0,100 C0,170 70,170 70,100 C70,40 40,-10 40,-30" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M0,100 C0,170 70,170 70,100 C70,40 40,-10 40,-30" fill="none" stroke="#39e0b0" stroke-width="22" stroke-linecap="round"/>'
    + el(0, 20, 55, 85, '#39e0b0') + el(0, -80, 40, 30, '#39e0b0') + P('M-35,-90 Q-100,-110 -80,-170 Q-40,-160 -40,-110', '#39e0b0') + P('M35,-90 Q100,-110 80,-170 Q40,-160 40,-110', '#39e0b0') + dot(-14, -85, 5) + dot(14, -85, 5), 330, 320, 1.1)
    + g(R(0, -22, 120, 44, '#8e44ad', 10) + R(-26, -30, 30, 60, '#555', 6), 680, 100, 1, 25))
D['sparkler'] = bg('#1f2440', th(400, 600, 400, 330, '#8f98a8', 8) + R(386, 300, 28, 150, '#555', 4).replace('y="300"', 'y="300"') + ''.join(th(400, 295, 400 + math.cos(a) * r, 295 + math.sin(a) * r, c, 4) for a, r, c in ((x * 0.4, 100 + (x % 3) * 40, c) for x, c in zip(range(16), (YEL, '#fff', ORG, '#fff6e0') * 4))) + circ(400, 295, 16, '#fff'))
D['hot_rod'] = bg('#3a3a4a', R(80, 460, 640, 120, '#555', 10) + g(R(-260, -14, 520, 28, '#e8593b', 14) + R(-150, -9, 330, 10, '#ffd36a', 5), 400, 300, 1, -6) + '<circle cx="580" cy="260" r="70" fill="#ff8a3b" opacity=".3"/>' + ''.join(th(540 + k * 40, 230, 530 + k * 40, 190, YEL, 4) for k in range(3)) + g(R(0, -8, 160, 16, STEEL, 6) + R(-14, -24, 40, 48, '#8f98a8', 6), 130, 330, 1, 12))
D['tubelight'] = bg(CRM, R(0, 0, 800, 120, '#dfe9ef', 0) + th(0, 120, 800, 120) + R(110, 200, 580, 50, '#fff', 25) + R(80, 190, 40, 70, STEEL, 6) + R(680, 190, 40, 70, STEEL, 6) + th(240, 120, 240, 200, INK, 5) + th(560, 120, 560, 200, INK, 5) + '<polygon points="130,250 670,250 780,560 20,560" fill="#fffbd0" opacity=".5"/>')
D['sun'] = bg('#8fd0f0', sun(400, 300, 120, 16))

# ---------------- reflection ----------------
D['mirror'] = bg(CRM, R(200, 80, 400, 440, '#8a6a3a', 20) + R(230, 110, 340, 380, '#cfeaf7', 8) + glow([(260, 480), (340, 480), (500, 120), (420, 120)], '#ffffff', .6) + glow([(470, 480), (520, 480), (560, 340), (530, 340)], '#fff', .5) + R(110, 520, 580, 24, '#c9ced8', 8))
D['pond_sunrise'] = bg('#ffd9a0', circ(400, 330, 70, '#ff8a3b') + R(0, 340, 800, 260, '#7ab8d8', 0) + th(0, 340, 800, 340) + R(120, 220, 40, 120, BROWN, 4) + circ(140, 190, 70, '#3a8f3a') + R(640, 240, 36, 100, BROWN, 4) + circ(658, 215, 60, '#3a8f3a')
    + R(120, 340, 40, 120, BROWN, 4).replace('class="o"', 'class="o" opacity=".4"') + circ(140, 480, 70, '#3a8f3a').replace('class="o"', 'class="o" opacity=".4"') + th(330, 400, 470, 400, '#ffd9a0', 8) + th(350, 440, 450, 440, '#ffd9a0', 8) + th(370, 480, 430, 480, '#ffd9a0', 8))
D['phone_black'] = bg(CRM, R(210, 70, 380, 460, INK, 40) + R(232, 110, 336, 380, '#12141f', 14) + glow([(250, 480), (330, 480), (510, 120), (430, 120)], '#fff', .18) + circ(500, 150, 8, '#333'))
D['tumbler'] = bg(CRM, glass(250, 120, 300, 400, '#c9ced8', 220) + el(400, 120, 150, 24, '#e8ecf2') + th(300, 160, 330, 480, '#fff', 20) + el(400, 520, 110, 12, '#8f98a8'))
D['marble_floor'] = bg(CRM, R(0, 300, 800, 300, '#e8e0d0', 0) + ''.join(th(0, 300 + k * 70, 800, 300 + k * 70, GREY, 3) for k in range(1, 5)) + ''.join(th(400 + (x - 400) * 0.2, 300, x, 600, GREY, 3) for x in range(-200, 1000, 150)) + el(400, 470, 90, 60, '#fff').replace('class="o"', 'class="n" style="fill:#fff;opacity:.6"') + th(0, 300, 800, 300, INK, 4) + th(400, 0, 400, 80, INK, 6) + poly([(340, 80), (460, 80), (500, 140), (300, 140)], '#f6a54a') + el(400, 140, 50, 12, '#fff2a8'))
D['magazine'] = bg(CRM, g(R(-220, -140, 440, 280, '#f6c744', 6) + R(-200, -120, 400, 120, '#e8593b', 4) + circ(80, -60, 36, '#fff') + ''.join(th(-190, 30 + k * 28, 190, 30 + k * 28, GREY, 5) for k in range(4)) + glow([(-60, -140), (40, -140), (-20, 140), (-120, 140)], '#fff'), 400, 320, 1, -4))
D['spoon_scratched'] = bg(CRM, g(el(0, -120, 80, 110, '#d6dbe4') + P('M-26,-20 L26,-20 L36,240 L-36,240Z', '#c9ced8') + ''.join(th(-50 + k * 14, -150 + (k % 3) * 20, -30 + k * 16, -90 + (k % 2) * 20, '#8f98a8', 2) for k in range(6)) + th(-30, -190, -50, -100, '#fff', 12), 400, 250, 1.1, 15))
D['steel_tray'] = bg(CRM, poly([(120, 270), (680, 270), (740, 450), (60, 450)], '#c9ced8') + poly([(160, 290), (640, 290), (690, 430), (110, 430)], '#dde2ea') + ''.join(th(180 + k * 34, 330 + (k % 3) * 20, 230 + k * 34, 360 + (k % 4) * 15, '#aab2c2', 2) for k in range(14)))
D['white_wall'] = bg(CRM, R(60, 80, 680, 440, '#fffdf8', 10) + ''.join(el(int(110 + rnd(k) * 580), int(120 + rnd(k + 5) * 360), 22, 9, '#ece6d8', int(rnd(k + 3) * 180)) for k in range(26)) + R(0, 520, 800, 80, '#c9a27a', 0))
D['white_paper'] = bg(CRM, g(R(-170, -230, 340, 460, '#fff', 4) + ''.join(el(-120 + (k * 53) % 240, -180 + (k * 71) % 360, 24, 3, '#e6e0d0', k * 30) for k in range(16)), 400, 300, 1, -6) + g(R(-170, -230, 340, 460, '#f2f2ee', 4), 440, 310, 1, 5).replace('class="o"', 'class="o" opacity="0"'))
def shirt(f): return P('M-110,-110 L-50,-130 Q0,-95 50,-130 L110,-110 L170,-30 L120,0 L90,-30 L90,150 L-90,150 L-90,-30 L-120,0 L-170,-30 Z', f)
D['shirt'] = bg(CRM, g(shirt('#f2f6ff') + ''.join(th(-60 + k * 30, -40, -60 + k * 30, 120, '#d8e0f0', 3) for k in range(5)) + ''.join(dot(0, -60 + k * 40, 6, '#c9ced8') for k in range(4)), 400, 310, 1.5))
D['matka'] = bg(CRM, g(P('M-110,-50 Q-150,70 -70,115 Q0,135 70,115 Q150,70 110,-50 Z', '#c0603c') + el(0, -50, 110, 22, '#8a3a24') + th(-85, -5, -85, 60, '#e8a080', 10), 400, 330, 2))
D['brick_wall'] = bg(CRM, brick(100, 100, 600, 400) + ''.join(el(150 + (k * 97) % 500, 130 + (k * 61) % 340, 8, 5, '#8a3a24') for k in range(12)))
D['chalkboard'] = bg(CRM, R(80, 90, 640, 400, '#8a6a3a', 8) + R(104, 114, 592, 352, '#2f5a46', 4) + ''.join(th(160 + k * 10, 200 + (k % 3) * 20, 340, 210 + k * 25, '#e6e6e6', 5) for k in range(3)) + R(250, 480, 300, 22, '#c9a27a', 4) + R(500, 440, 70, 40, '#8f6a3a', 4) + R(300, 462, 60, 14, '#fff', 4))
D['velvet'] = bg(CRM, P('M120,120 Q260,100 400,140 Q540,100 680,120 L700,480 Q540,520 400,490 Q260,520 100,480 Z', '#15151f') + ''.join(f'<path d="M{200 + k * 100},130 Q{190 + k * 100},300 {205 + k * 100},490" fill="none" stroke="#2c2c40" stroke-width="10" stroke-linecap="round"/>' for k in range(5)))
D['snow'] = bg('#bfe3f5', P('M0,430 Q200,340 400,420 Q600,340 800,430 L800,600 L0,600Z', '#fff') + ''.join(g(''.join(th(0, 0, math.cos(a) * 36, math.sin(a) * 36, '#fff', 5) for a in [k * 1.047 for k in range(6)]), 100 + (k * 130) % 700, 90 + (k * 71) % 230, 1.2) for k in range(8)) + g(''.join(th(0, 0, math.cos(a) * 90, math.sin(a) * 90, '#fff', 9) for a in [k * 1.047 for k in range(6)]) + circ(0, 0, 18, '#fff'), 400, 270, 1.3))
D['sunglasses'] = bg(CRM, el(250, 300, 130, 100, '#1a1f2f') + el(550, 300, 130, 100, '#1a1f2f') + P('M380,280 Q400,250 420,280', 'none', 8) + th(120, 280, 40, 230, INK, 10) + th(680, 280, 760, 230, INK, 10) + th(190, 260, 250, 230, '#fff', 8) + th(490, 260, 550, 230, '#fff', 8))
D['leaf_red'] = bg(CRM, leaf(470, 360, 1.3, -10) + ''.join(th(40, 150 + k * 40, 290 + k * 10, 270 + k * 20, RED, 8) for k in range(3)))
D['wall_paint'] = bg(CRM, R(60, 80, 520, 440, '#fffdf8', 10) + R(0, 520, 800, 80, '#c9a27a', 0) + R(610, 380, 140, 150, '#4aa3df', 14) + R(600, 360, 160, 40, STEEL, 8) + g(R(0, -26, 100, 52, '#4aa3df', 14) + R(95, -4, 70, 8, INK, 3), 200, 220, 1, 0) + th(200, 260, 200, 520, '#bfe3f5', 18) + th(200, 260, 200, 520, '#d8f1fb', 3))
D['wifi_brick'] = bg(CRM, brick(430, 100, 200, 400) + R(80, 380, 180, 70, '#555', 14) + th(120, 380, 100, 300, INK, 6) + th(220, 380, 240, 300, INK, 6) + ''.join(f'<path d="M{300 + k * 36},{300 - k * 26} q60,{26 + k * 26} 0,{52 + k * 52}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round" transform="translate(0 20)"/>' for k in range(3)) + circ(150, 415, 8, GREEN) + circ(180, 415, 8, GREEN))

# ---------------- what is light ----------------
D['microwave'] = bg(CRM, R(100, 160, 600, 320, '#dfe9ef', 20) + R(130, 190, 380, 260, '#26294a', 12) + circ(320, 410, 70, '#a8d8f0') + P('M240,400 Q320,300 400,400 Z', '#e8593b') + R(540, 200, 120, 40, '#fff', 6) + circ(570, 330, 30, STEEL) + circ(570, 410, 14, GREEN) + th(280, 330, 360, 330, '#f6c744', 4))
D['diya'] = bg('#26294a', '<circle cx="400" cy="260" r="200" fill="#fff2a8" opacity=".25"/>' + P('M170,380 Q400,340 630,380 Q580,500 400,510 Q220,500 170,380Z', '#c0603c') + el(400, 380, 230, 30, '#a04a2a') + flame(400, 330, 1.6) + R(260, 510, 280, 36, '#a04a2a', 8))
D['leaf_sun'] = bg('#8fd0f0', sun(130, 110, 50) + leaf(460, 370, 1.4, -15) + th(210, 200, 330, 280, YEL, 8) + th(240, 160, 370, 250, YEL, 8))

# ---------------- magnets ----------------
D['lodestone'] = bg(CRM, g(P('M-160,60 L-120,-80 L-20,-130 L100,-100 L170,0 L130,90 L10,120Z', '#3a3a4a') + P('M-80,-60 L-20,-90 L20,-50Z', '#555'), 400, 330, 1.2) + ''.join(g(R(-3, -50, 6, 100, STEEL, 2) + poly([(-3, -50), (3, -50), (0, -60)], STEEL), x, y, 1, a) for x, y, a in ((250, 160, -50), (400, 120, 10), (550, 180, 55), (240, 470, -120), (580, 470, 120))))
D['needle_magnet'] = bg(CRM, g(R(-210, -34, 200, 68, RED, 6) + R(-10, -34, 200, 68, BLUE, 6), 400, 440, 1) + g(R(-200, -6, 400, 12, '#c9ced8', 6) + el(-190, 0, 6, 14, CRM) + P('M200,-6 L260,0 L200,6Z', '#c9ced8'), 400, 280, 1) + th(250, 360, 540, 360, INK, 5) + poly([(540, 360), (520, 348), (520, 372)], INK))
D['card_stripe'] = bg(CRM, g(R(-250, -160, 500, 320, '#4aa3df', 24) + R(-250, -90, 500, 80, '#2a2a35', 0) + R(-200, 60, 200, 28, '#fff', 6) + circ(180, 100, 30, '#f6c744'), 400, 300, 1, -6))
D['crane_magnet'] = bg(CRM, R(0, 0, 800, 70, '#8f98a8', 0) + th(0, 70, 800, 70) + th(400, 70, 400, 220, INK, 6) + R(300, 220, 200, 56, '#555', 12) + R(330, 276, 140, 24, RED, 6) + ''.join(g(P('M-30,-18 L30,-24 L24,24 L-26,20Z', '#8a5a3a') + th(-15, 0, 10, 4, '#6a3a1a', 3), 330 + k * 70 + (k % 2) * 6, 330 + (k % 2) * 30, 1.2, k * 25) for k in range(3)) + R(0, 480, 800, 120, '#a9794a', 0) + g(P('M-30,-18 L30,-24 L24,24 L-26,20Z', '#8a5a3a'), 160, 470, 1.4, 10) + g(P('M-30,-18 L30,-24 L24,24 L-26,20Z', '#7a4a2a'), 640, 480, 1.4, -15) + th(0, 480, 800, 480))
def fan_blade(a): return g(P('M0,-10 Q60,-30 190,-22 Q200,10 120,18 Q40,14 0,10Z', '#e8593b'), 0, 0, 1, a)
D['fan'] = bg(CRM, R(0, 0, 800, 50, '#dfe9ef', 0) + th(0, 50, 800, 50) + R(390, 50, 20, 100, INK, 4) + g(fan_blade(0) + fan_blade(120) + fan_blade(240) + circ(0, 0, 42, '#8f98a8') + circ(0, 0, 14, INK), 400, 270, 1.35, -10))
D['mri'] = bg(CRM, R(120, 100, 560, 400, '#dfe9ef', 70) + circ(400, 300, 135, '#fff') + circ(400, 300, 105, '#26294a') + R(160, 330, 480, 36, '#8f98a8', 12) + R(360, 366, 30, 100, '#555', 4) + R(430, 366, 30, 100, '#555', 4) + circ(600, 190, 14, GREEN))
D['maglev'] = bg('#bfe3f5', R(0, 440, 800, 160, '#8f98a8', 0) + th(0, 440, 800, 440) + R(40, 420, 720, 24, '#555', 4) + ''.join(R(60 + k * 100, 444, 40, 20, RED, 3) for k in range(7)) + P('M80,360 L560,360 Q700,360 740,400 L740,410 L80,410 Z', '#fff') + R(100, 340, 520, 70, '#fff', 20) + ''.join(R(130 + k * 80, 360, 50, 30, '#4aa3df', 6) for k in range(5)) + P('M600,340 Q700,340 740,400 L600,400Z', '#e8593b') + ''.join(th(150 + k * 120, 420, 150 + k * 120, 412, YEL, 3) for k in range(0)))
D['spoon_wood'] = bg(CRM, g(el(0, -150, 70, 100, '#c9985a') + P('M-22,-60 L22,-60 L30,250 L-30,250Z', '#c9985a') + th(-8, -200, -8, -100, '#a8743a', 3), 400, 300, 1.2, -20))
D['ruler'] = bg(CRM, g(R(-300, -50, 600, 100, '#bfe3f5', 8) + ''.join(th(-280 + k * 20, -50, -280 + k * 20, -50 + (28 if k % 5 == 0 else 14), INK, 3) for k in range(29)) + ''.join(th(-280 + k * 100, -22, -280 + k * 100, -22, INK, 1) for k in range(1)), 400, 300, 1, -8))
D['alu_pot'] = bg(CRM, g(P('M-170,-90 L170,-90 L150,140 Q0,170 -150,140Z', '#d6dbe4') + el(0, -90, 170, 26, '#e8ecf2') + R(160, -60, 100, 30, '#555', 10) + R(-260, -60, 100, 30, '#555', 10) + th(-110, -60, -90, 100, '#fff', 14), 400, 320, 1.2))
D['copper_wire'] = bg(CRM, th(60, 400, 140, 400, INK, 24) + th(60, 400, 140, 400, '#d2753a', 14) + ''.join(f'<ellipse cx="{200 + k * 56}" cy="300" rx="38" ry="100" fill="none" stroke="{INK}" stroke-width="24" transform="rotate(12 {200 + k * 56} 300)"/><ellipse cx="{200 + k * 56}" cy="300" rx="38" ry="100" fill="none" stroke="#d2753a" stroke-width="14" transform="rotate(12 {200 + k * 56} 300)"/>' for k in range(9)) + th(660, 210, 740, 210, INK, 24) + th(660, 210, 740, 210, '#d2753a', 14))
D['iron_nail'] = bg(CRM, g(R(-200, -8, 360, 16, '#8f98a8', 4) + P('M160,-8 L220,0 L160,8Z', '#8f98a8') + el(-205, 0, 12, 34, '#8f98a8'), 400, 300, 1.4, -25))
D['nail'] = D['iron_nail'].replace('#8f98a8', '#aab2c2')
D['tawa'] = bg(CRM, el(330, 330, 250, 130, '#3a3a45') + el(330, 322, 220, 105, '#4a4a58') + R(560, 315, 190, 34, '#555', 14) + th(330, 250, 440, 250, '#777', 5) + th(250, 330, 420, 340, '#6a6a78', 5))
D['almirah'] = bg(CRM, R(170, 70, 460, 470, '#8f98a8', 10) + R(190, 90, 200, 430, '#aab2c2', 6) + R(410, 90, 200, 430, '#aab2c2', 6) + R(360, 290, 20, 70, INK, 8) + R(420, 290, 20, 70, INK, 8) + R(190, 540, 40, 30, INK, 4) + R(570, 540, 40, 30, INK, 4) + th(210, 120, 210, 300, '#fff', 8))
D['bolt'] = bg(CRM, g(P('M-120,-60 L-60,-100 L0,-60 L0,60 L-60,100 L-120,60Z', '#a05a3a') + R(0, -30, 220, 60, '#b86a40', 4) + ''.join(th(20 + k * 32, -30, 20 + k * 32, 30, '#7a3a20', 6) for k in range(6)) + ''.join(dot(-80 + (k * 37) % 80, -50 + (k * 29) % 90, 7, '#7a3a20') for k in range(6)), 400, 300, 1.2, -10))
D['safety_pin'] = bg(CRM, f'<path d="M180,260 L620,230 M180,310 L620,340 M180,260 Q120,285 180,310 M620,230 Q700,230 700,285 Q700,340 620,340" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M180,260 L620,230 M180,310 L620,340 M180,260 Q120,285 180,310 M620,230 Q700,230 700,285 Q700,340 620,340" fill="none" stroke="#c9ced8" stroke-width="12" stroke-linecap="round"/>')
D['chain'] = bg(CRM, ''.join(g(f'<rect x="-50" y="-26" width="100" height="52" rx="26" fill="none" stroke="{INK}" stroke-width="22"/><rect x="-50" y="-26" width="100" height="52" rx="26" fill="none" stroke="#c9ced8" stroke-width="11"/>', 130 + k * 85, 300 + math.sin(k) * 14, 1, 0) for k in range(8)))
def can_body(f, lid): return R(-100, -140, 200, 280, f, 14) + el(0, -140, 100, 26, lid) + el(0, 140, 100, 20, f).replace('class="o"', 'class="o" opacity="0"')
D['steel_tin'] = bg(CRM, g(R(-110, -130, 220, 260, '#c9ced8', 10) + ''.join(th(-110, y, 110, y, '#8f98a8', 3) for y in (-100, -60, 60, 100)) + el(0, -130, 110, 28, '#e8ecf2') + el(0, -130, 70, 16, '#c9ced8') + R(-100, -70, 200, 110, '#e8593b', 4), 400, 320, 1.3))
D['pressure_cooker'] = bg(CRM, g(P('M-170,-60 L170,-60 L150,130 Q0,160 -150,130Z', '#d6dbe4') + P('M-180,-60 Q0,-170 180,-60Z', '#dde2ea') + R(-14, -140, 28, 44, '#555', 6) + R(-300, -30, 130, 30, '#555', 10) + R(170, -30, 130, 30, '#555', 10) + th(-110, -50, -90, 100, '#fff', 12), 400, 330, 1.1))
D['cold_can'] = bg(CRM, g(R(-100, -150, 200, 300, '#e8593b', 16) + el(0, -150, 100, 24, '#c9ced8') + el(0, 150, 100, 20, '#e8593b').replace('class="o"', 'class="o" opacity="0"') + R(-100, -40, 200, 90, '#fff', 0) + circ(0, 5, 28, '#e8593b') + th(-70, -120, -60, 120, '#fff', 10), 400, 320, 1.3))
D['copper_pot'] = bg(CRM, g(P('M-110,-50 Q-150,70 -70,115 Q0,135 70,115 Q150,70 110,-50 Z', '#d2753a') + el(0, -50, 110, 22, '#7a3a1a') + th(-85, -5, -85, 60, '#ffd0a0', 10), 400, 330, 2))
D['copper_pipe'] = bg(CRM, g(R(-300, -60, 600, 120, '#d2753a', 20) + el(300, 0, 36, 60, '#a8582a') + el(300, 0, 22, 40, '#3a2a2a') + th(-260, -35, 220, -35, '#ffd0a0', 12), 400, 300, 1, -12))
D['brass_bell'] = bg(CRM, th(400, 70, 400, 170, INK, 8) + circ(400, 70, 18, STEEL) + g(P('M-140,140 Q-150,-20 -60,-70 Q0,-100 60,-70 Q150,-20 140,140 Z', '#e0b030') + el(0, 140, 140, 28, '#c89a20') + th(-90, 20, -70, 100, '#fff2a8', 12) + R(-8, 140, 16, 100, '#c89a20', 4) + circ(0, 250, 22, '#c89a20'), 400, 230, 1.2))
D['tiffin'] = bg(CRM, g(''.join(R(-130, -150 + k * 100, 260, 90, '#c9ced8', 16) + th(-130, -130 + k * 100, 130, -130 + k * 100, '#aab2c2', 3) for k in range(3)) + th(-110, -170, 110, -170, INK, 8) + P('M-150,-100 L-150,150 M150,-100 L150,150', 'none', 6).replace('class="o"', 'class="o"') + R(-40, -184, 80, 24, INK, 10), 400, 310, 1.1))
D['takeaway'] = bg(CRM, poly([(120, 300), (680, 300), (620, 500), (180, 500)], '#c9ced8') + poly([(150, 320), (650, 320), (600, 480), (200, 480)], '#e1e5ec') + ''.join(th(150 + k * 60, 310, 200 + k * 55, 490, '#aab2c2', 3) for k in range(8)) + el(400, 300, 280, 22, '#dde2ea'))
D['brass_lamp'] = bg(CRM, g(R(-110, 190, 220, 30, '#d9a420', 8) + P('M-70,190 Q-20,150 -14,90 L14,90 Q20,150 70,190Z', '#e0b030') + R(-16, -120, 32, 220, '#e0b030', 6) + el(0, -120, 70, 16, '#c89a20') + el(0, -140, 40, 14, '#e0b030') + flame(0, -190, 0.8) + circ(0, 20, 28, '#c89a20') + circ(0, -60, 20, '#c89a20'), 400, 300, 1.2))
D['plastic_bottle'] = bg(CRM, glass(260, 170, 280, 380, '#bfe3f5', 230) + R(350, 90, 100, 90, '#bfe3f5', 14) + R(340, 70, 120, 36, '#4aa3df', 8) + ''.join(th(272, 270 + k * 80, 528, 270 + k * 80, '#8dc4e3', 4) for k in range(3)) + th(310, 220, 320, 500, '#fff', 12))
D['glass_tumbler'] = bg(CRM, glass(270, 120, 260, 400, '#e8f6ff', 200) + el(400, 120, 130, 22, '#fff') + th(310, 170, 325, 460, '#fff', 14) + R(290, 480, 220, 30, '#cfeaf7', 4))
D['rubber_band'] = bg(CRM, f'<ellipse cx="400" cy="300" rx="240" ry="130" fill="none" stroke="{INK}" stroke-width="36"/><ellipse cx="400" cy="300" rx="240" ry="130" fill="none" stroke="#e8c35a" stroke-width="22"/><ellipse cx="400" cy="300" rx="240" ry="130" fill="none" stroke="#fff2a8" stroke-width="5" stroke-dasharray="40 300"/>')
D['paper_cup'] = bg(CRM, glass(250, 190, 300, 330, '#fff', 200) + el(400, 190, 150, 26, '#f4f8fb') + ''.join(th(262 + k * 6, 270 + k * 70, 538 - k * 6, 270 + k * 70, '#e8593b', 22) for k in range(1)) + el(400, 190, 150, 26, 'none').replace('fill="none"', 'fill="none"'))
D['tea_cup'] = bg(CRM, el(400, 500, 260, 40, '#fff') + P('M240,280 Q250,450 400,460 Q550,450 560,280Z', '#fff') + el(400, 280, 160, 30, '#c9783a') + f'<path d="M558,320 Q650,320 650,370 Q650,420 540,420" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>' + ''.join(f'<path d="M{330 + k * 70},230 q-20,-30 6,-60 q20,-30 -4,-60" fill="none" stroke="{GREY}" stroke-width="7" stroke-linecap="round"/>' for k in range(2)))

# ---------------- magnets continued ----------------
D['loudspeaker'] = bg(CRM, R(220, 70, 360, 460, '#3a3a45', 24) + circ(400, 200, 70, '#555') + circ(400, 200, 30, '#777') + circ(400, 390, 110, '#555') + circ(400, 390, 62, '#777') + circ(400, 390, 22, '#333') + th(360, 160, 380, 140, '#fff', 4))
D['bell'] = bg(CRM, R(130, 460, 540, 60, '#8a6a3a', 10) + P('M250,430 Q250,230 400,230 Q550,230 550,430Z', '#e0b030') + el(400, 430, 150, 22, '#c89a20') + circ(400, 220, 22, '#c89a20') + th(300, 300, 290, 400, '#fff2a8', 12) + g(th(0, 0, 80, 0, INK, 6) + circ(90, 0, 18, STEEL), 560, 330, 1, 10))
D['compass'] = bg(CRM, circ(400, 300, 210, '#4aa3df') + circ(400, 300, 175, '#fff') + ''.join(th(400 + math.cos(a) * 160, 300 + math.sin(a) * 160, 400 + math.cos(a) * 175, 300 + math.sin(a) * 175, INK, 4) for a in [k * 0.5236 for k in range(12)]) + g(poly([(0, -140), (24, 0), (-24, 0)], RED) + poly([(0, 140), (24, 0), (-24, 0)], '#dfe9ef') + circ(0, 0, 10, INK), 400, 300, 1, 25))
D['fridge_magnet'] = bg(CRM, R(60, 60, 680, 480, '#dfe9ef', 20) + th(60, 300, 740, 300) + R(80, 150, 22, 80, STEEL, 6) + R(80, 380, 22, 80, STEEL, 6) + g(P('M-90,-60 Q-90,-110 0,-110 Q90,-110 90,-60 Q90,10 0,80 Q-90,10 -90,-60Z', '#e8593b') + circ(0, -40, 24, '#fff2a8'), 400, 380, 1.2))
D['hard_disk'] = bg(CRM, R(120, 80, 560, 440, '#aab2c2', 20) + circ(380, 300, 180, '#3a3a45') + circ(380, 300, 150, '#8f98a8') + circ(380, 300, 40, '#dfe9ef') + circ(380, 300, 12, INK) + g(P('M0,0 L-180,-30 L-170,-6 Z', '#555') + circ(0, 0, 20, STEEL), 600, 440, 1.1, -20))
D['sewing_needle'] = bg(CRM, g(R(-250, -6, 480, 12, '#c9ced8', 6) + P('M230,-6 L300,0 L230,6Z', '#c9ced8') + el(-232, 0, 12, 30, '#fff').replace('fill="#fff"', 'fill="#fff"'), 400, 300, 1.2, -20) + f'<path d="M180,260 Q150,380 280,420 Q420,460 520,400 Q600,360 650,430" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>')
D['earphones'] = bg(CRM, f'<path d="M250,240 Q250,420 400,430 Q550,420 550,240" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>' + ''.join(g(el(0, 0, 55, 48, '#fff') + circ(0, 0, 30, '#c9ced8') + R(-8, -90, 16, 50, '#fff', 6), x, 220, 1, 0) for x in (250, 550)) + f'<path d="M400,430 L400,560" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
D['cassette'] = bg(CRM, R(130, 150, 540, 340, '#4a4a58', 20) + R(190, 190, 420, 110, '#fff6e0', 8) + circ(300, 245, 40, '#555') + circ(500, 245, 40, '#555') + circ(300, 245, 14, '#fff') + circ(500, 245, 14, '#fff') + poly([(220, 490), (250, 390), (550, 390), (580, 490)], '#3a3a45') + ''.join(circ(290 + k * 220, 440, 12, '#aab2c2') for k in range(2)))
D['horseshoe'] = bg(CRM, magnet_u(400, 350, 1.8, 180) + ''.join(g(R(-3, -40, 6, 80, STEEL, 2), 250 + k * 150, 530 + (k % 2) * 20, 1, k * 30) for k in range(0)))
# ---------------- paper ----------------
D['textbook'] = bg(CRM, g(P('M-250,-170 Q-130,-200 0,-150 L0,190 Q-130,150 -250,180Z', '#fff') + P('M250,-170 Q130,-200 0,-150 L0,190 Q130,150 250,180Z', '#fff') + ''.join(th(-220, -110 + k * 36, -40, -90 + k * 36, GREY, 4) + th(220, -110 + k * 36, 40, -90 + k * 36, GREY, 4) for k in range(5)) + R(-250, 175, 500, 22, '#4aa3df', 4), 400, 300, 1))
def eggcup(x, y): return P(f'M{x - 70},{y} L{x - 50},{y + 80} L{x + 50},{y + 80} L{x + 70},{y} Z', '#c9ae88') + el(x, y, 70, 18, '#a8916c')
D['egg_tray'] = bg(CRM, ''.join(eggcup(190 + c * 210, 250 + r * 130) for r in range(2) for c in range(3)))
D['blotting'] = bg(CRM, g(R(-250, -170, 500, 340, '#f4a6b8', 4), 400, 300, 1, -4) + '<circle cx="400" cy="290" r="110" fill="#3a4a8a" opacity=".6"/><circle cx="400" cy="290" r="70" fill="#26357a"/>' + g(P('M0,0 L40,-80 L60,-70 L25,10Z', INK) + poly([(0, 0), (25, 10), (-4, 30)], INK), 560, 160, 1))
D['kraft'] = bg(CRM, R(170, 180, 460, 300, '#b88a50', 18) + th(170, 330, 630, 330, '#8f6a3a', 4) + th(400, 180, 400, 480, '#e8593b', 22) + th(170, 330, 630, 330, '#e8593b', 22) + P('M400,330 Q340,240 300,300 Q340,330 400,330 Q460,330 500,300 Q460,240 400,330', '#e8593b') + ''.join(circ(230 + k * 50, 520, 18, c) for k, c in enumerate((PINK, YEL, ORG, '#8ee0a0'))))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(v))

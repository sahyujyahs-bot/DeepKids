"""Code-drawn card-front pictures (batch h346): kitchen changes, reversible changes, elements, seasons, sun and shadows,
electrical safety, uses of electricity, heat, phones and a lift panel.
python3 app/build/drawings_py/card_h346.py <out dir>   writes <slug>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(k, body): out[k] = wrap(body)
def R(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def P(d, f='none', w=None, extra=''):
    st = f' style="stroke-width:{w}"' if w else ''
    return f'<path class="o" d="{d}" fill="{f}"{st} {extra}/>'
def L(x1, y1, x2, y2, col=INK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def shadow(cx, cy, rx): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.12}" fill="#e6d9b8"/>'
def steam(x, y): return ''.join(P(f'M{x+dx},{y} q-18,-30 0,-55 q18,-25 0,-50', 'none', 5, 'stroke="#b9b2a0"') for dx in (-40, 0, 40))
def flame(x, y, s=1): return g(P('M0,-60 C25,-30 32,-5 18,15 C8,28 -8,28 -18,15 C-32,-5 -15,-30 0,-60Z', ORG) + P('M0,-22 C12,-8 14,4 6,12 C0,17 -6,17 -9,10 C-12,0 -4,-10 0,-22Z', YEL), x, y, s)
def sparkle(x, y, s=1): return g(poly([(0, -22), (5, -5), (22, 0), (5, 5), (0, 22), (-5, 5), (-22, 0), (-5, -5)], '#fff'), x, y, s)
def bowl(cx, cy, w, h, f, rim='#fff'):
    return (P(f'M{cx-w},{cy} Q{cx-w},{cy+h} {cx},{cy+h} Q{cx+w},{cy+h} {cx+w},{cy} Z', f) + el(cx, cy, w, h * .22, rim))
def pan(cx, cy, r, fill='#555b6a', inner='#3c4150'):
    return R(cx + r - 10, cy - 18, 190, 36, '#6b4a3a', 14) + circ(cx, cy, r, fill) + circ(cx, cy, r - 22, inner)
def tawa(cx, cy, r): return R(cx + r - 10, cy - 14, 160, 28, '#6b4a3a', 12) + circ(cx, cy, r, '#4a4f5c') + circ(cx, cy, r - 14, '#363a46')
def chap(cx, cy, r, puff=False):
    b = circ(cx, cy, r, '#f1d49a')
    for dx, dy, rr in ((-.4, -.3, .1), (.3, -.2, .13), (-.1, .35, .12), (.45, .3, .09), (-.5, .25, .08), (.05, -.05, .08)):
        b += el(cx + dx * r, cy + dy * r, rr * r, rr * r * .8, '#b9702f')
    return b
def jar(f='#fbe9a0', grain=False):
    b = shadow(400, 520, 160) + R(280, 190, 240, 320, f, 36) + R(260, 135, 280, 70, '#e8593b', 18) + R(310, 300, 180, 110, '#fff6e0', 12)
    if grain: b += ''.join(circ(300 + (i * 53) % 200, 230 + (i * 37) % 70, 6, '#f1d77a') for i in range(14))
    return b + R(330, 330, 140, 14, INK, 5) + R(340, 360, 120, 10, GREY, 4)
def cube(cx, cy, s, f='#cfeaf7'):
    return (poly([(cx - s, cy - s * .5), (cx, cy - s * 1.1), (cx + s * 1.2, cy - s * .5), (cx + s * .2, cy)], '#e8f6fc')
            + poly([(cx - s, cy - s * .5), (cx + s * .2, cy), (cx + s * .2, cy + s * 1.2), (cx - s, cy + s * .7)], f)
            + poly([(cx + s * .2, cy), (cx + s * 1.2, cy - s * .5), (cx + s * 1.2, cy + s * .7), (cx + s * .2, cy + s * 1.2)], '#a9d4ea')
            + L(cx - s * .7, cy - s * .1, cx - s * .3, cy + s * .1, '#fff', 4))

# ---------------- kitchen ----------------
put('butter_dosa', shadow(400, 500, 280) + circ(400, 300, 200, '#e4a447') + circ(400, 300, 160, '#efbd62')
    + ''.join(circ(400 + 120 * math.cos(a), 300 + 120 * math.sin(a), 11, '#c9832c') for a in [i * 0.9 for i in range(7)])
    + el(430, 320, 70, 42, '#fde88a') + R(385, 280, 70, 50, '#ffe46b', 8, 'transform="rotate(-10 420 305)"') + el(480, 345, 40, 20, '#fde88a') + steam(400, 150))
put('chocolate', shadow(400, 530, 190) + R(230, 100, 340, 420, '#7a4426', 14) + ''.join(L(230 + i * 85, 100, 230 + i * 85, 520, '#4d2a14', 5) for i in (1, 2, 3)) + ''.join(L(230, 100 + j * 84, 570, 100 + j * 84, '#4d2a14', 5) for j in range(1, 5))
    + ''.join(R(246 + i * 85, 112 + j * 84, 60, 20, '#a56a3f', 6) for i in range(4) for j in range(5)) + poly([(230, 430), (570, 400), (570, 520), (230, 520)], '#d9d9e2'))
put('ghee_grainy', jar('#fbe9a0', True))
put('ghee_jar', jar('#f6d56a'))
put('ice_tray', shadow(400, 500, 300) + R(100, 250, 600, 240, '#6fa8d6', 28) + ''.join(R(130 + i * 140, 280, 120, 180, '#d9f0fb', 14) + L(150 + i * 140, 300, 190 + i * 140, 300, '#fff', 8) for i in range(4)))
put('ice_cream_bowl', shadow(400, 500, 250) + bowl(400, 330, 220, 170, '#5aa6d8') + circ(340, 300, 85, '#f9b6c8') + circ(450, 270, 90, '#fff0c9')
    + P('M270,310 q-10,50 10,70 M360,350 q5,40 20,50 M440,340 q-8,45 6,70', 'none', 14, 'stroke="#f9b6c8"') + el(400, 430, 190, 22, '#f9d6e0'))
put('rice_bowl', shadow(400, 520, 230) + bowl(400, 330, 200, 180, '#c8553d') + P('M220,330 Q250,170 400,160 Q550,170 580,330Z', '#fffdf5')
    + ''.join(el(300 + (i * 47) % 200, 210 + (i * 31) % 100, 11, 5, '#e9e2d0', (i * 40) % 180) for i in range(18)) + steam(400, 140))
put('curd_bowl', shadow(400, 520, 230) + bowl(400, 330, 200, 170, '#3f8f8a') + el(400, 330, 188, 40, '#fffdf5') + el(380, 322, 110, 14, '#f1ecdf') + R(450, 140, 20, 170, '#c9ced8', 8, 'transform="rotate(25 460 300)"'))
put('dosa_masala', shadow(400, 500, 300) + P('M110,330 Q400,110 690,330 Q400,430 110,330Z', '#e0a24a') + P('M110,330 Q400,430 690,330 Q400,500 110,330Z', '#c98a34')
    + ''.join(P(f'M{200+i*80},{300-abs(i-3)*10+20} q20,30 30,80', 'none', 4, 'stroke="#b87225"') for i in range(6)) + el(130, 330, 30, 20, '#f6c744'))
put('chapati_tawa', shadow(400, 520, 280) + tawa(380, 310, 210) + chap(380, 310, 175))
put('popcorn', shadow(400, 520, 250) + P('M220,330 L260,520 L540,520 L580,330Z', '#e8593b') + ''.join(L(290 + i * 60, 335, 305 + i * 55, 520, '#fff6e0', 12) for i in range(4))
    + ''.join(circ(250 + (i * 71) % 300, 300 - (i * 53) % 90, 34, '#fffdf5') + circ(250 + (i * 71) % 300 + 12, 290 - (i * 53) % 90, 14, '#f6d56a') for i in range(11)))
put('butter_to_ghee', shadow(400, 520, 300) + pan(360, 320, 210, '#555b6a', '#3c4150') + circ(360, 320, 160, '#f6c744') + circ(360, 320, 110, '#f9d86a')
    + R(305, 290, 70, 50, '#fff0a0', 8, 'transform="rotate(-8 340 315)"') + steam(360, 150))
put('onion_brown', shadow(400, 520, 300) + pan(360, 320, 210, '#555b6a', '#9a8f80')
    + ''.join(el(250 + (i * 67) % 220, 230 + (i * 47) % 170, 52, 26, '#a8671f', (i * 37) % 180) + el(250 + (i * 67) % 220, 230 + (i * 47) % 170, 30, 12, '#d89a4a', (i * 37) % 180) for i in range(8)))
put('idli_batter', shadow(400, 520, 230) + bowl(400, 320, 200, 190, '#4aa3df') + P('M210,320 Q220,200 300,190 Q330,140 400,170 Q480,130 520,190 Q580,200 590,320Z', '#fffdf5')
    + ''.join(circ(260 + (i * 59) % 280, 230 + (i * 37) % 70, 8 + i % 3 * 4, '#fff6e0') for i in range(9)))

# ---------------- reversible ----------------
put('dough_flat', shadow(220, 450, 130) + el(220, 330, 105, 95, '#f3e2bb') + el(190, 300, 30, 14, '#fff6e0', -30)
    + arrow(350, 330, 450, 330) + shadow(570, 450, 140) + el(570, 400, 130, 38, '#f3e2bb') + el(540, 392, 40, 8, '#fff6e0'))
put('roti', shadow(400, 520, 280) + chap(400, 310, 215))
put('ice_cubes', shadow(400, 520, 260) + cube(270, 340, 90) + cube(440, 380, 90) + cube(380, 220, 90) + cube(520, 250, 70))
put('toothpick_snapped', shadow(400, 500, 300) + P('M110,360 L380,320 L395,345 L120,390Z', '#e8c276') + poly([(110, 360), (60, 400), (120, 390)], '#e8c276') + P('M440,300 L690,230 L700,255 L460,330Z', '#e8c276') + poly([(690, 230), (740, 200), (700, 255)], '#e8c276')
    + poly([(380, 320), (440, 300), (460, 330), (395, 345)], '#d8a850'))
put('sponge', shadow(400, 500, 250) + R(180, 230, 440, 130, '#8ccf5a', 14) + R(180, 330, 440, 120, '#f6d04a', 14) + ''.join(el(220 + (i * 61) % 360, 370 + (i * 23) % 60, 12, 8, '#d8aa20') for i in range(8)) + ''.join(el(210 + (i * 53) % 380, 270 + (i * 29) % 50, 10, 6, '#5e9e32') for i in range(6)))
put('papad', shadow(400, 520, 270) + circ(400, 300, 215, '#f0cf88') + ''.join(circ(400 + r * math.cos(a), 300 + r * math.sin(a), 12, '#c9832c') for r, a in [(60 + (i * 37) % 120, i * 1.1) for i in range(14)]) + ''.join(circ(400 + (i * 61) % 300 - 150, 300 + (i * 43) % 280 - 140, 5, '#7a4a2a') for i in range(14)))
put('egg_boiled', shadow(400, 520, 220) + el(400, 320, 170, 210, '#fffdf5') + el(400, 340, 80, 90, '#f6c744') + el(375, 310, 22, 22, '#fde88a'))
put('rubber_band', R(120, 260, 36, 100, GREY, 6) + R(644, 260, 36, 100, GREY, 6) + '<ellipse cx="400" cy="310" rx="265" ry="38" fill="none" stroke="#1f2440" stroke-width="22"/><ellipse cx="400" cy="310" rx="265" ry="38" fill="none" stroke="#e8593b" stroke-width="12"/>')
put('clay_pot', shadow(400, 530, 230) + P('M260,160 Q150,300 280,480 Q400,540 520,480 Q650,300 540,160 Z', '#c8553d') + R(240, 120, 320, 60, '#a9432d', 14) + P('M200,300 Q400,360 600,300', 'none', 6, 'stroke="#8a321f"') + el(300, 280, 22, 60, '#e07a5a', 20))
put('shirt', shadow(400, 540, 260) + P('M250,100 L330,80 Q400,150 470,80 L550,100 L690,230 L610,290 L560,240 L560,500 L240,500 L240,240 L190,290 L110,230Z', '#4aa3df') + P('M330,80 Q400,150 470,80 L440,70 Q400,110 360,70Z', '#2f78b0')
    + ''.join(circ(400, 190 + i * 70, 9, '#fff6e0') for i in range(4)) + R(270, 280, 90, 80, '#3f8fcb', 6))
put('match_burnt', shadow(400, 540, 260) + R(180, 440, 460, 30, '#e8c276', 8, 'transform="rotate(-24 400 455)"') + circ(600, 300, 42, '#2b2b33') + circ(585, 280, 14, '#4a4a55')
    + el(250, 430, 45, 16, '#8f8f98', -20) + el(320, 410, 30, 12, '#b0b0b8', -10) + P('M600,230 q-20,-40 0,-80 q20,30 0,80', '#4a4a55') )

# ---------------- elements ----------------
put('gold_coin', shadow(400, 520, 230) + circ(400, 300, 215, '#e8b422') + circ(400, 300, 175, '#f6d44e') + text(400, 345, 'Au', 't').replace('class="t"', 'class="t" style="font-size:110px"') + sparkle(190, 130, 1.4) + sparkle(640, 150, 1) + sparkle(620, 470, 1.1))
put('silver_coin', shadow(400, 520, 230) + circ(400, 300, 215, '#a7adb8') + circ(400, 300, 175, '#dfe3ea') + text(400, 345, 'Ag', 't').replace('class="t"', 'class="t" style="font-size:110px"') + sparkle(190, 130, 1.4) + sparkle(640, 150, 1))
put('diamond', shadow(400, 540, 230) + poly([(200, 230), (300, 130), (500, 130), (600, 230), (400, 500)], '#bfe8f8') + poly([(200, 230), (600, 230), (500, 130), (300, 130)], '#e0f5fd')
    + L(300, 130, 340, 230, INK, 3) + L(500, 130, 460, 230, INK, 3) + L(340, 230, 400, 500, INK, 3) + L(460, 230, 400, 500, INK, 3) + L(400, 130, 340, 230, INK, 3) + L(400, 130, 460, 230, INK, 3) + sparkle(640, 120, 1.3) + sparkle(160, 180, 1))
put('copper_wire', shadow(400, 530, 260) + ''.join(el(250 + i * 50, 300, 42, 135, '#c8693c') + el(250 + i * 50, 300, 22, 120, 'none') for i in range(7)) + ''.join(P(f'M{250+i*50-40},300 q40,-110 80,0', 'none', 7, 'stroke="#f0a070"') for i in range(0)) + P('M120,390 Q60,430 40,520', 'none', 20, 'stroke="#1f2440"') + P('M120,390 Q60,430 40,520', 'none', 12, 'stroke="#d97a3c"'))
put('sulfur', shadow(400, 520, 280) + el(400, 440, 270, 60, '#e8e2d0') + P('M170,440 Q250,200 400,170 Q550,200 630,440 Q400,500 170,440Z', '#f4e04a') + ''.join(circ(250 + (i * 59) % 300, 300 + (i * 41) % 120, 5, '#c9b52a') for i in range(16)) + P('M300,330 Q360,250 420,240', 'none', 6, 'stroke="#fff6a0"'))
put('helium_balloon', circ(400, 230, 170, '#e8593b') + poly([(375, 395), (425, 395), (400, 365)], '#c94327') + el(330, 160, 40, 70, '#f5907a', 30) + P('M400,395 q-30,50 20,90 q40,40 -20,100', 'none', 5) + '<g opacity=".95">' + el(130, 480, 70, 28, '#fff') + el(180, 500, 60, 24, '#fff') + el(650, 540, 80, 28, '#fff') + '</g>')
put('water_glass', shadow(400, 540, 200) + P('M240,110 L560,110 L520,500 Q400,540 280,500Z', '#e8f6fc') + P('M252,190 L548,190 L515,490 Q400,530 285,490Z', '#8fd0f2') + L(300, 130, 320, 170, '#fff', 7) + P('M270,190 Q335,215 400,190 Q465,165 530,190', 'none', 4, 'stroke="#fff"'))
put('salt', shadow(400, 530, 300) + el(400, 450, 270, 62, '#e8e2d0') + P('M220,450 Q260,260 400,240 Q540,260 580,450 Q400,500 220,450Z', '#fffdf5')
    + ''.join(R(270 + (i * 53) % 220, 300 + (i * 37) % 110, 18, 18, '#e0f0f8', 3, f'transform="rotate({(i*29)%60} 300 330)"') for i in range(14)) + sparkle(560, 200, 1))
put('sugar', shadow(400, 540, 300) + ''.join(R(270 + i * 100, 400 - (i % 2) * 60, 90, 90, '#fffdf5', 10) for i in range(0)) + el(400, 450, 270, 62, '#e8e2d0') + P('M220,450 Q260,260 400,240 Q540,260 580,450 Q400,500 220,450Z', '#fffaf0')
    + ''.join(circ(270 + (i * 53) % 260, 310 + (i * 37) % 110, 6, '#fff') + circ(270 + (i * 53) % 260, 310 + (i * 37) % 110, 3, '#f1e6c6') for i in range(18)) + R(500, 170, 60, 60, '#fffdf5', 8, 'transform="rotate(14 530 200)"') + R(570, 220, 60, 60, '#fffdf5', 8, 'transform="rotate(-10 600 250)"'))
put('steel_tumbler', shadow(400, 540, 200) + P('M250,150 L550,150 L510,500 Q400,530 290,500Z', '#b9bfcb') + el(400, 150, 150, 26, '#e8ebf0') + el(400, 150, 128, 18, '#8b91a0') + P('M290,190 L320,190 L335,480 L305,478Z', '#fff', None, 'opacity=".7"') + R(250, 400, 300, 20, '#9aa0ae', 4, 'transform="rotate(0)"'))
put('brass_lamp', shadow(400, 540, 230) + el(400, 500, 150, 34, '#c99a2a') + R(380, 330, 40, 170, '#d9aa3a', 8) + P('M200,300 Q400,430 600,300 Q560,230 400,230 Q240,230 200,300Z', '#e0b240') + el(400, 235, 90, 18, '#c99a2a') + R(480, 200, 40, 40, '#d9aa3a', 8) + flame(400, 215, 1.2) + L(260, 285, 300, 330, '#fff2b0', 7))
put('tarnished_spoon', shadow(400, 540, 300) + P('M110,420 L430,330 L450,370 L130,460Z', '#b9bfcb') + el(560, 320, 140, 100, '#b9bfcb', -15) + el(560, 320, 112, 74, '#d0d5de', -15)
    + el(520, 340, 50, 30, '#333340', -15) + el(600, 290, 36, 24, '#4a4a58', -15) + el(300, 395, 38, 14, '#333340', -15))
put('rusty_nail', shadow(400, 540, 300) + P('M140,360 L610,260 L630,300 L160,410Z', '#b0b0b8') + circ(650, 270, 0, '#fff') + el(650, 275, 28, 55, '#8f8f98', -12) + poly([(140, 360), (60, 400), (160, 410)], '#b0b0b8')
    + el(300, 350, 90, 30, '#c8693c', -12) + el(480, 310, 60, 26, '#a9432d', -12) + el(190, 385, 30, 16, '#c8693c', -12) + el(600, 288, 40, 22, '#c8693c', -12))

# ---------------- seasons ----------------
rain = lambda: ''.join(L(60 + i * 62, 40 + (i % 3) * 25, 40 + i * 62, 100 + (i % 3) * 25, '#4aa3df', 6) for i in range(12))
put('wet_clothes_rain', rain() + L(60, 190, 740, 190, INK, 5) + ''.join(P(f'M{x},190 L{x+12},330 Q{x+80},350 {x+140},330 L{x+135},190Z', c, None) for x, c in ((110, '#f4a6b8'), (310, '#fff0a0'), (510, '#bfe3f5'))) + L(60, 190, 60, 540) + L(740, 190, 740, 540) + ''.join(L(60 + i * 62, 380 + (i % 3) * 25, 40 + i * 62, 440 + (i % 3) * 25, '#4aa3df', 6) for i in range(0)))
put('moss_wall', R(100, 100, 600, 420, '#c97d5a', 6) + ''.join(L(100, 100 + j * 70, 700, 100 + j * 70, '#8a4a30', 4) for j in range(1, 6)) + ''.join(L(160 + (i * 90 + j * 45) % 520, 100 + j * 70, 160 + (i * 90 + j * 45) % 520, 170 + j * 70, '#8a4a30', 4) for j in range(0, 5) for i in range(1) )
    + P('M100,520 Q120,380 220,400 Q280,300 380,380 Q480,320 540,420 Q640,360 700,470 L700,520Z', '#5fae4a') + ''.join(circ(150 + (i * 67) % 520, 400 + (i * 31) % 100, 12, '#7ec862') for i in range(12)))
put('laddoo_chikki', shadow(400, 540, 300) + ''.join(circ(200 + i * 120 + (j % 2) * 60, 300 + j * 20, 62, '#4a3a2a') + circ(200 + i * 120 + (j % 2) * 60, 300 + j * 20, 56, '#8a6a4a') for i in range(2) for j in range(1)) + circ(260, 330, 75, '#5a4634') + ''.join(circ(260 + (i*47) % 100 - 50, 330 + (i*31) % 100 - 50, 5, '#e8dcc0') for i in range(14)) + circ(420, 340, 70, '#5a4634') + ''.join(circ(420 + (i*43) % 100 - 50, 340 + (i*29) % 90 - 45, 5, '#e8dcc0') for i in range(14))
    + P('M510,260 L690,300 L670,400 L490,360Z', '#c8863a') + ''.join(circ(520 + (i * 41) % 160, 290 + (i * 23) % 90, 8, '#8a5320') for i in range(8)))

# ---------------- sun and shadow ----------------
def sunscene(slug, sunx, suny, shlen, shdir, sky, night=False):
    b = f'<rect width="800" height="600" fill="{sky}"/>' + R(0, 440, 800, 160, '#8fbf6a' if not night else '#2d4a3a', 0)
    if night:
        b += ''.join(circ((k * 173) % 800, (k * 97) % 380, 2 + k % 3, '#fff6e0') for k in range(25)) + circ(600, 110, 55, '#f4efd0') + circ(625, 95, 48, sky)
    else:
        b += ''.join(L(sunx + 70 * math.cos(a), suny + 70 * math.sin(a), sunx + 95 * math.cos(a), suny + 95 * math.sin(a), '#f28c28', 6) for a in [i * math.pi / 5 for i in range(10)]) + circ(sunx, suny, 52, '#f6c744')
    px = 400
    if shlen: b += poly([(px - 10, 500), (px + 10, 500), (px + shdir * shlen + 10, 520), (px + shdir * shlen - 10, 520)], '#2d4a2a' if not night else '#1d3a2a')
    b += R(px - 14, 330, 28, 175, '#8a5a3a', 6) + circ(px, 290, 70, '#3f9a52') + circ(px - 40, 320, 45, '#4faa62') + circ(px + 40, 320, 45, '#4faa62') if not night else ''
    return b
def tree(px, sh, night=False, shdir=1):
    b = ''
    if sh: b += poly([(px - 14, 500), (px + 14, 500), (px + shdir * sh + 14, 530), (px + shdir * sh - 14, 530)], '#4d7a3a')
    return b + R(px - 14, 330, 28, 180, '#8a5a3a', 6) + circ(px, 290, 72, '#3f9a52') + circ(px - 42, 325, 46, '#4faa62') + circ(px + 42, 325, 46, '#4faa62')
def scene(slug, sx, sy, sh, sky, night=False, label=''):
    b = f'<rect width="800" height="600" fill="{sky}"/>'
    if night:
        b += ''.join(circ((k * 173) % 800, (k * 97) % 380, 2 + k % 3, '#fff6e0') for k in range(30)) + circ(600, 110, 55, '#f4efd0') + circ(625, 95, 48, sky)
    else:
        b += ''.join(L(sx + 66 * math.cos(a), sy + 66 * math.sin(a), sx + 90 * math.cos(a), sy + 90 * math.sin(a), '#f28c28', 6) for a in [i * math.pi / 5 for i in range(10)]) + circ(sx, sy, 50, '#f6c744')
    b += R(0, 480, 800, 120, '#2d4a3a' if night else '#8fbf6a', 0)
    b += tree(400, 0 if night else sh[0], night, sh[1] if not night else 1)
    put(slug, b)
scene('sun_sunrise', 70, 450, (330, 1), '#f9c9a0')
scene('sun_8am', 130, 330, (230, 1), '#fbe0b0')
scene('sun_10am', 230, 190, (130, 1), '#cfeaf7')
scene('sun_noon', 400, 90, (0, 1), '#bfe3f5')
scene('sun_2pm', 570, 190, (130, -1), '#cfeaf7')
scene('sun_4pm', 670, 330, (230, -1), '#fbe0b0')
scene('sun_sunset', 740, 450, (330, -1), '#f4a98a')
scene('sun_midnight', 0, 0, (0, 1), '#1b2250', True)

# ---------------- electrical safety ----------------
def socket(cx, cy, s=1): return g(R(-110, -110, 220, 220, '#f4efe0', 22) + circ(0, -10, 70, '#e0d8c4') + R(-45, -40, 18, 54, INK, 4) + R(27, -40, 18, 54, INK, 4) + circ(0, 40, 12, INK) + R(60, 70, 36, 18, '#e8593b', 5), cx, cy, s)
put('key_socket', shadow(400, 560, 220) + socket(400, 280, 1.5) + g(circ(0, 0, 46, '#e8b422') + circ(0, 0, 18, '#fff6e0') + R(40, -10, 190, 24, '#e8b422', 6) + R(160, 14, 20, 30, '#e8b422', 4) + R(195, 14, 20, 24, '#e8b422', 4), 120, 130, 0.9, 35)
    + g(poly([(0, -30), (25, 10), (-25, 10)], YEL) + L(0, -14, 0, 0, INK, 5) + dot(0, 6, 3), 640, 120, 1.6))
put('remote_cells', shadow(400, 540, 220) + R(280, 80, 240, 420, '#3a3f4e', 40) + ''.join(circ(340 + (i % 2) * 120, 160 + (i // 2) * 70, 24, c) for i, c in enumerate((RED, GREEN, BLUE, YEL, '#f4efe0', '#f4efe0'))) + R(310, 400, 180, 60, '#2a2e3a', 10) + circ(400, 280, 0, '#fff')
    + g(R(0, 0, 140, 60, '#d8d8e0', 14) + R(-14, 18, 20, 24, '#b9bfcb', 4) + R(20, 0, 22, 60, '#f6c744', 0) + R(100, 0, 8, 60, INK, 0), 560, 480, 1, -20))
put('water_board', shadow(400, 560, 320) + R(110, 300, 580, 110, '#4a4f5c', 24) + ''.join(R(160 + i * 100, 330, 70, 50, '#d9d9e0', 8) + circ(195 + i * 100, 355, 8, INK) for i in range(5)) + L(660, 410, 740, 470, INK, 8)
    + el(330, 480, 240, 50, '#8fd0f2') + el(250, 470, 60, 14, '#d9f0fb') + ''.join(g(P('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', '#8fd0f2'), x, y, 1.2) for x, y in ((250, 190), (190, 120), (420, 160))) + R(180, 180, 90, 40, 'none', 0, 'opacity="0"'))
put('crows_wire', f'<rect width="800" height="600" fill="{SKY}"/>' + L(0, 330, 800, 340, INK, 8) + L(0, 400, 800, 405, INK, 8) + L(150, 250, 150, 600, '#8a5a3a', 24) + L(650, 250, 650, 600, '#8a5a3a', 24)
    + ''.join(g(el(0, -30, 60, 40, '#2b2b33') + circ(55, -62, 24, '#2b2b33') + poly([(72, -66), (110, -56), (72, -48)], '#8f8f98') + dot(60, -68, 4, '#fff') + P('M-50,-30 L-100,-4 L-50,-12Z', '#2b2b33') + L(-8, 4, -8, 28, '#2b2b33', 6) + L(14, 4, 14, 28, '#2b2b33', 6), x, 330 + (x - 400) * .033 + 5, 1) for x in (300, 500)))

# ---------------- appliances ----------------
def appl(slug, body): put(slug, shadow(400, 560, 260) + body)
appl('fan', L(400, 80, 400, 200, INK, 14) + circ(400, 300, 50, '#c9ced8') + ''.join(g(el(120, 0, 120, 46, c), 400, 300, 1, a) for a, c in ((-90, '#4aa3df'), (30, '#f6c744'), (150, '#e8593b'))) + circ(400, 300, 30, '#8f8f98') + R(385, 80, 30, 40, '#8f8f98', 6))
appl('fridge', R(250, 70, 300, 470, '#e8f0f5', 24) + L(250, 250, 550, 250, INK, 5) + R(270, 120, 16, 100, GREY, 6) + R(270, 290, 16, 180, GREY, 6) + R(200, 520, 40, 20, INK, 4) + R(560, 520, 0, 0, INK) + L(330, 100, 360, 100, '#fff', 8))
appl('mixie', P('M290,200 L510,200 L480,360 L320,360Z', '#bfe3f5') + R(280, 170, 240, 36, '#2a2e3a', 10) + R(260, 350, 280, 190, '#e8593b', 28) + circ(400, 450, 40, '#fff6e0') + L(400, 450, 420, 430, INK, 6) + R(340, 130, 120, 48, '#2a2e3a', 12) + ''.join(el(350 + i * 50, 300, 20, 8, '#f4a6b8') for i in range(0)))
appl('tv', R(110, 100, 580, 380, '#2a2e3a', 28) + R(140, 128, 520, 320, '#8fd0f2', 10) + P('M140,360 Q260,280 400,350 Q540,290 660,360 L660,448 L140,448Z', '#7ab648') + circ(540, 210, 36, '#f6c744') + R(320, 480, 160, 30, '#2a2e3a', 8) + R(260, 510, 280, 24, '#2a2e3a', 10))
appl('tube_light', R(80, 230, 640, 90, '#fffdf5', 45) + R(60, 220, 40, 110, '#8f8f98', 10) + R(700, 220, 40, 110, '#8f8f98', 10) + L(180, 160, 150, 100, '#f6c744', 7) + L(400, 150, 400, 85, '#f6c744', 7) + L(620, 160, 650, 100, '#f6c744', 7) + ''.join(L(100 + i * 70, 275, 140 + i * 70, 275, '#fff6a0', 10) for i in range(0)))
appl('geyser', R(250, 70, 300, 420, '#e8f0f5', 60) + circ(400, 190, 48, '#c9ced8') + L(400, 190, 420, 165, '#e8593b', 7) + R(380, 490, 40, 60, '#8f8f98', 6) + R(300, 500, 0, 0, INK) + R(290, 330, 220, 56, '#bfe3f5', 10) + L(330, 358, 470, 358, '#e8593b', 7))
appl('iron', P('M130,420 Q150,300 300,280 L560,280 Q680,300 690,420Z', '#c9ced8') + R(130, 420, 560, 54, '#8f8f98', 14) + P('M250,280 Q400,100 530,280', 'none', 40, 'stroke="#1f2440"') + P('M250,280 Q400,110 530,280', 'none', 26, 'stroke="#e8593b"') + circ(210, 360, 18, '#f6c744') + L(300, 345, 560, 345, '#fff', 8))
appl('washing_machine', R(220, 70, 360, 470, '#e8f0f5', 28) + circ(400, 340, 130, '#8f8f98') + circ(400, 340, 105, '#8fd0f2') + P('M300,360 Q350,320 400,360 Q450,400 500,360', 'none', 6, 'stroke="#fff"') + R(250, 100, 100, 40, '#c9ced8', 8) + circ(450, 120, 20, '#e8593b') + circ(510, 120, 20, '#4aa3df'))
appl('water_pump', R(190, 300, 320, 180, '#4aa3df', 36) + R(500, 340, 160, 40, '#c9ced8', 8) + R(640, 280, 36, 100, '#c9ced8', 8) + R(220, 250, 260, 60, '#2a67a0', 14) + L(250, 360, 470, 360, '#fff', 8) + L(250, 410, 470, 410, '#fff', 8) + circ(350, 160, 70, '#fff6e0') + L(350, 160, 390, 130, '#e8593b', 7) + R(330, 220, 40, 40, '#c9ced8', 6) + ''.join(g(P('M0,-20 C12,-4 16,4 16,10 A16,16 0 0 1 -16,10 C-16,4 -12,-4 0,-20Z', '#8fd0f2'), x, y, 1) for x, y in ((700, 440), (740, 500))))
appl('lift', R(200, 60, 400, 480, '#c9ced8', 20) + R(240, 110, 150, 400, '#e8f0f5', 6) + R(410, 110, 150, 400, '#e8f0f5', 6) + L(400, 110, 400, 510, INK, 5) + poly([(380, 70), (420, 70), (400, 92)], '#e8593b') + R(612, 280, 70, 120, '#8f8f98', 10) + circ(647, 315, 14, YEL) + circ(647, 365, 14, YEL))
appl('wifi_box', R(150, 360, 500, 110, '#2a2e3a', 20) + L(240, 360, 200, 130, '#2a2e3a', 18) + L(560, 360, 600, 130, '#2a2e3a', 18) + circ(250, 415, 11, GREEN) + circ(300, 415, 11, GREEN) + circ(350, 415, 11, YEL) + ''.join(P(f'M{285+k*0},{180-k*0} ', 'none') for k in range(0)) + ''.join(P(f'M{400-k},{300-k*.6} a{k},{k} 0 0 1 {2*k},0', 'none', 10, 'stroke="#4aa3df"') for k in (50, 100, 150)) + dot(400, 308, 12, '#4aa3df'))
appl('kettle', P('M260,500 L270,230 Q400,160 530,230 L540,500Z', '#c9ced8') + R(250, 480, 300, 40, '#2a2e3a', 12) + P('M530,260 Q690,260 680,400 L640,400 Q650,300 540,330', '#2a2e3a') + P('M270,260 L190,190 L215,170 L290,230Z', '#c9ced8') + R(340, 190, 120, 24, '#2a2e3a', 10) + circ(360, 400, 16, GREEN) + L(300, 300, 310, 440, '#fff', 8) + steam(215, 150))
appl('torch', R(240, 270, 330, 100, '#e8b422', 20) + P('M570,250 L690,200 L690,440 L570,390Z', '#c9ced8') + P('M690,200 L700,200 L700,440 L690,440Z', '#fff') + R(250, 300, 100, 40, '#8f8f98', 8) + R(380, 300, 40, 40, INK, 6) + g(poly([(0, -8), (140, -70), (140, 70), (0, 8)], '#fff6a0') , 700, 320, 1) )
appl('wall_clock', circ(400, 290, 220, '#4aa3df') + circ(400, 290, 190, '#fffdf5') + ''.join(L(400 + 165 * math.sin(a), 290 - 165 * math.cos(a), 400 + 180 * math.sin(a), 290 - 180 * math.cos(a), INK, 6) for a in [i * math.pi / 6 for i in range(12)]) + L(400, 290, 400, 160, INK, 9) + L(400, 290, 480, 330, INK, 9) + L(400, 290, 330, 220, RED, 4) + circ(400, 290, 12, INK))
appl('tv_remote', R(300, 60, 200, 460, '#3a3f4e', 40) + circ(400, 130, 28, RED) + ''.join(R(330 + (i % 3) * 52, 210 + (i // 3) * 64, 40, 46, c, 10) for i, c in enumerate(('#c9ced8', '#c9ced8', '#c9ced8', '#c9ced8', '#c9ced8', '#c9ced8', '#4aa3df', '#4aa3df', '#4aa3df'))) + R(330, 470, 140, 20, '#8f8f98', 8) + ''.join(P(f'M{400+k},{50-k*.0} a0,0 0 0 1 0,0', 'none') for k in range(0)))
appl('toy_car', P('M110,400 L130,320 Q150,300 230,300 L290,220 Q310,200 400,200 L520,200 Q560,200 590,300 L660,320 Q690,330 690,400Z', '#e8593b') + P('M300,230 L400,230 L400,300 L260,300Z', '#bfe3f5') + P('M430,230 L520,230 L555,300 L430,300Z', '#bfe3f5') + circ(220, 410, 62, '#2a2e3a') + circ(220, 410, 26, '#c9ced8') + circ(580, 410, 62, '#2a2e3a') + circ(580, 410, 26, '#c9ced8') + circ(670, 350, 14, YEL))
appl('kitchen_scale', R(120, 330, 560, 170, '#9ad0c8', 40) + el(400, 330, 220, 36, '#c9ced8') + R(300, 380, 200, 70, '#2a3a38', 10) + text(400, 436, '250', 't').replace('class="t"', 'class="t" style="fill:#9fe870;font-size:44px;stroke:none"') + circ(160, 420, 0, INK) + el(400, 275, 160, 40, '#c9ced8') + P('M300,250 Q400,120 500,250Z', '#fff6e0'))
appl('radio', R(110, 220, 580, 300, '#a9794a', 30) + R(150, 270, 220, 200, '#f6d89a', 14) + ''.join(L(170 + i * 40, 300, 170 + i * 40, 440, '#c8863a', 4) for i in range(5)) + circ(480, 340, 56, '#2a2e3a') + circ(480, 340, 26, '#c9ced8') + circ(600, 340, 36, '#2a2e3a') + L(630, 220, 700, 90, INK, 8) + circ(700, 90, 10, INK) + R(430, 440, 200, 20, '#6b4a3a', 6))
appl('wrist_watch', R(330, 40, 140, 160, '#3a3f4e', 20) + R(330, 400, 140, 160, '#3a3f4e', 20) + circ(400, 300, 135, '#c9ced8') + circ(400, 300, 110, '#fffdf5') + L(400, 300, 400, 220, INK, 8) + L(400, 300, 450, 330, INK, 8) + ''.join(L(400 + 90 * math.sin(a), 300 - 90 * math.cos(a), 400 + 100 * math.sin(a), 300 - 100 * math.cos(a), INK, 5) for a in [i * math.pi / 6 for i in range(12)]) + circ(400, 300, 8, INK) + R(530, 285, 28, 30, '#8f8f98', 6))
appl('thermometer', R(110, 260, 560, 80, '#f4efe0', 40) + R(150, 285, 380, 30, '#bfe3f5', 14) + R(150, 285, 200, 30, RED, 14) + circ(150, 300, 0, RED) + circ(660, 300, 70, '#e8593b') + ''.join(L(380 + i * 30, 262, 380 + i * 30, 276 if i % 2 else 285, INK, 3) for i in range(6)) + circ(680, 300, 22, '#f5907a'))
appl('phone', R(250, 40, 300, 520, '#2a2e3a', 44) + R(272, 90, 256, 400, '#8fd0f2', 14) + P('M272,400 Q380,330 528,400 L528,490 L272,490Z', '#7ab648') + circ(440, 180, 36, '#f6c744') + circ(400, 525, 14, '#555b6a') + R(360, 62, 80, 10, '#555b6a', 4))
appl('laptop', R(170, 90, 460, 320, '#2a2e3a', 24) + R(195, 115, 410, 270, '#bfe3f5', 8) + P('M195,300 Q300,230 400,290 Q500,240 605,300 L605,385 L195,385Z', '#7ab648') + circ(500, 180, 30, '#f6c744') + P('M110,410 L690,410 L740,500 Q740,520 700,520 L100,520 Q60,520 60,500Z', '#c9ced8') + R(340, 450, 120, 30, '#8f8f98', 8))
appl('emergency_lamp', R(150, 280, 500, 220, '#fffdf5', 30) + R(150, 280, 500, 70, '#e8593b', 0) + R(210, 330, 380, 130, '#fff6a0', 14) + L(210, 330, 590, 330, INK, 4) + ''.join(L(250 + i * 60, 215, 220 + i * 70, 150, '#f6c744', 7) for i in range(0)) + L(240, 250, 190, 190, '#f6c744', 8) + L(400, 250, 400, 170, '#f6c744', 8) + L(560, 250, 610, 190, '#f6c744', 8) + circ(180, 400, 0, INK) + circ(640, 330, 14, GREEN))
appl('power_bank', R(180, 180, 440, 300, '#3a3f4e', 36) + R(210, 210, 380, 240, '#c9ced8', 20) + ''.join(R(240 + i * 80, 380, 60, 36, GREEN if i < 3 else '#8f8f98', 8) for i in range(4)) + R(560, 150, 40, 40, '#8f8f98', 6) + R(555, 478, 55, 20, '#8f8f98', 4) + poly([(400, 235), (360, 320), (400, 320), (380, 365), (440, 285), (402, 285), (425, 235)], YEL))
appl('hair_dryer', P('M120,170 Q120,100 280,100 L530,110 L530,300 L280,310 Q120,300 120,170Z', '#e8593b') + R(530, 140, 100, 130, '#2a2e3a', 12) + P('M300,300 L340,300 L370,520 L290,520Z', '#555b6a') + ''.join(P(f'M{660+i*20},{170+i*35} q50,10 90,0', 'none', 7, 'stroke="#f28c28"') for i in range(3)) + circ(250, 200, 36, '#f5907a'))
appl('air_conditioner', R(80, 150, 640, 220, '#f4efe0', 30) + R(110, 300, 580, 40, '#d0d8e0', 8) + ''.join(L(130 + i * 40, 316, 130 + i * 40, 330, INK, 4) for i in range(14)) + circ(620, 210, 12, '#4aa3df') + R(130, 190, 140, 24, '#c9ced8', 6) + ''.join(P(f'M{200+i*180},400 q30,60 -20,120', 'none', 8, 'stroke="#4aa3df"') for i in range(3)) + g(poly([(0, -30), (8, -10), (28, -18), (14, 0), (28, 18), (8, 10), (0, 30), (-8, 10), (-28, 18), (-14, 0), (-28, -18), (-8, -10)], '#bfe3f5'), 670, 480, 1))
appl('doorbell', R(260, 100, 280, 400, '#f4efe0', 40) + circ(400, 270, 80, '#c9ced8') + circ(400, 270, 52, '#e8593b') + P('M400,200 v30', 'none') + ''.join(P(f'M{600+k*0},{220+k*30} a{40+k*0},{40} 0 0 1 0,0', 'none') for k in range(0)) + ''.join(P(f'M{570+k*10},{210} q{40+k*10},{60} 0,{120}', 'none', 8, 'stroke="#f6c744"') for k in (0, 4, 8)) + ''.join(P(f'M{230-k*10},{210} q{-40-k*10},{60} 0,{120}', 'none', 8, 'stroke="#f6c744"') for k in (0, 4, 8)) + R(360, 400, 80, 40, '#c9ced8', 8))
appl('phone_ringing', R(280, 60, 240, 480, '#2a2e3a', 38) + R(300, 110, 200, 380, '#4aa3df', 10) + circ(400, 230, 50, '#fff6e0') + P('M380,215 q10,20 40,25 l12,-10 -14,-16 -12,6 q-8,-6 -12,-14 l6,-12 -16,-14z', GREEN) + R(340, 380, 120, 50, GREEN, 25) + ''.join(P(f'M{560+k*0},{150}', 'none') for k in range(0)) + ''.join(P(f'M{150+k*14},{240-k*30} q-50,{30+k*30} 0,{60+k*30}', 'none', 8, 'stroke="#f28c28"') for k in (0, 2, 4)) + ''.join(P(f'M{650-k*14},{240-k*30} q50,{30+k*30} 0,{60+k*30}', 'none', 8, 'stroke="#f28c28"') for k in (0, 2, 4)))

# ---------------- heat ----------------
put('sun_window', f'<rect width="800" height="600" fill="#f4e6c8"/>' + R(240, 100, 320, 400, '#8a5a3a', 8) + R(264, 124, 130, 170, SKY, 4) + R(406, 124, 130, 170, SKY, 4) + R(264, 306, 130, 170, SKY, 4) + R(406, 306, 130, 170, SKY, 4)
    + circ(110, 90, 60, '#f6c744') + ''.join(L(110 + 76 * math.cos(a), 90 + 76 * math.sin(a), 110 + 100 * math.cos(a), 90 + 100 * math.sin(a), '#f28c28', 6) for a in [i * math.pi / 4 for i in range(8)]) + poly([(170, 130), (264, 124), (394, 294), (264, 380)], '#fff6a0') .replace('class="o"', 'opacity=".6"') + poly([(170, 300), (700, 540), (560, 580), (140, 400)], '#fff6a0').replace('class="o"', 'opacity=".0"'))
put('gas_tawa', shadow(400, 560, 300) + R(100, 400, 600, 150, '#c9ced8', 14) + tawa(400, 330, 260).replace('R(', 'R(') + chap(400, 330, 130) + ''.join(g(P('M0,-40 C16,-20 20,0 12,12 C4,20 -4,20 -12,12 C-20,0 -16,-20 0,-40Z', '#4aa3df') + P('M0,-18 C8,-8 8,0 4,6 C0,9 -4,9 -6,4 C-8,-4 -4,-8 0,-18Z', '#bfe3f5'), 250 + i * 75, 430, 1.2) for i in range(5)))
put('diya', shadow(400, 540, 260) + P('M110,360 L220,340 Q400,300 580,340 Q660,350 700,330 Q690,440 560,490 Q400,530 240,490 Q130,450 110,360Z', '#c8693c') + el(400, 345, 190, 36, '#8a4a28') + el(400, 345, 120, 20, '#f6d56a') + flame(400, 325, 1.4) + sparkle(160, 150, 1) + sparkle(650, 170, 1.1))
put('hen', shadow(400, 540, 300) + el(400, 480, 280, 35, '#d8c28a') + el(330, 380, 210, 150, '#c8693c') + el(330, 410, 170, 100, '#d9814c') + circ(520, 250, 70, '#c8693c') + poly([(580, 240), (650, 270), (580, 290)], '#f6c744') + P('M500,185 Q490,130 520,150 Q525,110 550,145 Q570,130 560,185Z', RED) + dot(535, 235, 8) + P('M560,300 Q580,330 560,350', RED, None) + P('M140,350 Q80,300 90,250 Q150,280 190,330Z', '#8a321f'))
put('sweater', shadow(400, 550, 280) + P('M260,110 L340,80 Q400,130 460,80 L540,110 L730,330 L630,400 L560,330 L560,520 L240,520 L240,330 L170,400 L70,330Z', '#e8593b') + P('M340,80 Q400,130 460,80 L450,60 Q400,100 350,60Z', '#a9321f') + R(240, 480, 320, 44, '#c9432b', 10) + ''.join(L(250, 130 + i * 28, 550, 130 + i * 28, '#f5907a', 4) for i in range(0)) + ''.join(P(f'M{300+i*50},230 l25,40 l25,-40', 'none', 6, 'stroke="#fff6e0"') + P(f'M{300+i*50},320 l25,40 l25,-40', 'none', 6, 'stroke="#fff6e0"') for i in range(4)))
put('quilt', R(60, 280, 680, 240, '#4aa3df', 20) + ''.join(R(100 + i * 108, 310 + j * 100, 90, 80, c, 6) for i in range(6) for j in range(2) for c in [['#f6c744', '#e8593b', '#7ab648'][(i + j) % 3]]) + el(190, 270, 130, 56, '#fff6e0') + el(190, 262, 100, 30, '#f4efe0'))
put('woollen_cap', shadow(400, 540, 250) + P('M170,420 Q170,170 400,170 Q630,170 630,420Z', '#e8593b') + R(150, 380, 500, 100, '#c9432b', 40) + ''.join(L(200 + i * 40, 385, 200 + i * 40, 475, '#a9321f', 4) for i in range(12)) + circ(400, 130, 60, '#fff6e0') + ''.join(circ(400 + 26 * math.cos(a), 130 + 26 * math.sin(a), 18, '#f4efe0') for a in [i for i in range(0, 7, 2)]) + ''.join(P(f'M{210+i*60},300 q30,-80 60,-0', 'none', 6, 'stroke="#f5907a"') for i in range(0)))
put('pot_lid', shadow(400, 540, 300) + R(130, 340, 540, 190, '#8f8f98', 30) + el(400, 340, 280, 38, '#c9ced8') + P('M170,340 Q400,100 630,340Z', '#c9ced8') + circ(400, 210, 26, INK) + R(375, 160, 50, 30, INK, 8) + R(60, 380, 80, 30, INK, 10) + R(660, 380, 80, 30, INK, 10) + steam(200, 190).replace('stroke="#b9b2a0"', 'stroke="#b9b2a0"'))
put('flask', shadow(400, 550, 150) + R(285, 130, 230, 400, '#4aa3df', 40) + R(260, 60, 280, 90, '#2a2e3a', 20) + R(255, 40, 290, 40, '#555b6a', 14) + R(320, 200, 160, 200, '#fff6e0', 12) + P('M360,300 q40,-50 80,0', 'none', 7, 'stroke="#e8593b"'))
put('socks', shadow(400, 560, 260) + ''.join(g(P('M-70,-190 L70,-190 L70,40 Q150,80 150,140 Q140,200 60,200 L-60,200 Q-100,200 -100,150 L-100,-190Z', c) + R(-70, -200, 140, 55, d, 14) + R(-50, 110, 100, 30, d, 8), x, 300, 1, r) for x, c, d, r in ((290, '#7ab648', '#4a8a2a', -6), (510, '#f6c744', '#e8593b', 6))))
put('ice_lolly', shadow(400, 560, 200) + R(375, 400, 50, 150, '#e8c276', 16) + P('M280,200 Q280,70 400,70 Q520,70 520,200 L520,400 L280,400Z', '#e8593b') + P('M280,300 L520,300 L520,400 L280,400Z', '#f6c744') + P('M320,150 Q320,110 350,100', 'none', 8, 'stroke="#f5907a"') + R(280, 300, 240, 12, '#fff6e0', 0))
# ---------------- phones ----------------
put('phone_game', shadow(400, 560, 240) + R(240, 40, 320, 520, '#2a2e3a', 46) + R(262, 90, 276, 400, '#2a1f5a', 14) + circ(400, 250, 80, '#7ab648') + circ(370, 230, 11, INK) + circ(430, 230, 11, INK) + P('M365,285 Q400,310 435,285', 'none', 6) + R(300, 380, 200, 70, YEL, 35) + poly([(390, 400), (390, 430), (420, 415)], INK))
put('phone_road', f'<rect width="800" height="600" fill="#f4e6c8"/>' + R(0, 300, 800, 260, '#5a5f6c', 0) + ''.join(R(40 + i * 150, 420, 90, 14, '#fff6e0', 4) for i in range(5)) + R(0, 280, 800, 30, '#c9ced8', 0)
    + g(R(-70, -120, 140, 240, '#2a2e3a', 24) + R(-56, -90, 112, 170, '#8fd0f2', 8) + circ(0, 100, 9, '#555b6a'), 400, 440, 1, 68))
put('phone_coins', shadow(400, 560, 240) + R(240, 40, 320, 520, '#2a2e3a', 46) + R(262, 90, 276, 400, '#2a1f5a', 14) + ''.join(circ(330 + (i % 3) * 70, 200 + (i // 3) * 70, 32, '#f6c744') + text(330 + (i % 3) * 70, 211 + (i // 3) * 70, '$', 's') for i in range(0)) + ''.join(circ(340 + (i % 2) * 120, 180 + (i // 2) * 110, 45, '#f6c744') + circ(340 + (i % 2) * 120, 180 + (i // 2) * 110, 28, '#e8b422') for i in range(4)) + R(300, 410, 200, 56, RED, 28))
put('lift_braille', R(250, 40, 300, 520, '#c9ced8', 20) + ''.join(circ(400, 120 + i * 95, 38, '#f4efe0') + ''.join(dot(400 + dx, 120 + i * 95 + dy, 4.5) for dx, dy in ((-10, -12), (-10, 0), (-10, 12), (10, -12), (10, 0), (10, 12)) if (i + int(abs(dx + dy)) ) % 2 == 0 or True) for i in range(5)) + ''.join(R(480, 100 + i * 95, 30, 8, INK, 3) for i in range(0)))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

"""Code-drawn card fronts (flat style) for a batch of Science L3 cards.
python3 app/build/drawings_py/card_h342.py <out dir>   writes <slug>.svg; render with render_svg.js, then save each with
card_drawing.py using LOCS (slug -> (unit id, card locations))."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

out = {}
LOCS = {}
def put(slug, body, uid, locs, bg=None):
    out[slug] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
    LOCS[slug] = (uid, locs)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+8}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def shade(cx=400, cy=545, rx=230): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="22" fill="#ecdfba"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def zig(x0, x1, y, n, amp): return [(x0 + (x1 - x0) * i / n, y + (amp if i % 2 else 0)) for i in range(n + 1)]
def sc(b, x, y, s=1): return g(b, x, y, s)

# ---------- swachh bharat ----------
SB = 'sci.environment.swachh-bharat.L3'
def sb(slug, n, body): put(slug, body, SB, [f'g1/1/{n}'])
peel = lambda d: path(d, '#f1c93b')
sb('banana-peel', 0, shade() + peel('M400,250 Q290,310 235,470 Q330,450 408,290Z') + peel('M400,250 Q510,310 565,470 Q470,450 392,290Z') + peel('M392,260 Q350,400 400,510 Q460,400 408,260Z')
   + ''.join(circ(x, y, 9, '#6b4a2a') for x, y in ((240, 462), (560, 462), (400, 505))) + rect(380, 170, 40, 90, '#b99a4e', 10)
   + ''.join(dot(x, y, 4, '#8a5a2a') for x, y in ((300, 360), (500, 380), (385, 400), (330, 330))))
plate = lambda cx, cy, r: circ(cx, cy, r, '#d5dbe2') + circ(cx, cy, r * .78, '#eef1f5')
sb('sambar-rice', 1, shade() + plate(400, 300, 230) + el(350, 300, 120, 80, '#fffdf5') + ''.join(dot(300 + (i * 37) % 120, 260 + (i * 23) % 80, 4, '#d8d2c0') for i in range(14))
   + el(470, 320, 70, 55, '#e0922b') + ''.join(circ(450 + (i * 25) % 60, 300 + (i * 17) % 40, 8, '#b55a1f') for i in range(5)))
def leafy(cx, cy, rx, ry, rot, f): return el(cx, cy, rx, ry, f, rot)
def sprig(cols, n=6):
    b = path('M130,500 Q400,430 680,150', 'none', 10, '#6b4a2a')
    for i in range(n):
        t = (i + .6) / (n + .4); x = 130 + 550 * t; y = 500 - 350 * t - 70 * math.sin(math.pi * t) * .3
        for s in (-1, 1): b += leafy(x + s * 28, y + s * 52, 28, 70, 25 * s - 20, cols[i % len(cols)])
    return b
sb('curry-leaves', 6, shade() + sprig(['#7a8b3a', '#5f7a2f', '#8a8e45']))
def garland():
    b = path('M70,130 Q400,640 730,130', 'none', 6, '#5b8a3a')
    for i in range(13):
        t = i / 12; x = 70 + 660 * t; y = 130 + 4 * 255 * t * (1 - t) * 0.98 + (0 if i not in (0, 12) else 0)
        b += g(''.join(el(0, 0, 14, 26, '#f5a623' if i % 2 else '#e8731d', a) for a in (0, 45, 90, 135)) + circ(0, 0, 12, '#f7c948'), x, y, 1.6)
    return b
sb('marigold-garland', 3, garland())
sb('onion-skins', 4, shade() + path('M400,150 Q420,230 520,260 Q610,330 560,430 Q490,520 400,515 Q310,520 240,430 Q190,330 280,260 Q380,230 400,150Z', '#c2603a')
   + ''.join(path(f'M400,160 Q{400+d},330 400,515', 'none', 3) for d in (-110, -50, 50, 110)) + ''.join(thin(380 + 10 * k, 515, 372 + 14 * k, 550, INK, 3) for k in range(3))
   + poly([(620, 460), (680, 400), (720, 470), (660, 520)], '#e6c9a0') + poly([(110, 470), (170, 420), (200, 500), (140, 520)], '#e6c9a0'))
shell = lambda: path('M-95,0 Q-95,120 0,120 Q95,120 95,0 L70,-30 L45,0 L18,-32 L-8,0 L-35,-30 L-58,0Z', '#f7efe0')
sb('eggshells', 5, shade() + sc(shell(), 270, 330, 1.2) + sc(shell(), 540, 400, 1.0).replace('translate(540 400)', 'translate(540 400) rotate(-25)') + sc(poly([(0, 0), (60, -20), (40, 40)], '#f7efe0'), 420, 500, .8))
sb('roti', 7, shade() + circ(400, 300, 210, '#e8c58a') + ''.join(el(400 + 120 * math.cos(a), 300 + 110 * math.sin(a), 38, 22, '#b9733a', a * 57) for a in (0.5, 1.5, 2.6, 3.8, 5.0)) + el(400, 300, 60, 40, '#b9733a', 20))
sb('lemon-peels', 8, shade() + el(280, 330, 150, 105, '#f5dc3a', -15) + circ(140, 380, 18, '#f5dc3a') + circ(415, 275, 18, '#f5dc3a') + el(250, 300, 40, 18, '#fff3a0', -15)
   + '<path d="M500,500 C620,470 700,330 620,260 C560,220 490,290 560,330" fill="none" stroke="#1f2440" stroke-width="40" stroke-linecap="round"/><path d="M500,500 C620,470 700,330 620,260 C560,220 490,290 560,330" fill="none" stroke="#f5dc3a" stroke-width="28" stroke-linecap="round"/>')
def bottle(body, cap, label=True):
    b = rect(365, 55, 70, 50, cap, 8) + path('M378,105 L378,150 Q300,190 300,260 L300,500 Q300,545 345,545 L455,545 Q500,545 500,500 L500,260 Q500,190 422,150 L422,105Z', body)
    b += ''.join(thin(300, y, 500, y, INK, 2) for y in (230, 520)) + thin(335, 250, 335, 470, '#ffffff', 8)
    return b + (rect(300, 300, 200, 110, '#2e86c1', 0) if label else '')
sb('plastic-bottle', 10, shade() + bottle('#d9f0f7', '#2e86c1'))
sb('milk-packet', 11, shade() + path('M190,150 Q400,110 610,150 L585,440 Q400,485 215,440Z', '#fdfdfd') + ''.join(thin(200 + 20 * i, 135 + 4, 200 + 20 * i, 160, INK, 2) for i in range(1, 20)) + ''.join(thin(225 + 20 * i, 440, 225 + 20 * i, 465, INK, 2) for i in range(0, 17))
   + path('M400,190 C440,250 460,280 460,310 A60,60 0 0 1 340,310 C340,280 360,250 400,190Z', '#4aa3df') + rect(250, 390, 300, 28, '#4aa3df', 6))
sb('newspaper', 12, shade() + rect(170, 70, 460, 450, '#f2efe6', 6) + rect(200, 100, 400, 56, INK, 4) + rect(200, 175, 180, 130, '#b5b8c0', 4)
   + ''.join(thin(400, 185 + 22 * i, 600, 185 + 22 * i, INK, 4) for i in range(6)) + ''.join(thin(200, 325 + 22 * i, 600, 325 + 22 * i, INK, 4) for i in range(8)) + thin(400, 70, 400, 520, '#9a9a9a', 2))
sb('steel-tin', 13, shade() + rect(260, 170, 280, 340, '#b9c2cc', 0) + el(400, 510, 140, 36, '#b9c2cc') + rect(262, 172, 276, 336, '#b9c2cc', 0).replace('class="o"', 'class="o" style="stroke:none"') + el(400, 170, 140, 40, '#dde3e9') + el(400, 172, 118, 28, '#6d7782')
   + ''.join(thin(260, y, 540, y + 8, '#7e8a96', 4) for y in (260, 400)) + thin(300, 200, 300, 480, '#ffffff', 10))
sb('cardboard-box', 14, shade(400, 520, 300) + path('M120,260 L520,200 L690,300 L300,380Z', '#c8935a') + path('M120,260 L300,380 L300,460 L120,340Z', '#a9743e') + path('M300,380 L690,300 L690,380 L300,460Z', '#b5834a')
   + path('M330,250 L420,236 L500,290 L410,310Z', '#e8d7a8', 3) + thin(120, 260, 300, 380, INK, 3))
sb('cotton-tshirt', 15, shade() + poly([(320, 110), (400, 160), (480, 110), (570, 150), (690, 270), (600, 330), (560, 285), (560, 510), (240, 510), (240, 285), (200, 330), (110, 270), (230, 150)], '#3f8fd2')
   + path('M320,110 Q400,210 480,110', '#2d6fa8') + poly(zig(240, 560, 500, 16, 14) + [(560, 530), (240, 530)], '#fff6e0').replace('<polygon class="o"', '<polygon stroke="none"') + poly([(430, 330), (470, 350), (460, 400), (420, 380)], '#fff6e0'))
sb('glass-jar', 16, shade() + rect(300, 90, 200, 55, '#e0b030', 10) + rect(272, 145, 256, 380, '#d7eef5', 50) + thin(310, 200, 310, 470, '#ffffff', 12) + thin(300, 160, 500, 160, INK, 3))
def packet(f, f2):
    return path('M170,130 ' + ' '.join(f'L{x},{y}' for x, y in zig(170, 630, 130, 22, 18)) + ' L610,480 ' + ' '.join(f'L{x},{y}' for x, y in reversed(zig(190, 610, 480, 22, 18))) + 'Z', f) + el(400, 305, 160, 120, f2) + thin(215, 160, 215, 450, '#ffffff', 12)
sb('chips-packet', 17, shade() + packet('#e53935', '#f7c948') + path('M310,300 q30,-50 60,0 t60,0 t60,0 q-20,60 -90,50 q-80,0 -90,-50Z', '#e8a735'))
sb('chappal', 19, shade() + path('M300,110 Q380,50 435,150 Q480,260 445,400 Q425,520 340,525 Q260,525 270,410 Q280,260 300,110Z', '#d9a441')
   + tube('M315,240 L360,320 L440,230', 22, '#2e5aa8') + circ(360, 322, 16, '#2e5aa8') + poly([(330, 470), (360, 440), (400, 480), (350, 505)], '#fff6e0'))
sb('egg-tray', 20, shade() + path('M110,200 L690,200 L640,500 L160,500Z', '#c9b79b') + ''.join(el(x, y, 78, 62, '#b5a283') + el(x, y + 6, 58, 40, '#8e7d62') for x in (260, 400, 540) for y in (270, 410)))
sb('notebook', 21, shade() + rect(200, 70, 400, 470, '#2f6fb5', 14) + rect(200, 70, 50, 470, '#244f84', 14) + rect(300, 190, 250, 150, '#fff6e0', 8)
   + ''.join(thin(320, 235 + 28 * i, 530, 235 + 28 * i, INK, 3) for i in range(3)) + ''.join(circ(225, 110 + 60 * i, 7, '#fff6e0') for i in range(7)))
sb('rubber-band', 23, shade() + '<ellipse cx="400" cy="300" rx="220" ry="130" fill="none" stroke="#1f2440" stroke-width="44" transform="rotate(-15 400 300)"/><ellipse cx="400" cy="300" rx="220" ry="130" fill="none" stroke="#e0a43a" stroke-width="32" transform="rotate(-15 400 300)"/>')
sb('bandage', 24, shade() + '<g transform="rotate(-20 400 300)">' + rect(110, 210, 580, 170, '#f0cfa0', 36) + rect(300, 210, 200, 170, '#fffaf0', 6) + ''.join(dot(150 + 40 * i, y, 5, '#c9a070') for i in range(4) for y in (255, 335)) + ''.join(dot(560 + 40 * i, y, 5, '#c9a070') for i in range(3) for y in (255, 335)) + '</g>')
sb('medicine-strip', 25, shade() + '<g transform="rotate(-12 400 300)">' + rect(130, 150, 540, 300, '#d4d8dd', 18)
   + ''.join(circ(215 + 123 * i, y, 42, '#eef2f6') + (circ(215 + 123 * i, y, 24, '#f4a6b8') if (i + y) % 3 else '') for i in range(4) for y in (240, 360)) + '</g>')
sb('button-battery', 26, shade() + circ(400, 300, 190, '#c9ced8') + circ(400, 300, 150, '#e6eaf0') + thin(400, 220, 400, 380, INK, 14) + thin(320, 300, 480, 300, INK, 14) + thin(300, 190, 340, 160, '#ffffff', 10))
sb('tube-light', 27, shade() + rect(70, 250, 660, 100, '#f4f8ff', 50) + rect(60, 240, 60, 120, '#8f8f98', 10) + rect(680, 240, 60, 120, '#8f8f98', 10) + thin(150, 270, 650, 270, '#ffffff', 12) + thin(40, 300, 60, 300, INK, 8) + thin(740, 300, 760, 300, INK, 8))
sb('coconut-shell', 33, shade() + path('M120,390 Q120,130 400,130 Q680,130 680,390Z', '#7b4a2a') + el(400, 390, 280, 62, '#f6ecd8') + el(400, 396, 230, 42, '#d9c7a3')
   + ''.join(thin(200 + 40 * i, 200 + 20 * (i % 3), 190 + 44 * i, 230 + 20 * (i % 3), '#4a2a14', 4) for i in range(11)))
sb('tea-bag', 34, shade() + rect(280, 170, 240, 300, '#e6d6b0', 14) + thin(300, 205, 500, 205, INK, 4).replace('stroke-linecap="round"', 'stroke-dasharray="10 8"') + tube('M400,170 Q380,90 270,80', 4, INK)
   + rect(150, 60, 110, 60, '#3a8f4a', 8) + circ(210, 90, 9, '#fff6e0') + ''.join(dot(310 + 30 * i, 300 + (i % 2) * 40, 6, '#9a7a45') for i in range(7)))

# ---------- bee / flower ----------
def flower(cx, cy, r, f, c, n=5, rot=0):
    b = ''.join(el(cx + r * .6 * math.sin(math.radians(a + rot)), cy - r * .6 * math.cos(math.radians(a + rot)), r * .45, r * .62, f, a + rot) for a in range(0, 360, 360 // n))
    return b + circ(cx, cy, r * .22, c)
def bee(x, y, s=1, rot=0):
    b = el(-30, -50, 36, 20, '#e7f3fb', -30) + el(20, -55, 36, 20, '#e7f3fb', 20) + el(0, 0, 70, 44, '#f6c744') + ''.join(thin(x0, -38, x0, 38, INK, 14) for x0 in (-18, 20)) + circ(-72, -2, 28, INK).replace('class="o"', 'class="o"') + dot(-82, -8, 5, '#fff6e0') + poly([(70, 0), (96, 6), (70, 10)], INK)
    return g(b, x, y, s, rot)
put('bee-hibiscus', shade(400, 560) + thin(400, 360, 400, 560, '#3f7d35', 16) + flower(400, 300, 190, '#e0334a', '#f6c744') + path('M400,300 Q470,230 520,180', 'none', 8, '#f6c744') + bee(560, 150, 1.0, 15), 'sci.microorganisms.parasites.L3', ['g2/0/3'])
put('bee-crop', thin(400, 400, 400, 570, '#3f7d35', 16) + leafy(300, 520, 70, 28, -30, '#5fae4a') + leafy(500, 500, 70, 28, 30, '#5fae4a') + flower(400, 300, 200, '#f5a623', '#e8731d') + bee(560, 130, 1.1, 15), 'sci.environment.conservation.L3', ['g1/2/14'])

# ---------- animals ----------
def cat(s=1):
    b = path('M-80,60 Q-170,60 -150,-30', 'none', 18, '#e29a4a') + el(0, 40, 95, 70, '#e29a4a') + rect(40, 70, 28, 70, '#e29a4a', 12) + rect(-50, 80, 28, 60, '#e29a4a', 12)
    b += circ(100, -30, 52, '#e29a4a') + poly([(62, -66), (68, -112), (98, -80)], '#e29a4a') + poly([(118, -80), (146, -108), (148, -56)], '#e29a4a')
    b += dot(118, -38, 6) + dot(86, -40, 6) + poly([(100, -22), (110, -22), (105, -14)], '#f08ca0') + ''.join(thin(130, -20, 170, -20 + 12 * k, INK, 2) for k in (-1, 0, 1))
    return b + ''.join(thin(-30 + 30 * i, -10, -35 + 30 * i, 30, '#b8702a', 7) for i in range(3))
def mouse(s=1):
    return path('M-60,20 Q-130,30 -120,-30', 'none', 6, '#8f8f98') + el(0, 0, 60, 40, '#b5b8c0') + circ(52, -10, 26, '#b5b8c0') + circ(30, -34, 16, '#f4a6b8') + dot(60, -16, 4) + dot(76, -6, 5, '#f08ca0') + thin(66, -4, 100, -14, INK, 2) + thin(66, 0, 100, 8, INK, 2)
def tick(s=1):
    return ''.join(thin(0, 0, 40 * math.cos(math.radians(a)), 40 * math.sin(math.radians(a)), INK, 5) for a in (-70, -35, 35, 70, 110, 145, 215, 250)) + el(0, 4, 26, 32, '#7a4a2a') + circ(0, -30, 11, '#4a2a14')
def flea():
    return ''.join(thin(0, 0, 30 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a)), INK, 5) for a in (60, 110, 150, 210)) + thin(0, 0, 50, 36, INK, 5) + el(0, -4, 20, 32, '#7a3a1a', 20) + circ(-14, -30, 10, '#7a3a1a')
def zoom(cx, cy, r, inner):
    return thin(cx + r * .7, cy + r * .7, cx + r * 1.5, cy + r * 1.5, INK, 22) + circ(cx, cy, r, '#f4f8ff') + g(inner, cx, cy, 1.6)
put('flea-cat', shade() + sc(cat(), 330, 330, 1.7) + zoom(650, 140, 90, flea()), 'sci.microorganisms.parasites.L3', ['g2/0/2'])
put('cat-mouse', shade() + sc(cat(), 330, 340, 1.4) + sc(mouse(), 620, 470, 1.5), 'sci.microorganisms.parasites.L3', ['g2/0/15'])
def cow():
    b = path('M-150,-20 Q-190,10 -175,80', 'none', 8, INK) + el(0, 0, 160, 80, '#fffaf0') + el(-40, -20, 40, 26, '#2a2a30', 10) + el(70, 20, 35, 28, '#2a2a30', -10)
    b += ''.join(rect(x, 50, 26, 100, '#fffaf0', 8) for x in (-125, -80, 60, 105)) + ''.join(rect(x, 130, 26, 20, '#2a2a30', 4) for x in (-125, -80, 60, 105))
    b += rect(125, -70, 90, 100, '#fffaf0', 30) + rect(165, -10, 55, 50, '#f4a6b8', 20) + el(150, -30, 14, 22, '#2a2a30', 30) + dot(168, -30, 5)
    b += poly([(140, -75), (130, -105), (155, -80)], '#f4f4ec') + poly([(175, -80), (185, -108), (195, -76)], '#f4f4ec') + el(110, -52, 24, 12, '#2a2a30', 20)
    return b
put('tick-cow', shade() + sc(cow(), 330, 300, 1.35) + zoom(580, 150, 90, tick()) + thin(300, 250, 520, 180, INK, 2), 'sci.microorganisms.parasites.L3', ['g2/0/4'])
def deer():
    b = ''.join(thin(x, 40, x + dx, 150, '#8a5a2e', 12) for x, dx in ((-70, -6), (-45, 8), (50, -8), (75, 6)))
    b += el(0, 0, 100, 48, '#c98a4b') + path('M80,-10 Q110,-60 125,-100', 'none', 40, '#c98a4b') + el(135, -112, 32, 22, '#c98a4b', -20) + dot(140, -118, 4) + poly([(112, -125), (95, -150), (125, -138)], '#c98a4b')
    b += ''.join(dot(-60 + 25 * (i % 5), -20 + 20 * (i // 5), 5, '#fff6e0') for i in range(10))
    return b
def tiger():
    b = path('M-120,-10 Q-190,-30 -170,-110', 'none', 18, '#e88a2b') + ''.join(rect(x, 30, 26, 100, '#e88a2b', 10) for x in (-95, -60, 50, 85))
    b += el(0, 0, 125, 62, '#e88a2b') + ''.join(thin(x, -58, x + 8, -10, INK, 8) for x in (-70, -35, 0, 35, 70)) + circ(130, -30, 48, '#e88a2b') + circ(112, -74, 17, '#e88a2b') + circ(150, -74, 17, '#e88a2b')
    b += el(145, -12, 26, 18, '#fff6e0') + dot(150, -16, 6) + dot(122, -42, 5) + dot(148, -44, 5) + ''.join(thin(100 + 8 * k, -62, 106 + 8 * k, -76, INK, 4) for k in range(3))
    return b
put('tiger-deer', shade() + sc(deer(), 170, 350, 1.4) + sc(tiger(), 500, 350, 1.25), 'sci.microorganisms.parasites.L3', ['g2/0/5'])
def buffalo():
    b = ''.join(rect(x, 40, 34, 110, '#3b3b42', 10) for x in (-110, -60, 60, 105)) + el(0, 0, 150, 70, '#4a4a52') + el(150, 10, 60, 48, '#3b3b42', 20)
    b += path('M130,-30 Q80,-110 20,-70', 'none', 14, '#d8d2c0') + dot(160, 0, 6, '#fff6e0') + el(190, 30, 25, 16, '#2a2a30') + path('M-150,-10 Q-190,40 -170,100', 'none', 8, INK)
    return b
def egret():
    return thin(-6, 40, -6, 110, '#2a2a30', 6) + thin(10, 40, 10, 110, '#2a2a30', 6) + el(0, 0, 60, 34, '#ffffff', -15) + path('M40,-10 Q70,-40 40,-70 Q30,-90 50,-100', 'none', 14, '#ffffff') + circ(52, -104, 14, '#ffffff') + poly([(62, -106), (110, -98), (62, -96)], '#f6c744') + dot(56, -108, 3)
put('egret-buffalo', shade() + sc(buffalo(), 330, 360, 1.5) + sc(egret(), 280, 175, 1.1), 'sci.microorganisms.parasites.L3', ['g2/0/12'])
stem = path('M400,570 L400,60', 'none', 24, '#5fae4a') 
put('dodder', thin(400, 570, 400, 40, INK, 38) + thin(400, 570, 400, 40, '#5fae4a', 26) + leafy(300, 460, 60, 28, -25, '#5fae4a') + leafy(500, 330, 60, 28, 25, '#5fae4a') + leafy(300, 200, 60, 28, -25, '#5fae4a')
    + '<polyline fill="none" stroke="#1f2440" stroke-width="13" stroke-linecap="round" points="' + ' '.join(f'{400 + 40 * math.sin(i / 2):.0f},{540 - i * 8}' for i in range(0, 58)) + '"/>'
    + '<polyline fill="none" stroke="#f0a92a" stroke-width="7" stroke-linecap="round" points="' + ' '.join(f'{400 + 40 * math.sin(i / 2):.0f},{540 - i * 8}' for i in range(0, 58)) + '"/>'
    + path('M430,300 Q560,260 600,180', 'none', 5, '#f0a92a') + path('M370,200 Q250,150 200,90', 'none', 5, '#f0a92a'), 'sci.microorganisms.parasites.L3', ['g2/0/9'])

# ---------- balanced diet ----------
BD = 'sci.food.balanced-diet.L3'
def bowl(col, extra=''): return el(0, 12, 88, 60, '#9aa7b4') + el(0, 0, 76, 44, col) + extra
def rice(col='#fffdf5'): return el(0, 12, 95, 62, col) + ''.join(dot(-50 + (i * 31) % 100, -10 + (i * 17) % 50, 4, '#d8d2c0') for i in range(12))
def chapati(): return circ(0, 0, 85, '#e8c58a') + ''.join(el(40 * math.cos(a), 38 * math.sin(a), 15, 9, '#b9733a', 20) for a in (0.4, 1.7, 3, 4.2, 5.3))
def glass(col): return path('M-38,-75 L38,-75 L30,75 L-30,75Z', '#e8f4fa') + path('M-35,-30 L35,-30 L30,75 L-30,75Z', col)
def idli(): return el(0, 0, 55, 40, '#fffdf5') + thin(-30, -15, -10, -25, '#ffffff', 5)
def papad(): return circ(0, 0, 68, '#e6c27a') + ''.join(dot(-35 + (i * 23) % 70, -30 + (i * 29) % 60, 4, '#a8742a') for i in range(9))
def cup(): return el(0, 50, 90, 24, '#d5dbe2') + path('M-60,-30 L60,-30 L50,50 Q0,70 -50,50Z', '#fffdf5') + el(0, -30, 60, 14, '#8a5a32') + '<path d="M60,-10 Q100,-10 90,25 Q80,40 52,35" fill="none" stroke="#1f2440" stroke-width="10"/>'
def bread(jam): return path('M-60,60 L-60,-15 Q-75,-70 -30,-70 Q0,-88 30,-70 Q75,-70 60,-15 L60,60Z', '#e8c07a') + path('M-45,48 L-45,-12 Q-55,-52 -25,-54 Q0,-68 25,-54 Q55,-52 45,-12 L45,48Z', '#f7e2b0') + (el(0, 0, 36, 28, '#b3202e') if jam else '')
def noodles(): return bowl('#f2cf5a', ''.join(f'<path d="M-50,{y} q12,-14 24,0 t24,0 t24,0 t24,0" fill="none" stroke="#c99a1a" stroke-width="5"/>' for y in (-14, 0, 14)))
def bhurji(): return ''.join(el(x, y, 34, 24, '#f6d44a', r) for x, y, r in ((-40, 0, 20), (10, -14, -15), (40, 20, 10), (-10, 25, 30), (35, -25, 0)))
def banana(): return path('M-95,-30 Q-40,60 70,20 Q100,10 105,-30 Q100,0 60,0 Q-30,20 -70,-60Z', '#f6d03a') + circ(-92, -42, 8, '#6b4a2a')
def puri(): return el(0, 0, 70, 56, '#e0a23c') + el(-12, -14, 30, 14, '#f4c866', -15)
def onion(): return circ(0, 6, 56, '#c2603a') + poly([(-10, -40), (0, -75), (10, -40)], '#c2603a')
def fish(): return bowl('#c8452b', el(0, 0, 40, 20, '#e8a37a') + poly([(35, 0), (62, -16), (62, 16)], '#e8a37a'))
def pongal(): return el(0, 12, 90, 58, '#f3e6b8') + ''.join(dot(-40 + (i * 29) % 80, -10 + (i * 19) % 40, 4, '#5a3a1a') for i in range(9)) + el(0, -10, 24, 12, '#f6c744')
def poha(): return el(0, 10, 90, 58, '#f0cf3a') + ''.join(dot(-45 + (i * 27) % 90, -14 + (i * 21) % 50, 5, '#c98a4b') for i in range(10))
def meal(slug, n, parts, plate_cx=400, scale=1):
    b = shade() + circ(plate_cx, 310, 240, '#cfd6dd') + circ(plate_cx, 310, 200, '#eef1f5')
    for fn, x, y, s in parts: b += sc(fn, x, y, s)
    put(slug, b, BD, [f'g2/0/{n}'])
meal('meal-rice-aloo-papad', 0, [(rice(), 340, 310, 1.0), (bowl('#d98a2b'), 480, 370, .85), (papad(), 480, 220, .9)])
put('meal-chapati-dal', shade() + circ(330, 320, 230, '#cfd6dd') + circ(330, 320, 190, '#eef1f5') + sc(chapati(), 280, 270, 1.0) + sc(bowl('#e8b93a'), 400, 400, .95) + sc(glass('#9ed0f0'), 650, 340, 1.5), BD, ['g2/0/1'])
meal('meal-idli-chutney', 2, [(idli(), 300, 270, 1.1), (idli(), 410, 330, 1.1), (idli(), 290, 380, 1.1), (bowl('#f4f1e6'), 500, 250, .8)])
put('meal-poha-tea', shade() + circ(330, 320, 230, '#cfd6dd') + circ(330, 320, 190, '#eef1f5') + sc(poha(), 330, 320, 1.3) + sc(cup(), 640, 330, 1.2), BD, ['g2/0/3'])
put('meal-rice-fish', shade() + circ(330, 320, 230, '#cfd6dd') + circ(330, 320, 190, '#eef1f5') + sc(rice(), 270, 290, 1.0) + sc(fish(), 400, 400, 1.0) + sc(glass('#9ed0f0'), 650, 340, 1.5), BD, ['g2/0/4'])
meal('meal-aloo-paratha', 5, [(chapati(), 340, 290, 1.1), (bowl('#a53f1f'), 530, 390, .6)])
meal('meal-bhakri-pitla', 6, [(chapati(), 300, 290, 1.0), (bowl('#e0b030'), 470, 390, .9), (onion(), 520, 230, 1.0)])
put('meal-curd-rice', shade() + circ(330, 320, 230, '#cfd6dd') + circ(330, 320, 190, '#eef1f5') + sc(rice('#ffffff'), 330, 320, 1.4) + sc(glass('#9ed0f0'), 650, 340, 1.5), BD, ['g2/0/7'])
meal('meal-rajma-rice', 8, [(rice(), 300, 320, 1.1), (bowl('#8b2f26'), 490, 330, 1.0)])
put('meal-bread-jam', shade() + sc(bread(True), 230, 310, 1.5) + sc(bread(False), 400, 330, 1.5) + sc(glass('#ffffff'), 640, 330, 1.7), BD, ['g2/0/9'])
put('meal-noodles', shade() + sc(noodles(), 400, 300, 2.0), BD, ['g2/0/10'])
meal('meal-bhurji', 11, [(bhurji(), 290, 320, 1.4), (chapati(), 500, 310, .95)])
meal('meal-upma-banana', 12, [(poha(), 320, 300, 1.1), (banana(), 470, 420, 1.0)])
meal('meal-pongal', 13, [(pongal(), 400, 310, 1.6)])
meal('meal-puri-chole', 14, [(puri(), 290, 260, 1.0), (puri(), 330, 380, 1.0), (bowl('#a8662a'), 480, 300, 1.0)])

# ---------- forces: things and weights ----------
FM = 'sci.forces.measuring-forces.L3'
put('paper-sheet', shade() + '<g transform="rotate(-8 400 300)">' + rect(190, 110, 420, 390, '#ffffff', 4) + ''.join(thin(220, 160 + 36 * i, 580, 160 + 36 * i, '#b8d4ee', 3) for i in range(9)) + thin(250, 110, 250, 500, '#e8a0a0', 3) + '</g>', FM, ['g2/0/3'])
put('coin', shade() + circ(400, 300, 190, '#c9ced8') + circ(400, 300, 150, '#e6eaf0') + text(400, 350, '1', 't').replace('class="t"', 'class="t" style="font-size:150px"'), FM, ['g2/0/4'])
phone = lambda c: rect(260, 40, 280, 520, c, 36) + rect(280, 100, 240, 400, '#7ec8e3', 8) + circ(400, 70, 8, '#fff6e0') + circ(400, 530, 16, '#fff6e0') + ''.join(rect(305 + 85 * (i % 3), 130 + 85 * (i // 3), 60, 60, ['#e8593b', '#f6c744', '#7ab648', '#4aa3df', '#f4a6b8', '#f28c28'][i], 14) for i in range(6))
put('phone', phone('#2a2a38'), FM, ['g2/0/5'])
put('apple', shade() + path('M400,160 C330,100 190,150 200,320 C210,470 320,540 400,500 C480,540 590,470 600,320 C610,150 470,100 400,160Z', '#d9362f') + thin(400, 160, 410, 90, '#6b4a2a', 14) + el(470, 110, 55, 25, '#5fae4a', -30) + thin(270, 260, 260, 340, '#ffffff', 12), FM, ['g2/0/6'])
put('cricket-ball', shade() + circ(400, 300, 220, '#c0272d') + '<path d="M215,230 Q400,330 585,230 M215,370 Q400,270 585,370" fill="none" stroke="#fff6e0" stroke-width="7"/>' + ''.join(thin(x, y - 18 * s2, x, y + 18 * s2, '#fff6e0', 5) for x in range(250, 560, 36) for y, s2 in ((250 + 0.0, 1),)) , FM, ['g2/0/7'])
put('drawer', shade() + rect(150, 100, 500, 420, '#a9743e', 12) + rect(180, 130, 440, 110, '#8a5a2e', 6) + rect(180, 400, 440, 100, '#8a5a2e', 6) + poly([(190, 255), (610, 255), (660, 380), (140, 380)], '#c8935a') + poly([(205, 275), (595, 275), (630, 360), (170, 360)], '#5a3a1a') + rect(350, 380, 100, 26, '#d5dbe2', 10) + circ(400, 185, 14, '#d5dbe2') + circ(400, 450, 14, '#d5dbe2'), FM, ['g2/0/8'])
put('water-bottle', shade() + bottle('#cfeaf6', '#4aa3df', False) + path('M302,280 L498,280 L498,500 Q498,543 455,543 L345,543 Q302,543 302,500Z', '#7cc4ee'), FM, ['g2/0/9'])
put('fridge', shade() + rect(230, 40, 340, 510, '#eaf2f7', 20) + thin(230, 220, 570, 220, INK, 5) + thin(525, 90, 525, 190, INK, 12) + thin(525, 260, 525, 400, INK, 12) + rect(255, 480, 290, 10, '#c9ced8', 4), FM, ['g2/0/10'])
def schoolbag(c): return path('M230,170 Q400,60 570,170 L600,500 Q400,550 200,500Z', c) + rect(290, 330, 220, 150, '#fff6e0', 20).replace('#fff6e0', c) + path('M290,420 Q400,455 510,420', 'none', 4) + path('M330,110 Q400,0 470,110', 'none', 20, INK) + rect(380, 380, 40, 40, '#f6c744', 8) + thin(230, 230, 230, 400, '#ffffff', 8)
put('school-bag', shade() + schoolbag('#e8593b'), FM, ['g2/0/11'])
put('scooter', shade(400, 520, 300) + circ(210, 440, 70, '#2a2a30') + circ(210, 440, 30, '#d5dbe2') + circ(590, 440, 70, '#2a2a30') + circ(590, 440, 30, '#d5dbe2')
    + path('M130,400 L270,400 Q300,330 380,330 L480,330 L540,400 L560,430 L560,360 L520,200 L480,200 L500,330Z', '#2e86c1') + thin(520, 200, 590, 150, INK, 12) + thin(560, 150, 625, 150, INK, 12) + rect(300, 270, 190, 55, '#2a2a30', 25) + rect(280, 410, 250, 20, '#8f8f98', 8), FM, ['g2/0/16'])
put('car', shade(400, 520, 330) + path('M70,420 L70,350 Q80,310 150,305 L230,230 Q250,205 290,205 L500,205 Q540,205 565,235 L640,305 Q720,320 730,380 L730,420Z', '#e8593b')
    + poly([(260, 245), (330, 245), (330, 305), (205, 305)], '#bfe3f5') + poly([(360, 245), (490, 245), (540, 305), (360, 305)], '#bfe3f5') + circ(215, 425, 62, '#2a2a30') + circ(215, 425, 26, '#d5dbe2') + circ(585, 425, 62, '#2a2a30') + circ(585, 425, 26, '#d5dbe2') + rect(690, 340, 36, 30, '#f6c744', 6), FM, ['g2/0/17'])

# ---------- falling ----------
GF = 'sci.gravity.falling.L3'
coin = lambda: circ(0, 0, 45, '#c9ced8') + circ(0, 0, 33, '#e6eaf0')
put('paper-coin', poly([(70, 230), (340, 230), (400, 290), (130, 290)], '#ffffff') + sc(coin(), 580, 240, 1.3) + arrow(230, 300, 230, 500) + arrow(580, 330, 580, 500) + thin(100, 540, 700, 540, INK, 4), GF, ['g1/0/3'])
def crumple(): return poly([(-60, -10), (-40, -60), (0, -50), (40, -66), (66, -20), (56, 30), (30, 62), (-14, 56), (-56, 40)], '#f4f1e8') + thin(-30, -20, 10, 10, '#b5b8c0', 3) + thin(20, -40, 30, 30, '#b5b8c0', 3) + thin(-40, 20, 0, 30, '#b5b8c0', 3)
put('crumple-coin', sc(crumple(), 230, 220, 1.6) + sc(coin(), 580, 240, 1.3) + arrow(230, 330, 230, 500) + arrow(580, 330, 580, 500) + thin(100, 540, 700, 540, INK, 4), GF, ['g1/0/4'])
feather = lambda: path('M-110,50 Q-20,-110 110,-90 Q80,10 -110,50Z', '#f4f1e8') + thin(-120, 60, 60, -60, INK, 4)
hammer = lambda: rect(-12, -20, 24, 170, '#a9743e', 6) + rect(-70, -60, 140, 56, '#8f8f98', 8)
put('moon-feather-hammer', ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%380}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(30)) + '<path d="M0,470 Q400,420 800,470 L800,600 L0,600Z" fill="#b5b8c0" stroke="#1f2440" stroke-width="4"/>' + el(160, 540, 60, 18, '#9a9da5') + el(620, 530, 80, 22, '#9a9da5')
    + sc(hammer(), 230, 180, 1.1) + sc(feather(), 580, 200, 1.0) + arrow(230, 340, 230, 430) + arrow(580, 340, 580, 430) + circ(690, 80, 50, '#4aa3df') + el(680, 70, 18, 12, '#7ab648'), GF, ['g1/0/5'], '#1f2440')

# ---------- habitats ----------
WH = 'sci.habitats.water-habitats.L3'
def pondbg(): return rect(0, 0, 800, 600, '#8fd0e8', 0).replace('class="o"', 'class="o" style="stroke:none"') + ''.join(path(f'M{x},600 L{x+5},{470}', 'none', 8, '#3f7d35') for x in (60, 90, 700, 740))
put('frog-eggs', pondbg() + ''.join(circ(400 + 24 * math.sqrt(i) * 1.0 * 1.6 * math.cos(i * 2.4), 320 + 24 * math.sqrt(i) * 1.0 * 1.2 * math.sin(i * 2.4), 40, '#d6f0c8') + dot(400 + 24 * math.sqrt(i) * 1.0 * 1.6 * math.cos(i * 2.4), 320 + 24 * math.sqrt(i) * 1.0 * 1.2 * math.sin(i * 2.4), 15, '#2a2a30') for i in range(16)), WH, ['g1/1/1'])
put('tadpole', pondbg() + path('M520,300 Q620,240 700,300 Q620,340 520,300Z', '#5a7a3a') + el(400, 300, 120, 85, '#3f5a2a') + dot(330, 270, 12, '#fff6e0') + dot(330, 270, 6) + dot(330, 330, 12, '#fff6e0') + dot(330, 330, 6) + el(400, 300, 60, 40, '#5a7a3a'), WH, ['g1/1/4'])

# ---------- how we know ----------
HW = 'sci.how-we-know.questioning-evidence.L3'
put('heart', shade() + path('M400,520 C190,380 130,260 170,190 C220,110 340,120 400,210 C460,120 580,110 630,190 C670,260 610,380 400,520Z', '#d9362f') + path('M250,300 L340,300 L380,220 L430,390 L470,300 L560,300', 'none', 12, '#fff6e0'), HW, ['g1/0/4'])
put('plant-light', rect(520, 60, 240, 330, '#fff6e0', 6) + rect(535, 75, 210, 300, '#9ad7f2', 2) + thin(640, 75, 640, 375, INK, 5) + thin(535, 225, 745, 225, INK, 5)
    + ''.join(thin(500, 130 + 50 * i, 420, 140 + 50 * i, '#f6c744', 7) for i in range(5)) + path('M250,450 Q250,300 320,200 Q380,150 430,200', 'none', 18, INK).replace('fill="none"', 'fill="none"') + path('M250,450 Q250,300 320,200 Q380,150 430,200', 'none', 12, '#5fae4a')
    + leafy(280, 340, 50, 24, -50, '#5fae4a') + leafy(380, 170, 50, 24, 20, '#5fae4a') + path('M170,450 L330,450 L310,560 L190,560Z', '#c8693a') + rect(160, 435, 180, 28, '#a9482a', 6), HW, ['g1/0/10'])
put('bell-jar', shade() + rect(150, 480, 400, 40, '#8f8f98', 8) + path('M200,480 L200,230 Q200,90 350,90 Q500,90 500,230 L500,480Z', 'rgba(220,240,250,.75)') + thin(350, 90, 350, 150, INK, 5) + path('M300,260 Q300,170 350,170 Q400,170 400,260 Z', '#e0b030') + circ(350, 270, 12, '#e0b030')
    + thin(240, 120, 240, 300, '#ffffff', 8) + tube('M550,500 L640,500 L640,440', 14, '#6d7782') + rect(600, 330, 90, 120, '#cfd6dd', 8) + thin(645, 330, 645, 270, INK, 10) + thin(610, 270, 680, 270, INK, 10), HW, ['g1/0/15'])

# ---------- government ----------
GR = 'sci.india.government-and-rights.L3'
def biscuit(x, y): return circ(x, y, 44, '#d9a441') + ''.join(dot(x + dx, y + dy, 5, '#7a4a1a') for dx, dy in ((-18, -14), (14, -16), (0, 12), (-16, 18), (20, 10)))
put('biscuit-packet', shade() + packet('#2e6fb5', '#fff6e0') + biscuit(360, 290) + biscuit(450, 330), GR, ['g2/0/0'])
put('oil-bottle', shade() + rect(350, 50, 100, 60, '#e8593b', 8) + path('M365,110 L365,170 Q290,210 290,290 L290,500 Q290,545 335,545 L465,545 Q510,545 510,500 L510,290 Q510,210 435,170 L435,110Z', '#f2c230') + rect(290, 300, 220, 140, '#7ab648', 0) + circ(400, 370, 40, '#f6c744') + thin(325, 250, 325, 490, '#fff6e0', 10), GR, ['g2/0/1'])
put('phone-new', phone('#d9362f'), GR, ['g2/0/3'])
def tomato(x, y, r=70): return circ(x, y, r, '#e03a2e') + poly([(x - 28, y - r + 10), (x, y - r + 28), (x + 28, y - r + 10), (x + 8, y - r - 8), (x - 8, y - r - 8)], '#5fae4a')
put('vegetables', shade() + el(400, 410, 300, 120, '#a9743e') + rect(100, 300, 600, 30, '#8a5a2e', 4) + ''.join(tomato(220 + 80 * i, 280 - 10 * (i % 2)) for i in range(0, 2)) + el(430, 310, 50, 110, '#6a3a8a', 70) + poly([(540, 330), (590, 200), (610, 340)], '#f28c28') + poly([(580, 220), (610, 190), (600, 235)], '#5fae4a') + tomato(330, 220, 62), GR, ['g2/0/4'])
put('soap-toothpaste', shade() + rect(120, 330, 280, 160, '#f4a6b8', 40) + ''.join(circ(x, y, r, 'rgba(255,255,255,.8)') for x, y, r in ((200, 270, 30), (270, 220, 22), (330, 290, 18))) + '<g transform="rotate(-20 560 300)">' + rect(450, 250, 220, 100, '#ffffff', 18) + rect(390, 270, 70, 60, '#2e86c1', 8) + poly([(670, 255), (700, 270), (700, 330), (670, 345)], '#ffffff') + rect(480, 280, 140, 40, '#4aa3df', 8) + '</g>', GR, ['g2/0/5'])
def wheel(x, y): return circ(x, y, 110, '#fff6e0') + ''.join(thin(x, y, x + 110 * math.cos(a), y + 110 * math.sin(a), INK, 2) for a in [i * math.pi / 8 for i in range(16)]) + circ(x, y, 12, INK)
put('cycle', shade(400, 530, 330) + wheel(190, 420) + wheel(610, 420) + thin(190, 420, 340, 270, '#2e86c1', 14) + thin(340, 270, 480, 420, '#2e86c1', 14) + thin(190, 420, 480, 420, '#2e86c1', 14) + thin(340, 270, 560, 270, '#2e86c1', 14) + thin(560, 270, 610, 420, '#2e86c1', 14) + thin(560, 270, 530, 200, INK, 12) + thin(500, 195, 580, 195, INK, 12) + rect(290, 235, 100, 26, '#2a2a30', 12) + thin(340, 262, 340, 270, INK, 10), GR, ['g2/0/6'])
put('school-bag-tax', shade() + schoolbag('#2e86c1'), GR, ['g2/0/7'])
put('tv', shade() + rect(100, 90, 600, 380, '#2a2a38', 24) + rect(130, 120, 540, 320, '#7ec8e3', 10) + thin(200, 200, 320, 160, '#ffffff', 12) + poly([(260, 470), (540, 470), (600, 540), (200, 540)], '#8f8f98'), GR, ['g2/0/8'])
put('road', rect(0, 0, 800, 600, '#9ad7f2', 0) + '<rect y="210" width="800" height="390" fill="#7ab648" stroke="#1f2440" stroke-width="4"/>' + poly([(330, 210), (470, 210), (780, 590), (20, 590)], '#6d7782') + ''.join(poly([(398, 225 + 80 * i * i * .4 + 40 * i), (402, 225 + 80 * i * i * .4 + 40 * i), (406 + 4 * i, 255 + 80 * i * i * .4 + 55 * i), (394 - 4 * i, 255 + 80 * i * i * .4 + 55 * i)], '#fff6e0') for i in range(0, 3)) + el(330, 500, 110, 36, '#3a3a42') + el(500, 400, 60, 18, '#3a3a42'), GR, ['g2/0/10'])
put('street-light', ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%260}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(20)) + poly([(440, 150), (750, 570), (130, 570)], 'rgba(246,199,68,.5)').replace('class="o"', 'class="o" style="stroke:none"') + rect(380, 120, 40, 450, '#8f8f98', 8) + path('M400,140 L400,80 Q400,60 440,60 L560,60', 'none', 18, '#8f8f98') + rect(520, 52, 90, 30, '#f6c744', 12) + rect(0, 560, 800, 40, '#3a3a42', 0), GR, ['g2/0/12'], '#1f2440')
put('lake', rect(0, 0, 800, 600, '#9ad7f2', 0) + poly([(0, 260), (170, 150), (330, 260)], '#7ab648') + poly([(250, 260), (460, 120), (700, 260)], '#5f9a3a') + '<rect y="250" width="800" height="350" fill="#4aa3df" stroke="#1f2440" stroke-width="4"/>' + ''.join(f'<path d="M{x},{y} q30,-18 60,0 t60,0" fill="none" stroke="#fff6e0" stroke-width="5"/>' for x, y in ((120, 340), (480, 380), (250, 460), (580, 500)))
    + ''.join(el(x, y, 48, 18, '#5fae4a') + circ(x, y - 6, 16, '#f4a6b8') for x, y in ((330, 400), (600, 330))) + ''.join(thin(x, 580, x + 6, 440, '#3f7d35', 10) for x in (60, 90, 720, 750)), GR, ['g2/0/14'])
def book(x, y, w, c): return rect(x, y, w, 70, c, 6) + thin(x + 20, y, x + 20, y + 70, INK, 4) + rect(x + 60, y + 20, w - 120, 28, '#fff6e0', 4)
put('books', shade() + book(150, 450, 500, '#e8593b') + book(180, 380, 440, '#2e86c1') + book(160, 310, 480, '#7ab648') + book(210, 240, 380, '#f6c744') + book(190, 170, 400, '#6a3a8a'), GR, ['g2/0/15'])

# ---------- national identity ----------
NI = 'sci.india.national-identity.L3'
def pugmark(): return el(400, 340, 20, 20, '#9a7a4a').replace('rx="20"', 'rx="0"') + ''.join(el(x, y, 62 if i in (1, 2) else 52, 70 if i in (1, 2) else 60, '#6a4a2a', r) for i, (x, y, r) in enumerate(((250, 300, -25), (330, 190, -8), (470, 190, 8), (550, 300, 25)))) + path('M270,420 Q250,340 400,310 Q550,340 530,420 Q520,480 470,490 Q430,470 400,490 Q370,470 330,490 Q280,480 270,420Z', '#6a4a2a')
put('pugmark', rect(0, 0, 800, 600, '#d9bd8c', 0).replace('class="o"', 'class="o" style="stroke:none"') + ''.join(dot((i * 211) % 800, (i * 127) % 600, 5, '#c0a070') for i in range(30)) + pugmark() + arrow(400, 548, 270, 548) + arrow(400, 548, 535, 548), NI, ['g1/0/1', 'g1/0/3', 'g1/0/4', 'g1/0/5', 'g1/0/7'])
def flag(top, bot):
    b = rect(140, 40, 18, 540, '#8f8f98', 6) + rect(158, 100, 520, 100, top, 0) + rect(158, 200, 520, 100, '#ffffff', 0) + rect(158, 300, 520, 100, bot, 0) + circ(418, 250, 42, 'none')
    return b + ''.join(thin(418, 250, 418 + 42 * math.cos(a), 250 + 42 * math.sin(a), '#1a2f8a', 2) for a in [i * math.pi / 12 for i in range(24)]) + circ(418, 250, 12, '#1a2f8a') + circ(418, 250, 42, 'none').replace('class="o"', 'class="n" stroke="#1a2f8a" stroke-width="5"')
put('flag-right', flag('#ff9933', '#138808'), NI, ['g2/0/0'])
put('flag-wrong', flag('#138808', '#ff9933'), NI, ['g2/0/1'])

# ---------- magnets ----------
put('magnet-nails', shade() + '<path d="M250,400 L250,250 A150,150 0 0 1 550,250 L550,400" fill="none" stroke="#1f2440" stroke-width="96" stroke-linecap="butt"/><path d="M250,400 L250,250 A150,150 0 0 1 550,250 L550,400" fill="none" stroke="#d9362f" stroke-width="82" stroke-linecap="butt"/>'
    + rect(204, 390, 92, 50, '#d5dbe2', 0) + rect(504, 390, 92, 50, '#d5dbe2', 0) + ''.join(thin(x, 450, x + dx, 540, '#6d7782', 12) + circ(x, 450, 12, '#6d7782') for x, dx in ((230, -8), (270, 6), (530, -6), (572, 10))), 'sci.magnets.magnets-and-materials.L3', ['g1/1/2'])

# ---------- shelter shapes ----------
HS = 'sci.making-things.houses-and-shelter.L3'
def strips(segs, joints):
    b = ''.join(thin(x1, y1, x2, y2, INK, 30) for x1, y1, x2, y2 in segs) + ''.join(thin(x1, y1, x2, y2, '#c8935a', 20) for x1, y1, x2, y2 in segs)
    return b + ''.join(circ(x, y, 11, '#d5dbe2') for x, y in joints)
def shapeset(pts, extra=()):
    n = len(pts); segs = [(*pts[i], *pts[(i + 1) % n]) for i in range(n)] + list(extra)
    return strips(segs, pts)
def sq(x, y, w, h=None): h = h or w; return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def hs(slug, n, body): put(slug, body, HS, [f'g2/0/{n}'])
hs('shape-square', 0, shapeset(sq(220, 120, 360)))
hs('shape-triangle', 1, shapeset([(400, 110), (590, 480), (210, 480)]))
hs('shape-square-diagonal', 2, shapeset(sq(220, 120, 360), [(220, 480, 580, 120)]))
hs('shape-rectangle', 3, shapeset(sq(130, 190, 540, 240)))
hs('shape-three-squares', 5, shapeset(sq(100, 220, 200, 160)) + shapeset(sq(300, 220, 200, 160)) + shapeset(sq(500, 220, 200, 160)))
hs('shape-three-triangles', 6, shapeset([(100, 400), (200, 200), (300, 400)]) + shapeset([(300, 400), (400, 200), (500, 400)]) + shapeset([(500, 400), (600, 200), (700, 400)]) + shapeset([(200, 200), (400, 200), (300, 400)]) + shapeset([(400, 200), (600, 200), (500, 400)]))
gate = lambda x: shapeset(sq(150, 130, 500, 340), x) + strips([(310, 130, 310, 470), (490, 130, 490, 470)], [])
hs('gate-plain', 8, gate(()))
hs('gate-brace', 9, gate([(150, 470, 650, 130)]))
hs('shape-tall-rectangle', 10, shapeset(sq(290, 50, 220, 470)))
hs('shape-pentagon', 11, shapeset([pol(400, 320, 220, a) for a in range(0, 360, 72)]))
hs('shape-hexagon', 13, shapeset([pol(400, 310, 220, a) for a in range(0, 360, 60)]))

# ---------- story of life ----------
put('first-oceans', rect(0, 0, 800, 600, '#8f8f98', 0).replace('class="o"', 'class="o" style="stroke:none"') + path('M0,600 L0,360 Q100,300 200,380 Q400,500 600,380 Q700,300 800,360 L800,600Z', '#6a4a3a') + path('M200,380 Q400,500 600,380 Q500,470 400,470 Q300,470 200,380Z', '#4aa3df')
    + ''.join(thin(x, 90 + (x % 3) * 8, x - 16, 200 + (x % 5) * 10, '#4aa3df', 6) for x in range(180, 640, 36)) + g(el(0, 0, 90, 38, '#4a4a55') + el(-60, 18, 50, 28, '#4a4a55') + el(60, 18, 50, 28, '#4a4a55') + el(0, -26, 52, 32, '#4a4a55'), 400, 80, 1.5), 'sci.evolution.story-of-life.L3', ['g2/0/1'])

# ---------- food safety ----------
put('besan-tin', shade() + rect(250, 150, 300, 380, '#c9ced8', 30) + el(400, 150, 150, 36, '#e6eaf0') + rect(285, 270, 230, 130, '#f6c744', 10) + text(400, 352, 'Besan', 't') + thin(280, 200, 280, 480, '#ffffff', 10), 'sci.food.food-safety.L3', ['g2/0/13'])

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

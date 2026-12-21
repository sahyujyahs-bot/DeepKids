"""Code-drawn card fronts for printable cut-out cards (sport balls, symmetry, soil, plant parts, seeds, space, time).
python3 app/build/drawings_py/card_h343.py <out dir>   writes <slug>.svg; render with render_svg.js, then add with card_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

out = {}
def put(slug, body): out[slug] = wrap(body)
def path(d, f='none', w=None, extra=''):
    sty = (f'stroke-width:{w};' if w else '') + (f'stroke:{extra.split(chr(34))[1]};' if extra.startswith('stroke=') else '')
    if extra.startswith('stroke='): extra = ''
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{sty}"' if sty else '') + f' {extra}/>'
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def shadow(cx, cy, rx): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.13}" fill="#1f2440" opacity=".18"/>'
def reg(cx, cy, r, n, rot=0): return [(cx + r * math.sin(math.radians(rot + 360 * k / n)), cy - r * math.cos(math.radians(rot + 360 * k / n))) for k in range(n)]
def starpts(cx, cy, ro, ri, n):
    return [(cx + (ro if k % 2 == 0 else ri) * math.sin(math.pi * k / n), cy - (ro if k % 2 == 0 else ri) * math.cos(math.pi * k / n)) for k in range(2 * n)]
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def night(): return '<rect width="800" height="600" fill="#1f2440"/>' + stars(36)
def mound(cx, cy, w, h, f, specks=None, n=30, seed=1):
    r = random.Random(seed)
    b = path(f'M{cx-w},{cy} Q{cx-w*.5},{cy-h*1.5} {cx},{cy-h} Q{cx+w*.5},{cy-h*1.5} {cx+w},{cy} Z', f)
    if specks:
        for _ in range(n):
            x = cx + r.uniform(-w * .7, w * .7); y = cy - r.uniform(8, h * .8) * (1 - abs(x - cx) / (w * 1.1))
            b += dot(round(x), round(y), r.choice((3, 4, 5)), specks)
    return b

# ---------- balls on surfaces (surface top at y=430) ----------
TOP = 430
def surface(kind):
    if kind == 'stone': return rect(40, TOP, 720, 130, '#b9b4a8', 4) + ''.join(thin(x, TOP, x - 20, 560, INK, 3) for x in (240, 480, 700)) + thin(40, 500, 760, 500, INK, 3)
    if kind == 'cement': return rect(40, TOP, 720, 130, '#8f8f98', 4) + ''.join(f'<rect x="{x}" y="500" width="90" height="14" fill="#fff6e0" stroke="#1f2440" stroke-width="3"/>' for x in (80, 330, 580))
    if kind == 'steel': return rect(40, TOP, 720, 60, '#c9ced8', 10) + ''.join(circ(x, TOP + 30, 8, '#9aa1ad') for x in (90, 710)) + rect(60, TOP + 60, 680, 60, '#8f96a3', 6) + thin(120, TOP + 18, 360, TOP + 18, '#fff', 5)
    if kind == 'pitch': return rect(40, TOP, 720, 130, '#d9b878', 4) + ''.join(thin(x, TOP + 20, x + 30, TOP + 50, INK, 3) + thin(x + 30, TOP + 50, x + 10, TOP + 80, INK, 3) for x in (120, 360, 600)) + thin(40, TOP + 10, 760, TOP + 10, '#f4ead0', 5)
    if kind == 'mud': return rect(40, TOP, 720, 130, '#6b4a2b', 4) + ''.join(el(x, TOP + 15, 90, 12, '#8aa8b8') for x in (200, 560)) + ''.join(dot(x, TOP + 70, 6, '#4a3320') for x in (100, 330, 450, 690))
    if kind == 'sand': return path(f'M0,{TOP+25} Q200,{TOP-15} 400,{TOP} T800,{TOP+25} L800,600 L0,600Z', '#f0d58a') + ''.join(dot(x, TOP + 60 + (x % 5) * 12, 4, '#c9a85a') for x in range(70, 760, 60))
    if kind == 'pillow': return path(f'M70,{TOP+60} Q60,{TOP-10} 200,{TOP+5} Q400,{TOP+50} 600,{TOP+5} Q740,{TOP-10} 730,{TOP+60} Q740,{TOP+130} 600,{TOP+115} Q400,{TOP+135} 200,{TOP+115} Q60,{TOP+130} 70,{TOP+60}Z', '#f4a6b8') + thin(110, TOP + 60, 160, TOP + 60, INK, 3)
    if kind == 'sofa': return rect(60, TOP + 10, 680, 120, '#4aa3df', 40) + circ(400, TOP + 60, 12, '#2f7fb8') + thin(400, TOP + 72, 400, TOP + 125, INK, 3) + rect(30, TOP + 100, 740, 40, '#2f7fb8', 14)
    if kind == 'quilt':
        cols = ('#e8593b', '#f6c744', '#4aa3df', '#7ab648')
        return ''.join(f'<rect x="{60+i*90}" y="{TOP+j*55}" width="90" height="55" fill="{cols[(i+j)%4]}" stroke="#1f2440" stroke-width="3"/>' for i in range(8) for j in range(2)) + ''.join(thin(60 + i * 90 + 20, TOP + j * 55 + 27, 60 + i * 90 + 70, TOP + j * 55 + 27, '#fff6e0', 3) for i in range(8) for j in range(2))
    if kind == 'tramp': return f'<rect x="90" y="{TOP-4}" width="620" height="22" rx="11" fill="#2b2f4a" stroke="#1f2440" stroke-width="4"/>' + ''.join(thin(x, TOP + 18, x - 20 * (1 if x < 400 else -1), 560, INK, 8) for x in (140, 660)) + ''.join(thin(x, TOP + 18, x + 8, TOP + 40, '#c9ced8', 4) for x in range(130, 700, 36))
    if kind == 'mat': return rect(90, TOP, 620, 60, '#a9794a', 8) + ''.join(thin(x, TOP + 4, x + 6, TOP + 52, '#6b4a2b', 3) for x in range(110, 700, 14)) + rect(40, TOP + 60, 720, 70, '#b9b4a8', 4)
    if kind == 'carpet': return rect(40, TOP, 720, 110, '#c0392b', 12) + ''.join(thin(x, TOP + 4, x + (x % 3) - 1, TOP - 12, '#8f2a20', 4) for x in range(60, 760, 12))
    if kind == 'floor': return rect(40, TOP, 720, 130, '#d7c3a1', 4) + ''.join(thin(x, TOP, x - 20, 560, INK, 3) for x in (240, 480, 700)) + thin(40, 500, 760, 500, INK, 3)
def ball(kind, cx=400, ry=TOP):
    r = 90 if kind != 'rubberband' else 90
    cy = ry - r
    if kind == 'rubber': return circ(cx, cy, r, '#e8593b') + path(f'M{cx-r+10},{cy-20} Q{cx},{cy+40} {cx+r-10},{cy-20}', 'none', 4) + dot(cx - 30, cy - 40, 10, '#fff6e0')
    if kind == 'tennis': return circ(cx, cy, r, '#d6e84a') + path(f'M{cx-62},{cy-62} Q{cx-10},{cy} {cx-62},{cy+62}', 'none', 4, 'stroke="#fff"') + path(f'M{cx+62},{cy-62} Q{cx+10},{cy} {cx+62},{cy+62}', 'none', 4, 'stroke="#fff"')
    if kind == 'plastic': return circ(cx, cy, r, '#f6c744') + circ(cx, cy, 30, '#fff6e0') + ''.join(thin(*pt, cx, cy, INK, 3) for pt in reg(cx, cy, r, 6)) + dot(cx - 40, cy - 45, 8, '#fff')
    if kind == 'cricket': return circ(cx, cy, r, '#b3261e') + path(f'M{cx-r},{cy} Q{cx},{cy-28} {cx+r},{cy}', 'none', 4, 'stroke="#fff6e0"') + path(f'M{cx-r},{cy+10} Q{cx},{cy-18} {cx+r},{cy+10}', 'none', 4, 'stroke="#fff6e0"') + ''.join(thin(x, cy - 24 + (x - cx) ** 2 / 400 * 0 - 14 + (1 - ((x - cx) / r) ** 2) * 10, x, cy - 6 + (1 - ((x - cx) / r) ** 2) * 10, '#fff6e0', 3) for x in range(cx - 60, cx + 70, 20))
    if kind == 'football': return circ(cx, cy, r, '#fff') + poly(reg(cx, cy, 30, 5), INK) + ''.join(thin(*reg(cx, cy, 30, 5)[k], *reg(cx, cy, 90, 5)[k], INK, 3) for k in range(5))
def scene(ballk, surf, sink=0, lift=0):
    return surface(surf) + shadow(400, TOP + 4, 80) + ball(ballk, 400, TOP + sink)
for slug, bk, sf, sk in (('ball_rubber_stone', 'rubber', 'stone', 0), ('ball_rubber_pillow', 'rubber', 'pillow', 14), ('ball_tennis_cement', 'tennis', 'cement', 0),
        ('ball_tennis_sofa', 'tennis', 'sofa', 14), ('ball_plastic_steel', 'plastic', 'steel', 0), ('ball_cricket_pitch', 'cricket', 'pitch', 0),
        ('ball_cricket_mud', 'cricket', 'mud', 8), ('ball_sand', 'football', 'sand', 10), ('ball_quilt', 'rubber', 'quilt', 12), ('ball_trampoline', 'rubber', 'tramp', 0),
        ('ball_doormat', 'rubber', 'mat', 4), ('ball_carpet', 'rubber', 'carpet', 8)):
    put(slug, scene(bk, sf, sk))
# rubber band ball
bands = ''.join(f'<ellipse cx="400" cy="{TOP-90}" rx="{90-k*3}" ry="{(30+k*9)%88+14}" fill="none" stroke="{c}" stroke-width="8" transform="rotate({k*28} 400 {TOP-90})"/>' for k, c in enumerate(('#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#f28c28')))
put('ball_rubberband', surface('floor') + shadow(400, TOP + 4, 80) + circ(400, TOP - 90, 90, '#f6c744') + bands + f'<circle cx="400" cy="{TOP-90}" r="90" fill="none" stroke="#1f2440" stroke-width="4"/>')
# rolled socks
put('socks', surface('floor') + shadow(400, TOP + 4, 120) + el(400, TOP - 60, 120, 62, '#4aa3df') + ''.join(f'<path d="M{400+x},{TOP-118} q-10,60 0,116" fill="none" stroke="#fff6e0" stroke-width="12"/>' for x in (-70, -25, 20, 65)) + f'<ellipse cx="400" cy="{TOP-60}" rx="120" ry="62" fill="none" stroke="#1f2440" stroke-width="4"/>' + circ(400, TOP - 62, 26, '#2f7fb8'))
# balloon
put('balloon', surface('floor') + shadow(400, TOP + 4, 90) + path(f'M400,{TOP-250} C510,{TOP-250} 520,{TOP-60} 410,{TOP-4} L390,{TOP-4} C280,{TOP-60} 290,{TOP-250} 400,{TOP-250}Z', '#e8593b') + path(f'M390,{TOP-4} l-12,12 h44 l-12,-12', '#b3261e') + f'<path d="M400,{TOP+8} q40,40 -10,60 q-40,15 10,45" fill="none" stroke="#1f2440" stroke-width="3"/>' + el(350, TOP - 170, 14, 34, '#fff', 20))
# dough, clay
put('dough', surface('floor') + shadow(400, TOP + 4, 110) + path(f'M280,{TOP} Q270,{TOP-90} 400,{TOP-100} Q530,{TOP-90} 520,{TOP}Z', '#f3e3c2') + dot(360, TOP - 60, 4, '#c9b48a') + dot(440, TOP - 48, 4, '#c9b48a') + dot(400, TOP - 80, 4, '#c9b48a'))
put('clay', surface('floor') + shadow(400, TOP + 4, 120) + path(f'M270,{TOP} Q250,{TOP-80} 390,{TOP-84} Q540,{TOP-84} 530,{TOP}Z', '#9c5a3a') + thin(330, TOP - 50, 380, TOP - 44, '#6b3a22', 4) + thin(420, TOP - 56, 480, TOP - 40, '#6b3a22', 4))
# lagori
stones = ''.join(el(400, 520 - k * 38, 120 - k * 12, 20, ('#b9b4a8', '#d7c3a1', '#8f8f98')[k % 3]) for k in range(6))
put('lagori', rect(0, 500, 800, 100, '#d9b878', 0) + shadow(400, 545, 140) + stones + circ(640, 470, 55, '#e8593b') + path('M590,470 Q640,440 690,470', 'none', 4, 'stroke="#fff6e0"') + arrow(580, 330, 470, 400))

# ---------- symmetry ----------
C = (400, 300)
put('sym_starfruit', shadow(400, 530, 200) + f'<polygon class="o" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in starpts(400, 290, 220, 140, 5))}" fill="#bfe04a"/>' + f'<polygon class="o" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in starpts(400, 290, 130, 85, 5))}" fill="#e6f08a"/>' + ''.join(el(*pt, 9, 15, '#8a6a2a', 36 * k) for k, pt in enumerate(reg(400, 290, 75, 5, 0))))
put('sym_apple', circ(400, 300, 230, '#d9372b') + circ(400, 300, 200, '#fff1c9') + f'<polygon class="o" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in starpts(400, 300, 100, 48, 5))}" fill="#e6cf9a"/>' + ''.join(el(*pt, 11, 20, '#5a3a1a', 72 * k) for k, pt in enumerate(reg(400, 300, 55, 5, 0))))
hx = lambda cx, cy, r, f: poly(reg(cx, cy, r, 6, 30), f)
put('sym_honeycomb', ''.join(hx(400 + dx, 300 + dy, 96, '#f6c744') for dx, dy in [(0, 0)] + [(167 * math.sin(math.radians(60 * k + 0)), -167 * math.cos(math.radians(60 * k))) for k in range(6)]) + hx(400, 300, 70, '#f28c28') + hx(400, 300, 40, '#ffd84a') + el(380, 280, 10, 6, '#fff6e0', -30))
put('sym_nut', poly(reg(400, 300, 230, 6, 30), '#aab2bf') + circ(400, 300, 105, '#fff6e0') + circ(400, 300, 75, '#8f96a3') + ''.join(thin(*reg(400, 300, 105, 6, 30)[k], *reg(400, 300, 230, 6, 30)[k], '#fff', 4) for k in range(6)) + ''.join(thin(400 + 75 * math.cos(math.radians(a)), 300 + 75 * math.sin(math.radians(a)), 400 + 105 * math.cos(math.radians(a)), 300 + 105 * math.sin(math.radians(a)), INK, 3) for a in range(0, 360, 20)))
put('sym_fan', ''.join(g(el(0, -150, 60, 130, '#7ab648') , 400, 300, 1, 120 * k + 10) for k in range(3)) + circ(400, 300, 62, '#c9ced8') + circ(400, 300, 24, '#8f96a3'))
put('sym_cucumber', circ(400, 300, 230, '#3f8f3a') + circ(400, 300, 200, '#dff0b4') + ''.join(g(el(0, -80, 30, 56, '#b9d86a') + ''.join(dot(x, -90 + y, 6, '#fff6e0') for x, y in ((-10, 0), (10, 10), (-8, 30), (8, 40))), 400, 300, 1, 120 * k) for k in range(3)) + circ(400, 300, 20, '#b9d86a'))
put('sym_triangle', poly(reg(400, 330, 250, 3), '#4aa3df') + poly(reg(400, 330, 250, 3), 'none'))
bn = lambda R, k: [(400 + R * (1 + .16 * math.cos(3 * math.radians(a))) * math.sin(math.radians(a)), 300 - R * (1 + .16 * math.cos(3 * math.radians(a))) * math.cos(math.radians(a))) for a in range(0, 360, 6)]
put('sym_banana', poly(bn(215, 0), '#f6c744') + poly(bn(185, 0), '#fff1c9') + circ(400, 300, 22, '#e6cf9a') + ''.join(dot(*pt, 4, '#8a6a2a') for pt in reg(400, 300, 60, 3, 60)) + poly(bn(215, 0), 'none'))
put('sym_kolam', rect(120, 40, 560, 520, '#a9573a', 10) + ''.join(g(el(0, -110, 52, 100, '#fff6e0'), 400, 300, 1, 90 * k) for k in range(4)) + ''.join(dot(x, y, 12, '#fff6e0') for x, y in ((190, 110), (610, 110), (190, 490), (610, 490))) + circ(400, 300, 36, '#f6c744'))
put('sym_tile', rect(130, 50, 540, 500, '#4aa3df', 6) + ''.join(g(poly([(0, -200), (60, -90), (0, -40), (-60, -90)], '#f6c744'), 400, 300, 1, 90 * k) for k in range(4)) + circ(400, 300, 50, '#e8593b') + ''.join(poly(reg(x, y, 40, 4, 45), '#fff6e0') for x, y in ((190, 110), (610, 110), (190, 490), (610, 490))))
put('sym_plus', poly([(300, 80), (500, 80), (500, 200), (620, 200), (620, 400), (500, 400), (500, 520), (300, 520), (300, 400), (180, 400), (180, 200), (300, 200)], '#e8593b'))
put('sym_s', f'<text x="400" y="500" text-anchor="middle" style="font:900 560px sans-serif;fill:#4aa3df;stroke:#1f2440;stroke-width:8;stroke-linejoin:round">S</text>')
put('sym_z', poly([(170, 90), (630, 90), (630, 170), (300, 430), (630, 430), (630, 510), (170, 510), (170, 430), (500, 170), (170, 170)], '#7ab648'))
dia = lambda x, y, s=1, rot=0: g(poly([(0, -34), (22, 0), (0, 34), (-22, 0)], '#d9372b'), x, y, s, rot)
put('sym_card8d', rect(190, 20, 420, 560, '#fff', 24) + ''.join(dia(x, y, 1.15, 0 if y < 300 else 180) for x in (290, 510) for y in (130, 300, 470)) + dia(400, 215, 1.15) + dia(400, 385, 1.15, 180)
    + text(236, 80, '8', 't') + g(text(0, 0, '8', 't'), 564, 520, 1, 180))
put('sym_rectangle', rect(100, 150, 600, 300, '#f28c28', 4))

# ---------- soil ----------
SOILB = ''
put('soil_pebble', shadow(400, 440, 190) + el(400, 360, 190, 100, '#8f8f98', -8) + el(340, 320, 60, 24, '#b9b4a8', -20) + dot(470, 370, 6, '#6e6e78') + dot(500, 350, 4, '#6e6e78'))
put('soil_sand', shadow(400, 470, 250) + mound(400, 460, 240, 150, '#e6c37a', '#b8924a', 40, 2))
put('soil_atta', shadow(400, 470, 250) + mound(400, 460, 240, 150, '#e9d6a8', '#c9b080', 22, 3))
put('soil_clay', shadow(400, 470, 250) + mound(400, 460, 240, 150, '#b5653a', '#8a4526', 10, 4) + thin(360, 380, 440, 360, '#8a4526', 5))
put('soil_riceflour', shadow(400, 470, 250) + mound(400, 460, 240, 150, '#fffdf5', '#e6e0d0', 12, 5))
put('soil_chalk', shadow(400, 470, 250) + mound(330, 460, 220, 130, '#f4f4f4', '#d9d9d9', 14, 6) + g(rect(-100, -26, 200, 52, '#fff', 14), 560, 430, 1, -20))
put('soil_cocopeat', shadow(400, 470, 250) + mound(400, 460, 240, 150, '#6b4a2b', None) + ''.join(thin(300 + (k * 37) % 200, 360 + (k * 23) % 80, 320 + (k * 37) % 200, 350 + (k * 23) % 80, '#3a2614', 5) for k in range(14)) + ''.join(thin(300 + (k * 41) % 200, 400 + (k * 19) % 50, 316 + (k * 41) % 200, 410 + (k * 19) % 50, '#a9794a', 4) for k in range(10)))
put('soil_leaf', shadow(400, 480, 250) + path('M120,360 Q250,150 520,260 Q700,330 690,330 Q600,470 400,450 Q220,440 120,360Z', '#b5793a') + thin(120, 360, 680, 330, INK, 4) + ''.join(thin(300 + k * 70, 345 - k * 5, 340 + k * 70, 270 + k * 3 - k * 5, INK, 3) + thin(300 + k * 70, 345 - k * 5, 340 + k * 70, 410 - k * 4, INK, 3) for k in range(5)))
put('soil_twig', shadow(400, 480, 260) + thin(110, 400, 690, 300, INK, 22) + thin(110, 400, 690, 300, '#8a5a2a', 14) + thin(300, 370, 360, 250, INK, 16) + thin(300, 370, 360, 250, '#8a5a2a', 8) + thin(500, 335, 560, 440, INK, 16) + thin(500, 335, 560, 440, '#8a5a2a', 8) + circ(370, 240, 8, '#8a5a2a') + circ(150, 392, 9, '#6b4a2b'))
put('soil_spoon', shadow(400, 480, 260) + g(path('M-210,-14 L-40,-22 L-40,22 L-210,14 Q-225,0 -210,-14Z', '#c9ced8') + el(60, 0, 130, 80, '#c9ced8') + el(60, 0, 98, 54, '#aab2bf') + el(30, -16, 40, 12, '#fff', -10), 400, 340, 1, -12))
put('soil_root', shadow(400, 480, 250) + path('M120,330 Q300,330 400,360 T690,400', 'none', 18, 'stroke="#1f2440"') + path('M120,330 Q300,330 400,360 T690,400', 'none', 10, 'stroke="#a9794a"') + ''.join(path(d, 'none', 7, 'stroke="#1f2440"') + path(d, 'none', 3.5, 'stroke="#c99a68"') for d in ('M250,336 Q290,260 340,230', 'M330,350 Q390,430 380,470', 'M470,375 Q520,310 580,300', 'M560,385 Q620,450 660,460', 'M180,330 Q150,400 110,420')))
put('soil_rice', shadow(400, 450, 190) + g(path('M-200,0 C-180,-90 150,-110 220,-20 C230,0 230,0 220,20 C150,110 -180,90 -200,0Z', '#fffdf5') + thin(-150, -30, 150, -48, '#e6e0d0', 6), 400, 320, 1, -12))

# ---------- plant parts ----------
leafs = ''.join(g(el(0, -80, 24, 90, '#5fae4a'), 400, 150, 1, a) for a in (-35, 0, 35))
put('carrot', shadow(400, 560, 200) + leafs + path('M300,150 Q400,120 500,150 Q470,360 410,550 Q400,565 390,550 Q330,360 300,150Z', '#f28c28') + ''.join(thin(x1, y, x2, y + 8, '#b85e10', 4) for x1, x2, y in ((330, 370, 220), (440, 480, 280), (350, 385, 350), (405, 440, 430))))
mud = rect(0, 400, 800, 200, '#6b4a2b', 0) + rect(0, 400, 800, 40, '#8aa8b8', 0) + thin(0, 400, 800, 400, INK, 4)
put('mangrove_root', '<rect width="800" height="600" fill="#bfe3f5"/>' + mud + ''.join(path(f'M{x-16},{420} L{x-8},{250+h} Q{x},{235+h} {x+8},{250+h} L{x+16},{420}Z', '#a9794a') for x, h in ((130, 50), (240, 0), (350, 70), (470, 20), (580, 80), (690, 30))) + ''.join(thin(x, 440, x, 560, '#3a2614', 5) for x in (130, 240, 350, 470, 580, 690)))
fing = lambda cx, cy, rot, L: g(el(0, 0, L, 42, '#e8a317') + ''.join(thin(x, -34, x, 34, '#b97800', 3) for x in range(-int(L * .8), int(L * .8), 22)), cx, cy, 1, rot)
put('turmeric', shadow(400, 520, 280) + fing(250, 240, -40, 110) + fing(550, 240, 40, 110) + fing(260, 440, 35, 100) + fing(540, 440, -35, 100) + fing(400, 340, 0, 190) + g(el(0, 0, 70, 42, '#f28c28') + el(0, 0, 40, 22, '#ffb347'), 400, 340, 1, 0))
put('sweetpotato', shadow(400, 500, 280) + path('M110,330 Q150,240 400,250 Q640,250 700,310 Q710,360 640,390 Q420,420 200,400 Q100,390 110,330Z', '#a24a6e') + path('M110,330 Q170,300 260,310', 'none', 4, 'stroke="#6b2a47"') + thin(230, 340, 320, 330, '#d77fa0', 6) + thin(430, 320, 520, 335, '#d77fa0', 6) + thin(640, 350, 700, 320, INK, 5))

# ---------- seed dispersal ----------
put('drumstick_seed', ''.join(g(el(0, -120, 52, 110, '#f4ead0') + thin(0, -40, 0, -200, '#c9b48a', 3) + thin(-20, -60, -34, -160, '#c9b48a', 3) + thin(20, -60, 34, -160, '#c9b48a', 3), 400, 310, 1, 120 * k) for k in range(3)) + circ(400, 310, 56, '#8a5a2a') + el(380, 290, 18, 10, '#c99a68', -30))
silk = ''.join(path(f'M{400+dx*.2},{450} Q{400+dx},{300} {400+dx*1.4},{150}', 'none', 2.5, 'stroke="#aab2bf"') for dx in range(-190, 200, 25))
put('erukku_silk', silk + ''.join(circ(400 + dx * 1.4, 150, 6, '#fff') for dx in range(-190, 200, 25)) + el(400, 470, 38, 62, '#8a5a2a') + el(388, 450, 10, 28, '#c99a68', 10) + thin(400, 410, 400, 330, '#aab2bf', 6))
hk = ''.join(thin(*reg(400, 300, 150, 18)[k], *reg(400, 300, 200, 18)[k], INK, 4) + path(f'M{reg(400,300,200,18)[k][0]:.0f},{reg(400,300,200,18)[k][1]:.0f} q10,-14 18,-4', 'none', 4) for k in range(18))
put('burr', hk + circ(400, 300, 150, '#8a5a2a') + ''.join(dot(*pt, 7, '#6b4a2b') for pt in reg(400, 300, 80, 6, 20)) + el(350, 250, 30, 14, '#b5793a', -30))
put('peepal_fig', thin(120, 100, 700, 220, INK, 16) + thin(120, 100, 700, 220, '#8a5a2a', 9) + g(path('M0,0 C-110,-60 -150,-210 0,-250 C150,-210 110,-60 0,0 Z', '#5fae4a') + path('M0,0 L0,70', 'none', 8) + thin(0, -230, 0, -20, INK, 3) + ''.join(thin(0, -60 - k * 45, s * 60, -90 - k * 45, INK, 3) for k in range(3) for s in (-1, 1)), 250, 330, .9, 8) + thin(520, 190, 520, 270, INK, 5) + circ(520, 330, 70, '#8a3f6e') + ''.join(dot(500 + (k * 17) % 50, 300 + (k * 29) % 60, 5, '#e8b4d0') for k in range(8)) + el(520, 262, 16, 8, '#5fae4a'))
put('balsam_pod', thin(150, 130, 650, 130, INK, 12) + thin(150, 130, 650, 130, '#5fae4a', 6) + thin(400, 130, 400, 200, INK, 8) + path('M400,200 C490,230 500,430 400,520 C300,430 310,230 400,200Z', '#7ab648') + ''.join(path(f'M400,205 C{400+s*40},300 {400+s*40},420 400,515', 'none', 3) for s in (-1, 1)) + path('M400,515 L400,560', 'none', 5) + el(360, 290, 16, 42, '#a8d878', 10))
put('chilli', g(path('M-120,-40 C-60,-70 120,-30 270,60 C290,80 280,100 255,92 C120,60 -60,60 -130,20 C-150,0 -140,-30 -120,-40Z', '#d9372b') + el(-70, -30, 70, 12, '#ff7a6a', 10) + path('M-120,-40 C-150,-60 -170,-40 -160,-20 C-140,-10 -135,0 -150,25 C-130,30 -115,15 -120,-40Z', '#5fae4a') + thin(-160, -30, -200, -80, INK, 8), 400, 290, 1.1, -10))
for k in ('chilli',): pass

# ---------- seeds ----------
def pile(slug, body): put(slug, shadow(400, 480, 280) + body)
halves = ''
for i, (x, y, r) in enumerate(((250, 380, -15), (420, 330, 10), (560, 400, -30), (330, 450, 20), (520, 290, 40), (200, 280, 0))):
    halves += g(el(0, 0, 80, 56, '#f6c744') + thin(-60, 0, 60, 0, '#b97800', 4), x, y, 1, r)
pile('moong_dal', halves)
bean = lambda x, y, r: g(path('M-90,-10 C-100,-60 60,-80 90,-30 C110,10 70,60 10,60 C-50,60 -90,40 -90,-10Z', '#8a2a2a') + el(-10, 30, 14, 6, '#f4ead0'), x, y, 1, r) + g(el(-30, -30, 28, 10, '#b34a3f', 20), x, y, 1, r)
pile('rajma', bean(300, 300, -20) + bean(500, 370, 30) + bean(330, 440, 170))
pn = lambda x, y, r: g(path('M-80,-26 C-100,-60 -20,-50 0,-28 C20,-50 100,-60 80,-26 C75,0 80,26 60,40 C20,56 10,10 0,10 C-10,10 -20,56 -60,40 C-80,26 -75,0 -80,-26Z', '#d9a066') + thin(-40, -20, -40, 12, '#a9672f', 3) + thin(40, -20, 40, 12, '#a9672f', 3), x, y, 1, r)
put('peanut', shadow(400, 500, 280) + ''.join(g(path('M-130,0 C-150,-60 -40,-70 0,-30 C40,-70 150,-60 130,0 C150,60 40,70 0,30 C-40,70 -150,60 -130,0Z', '#d9a066') + path('M-130,0 C-150,-60 -40,-70 0,-30', 'none', 3, 'stroke="#a9672f"'), x, y, 1, r) for x, y, r in ((300, 300, -15), (480, 420, 20))) + ''.join(el(x, y, 28, 18, '#9c4a2a', r) for x, y, r in ((560, 280, 30), (230, 440, -10))))
rice = lambda x, y, r: g(path('M-60,0 C-50,-22 50,-22 62,0 C50,22 -50,22 -60,0Z', '#fffdf5'), x, y, 1, r)
put('white_rice', shadow(400, 480, 280) + ''.join(rice(260 + (k % 4) * 90 + (k // 4) % 2 * 40, 300 + (k // 4) * 55, (k * 37) % 50 - 25) for k in range(12)))
pile('mustard', ''.join(circ(250 + (k * 53) % 300 + (k // 6) * 7, 380 + (k * 31) % 90 - (k // 3) * 3, 22, '#4a3320') + dot(250 + (k * 53) % 300 + (k // 6) * 7 - 7, 372 + (k * 31) % 90 - (k // 3) * 3, 5, '#8a6a4a') for k in range(18)))
jr = lambda x, y, r: g(path('M-70,0 C-60,-26 60,-26 74,0 C60,26 -60,26 -70,0Z', '#9a8a5a') + ''.join(thin(i, -18, i, 18, '#5a4a2a', 3) for i in (-40, -20, 0, 20, 40)), x, y, 1, r)
put('jeera', shadow(400, 480, 280) + ''.join(jr(260 + (k % 3) * 140 + (k // 3) % 2 * 50, 270 + (k // 3) * 90, (k * 41) % 70 - 35) for k in range(9)))
pepp = lambda x, y: circ(x, y, 34, '#2b2b34') + ''.join(path(f'M{x-20},{y+i*10} q10,-10 20,0 q10,10 20,0', 'none', 2.5, 'stroke="#6a6a78"') for i in (-1, 0, 1))
put('black_pepper', shadow(400, 490, 280) + ''.join(pepp(250 + (k % 4) * 100 + (k // 4) % 2 * 45, 290 + (k // 4) * 80) for k in range(12)))
put('maize_kernel', shadow(400, 530, 200) + path('M250,120 Q400,70 550,120 Q570,260 480,360 Q430,420 410,520 Q400,540 390,520 Q370,420 320,360 Q230,260 250,120Z', '#f6c744') + path('M370,380 Q400,350 430,380 Q420,450 400,490 Q380,450 370,380Z', '#fff1c9') + el(340, 160, 40, 16, '#ffe98a', -10))
pc = ''.join(circ(x, y, r, '#fffdf5') for x, y, r in ((300, 380, 60), (400, 330, 70), (500, 380, 60), (350, 440, 55), (450, 450, 58), (400, 400, 50), (260, 450, 40), (540, 450, 42))) + ''.join(el(x, y, 20, 14, '#f6c744', r) for x, y, r in ((300, 360, 30), (480, 340, -20), (420, 440, 10)))
put('popcorn', shadow(400, 510, 260) + pc)
put('potato', shadow(400, 500, 270) + path('M120,330 Q140,210 330,200 Q560,190 660,290 Q700,390 570,430 Q400,470 240,440 Q100,420 120,330Z', '#b98a52') + ''.join(circ(x, y, 9, '#7a5a30') + thin(x - 12, y - 10, x + 12, y - 10, '#7a5a30', 3) for x, y in ((250, 320), (420, 280), (520, 370), (330, 400), (600, 320))) + el(280, 260, 60, 14, '#d9b078', -10))
put('onion', shadow(400, 530, 200) + thin(400, 160, 380, 70, INK, 14) + thin(400, 160, 380, 70, '#d9a066', 7) + path('M400,150 C520,200 640,260 600,380 C570,480 470,510 400,510 C330,510 230,480 200,380 C160,260 280,200 400,150Z', '#c9763a') + ''.join(path(f'M400,155 C{400+s*140},260 {400+s*160},400 400,508', 'none', 3, 'stroke="#8a4a1a"') for s in (-1, -.5, .5, 1)) + ''.join(thin(380 + k * 14, 510, 370 + k * 18, 560, INK, 4) for k in range(-2, 3)))
put('garlic_clove', shadow(400, 520, 220) + path('M330,520 C230,420 270,230 400,110 L440,100 C480,230 540,420 470,520 C440,540 360,540 330,520Z', '#f4e7e2') + path('M400,112 C300,260 330,430 360,520', 'none', 3, 'stroke="#c9a9b0"') + path('M440,102 C500,250 500,420 465,520', 'none', 3, 'stroke="#c9a9b0"') + thin(400, 112, 420, 70, INK, 6) + el(420, 400, 30, 8, '#d9b8b8', 70))
put('sabudana', shadow(400, 500, 280) + ''.join(circ(250 + (k * 47) % 300 + (k // 7) * 9, 330 + (k * 29) % 140, 24, '#fffdf5') + dot(250 + (k * 47) % 300 + (k // 7) * 9 - 6, 322 + (k * 29) % 140, 5, '#fff') for k in range(20)))
put('cashew', shadow(400, 500, 250) + path('M230,260 C250,150 450,130 540,250 C620,350 560,480 470,470 C400,460 440,380 400,340 C360,300 310,330 300,350 C270,350 220,320 230,260Z', '#ecd6a0') + path('M250,270 C280,180 420,170 500,260', 'none', 4, 'stroke="#c9b070"') + el(470, 230, 40, 12, '#fff6e0', 25))
mt = lambda x, y, r: g(path('M-30,-20 L28,-24 L34,18 L-26,22Z', '#c9a24a') + thin(-26, 0, 30, -2, '#8a6a22', 3), x, y, 1, r)
put('methi', shadow(400, 490, 280) + ''.join(mt(250 + (k % 5) * 75 + (k // 5) % 2 * 30, 280 + (k // 5) * 75, (k * 53) % 60 - 30) for k in range(15)))
put('sugar', shadow(400, 490, 270) + mound(400, 480, 250, 170, '#fff', None) + ''.join(g(f'<rect x="-9" y="-9" width="18" height="18" fill="#e9f3fb" stroke="#1f2440" stroke-width="2"/>', 280 + (k * 37) % 250, 380 + (k * 23) % 90 - (abs(280 + (k * 37) % 250 - 400)) * .3, 1, k * 23) for k in range(30)))

# ---------- perception, space, time ----------
put('ebbinghaus', ''.join(circ(*pt, 40, '#4aa3df') for pt in reg(400, 300, 200, 8)) + ''.join(circ(*pt, 40, '#4aa3df') for pt in []) + circ(400, 300, 100, '#f28c28'))
put('satellite', night() + path('M-100,700 A560,560 0 0 1 900,700', '#4aa3df', None, 'transform="translate(0 -40)"') + g(poly(reg(0, 0, 100, 12, 15), '#c9ced8') + ''.join(poly(reg(*reg(0, 0, 66, 12, 30 * k)[0:1][0], 20, 4, 45), '#2b3d8a') for k in range(0)) + ''.join(f'<rect x="{-70+20*i}" y="{-58+22*j}" width="14" height="16" fill="#2b3d8a" stroke="#1f2440" stroke-width="2"/>' for i in range(7) for j in range(6)) + thin(0, -100, 0, -160, '#fff6e0', 6) + circ(0, -166, 8, '#e8593b'), 400, 230, 1.1, 10))
put('space_station', night() + path('M-100,700 A560,560 0 0 1 900,700', '#4aa3df', None, 'transform="translate(0 -20)"') + rect(160, 270, 480, 36, '#c9ced8', 8) + rect(340, 250, 120, 76, '#e6e9ef', 14) + rect(200, 120, 80, 150, '#2b3d8a', 4) + rect(200, 310, 80, 150, '#2b3d8a', 4) + rect(520, 120, 80, 150, '#2b3d8a', 4) + rect(520, 310, 80, 150, '#2b3d8a', 4) + rect(380, 190, 40, 60, '#aab2bf', 6) + circ(400, 288, 14, '#7cc4ee'))
put('rocket', night() + g(path('M0,-210 C70,-150 70,40 50,150 L-50,150 C-70,40 -70,-150 0,-210Z', '#f4f4f4') + path('M0,-210 C30,-190 50,-170 56,-150 L-56,-150 C-50,-170 -30,-190 0,-210Z', '#e8593b') + circ(0, -60, 30, '#7cc4ee') + path('M-50,60 L-110,170 L-50,150Z', '#e8593b') + path('M50,60 L110,170 L50,150Z', '#e8593b') + path('M-40,150 Q0,330 40,150Z', '#f6c744') + path('M-20,150 Q0,250 20,150Z', '#f28c28'), 400, 270, 1.15))
put('space_100km', '<rect width="800" height="600" fill="#1f2440"/>' + '<rect y="250" width="800" height="150" fill="#2b3d8a"/><rect y="400" width="800" height="120" fill="#4aa3df"/>' + '<rect y="520" width="800" height="80" fill="#7cc4ee"/>' + stars(18) + f'<line x1="0" y1="250" x2="800" y2="250" stroke="#fff6e0" stroke-width="5" stroke-dasharray="14 10"/>' + text(400, 215, '100 km', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"') + path('M0,560 Q200,540 400,556 T800,550 L800,600 L0,600Z', '#7ab648'))
put('chandrayaan', night() + path('M-50,500 Q400,420 850,500 L850,600 L-50,600Z', '#b9b4a8') + ''.join(el(x, y, w, w * .3, '#8f8f98') for x, y, w in ((140, 540, 60), (640, 560, 80), (500, 520, 36))) + circ(640, 120, 50, '#4aa3df') + el(630, 108, 18, 12, '#7ab648') + g(rect(-60, -60, 120, 70, '#e6c27a', 6) + rect(-40, -80, 80, 24, '#c9ced8', 6) + thin(-60, 10, -100, 80, INK, 7) + thin(60, 10, 100, 80, INK, 7) + thin(-30, 10, -40, 80, INK, 6) + thin(30, 10, 40, 80, INK, 6) + ''.join(thin(x, 80, x + 24, 80, INK, 7) for x in (-114, -54, 28, 88)) + rect(-10, -125, 20, 40, '#aab2bf', 4), 330, 400, 1.2))
put('mars_orbiter', night() + circ(520, 360, 210, '#c9552e') + ''.join(el(x, y, w, w * .5, '#9a3a1a') for x, y, w in ((440, 300, 46), (580, 420, 56), (500, 460, 28))) + g(rect(-34, -26, 68, 52, '#e6c27a', 6) + rect(-126, -14, 80, 28, '#2b3d8a', 3) + rect(46, -14, 80, 28, '#2b3d8a', 3) + thin(0, -26, 0, -60, INK, 5) + circ(0, -64, 9, '#c9ced8'), 230, 160, 1, -20))
put('telescope', night() + g(path('M-60,-30 L-140,-52 L-140,52 L-60,30Z', '#c9ced8') + rect(-60, -30, 280, 60, '#2b3d8a', 8) + rect(210, -22, 50, 44, '#e8593b', 6) + circ(-140, 0, 46, '#7cc4ee'), 340, 240, 1, -30) + ''.join(thin(340 + a, 330, 340 + a * 1.9, 560, '#8f96a3', 14) for a in (-80, 0, 80)) + ''.join(poly(starpts(x, y, r, r * .4, 4), '#fff6e0') for x, y, r in ((120, 90, 18), (260, 60, 10), (80, 250, 12))))
# time
heart = lambda cx, cy, s: g(path('M0,70 C-110,-10 -90,-90 -30,-80 C-10,-76 0,-60 0,-50 C0,-60 10,-76 30,-80 C90,-90 110,-10 0,70Z', '#d9372b'), cx, cy, s)
put('heartbeat', heart(400, 290, 2.2) + ''.join(path(f'M{400+s*(240+i*34)},{210+i*0} q{s*14},{50} 0,{100}', 'none', 7, 'stroke="#1f2440"') for s in (-1, 1) for i in (0, 1)))
put('lungs', thin(400, 90, 400, 280, INK, 36) + thin(400, 90, 400, 280, '#aab2bf', 22) + thin(400, 280, 300, 340, INK, 24) + thin(400, 280, 500, 340, INK, 24) + path('M280,200 C200,220 150,380 170,480 C190,540 290,520 330,460 C360,400 340,260 280,200Z', '#f4a6b8') + path('M520,200 C600,220 650,380 630,480 C610,540 510,520 470,460 C440,400 460,260 520,200Z', '#f4a6b8') + thin(400, 280, 300, 340, '#aab2bf', 12) + thin(400, 280, 500, 340, '#aab2bf', 12))
put('ghati', path('M150,200 L190,540 Q400,590 610,540 L650,200Z', '#bfe3f5') + el(400, 200, 250, 36, '#8fcdea') + g(path('M-100,0 Q-100,70 0,70 Q100,70 100,0Z', '#e6a850') + el(0, 0, 100, 16, '#c98a30') + thin(60, 60, 70, 70, '#8a5a2a', 3), 400, 280, 1, 6) + ''.join(el(400 + dx, 240, w, 8, '#fff6e0') for dx, w in ((-160, 40), (170, 30))) + path('M0,0', 'none'))
day = f'<clipPath id="cl"><circle cx="400" cy="300" r="230"/></clipPath>'
put('earth_turn', night() + '<defs><clipPath id="cl"><circle cx="440" cy="300" r="210"/></clipPath></defs>' + circ(440, 300, 210, '#4aa3df') + el(380, 240, 60, 40, '#7ab648', -20) + el(520, 340, 50, 70, '#7ab648', 20) + el(420, 440, 50, 20, '#7ab648') + '<path d="M440,90 A210,210 0 0 1 440,510 Z" fill="#1f2440" opacity=".72"/>' + circ(440, 300, 210, 'none') + g(circ(0, 0, 44, '#ffd84a') + ''.join(thin(*reg(0, 0, 56, 12, 30 * k)[0], *reg(0, 0, 78, 12, 30 * k)[0], '#f2a516', 5) for k in range(12)), 90, 300, 1) + arrow(150, 300, 215, 300) + '<path class="o n" d="M610,150 A260,260 0 0 1 680,300" marker-end="url(#a)" style="stroke:#fff6e0"/>')
def phase(cx, cy, r, kind):
    b = circ(cx, cy, r, '#2b3d8a')
    if kind == 'full': return circ(cx, cy, r, '#fff1c9') + el(cx - r * .3, cy - r * .2, r * .2, r * .14, '#e6cf9a') + el(cx + r * .3, cy + r * .3, r * .24, r * .16, '#e6cf9a')
    if kind == 'half_r': return b + path(f'M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r}Z', '#fff1c9') + circ(cx, cy, r, 'none')
    if kind == 'half_l': return b + path(f'M{cx},{cy-r} A{r},{r} 0 0 0 {cx},{cy+r}Z', '#fff1c9') + circ(cx, cy, r, 'none')
    return b
put('moon_cycle', night() + ''.join(phase(100 + k * 150, 300, 62, kd) for k, kd in enumerate(('full', 'half_l', 'new', 'half_r', 'full'))) + arrow(100, 430, 700, 430))
put('sun_year', night() + g(circ(0, 0, 60, '#ffd84a') + ''.join(thin(*reg(0, 0, 74, 16, 22.5 * k)[0], *reg(0, 0, 96, 16, 22.5 * k)[0], '#f2a516', 6) for k in range(16)), 400, 300, 1) + '<ellipse cx="400" cy="300" rx="320" ry="220" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 9"/>' + ''.join(circ(x, y, 34, '#4aa3df') + el(x - 8, y - 6, 12, 9, '#7ab648') for x, y in ((400, 80), (720, 300), (400, 520), (80, 300))))
put('venus_dawn', '<defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3d8a"/><stop offset=".6" stop-color="#f4a6b8"/><stop offset="1" stop-color="#ffd84a"/></linearGradient></defs><rect width="800" height="600" fill="url(#dg)"/>' + circ(560, 470, 70, '#ffd84a') + ''.join(poly(starpts(280, 170, 90 - k * 0, 20, 4), '#fff') for k in range(1)) + circ(280, 170, 26, '#fff') + '<path d="M0,480 Q150,420 300,480 T620,470 T800,490 L800,600 L0,600Z" fill="#1f2440" stroke="#1f2440" stroke-width="4"/>' + ''.join(dot(x, y, 3, '#fff') for x, y in ((90, 80), (500, 60), (680, 140), (180, 280))))
put('eclipse', night() + ''.join(thin(*reg(400, 300, 150, 24, 15 * k)[0], *reg(400, 300, 230 + (k % 2) * 40, 24, 15 * k)[0], '#fff6e0', 5) for k in range(24)) + circ(400, 300, 160, '#fff6e0') + '<circle cx="400" cy="300" r="148" fill="#0e1126"/>')
put('comet', night() + '<polygon points="560,160 40,470 70,530 600,240" fill="#bfe3f5" opacity=".6"/><polygon points="565,175 220,420 250,470 590,235" fill="#fff6e0" opacity=".85"/>' + circ(585, 200, 42, '#fff6e0') + circ(585, 200, 26, '#bfe3f5'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

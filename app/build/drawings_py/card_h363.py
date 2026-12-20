"""Card-front pictures for Science L4 units (symmetry, landforms, crops, Earth layers, plant colours, plant cells,
photosynthesis, fruit ripening, seed dispersal, ambiguity, Moon phases).
python3 app/build/drawings_py/card_h363.py <out dir>   writes <slug>.svg; render with render_svg.js,
then put on cards with card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

D = {}
RED, BLUE, GREEN, YEL, ORG, PINK, SKY, STEEL, BROWN, DG, PUR, CRM = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#3f8a3a', '#8e5bb5', '#fff6e0'
def P(d, f='none', w=None, extra=''):
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def thick(pts, col, w=8):
    s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return (f'<polyline points="{s}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def rp(cx, cy, r, n, rot=-90): return [(cx + r * math.cos(math.radians(rot + 360 * k / n)), cy + r * math.sin(math.radians(rot + 360 * k / n))) for k in range(n)]
def sun(x, y, r=60):
    b = ''.join(thin(x + math.cos(a) * (r + 12), y + math.sin(a) * (r + 12), x + math.cos(a) * (r + 40), y + math.sin(a) * (r + 40), INK, 6) for a in [k * math.pi / 6 for k in range(12)])
    return b + circ(x, y, r, YEL)
def cloud(x, y, s=1, f='#fff'):
    return g(el(0, 0, 90, 38, f) + el(-60, 14, 50, 28, f) + el(60, 14, 50, 28, f) + el(0, -28, 52, 36, f), x, y, s)
def sky_bg(): return '<rect width="800" height="600" fill="#232a52"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%420}" r="{2+k%3}" fill="#fff6e0"/>' for k in range(26))
def crescent(x, y, r=45): return circ(x, y, r, '#fff1b8') + f'<circle cx="{x + r * .5}" cy="{y - r * .25}" r="{r * .85}" fill="#232a52"/>'
def ground(y=470, f='#8c6a3f'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}" stroke="{INK}" stroke-width="4"/>'
def leafs(cx, cy, rx, ry, rot, f=GREEN): return el(cx, cy, rx, ry, f, rot) + f'<line class="o" x1="{cx - rx * .8}" y1="{cy}" x2="{cx + rx * .8}" y2="{cy}" transform="rotate({rot} {cx} {cy})" style="stroke-width:2.5"/>'
def tree(x, y, s=1, f='#5fae4a'):
    return g(rect(-22, -150, 44, 150, BROWN, 6) + circ(0, -210, 90, f) + circ(-70, -160, 60, f) + circ(70, -160, 60, f) + circ(0, -280, 55, f), x, y, s)
def plant(x, y, s=1, f=GREEN):
    return g(thick([(0, 0), (0, -130)], '#5a9a3a', 8) + leafs(-45, -80, 50, 22, -30, f) + leafs(45, -110, 50, 22, 30, f) + leafs(-35, -150, 42, 18, -35, f) + leafs(0, -175, 22, 40, -90, f), x, y, s)
def bub(x, y, s='O2'): return circ(x, y, 26, '#dff3ff') + text(x, y + 8, s, 's')

# ---- shapes (symmetry)
D['tri_eq'] = poly([(400, 110), (620, 491), (180, 491)], '#f28c28')
D['square'] = poly([(250, 150), (550, 150), (550, 450), (250, 450)], BLUE)
D['pentagon'] = poly(rp(400, 320, 210, 5), '#7ab648')
D['tri_scalene'] = poly([(160, 470), (650, 470), (270, 140)], '#f4a6b8')
D['circle_lid'] = circ(400, 300, 220, STEEL) + circ(400, 300, 160, '#dfe3ea') + circ(400, 300, 38, '#8f8f98')
D['octagon'] = poly(rp(400, 300, 230, 8, -67.5), RED) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in rp(400, 300, 195, 8, -67.5))}" fill="none" stroke="#fff6e0" stroke-width="8"/>'
D['plus'] = poly([(330, 100), (470, 100), (470, 230), (600, 230), (600, 370), (470, 370), (470, 500), (330, 500), (330, 370), (200, 370), (200, 230), (330, 230)], '#e8593b')
def letter(ch, col): return f'<text x="400" y="470" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-weight="700" font-size="470" fill="{col}" stroke="{INK}" stroke-width="8" stroke-linejoin="round">{ch}</text>'
D['letter_h'] = letter('H', BLUE); D['letter_a'] = letter('A', ORG); D['letter_f'] = letter('F', GREEN); D['letter_s'] = letter('S', PUR)
D['periwinkle'] = ''.join(g(el(0, -90, 58, 90, '#c9a3e8'), 400, 300, 1, 72 * k) for k in range(5)) + ''.join(g(f'<line x1="0" y1="-25" x2="0" y2="-150" stroke="#8e5bb5" stroke-width="3"/>', 400, 300, 1, 72 * k) for k in range(5)) + circ(400, 300, 34, '#fff6e0') + circ(400, 300, 14, YEL)
D['star5'] = poly([(400 + (210 if k % 2 == 0 else 88) * math.cos(math.radians(-90 + 36 * k)), 310 + (210 if k % 2 == 0 else 88) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)], YEL)
def snow_arm(rot):
    pts = lambda l: l
    b = thick([(0, 0), (0, -215)], '#4aa3df', 10)
    for yy, ll in ((-100, 70), (-165, 50)):
        b += thick([(-ll * .7, yy - ll * .7), (0, yy), (ll * .7, yy - ll * .7)], '#4aa3df', 10)
    return g(b, 400, 300, 1, rot)
D['snowflake'] = ''.join(snow_arm(60 * k) for k in range(6)) + circ(400, 300, 22, '#dff3ff')

# ---- landforms, maps
D['thar'] = (f'<rect width="800" height="600" fill="#cfeaf7"/>' + sun(630, 130, 56) +
    P('M0,420 Q150,300 300,400 T520,380 T800,330 L800,600 L0,600Z', '#f1c46e') + P('M0,500 Q200,400 400,490 T800,450 L800,600 L0,600Z', '#e5ac4a') +
    P('M300,400 Q330,440 390,470', 'none', 3) + g(thick([(0, 0), (0, -60), (-25, -80)], '#6a8a3a', 7) + thick([(0, -40), (22, -62)], '#6a8a3a', 7), 120, 480, 1) +
    g(thick([(0, 0), (0, -60), (-25, -80)], '#6a8a3a', 7) + thick([(0, -40), (22, -62)], '#6a8a3a', 7), 560, 460, 1))
D['globe_grid'] = circ(400, 300, 230, SKY) + el(330, 220, 70, 40, GREEN, -30) + el(470, 340, 60, 90, GREEN, 20) + el(300, 400, 50, 30, GREEN, 10) + \
    ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="230" fill="none" stroke="{INK}" stroke-width="3"/>' for rx in (80, 160)) + \
    ''.join(f'<ellipse cx="400" cy="{300 + dy}" rx="{math.sqrt(230**2 - dy**2):.0f}" ry="14" fill="none" stroke="{INK}" stroke-width="3"/>' for dy in (-150, -75, 0, 75, 150)) + \
    thin(400, 70, 400, 530, INK, 3) + circ(400, 300, 230, 'none').replace('fill="none"', 'fill="none"') + g(P('M0,0 C-26,-34 -28,-70 0,-80 C28,-70 26,-34 0,0Z', RED) + circ(0, -52, 10, '#fff6e0'), 470, 280, 1)
D['mars_rock'] = ground(430, '#c4673f') + el(400, 400, 190, 110, '#8f8f98') + el(350, 360, 90, 50, '#aab0bb', -10) + ''.join(poly(rp(x, y, 40, 6, 0), '#bfe3f5') for x, y in ((250, 170), (400, 120), (550, 190)))

# ---- crops
def ear(x, y, s=1, col='#e6c35a', rot=0):
    b = ''.join(el(side * 14, -26 - 30 * k, 12, 22, col, side * 25) for k in range(5) for side in (-1, 1)) + el(0, -190, 12, 24, col)
    return g(b, x, y, s, rot)
D['rice'] = ground(500, '#7bb4d8') + ''.join(g(thick([(0, 0), (c * 20, -150), (c * 90, -220)], '#7ab648', 9), 400 + c * 30, 500) for c in (-3, -2, -1, 1, 2, 3)) + \
    g(thick([(0, 0), (0, -250), (60, -330), (95, -300)], '#5a9a3a', 7) + ''.join(el(58 + 12 * k, -330 + 10 * k, 8, 16, '#e6c35a', -30) for k in range(-3, 4)) + ''.join(el(14 + 12 * k, -250 - 28 * k + 60, 8, 15, '#e6c35a', -20) for k in range(0, 4)), 400, 500) + \
    '<path d="M60,540 Q120,520 180,540 T300,540" fill="none" stroke="#fff" stroke-width="5"/>'
D['wheat'] = ground(520, '#a9794a') + ''.join(g(thick([(0, 0), (0, -270)], '#c7a23c', 8) + ear(0, -250, 1.1), x, 520, 1, r) for x, r in ((400, 0), (270, -8), (530, 8)))
D['maize'] = ground(540, '#a9794a') + g(P('M-120,40 Q-150,-150 -20,-260 Q-30,-60 20,120Z', '#6aa43c') + P('M120,40 Q150,-150 20,-260 Q30,-60 -20,120Z', '#7ab648') + el(0, -20, 70, 190, '#f6c744') + ''.join(thin(-60, y, 60, y, '#c79a1a', 3) for y in range(-150, 130, 36)) + ''.join(thin(x, -190, x * 1.05, 150, '#c79a1a', 3) for x in (-36, 0, 36)), 400, 330, 1)
D['sugarcane'] = ground(530, '#a9794a') + ''.join(thick([(x, 530), (x + d, 140)], '#8e5bb5', 26) + ''.join(thin(x + d * (1 - t) - 15 + d * 0, 530 - 390 * t, x + d * t * 0 + 15 + d * (t * 0), 530 - 390 * t, INK, 4) for t in (.2, .4, .6, .8)) for x, d in ((330, -20), (410, 0), (490, 20))) + \
    ''.join(el(400 + dx, 120, 120, 18, GREEN, ang) for dx, ang in ((-90, -35), (90, 35), (0, -90)))
D['cotton'] = (ground(530, '#6b4a3a') + thick([(400, 530), (400, 160)], '#5a9a3a', 12) + thick([(400, 400), (290, 330)], '#5a9a3a', 10) + thick([(400, 330), (520, 260)], '#5a9a3a', 10) + leafs(250, 360, 60, 26, -25) + leafs(560, 290, 60, 26, 25) + leafs(340, 480, 60, 24, 20) + leafs(470, 460, 60, 24, -20) + ''.join(g(P('M-34,10 L-24,62 L24,62 L34,10 Q0,40 -34,10Z', '#7a5a3a') + circ(-16, -4, 26, '#fff') + circ(16, -4, 26, '#fff') + circ(0, -24, 28, '#fff'), x, y, 1) for x, y in ((400, 190), (290, 330), (520, 260))))
D['ragi'] = ground(530, '#a9794a') + thick([(400, 530), (400, 230)], '#5a9a3a', 10) + leafs(300, 440, 100, 20, -25) + leafs(500, 400, 100, 20, 25) + \
    ''.join(thick([(400, 230), (400 + 70 * math.sin(a), 130 - 40 * math.cos(a) + 30)], '#a0643a', 18) for a in (-1.0, -.5, 0, .5, 1.0))
D['bajra'] = ground(530, '#e5ac4a') + thick([(400, 530), (400, 220)], '#5a9a3a', 10) + leafs(300, 440, 100, 20, -25) + leafs(500, 400, 100, 20, 25) + \
    el(400, 140, 42, 110, '#9a8a6a') + ''.join(circ(400 + dx, 90 + 28 * k, 8, '#7a6a4a') for k in range(6) for dx in (-18, 0, 18)) 
def legume(pod, pod2, roots=False, bigpod=False):
    b = ground(520 if not roots else 400, '#8c6a3f')
    if roots:
        b += thick([(400, 400), (320, 480), (260, 560)], '#c8a070', 6) + thick([(400, 400), (480, 480), (540, 560)], '#c8a070', 6) + thick([(400, 400), (400, 490), (400, 570)], '#c8a070', 6)
        b += ''.join(circ(x, y, 17, '#f4d9a8') for x, y in ((290, 520), (350, 470), (450, 500), (510, 520), (400, 540)))
        b += ''.join(circ(x, y, 7, PINK) for x, y in ((330, 450), (470, 450), (380, 450)))
        base = 400
    else: base = 520
    b += thick([(400, base), (400, base - 270)], '#5a9a3a', 9) + thick([(400, base - 140), (300, base - 190)], '#5a9a3a', 8) + thick([(400, base - 190), (500, base - 240)], '#5a9a3a', 8)
    for x, y in ((290, base - 195), (510, base - 245), (400, base - 290)):
        b += leafs(x - 25, y, 34, 18, -20) + leafs(x + 25, y, 34, 18, 20) + leafs(x, y - 24, 30, 16, -90)
    if not roots:
        for x, y, r in ((372, base - 170, 15), (430, base - 190, -15), (400, base - 100, 8)):
            b += thin(400, y - 20, x, y - 24, '#5a9a3a', 4) + (g(el(0, 0, 14, 48, pod), x, y, 1, r) if not bigpod else g(el(0, 0, 26, 34, pod2) + circ(0, 0, 8, pod), x, y, 1, r))
    return b
D['groundnut'] = legume('#d9b27a', '', True)
D['moong'] = legume('#7ab648', '#7ab648')
D['urad'] = legume('#3a3a44', '#3a3a44')
D['chana'] = legume('#8fc04a', '#a8d060', False, True)
D['fallow'] = f'<rect width="800" height="600" fill="#cfeaf7"/>' + cloud(560, 120, 1) + ''.join(thin(500 + 30 * k, 190, 490 + 30 * k, 230, BLUE, 6) for k in range(5)) + \
    P('M0,330 L800,330 L800,600 L0,600Z', '#a9794a') + ''.join(P(f'M{-100 + 160 * k},600 L{80 + 80 * k},330 L{110 + 80 * k},330 L{50 + 160 * k},600Z', '#8c6a3f') for k in range(0, 8)) + \
    ''.join(g(leafs(-12, -12, 14, 8, -30) + leafs(12, -12, 14, 8, 30) + thick([(0, 0), (0, -22)], '#5a9a3a', 4), x, y, 1.4) for x, y in ((180, 410), (470, 390), (650, 450), (300, 520)))

# ---- Earth layers
def layers(hl):
    cols = ['#8f6a3a', '#f28c28', '#f6c744', '#e8593b']
    grey = '#e6e3dc'
    c = lambda i: cols[i] if i == hl else grey
    b = circ(400, 300, 250, c(0)) + circ(400, 300, 226, c(1)) + circ(400, 300, 150, c(2)) + circ(400, 300, 70, c(3))
    return b
D['earth_crust'] = layers(0); D['earth_mantle'] = layers(1); D['earth_outer'] = layers(2); D['earth_inner'] = layers(3)

# ---- colours
D['palak'] = leafs(400, 300, 230, 150, -35, '#3f8a3a') + thick([(230, 400), (140, 470)], '#5a9a3a', 12) + ''.join(thin(400 + 110 * math.cos(math.radians(-35)) * 0, 300, 0, 0, INK, 0) for _ in [0])
D['carrot'] = P('M300,200 Q400,150 500,200 L420,520 Q400,550 380,520Z', ORG) + ''.join(thin(330 + 20 * k, 260 + 60 * k, 380 + 10 * k, 262 + 60 * k, INK, 3) for k in range(3)) + ''.join(el(400 + dx, 110, 22, 70, '#5fae4a', a) for dx, a in ((-50, -25), (0, 0), (50, 25)))
D['tomato'] = circ(400, 330, 200, RED) + el(330, 250, 40, 22, '#ff9a8a', -35) + ''.join(el(400 + 70 * math.cos(math.radians(a)), 140 + 70 * math.sin(math.radians(a)), 70, 18, '#3f8a3a', a) for a in (0, 72, 144, 216, 288)) + thick([(400, 140), (400, 90)], '#3f8a3a', 12)
D['jamun'] = thick([(400, 60), (400, 170)], '#5a9a3a', 8) + ''.join(el(x, y, 62, 80, '#4b2a6b', r) + el(x - 20, y - 25, 14, 8, '#8e6bb0', -30) for x, y, r in ((300, 290, -15), (500, 290, 15), (400, 400, 0), (400, 230, 0))) + leafs(250, 150, 80, 28, -30) + leafs(560, 150, 80, 28, 30)
D['beetroot'] = ''.join(el(400 + dx, 120, 28, 100, '#3f8a3a', a) + thin(400 + dx, 40, 400 + dx * 0.7, 170, '#c0394b', 5) for dx, a in ((-80, -20), (0, 0), (80, 20))) + P('M400,230 C240,230 190,380 280,470 C330,520 370,560 400,580 C430,560 470,520 520,470 C610,380 560,230 400,230Z', '#a3174f') + ''.join(f'<path d="M{400 + dx},250 Q{400 + dx * 1.5},400 {400 + dx * .9},530" fill="none" stroke="#e58bb0" stroke-width="3"/>' for dx in (-70, 0, 70)) + thick([(400, 575), (400, 600)], '#a3174f', 8)
D['marigold'] = f'<path d="M80,170 Q400,520 720,170" fill="none" stroke="{INK}" stroke-width="5"/>' + ''.join(
    (lambda t: (lambda x, y: ''.join(el(x + 20 * math.cos(a), y + 20 * math.sin(a), 26, 14, ORG if k % 2 else YEL, math.degrees(a)) for a in [j * math.pi / 4 for j in range(8)]) + circ(x, y, 14, '#d9791b'))(80 + 640 * t, 170 + 2 * 0 + 4 * 0 + (1 - (2 * t - 1) ** 2) * 255 * 0.9 + 0))(k / 8.0) for k in range(9))
D['cabbage_purple'] = circ(400, 300, 230, '#7a2d86') + ''.join(f'<path d="M{400 + a},{300 - b} Q{400 + a * .4},{300} {400 + a},{300 + b}" fill="none" stroke="#d8a8e0" stroke-width="5"/>' for a, b in ((-150, 150), (-90, 190), (0, 215), (90, 190), (150, 150))) + f'<path d="M400,100 Q420,300 400,500" fill="none" stroke="#d8a8e0" stroke-width="6"/>'
D['bougainvillea'] = thick([(180, 520), (330, 330), (480, 250)], '#5a9a3a', 10) + leafs(280, 420, 60, 26, -50) + ''.join(g(P('M0,0 C-80,-40 -70,-130 0,-140 C70,-130 80,-40 0,0Z', '#e0338a') + thin(0, -10, 0, -100, '#f6b6d6', 3), 480, 250, 1, a) for a in (-70, 0, 70)) + circ(480, 215, 14, '#fff6e0')
D['amaranth'] = thick([(400, 560), (400, 160)], '#a02040', 12) + ''.join(leafs(400 + sx * 80, y, 80, 36, sx * ang, '#c0283f') for sx, y, ang in ((-1, 200, 30), (1, 250, -30), (-1, 330, 25), (1, 380, -25), (-1, 450, 20))) + leafs(400, 130, 36, 70, 90, '#6aa43c')
D['banana_raw'] = ''.join(g(P('M0,0 C60,20 120,140 90,300 C80,330 55,330 48,300 C55,180 20,80 -30,50 Q-20,10 0,0Z', '#8fc04a') + P('M-30,50 Q-20,10 0,0 L-16,-30 L-36,-22Z', '#6a8a3a'), x, y, 1, r) for x, y, r in ((320, 150, 0), (400, 130, 8), (480, 120, 16)))
D['brinjal'] = thick([(400, 150), (440, 100)], '#3f8a3a', 12) + P('M400,160 C300,160 230,300 260,420 C290,520 380,540 470,500 C560,450 560,200 400,160Z', '#4b1f6f') + el(350, 280, 20, 60, '#8e5bb5', 25) + P('M330,175 Q400,120 480,185 Q440,230 400,200 Q360,230 330,175Z', '#3f8a3a')
D['pomegranate_seeds'] = circ(400, 300, 230, '#c9402f') + circ(400, 300, 200, '#fff0d8') + ''.join(el(400 + r * math.cos(a), 300 + r * math.sin(a), 24, 32, '#d3173f', math.degrees(a) + 90) for r, n in ((150, 12), (80, 6)) for a in [j * 2 * math.pi / n for j in range(n)]) + circ(400, 300, 28, '#d3173f')
D['dragon'] = el(400, 330, 230, 190, '#e0338a', -10) + el(400, 330, 160, 130, '#fff6e0', -10) + ''.join(circ(400 + dx, 330 + dy, 5, INK) for dx in range(-110, 120, 36) for dy in range(-70, 90, 36)) + \
    ''.join(el(x, y, 20, 46, '#3f8a3a', a) for x, y, a in ((190, 270, -70), (210, 190, -40), (250, 140, -20), (590, 290, 70), (560, 200, 40)))
D['papaya'] = P('M400,100 C250,100 190,300 250,450 C300,560 500,560 550,450 C610,300 550,100 400,100Z', '#f28c28') + P('M400,170 C310,170 270,300 310,410 C340,480 460,480 490,410 C530,300 490,170 400,170Z', '#ff9a4a') + ''.join(circ(400 + dx, 330 + dy, 13, INK) for dx, dy in ((-40, -60), (30, -70), (-10, -20), (50, -10), (-50, 20), (10, 40), (-20, 80), (40, 70)))
D['hibiscus'] = ''.join(g(P('M0,0 C-90,-30 -100,-150 0,-170 C100,-150 90,-30 0,0Z', '#e8302f'), 400, 320, 1, a) for a in (0, 72, 144, 216, 288)) + circ(400, 320, 40, '#8a1520') + thick([(400, 320), (480, 190)], '#f6c744', 8) + ''.join(circ(480 + dx, 190 + dy, 9, '#f28c28') for dx, dy in ((-14, 4), (10, -12), (14, 14)))
D['curry_leaf'] = thick([(220, 540), (330, 380), (560, 130)], '#5a9a3a', 10) + ''.join(leafs(x, y, 70, 28, a, '#2e7a3a') for x, y, a in ((250, 440, 60), (370, 380, -60), (350, 290, 70), (460, 250, -60), (470, 160, 70), (560, 110, -50), (590, 220, 20), (300, 520, -50)))
D['kokum'] = ''.join(g(P('M0,0 C-70,0 -90,80 -40,110 C10,140 70,90 70,40 C70,10 40,0 0,0Z', '#5a1442') + P('M-30,25 C-45,60 -20,85 20,75', 'none', 3, 'stroke="#c98ab0"'), x, y, 1, a) for x, y, a in ((190, 380, -20), (330, 440, 15), (240, 270, 30))) + P('M470,170 L650,170 L630,500 Q630,530 600,530 L520,530 Q490,530 490,500Z', '#f4a6b8') + el(560, 170, 90, 16, '#ffd0e0') + thin(600, 80, 560, 330, INK, 8)
D['watermelon'] = P('M110,200 Q400,120 690,200 A290,290 0 0 1 110,200Z', '#e8302f') + P('M110,200 Q400,120 690,200 Q400,140 110,200Z', '#fff6e0') + P('M110,200 A290,290 0 0 0 690,200', 'none', 9, 'stroke="#2e7a3a"') + P('M130,215 A270,270 0 0 0 670,215', 'none', 5, 'stroke="#d5ecc0"') + ''.join(el(x, y, 8, 15, INK, a) for x, y, a in ((300, 260, 20), (400, 330, -10), (500, 260, -20), (350, 380, 10), (450, 400, -15), (250, 330, 25), (550, 340, -25)))
D['mango_leaf'] = thick([(180, 540), (300, 420)], '#8a3a2a', 10) + el(500, 260, 280, 100, '#c0453a', -40) + P('M290,430 Q500,260 710,90', 'none', 4) + ''.join(thin(430 + 40 * k, 330 - 40 * k, 470 + 40 * k, 290 - 45 * k, '#e08a6a', 3) for k in range(0, 3))
D['sunflower'] = ''.join(g(el(0, -140, 40, 70, YEL), 400, 300, 1, 22.5 * k) for k in range(16)) + circ(400, 300, 100, '#5a3a22') + ''.join(circ(400 + 55 * math.cos(a) * r, 300 + 55 * math.sin(a) * r, 6, '#8a5a30') for r in (.3, .9) for a in [j * math.pi / 4 for j in range(8)])

D['jasmine'] = sky_bg() + crescent(620, 110, 50) + ''.join(g(el(0, -60, 22, 50, '#fffbe8'), x, y, 1, 72 * k) for x, y in ((280, 340), (520, 400)) for k in range(5)) + circ(280, 340, 14, YEL) + circ(520, 400, 14, YEL) + thick([(150, 520), (280, 340), (520, 400), (650, 540)], '#3f8a3a', 8)

# ---- plant cells
def cell(hl):
    b = rect(130, 100, 540, 400, '#7a9a3a', 60) + rect(150, 120, 500, 360, '#e8f4c8', 46) + P('M225,300 C225,200 335,170 345,190 C420,200 460,300 400,390 C340,430 225,400 225,300Z', SKY) + circ(560, 210, 56, '#c9a3e0') + circ(572, 220, 18, '#8e5bb5')
    for x, y, r in ((550, 340, -20), (490, 430, 10), (600, 400, 25)): b += el(x, y, 46, 26, '#4fa83d', r) + thin(x - 28, y, x + 28, y, '#2e6a2a', 3)
    tg = {'wall': (140, 130), 'vac': (330, 290), 'chl': (550, 340), 'nuc': (560, 210)}[hl]
    start = {'wall': (30, 40), 'vac': (300, 560), 'chl': (700, 560), 'nuc': (700, 50)}[hl]
    v = (tg[0] - start[0], tg[1] - start[1]); n = math.hypot(*v)
    return b + arrow(start[0], start[1], tg[0] - v[0] / n * 8, tg[1] - v[1] / n * 8)
D['cell_wall'] = cell('wall'); D['cell_vac'] = cell('vac'); D['cell_chl'] = cell('chl'); D['cell_nuc'] = cell('nuc')
D['guard'] = ''.join(rect(x, y, w, h, '#c9e6a0', 40) for x, y, w, h in ((60, 70, 180, 200), (60, 330, 180, 200), (560, 70, 180, 200), (560, 330, 180, 200))) + \
    P('M400,110 C260,150 260,450 400,490 C340,420 340,180 400,110Z', '#4fa83d') + P('M400,110 C540,150 540,450 400,490 C460,420 460,180 400,110Z', '#4fa83d') + \
    ''.join(circ(x, y, 12, '#2e6a2a') for x, y in ((335, 260), (345, 340), (465, 260), (455, 340)))
D['xylem'] = rect(320, 40, 160, 520, SKY, 16) + ''.join(thin(320, y, 480, y, '#8a6a3a', 10) for y in range(100, 540, 70)) + ''.join(g(P('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', BLUE), x, y, 1) for x, y in ((380, 480), (430, 380), (370, 290), (430, 200), (390, 110))) + arrow(240, 460, 240, 150) + arrow(560, 460, 560, 150)
D['phloem'] = ''.join(rect(300, 40 + 140 * k, 120, 130, '#f4efb0', 14) + ''.join(thin(310 + 18 * j, 172 + 140 * k, 310 + 18 * j, 180 + 140 * k, INK, 3) for j in range(6)) for k in range(4) if k < 3) + \
    ''.join(circ(x, y, 9, '#f28c28') for x, y in ((340, 90), (380, 130), (350, 240), (390, 280), (340, 400), (380, 440))) + rect(440, 60, 60, 220, '#c9a3e0', 14) + circ(470, 120, 16, '#8e5bb5') + rect(440, 340, 60, 200, '#c9a3e0', 14) + circ(470, 420, 16, '#8e5bb5') + arrow(600, 150, 600, 460) + ''.join(thin(300, 172 + 140 * k, 420, 172 + 140 * k, INK, 3) for k in range(3))
D['cuticle'] = rect(60, 200, 680, 36, YEL, 6) + ''.join(rect(60 + 113 * k, 236, 112, 50, '#c9e6a0', 6) for k in range(6)) + \
    ''.join(el(100 + 113 * k, 350, 36, 56, '#4fa83d') for k in range(6)) + ''.join(circ(110 + 120 * k, 470, 38, '#9fd07a') for k in range(5)) + rect(60, 530, 680, 40, '#c9e6a0', 6) + arrow(400, 90, 400, 196)

# ---- photosynthesis and respiration
D['plant_sun'] = sun(150, 130, 62) + plant(450, 540, 1.5) + bub(640, 200) + bub(700, 300) + bub(600, 330) + ground(540)
D['plant_cloud'] = cloud(250, 140, 1.4, '#e6e8ee') + plant(480, 540, 1.1) + bub(640, 380) + ground(540)
D['tree_sun'] = sun(150, 120, 62) + tree(430, 540, 1.1) + ground(540)
D['tree_cloud'] = cloud(250, 120, 1.4, '#e6e8ee') + tree(430, 540, 1.1) + ground(540)
D['tree_rain'] = cloud(250, 100, 1.4, '#c9d3e6') + ''.join(thin(150 + 45 * k, 170, 140 + 45 * k, 210, BLUE, 7) for k in range(7)) + ''.join(thin(190 + 45 * k, 230, 180 + 45 * k, 270, BLUE, 7) for k in range(5)) + tree(520, 540, 1.1) + ground(540)
D['fish_night'] = sky_bg().replace('232a52', '232a52') + crescent(650, 110, 50) + P('M0,260 L800,260 L800,600 L0,600Z', '#2f6aa8') + \
    g(el(0, 0, 130, 70, ORG) + poly([(120, 0), (200, -60), (200, 60)], ORG) + circ(-80, -15, 10, '#fff6e0') + dot(-80, -15, 5) + P('M-20,-60 Q10,-110 50,-60', ORG), 380, 400, 1) + ''.join(circ(x, y, r, '#bfe3f5') for x, y, r in ((200, 360, 14), (170, 310, 10), (240, 300, 8)))
D['mushroom_log'] = ground(480, '#7a5a3a') + el(400, 440, 300, 62, '#8a5a30') + el(130, 440, 52, 62, '#c79a62') + el(130, 440, 28, 36, '#a97a42') + \
    g(P('M-22,0 L-16,-90 L16,-90 L22,0Z', '#fff6e0') + P('M-110,-90 C-110,-190 110,-190 110,-90Z', '#e8593b') + ''.join(circ(x, y, 12, '#fff6e0') for x, y in ((-50, -130), (20, -150), (60, -115), (-10, -105))), 440, 400, 1.1)
D['potato_sack'] = f'<rect width="800" height="600" fill="#2e2a3a"/>' + P('M220,200 C200,300 190,420 230,540 L570,540 C610,420 600,300 580,200 Q400,170 220,200Z', '#c9a46a') + P('M220,200 Q400,150 580,200 Q400,240 220,200Z', '#8f6f3c') + ''.join(thin(260 + 30 * k, 260, 260 + 30 * k, 520, '#a9854a', 3) for k in range(10)) + el(400, 190, 100, 34, '#a9794a') + el(350, 170, 40, 28, '#a9794a', -10) + circ(440, 170, 6, '#6a4a2a')
D['chana_packet'] = P('M240,100 L560,100 L580,520 L220,520Z', '#f4a6b8') + P('M240,100 L560,100 L556,150 L244,150Z', '#e0338a') + el(400, 340, 110, 120, '#fff6e0') + ''.join(el(x, y, 20, 17, '#c79a4a') + thin(x - 8, y - 2, x + 8, y - 6, INK, 3) for x, y in ((355, 290), (430, 300), (390, 350), (340, 380), (450, 380), (400, 410), (400, 260)))
D['amaranth_sun'] = sun(150, 130, 60) + leafs(450, 360, 190, 100, -20, '#c0283f') + thick([(260, 450), (180, 520)], '#a02040', 10) + thin(300, 400, 600, 300, '#e08a9a', 4)
D['marigold_petal'] = sun(150, 130, 60) + ''.join(g(el(0, -85, 36, 62, ORG if k % 2 else YEL), 460, 380, 1, 24 * k) for k in range(15)) + circ(460, 380, 50, '#d9791b')
D['mitochondrion'] = P('M180,300 C180,140 620,140 620,300 C620,460 180,460 180,300Z', '#f4a6b8') + P('M205,300 C205,175 595,175 595,300 C595,425 205,425 205,300Z', '#f9d0da') + ''.join(rect(x, 190 if k % 2 == 0 else 270, 34, 150, '#e9879f', 17) for k, x in enumerate(range(260, 560, 62)))

D['cyano'] = f'<rect width="800" height="600" fill="#8ccbe8"/>' + sun(640, 120, 52) + ''.join(circ(150 + 62 * k, 330 + 40 * math.sin(k * .8), 34, '#2fa88a') + dot(150 + 62 * k, 330 + 40 * math.sin(k * .8), 6, '#1f6a54') for k in range(9)) + \
    P('M0,500 Q100,470 200,500 T400,500 T600,500 T800,500 L800,600 L0,600Z', '#4aa3df', None)
D['bacterium_leaves'] = ground(470, '#6b4a2a') + ''.join(leafs(x, y, 80, 30, a, c) for x, y, a, c in ((200, 520, -10, '#a9794a'), (330, 540, 12, '#8a5a30'), (470, 520, -8, '#c9a46a'), (600, 540, 10, '#a9794a'), (260, 490, 20, '#8a5a30'), (540, 490, -20, '#c9a46a'))) + \
    circ(400, 230, 170, '#fff6e0') + circ(400, 230, 170, 'none') + ''.join(g(el(0, 0, 60, 28, '#4aa3df') + ''.join(thin(-60 + 20 * j, 22, -60 + 20 * j, 40, INK, 3) for j in range(0)), x, y, 1, a) for x, y, a in ((340, 200, -20), (450, 270, 25)))

# ---- fruits
def fl(x, y, a=0, s=1): return g(leafs(0, 0, 40, 16, 0, '#3f8a3a'), x, y, s, a)
D['banana'] = P('M200,200 C180,420 360,500 600,300 C640,260 700,200 690,140 C650,150 630,200 580,250 C470,360 330,380 240,180Z', '#f6d044') + P('M690,140 L720,100 L700,92 L670,130Z', '#8a6a1a') + P('M200,200 L190,160 L230,150 L245,185Z', '#6a4a1a') + P('M250,230 C330,400 470,370 580,270', 'none', 3, 'stroke="#c79a1a"')
D['mango'] = P('M200,300 C200,140 400,100 560,170 C680,230 640,420 500,480 C340,530 200,440 200,300Z', '#f2b53a') + el(360, 180, 100, 40, '#e8593b', -20) + el(520, 380, 140, 70, '#8fc04a', 35) + thick([(310, 150), (290, 100)], '#6a4a1a', 8) + fl(330, 120, -30)
D['papaya_whole'] = P('M400,100 C240,100 200,300 250,440 C300,560 500,560 550,440 C600,300 560,100 400,100Z', '#f2a53a') + P('M400,100 C320,100 290,200 300,300 C330,420 330,520 400,555 C330,540 250,500 250,440 C200,300 240,100 400,100Z', '#9ac04a') + thick([(400, 100), (400, 60)], '#6a4a1a', 12)
D['guava'] = circ(400, 320, 200, '#b9d76a') + el(320, 250, 60, 30, '#d9eb9a', -30) + ''.join(circ(400 + 70 * math.cos(a), 150 + 14 * math.sin(a), 5, '#3f6a2a') for a in [j * math.pi / 3 for j in range(6)]) + thick([(400, 130), (400, 90)], '#6a4a1a', 10) + fl(450, 110, 10)
D['apple'] = P('M400,170 C300,100 160,170 180,330 C200,470 320,560 400,520 C480,560 600,470 620,330 C640,170 500,100 400,170Z', '#d93a2a') + el(300, 250, 40, 70, '#ff8a7a', 20) + thick([(400, 170), (410, 90)], '#6a4a1a', 12) + fl(470, 120, -15)
D['sapota'] = el(400, 320, 210, 190, '#a9794a') + ''.join(circ(400 + dx, 320 + dy, 3, '#6a4a2a') for dx in range(-150, 160, 38) for dy in range(-110, 120, 38) if dx * dx + dy * dy < 22000) + thick([(400, 140), (400, 100)], '#3f8a3a', 10) + ''.join(el(400 + 40 * math.cos(a), 140, 40, 10, '#3f8a3a', math.degrees(a)) for a in (0, 1.2, 2.4, 3.6, 4.8))
D['jackfruit'] = el(400, 320, 260, 190, '#9ab64a', -20) + ''.join(P(f'M{400 + dx - 14},{320 + dy} L{400 + dx},{320 + dy - 24} L{400 + dx + 14},{320 + dy}Z', '#6a8a3a') for dx in range(-190, 200, 48) for dy in range(-100, 130, 50) if dx * dx / 190000 * 1 + dy * dy / 26000 < 1) + thick([(260, 200), (230, 160)], '#6a4a1a', 12)
D['avocado'] = P('M400,90 C320,90 300,200 250,300 C180,430 270,540 400,540 C530,540 620,430 550,300 C500,200 480,90 400,90Z', '#2e5a2a') + P('M400,170 C350,170 340,250 300,320 C260,400 320,480 400,480 C480,480 540,400 500,320 C460,250 450,170 400,170Z', '#d9eb7a') + circ(400, 380, 58, '#8a5a2a') + el(380, 360, 14, 20, '#c78f5a', -30)
D['pear'] = P('M400,90 C350,90 340,180 300,260 C220,340 200,470 300,530 C360,570 440,570 500,530 C600,470 580,340 500,260 C460,180 450,90 400,90Z', '#b9c84a') + el(340, 400, 30, 60, '#d9e07a', 20) + thick([(400, 100), (420, 40)], '#6a4a1a', 12) + fl(470, 60, 20)
D['grapes'] = ''.join(circ(x, y, 46, '#6a2d8e') + el(x - 14, y - 16, 12, 7, '#b88ad8', -30) for x, y in ((300, 200), (400, 200), (500, 200), (350, 290), (450, 290), (300, 330), (500, 330), (400, 380), (350, 470), (450, 470)) if True) + thick([(400, 160), (400, 90)], '#6a4a1a', 12) + fl(480, 100, -20, 1.5)
D['orange'] = circ(400, 320, 210, '#f28c28') + el(320, 240, 60, 28, '#ffb860', -35) + ''.join(circ(400 + dx, 320 + dy, 3, '#c9701a') for dx in range(-150, 160, 36) for dy in range(-150, 160, 36) if dx * dx + dy * dy < 30000) + fl(450, 120, -20, 1.6) + thick([(400, 115), (400, 130)], '#3f8a3a', 8)
D['mosambi'] = circ(400, 320, 210, '#d7e070') + el(320, 240, 60, 28, '#eef2a0', -35) + circ(400, 124, 22, '#b9c84a') + fl(460, 110, -20, 1.4)
D['lemon'] = P('M130,320 Q180,300 200,270 C260,150 540,150 600,270 Q620,300 670,320 Q620,340 600,370 C540,490 260,490 200,370 Q180,340 130,320Z', '#f6e050') + el(330, 250, 70, 24, '#fff2a0', -15) + fl(400, 200, 0, 0.0)
D['pineapple'] = el(400, 380, 140, 190, '#e8a838') + ''.join(f'<path d="M{260 + 30 * k},240 L{540 - 30 * (7 - k)},520" fill="none" stroke="#a96a1a" stroke-width="4"/>' for k in range(0)) + ''.join(poly([(400 + dx, 380 + dy - 14), (400 + dx + 14, 380 + dy), (400 + dx, 380 + dy + 14), (400 + dx - 14, 380 + dy)], '#c9801a') for dx in range(-90, 100, 40) for dy in range(-140, 160, 40) if (dx / 130) ** 2 + (dy / 175) ** 2 < 1) + \
    ''.join(g(el(0, -60, 18, 80, '#3f8a3a'), 400, 220, 1, a) for a in (-50, -25, 0, 25, 50))
D['strawberry'] = P('M400,540 C220,430 170,300 190,230 C220,150 340,160 400,190 C460,160 580,150 610,230 C630,300 580,430 400,540Z', '#e0313a') + ''.join(el(400 + dx, 300 + dy, 6, 10, YEL) for dx, dy in ((-90, -20), (-40, -50), (30, -45), (90, -15), (-100, 60), (-50, 30), (10, 20), (60, 40), (100, 80), (-40, 110), (30, 120), (-10, 190), (0, 70))) + ''.join(el(400 + 60 * math.cos(a), 200 + 24 * math.sin(a), 60, 16, '#3f8a3a', math.degrees(a)) for a in (0, 1, 2.1, 3.2, 4.3, 5.3)) + thick([(400, 200), (400, 130)], '#3f8a3a', 10)
D['watermelon_whole'] = el(400, 320, 270, 210, '#4a9a42', 0) + ''.join(f'<path d="M{400 + dx},{320 - 205 * math.sqrt(max(0, 1 - (dx / 268) ** 2))} Q{400 + dx * 1.15},320 {400 + dx},{320 + 205 * math.sqrt(max(0, 1 - (dx / 268) ** 2))}" fill="none" stroke="#1f5a2a" stroke-width="14"/>' for dx in (-190, -110, -30, 50, 130, 210))
D['cucumber'] = el(400, 310, 300, 90, '#3f8a3a', -20) + ''.join(circ(400 + dx, 310 - dx * 0.364 + dy, 4, '#bfe3a0') for dx in range(-220, 240, 55) for dy in (-30, 20)) + el(380, 270, 170, 14, '#7ac26a', -20)
D['pomegranate'] = circ(400, 340, 200, '#c9302f') + el(320, 260, 50, 24, '#ee7a6a', -35) + P('M340,160 L360,100 L385,150 L415,90 L440,150 L465,100 L470,160Z', '#a82020') + ''.join(thin(400, 160, 400 + 90 * math.cos(a), 160 + 60 * math.sin(a), '#8f1a1a', 3) for a in (0.5, 1.2, 1.9, 2.6))
D['lychee'] = circ(330, 340, 150, '#d3303a') + ''.join(poly(rp(330 + dx, 340 + dy, 13, 3, a), '#9a1a28') for dx, dy, a in ((-60, -80, -90), (20, -90, -90), (-100, 0, 0), (0, 0, 90), (80, -30, 0), (-60, 80, 90), (40, 90, 0), (100, 50, 90))) + circ(550, 400, 100, '#fff6e0') + circ(550, 400, 52, '#8a4a2a') + thick([(330, 190), (330, 150)], '#6a4a1a', 8)

# ---- seed dispersal and perception
D['burr'] = el(400, 320, 190, 160, '#a98a3a', 0) + ''.join(thick([(400 + 190 * math.cos(a) * .92, 320 + 160 * math.sin(a) * .92), (400 + 250 * math.cos(a), 320 + 215 * math.sin(a)), (400 + 250 * math.cos(a) + 20 * math.sin(a), 320 + 215 * math.sin(a) - 20 * math.cos(a))], '#6a4a1a', 5) for a in [j * math.pi / 8 for j in range(16)]) + el(400, 320, 170, 140, '#c9a64a')
D['duck'] = P('M0,420 Q100,400 200,420 T400,420 T600,420 T800,420 L800,600 L0,600Z', '#4aa3df') + g(el(0, 0, 170, 100, YEL) + P('M110,-20 Q160,-190 220,-120 L330,-120 L330,-90 L225,-70 Q180,10 110,20Z', YEL) + circ(210, -125, 8, INK) + el(40, 10, 80, 50, '#e6b020', 20) + poly([(310, -115), (390, -100), (320, -80)], ORG), 330, 340, 1)
D['umbrella'] = P('M120,330 C120,130 680,130 680,330 Q620,290 560,330 Q500,290 440,330 Q400,300 360,330 Q300,290 240,330 Q180,290 120,330Z', '#e0338a') + thin(400, 160, 400, 470, INK, 10) + P('M400,470 C400,540 330,540 330,490', 'none', 10) + ''.join(thin(400, 150, 400 + dx, 320, '#8a1a50', 3) for dx in (-260, -130, 130, 260))
D['binoculars'] = rect(180, 170, 150, 330, '#3a3f5c', 40) + rect(470, 170, 150, 330, '#3a3f5c', 40) + rect(320, 260, 160, 80, '#55597a', 12) + circ(255, 470, 52, '#8ac4e8') + circ(545, 470, 52, '#8ac4e8') + circ(255, 470, 30, '#bfe3f5') + circ(545, 470, 30, '#bfe3f5') + rect(205, 120, 100, 70, '#55597a', 14) + rect(495, 120, 100, 70, '#55597a', 14)
D['bank'] = '<rect width="400" height="600" fill="#cfeaf7"/><rect x="400" width="400" height="600" fill="#fff6e0"/>' + P('M0,380 Q150,330 400,400 L400,600 L0,600Z', '#7ab648') + P('M0,470 Q150,430 400,480 L400,600 L0,600Z', '#4aa3df') + thin(400, 0, 400, 600, INK, 6) + \
    poly([(430, 250), (600, 130), (770, 250)], '#c9ced8') + rect(450, 250, 300, 40, '#dfe3ea', 4) + ''.join(rect(470 + 60 * k, 290, 36, 190, '#fff', 4) for k in range(5)) + rect(430, 480, 340, 40, '#c9ced8', 4) + circ(600, 200, 28, YEL) + text(600, 212, '₹', 't')
D['glasses'] = ''.join(circ(x, 340, 90, '#bfe3f5') + circ(x, 340, 66, '#e6f5fc') for x in (230, 440)) + thick([(320, 330), (350, 310), (350, 310)], INK, 8) + thick([(140, 320), (90, 280)], INK, 8) + P('M590,200 L680,200 L670,500 Q668,520 650,520 L620,520 Q602,520 600,500Z', '#dff3ff') + P('M598,330 L672,330 L668,500 Q666,516 650,516 L620,516 Q604,516 602,500Z', '#8ac4e8')
D['chicken'] = (el(380, 370, 190, 140, '#f4efe0') + el(300, 380, 110, 70, '#d9d0b0', 30) + el(500, 200, 70, 70, '#f4efe0') + P('M470,140 Q480,70 510,100 Q530,60 550,110 Q570,90 560,150Z', '#e0313a') + poly([(560, 200), (630, 225), (560, 245)], ORG) + circ(520, 195, 10, INK) + P('M520,250 Q540,300 515,300 Q505,270 520,250Z', '#e0313a') + thick([(360, 500), (360, 560)], ORG, 8) + thick([(450, 500), (450, 560)], ORG, 8) + P('M200,300 Q150,230 120,260 Q150,340 210,380Z', '#c9b88a'))
D['plane'] = '<rect width="800" height="600" fill="#cfeaf7"/>' + cloud(150, 450, 1) + cloud(650, 140, 1) + g(el(0, 0, 250, 55, '#fff') + P('M-250,-10 L-290,-110 L-230,-110 L-170,-30Z', '#e8593b') + P('M-40,20 L-110,170 L-30,170 L90,20Z', '#c9ced8') + P('M-40,-30 L-110,-150 L-30,-150 L90,-30Z', '#c9ced8') + ''.join(circ(x, -5, 12, '#bfe3f5') for x in (80, 130, 180)) + P('M200,-30 Q250,-20 250,5 Q240,-5 200,-5Z', '#8ac4e8'), 400, 300, 1, -8)

# ---- Moon phases
def moon(age):
    r, cx, cy = 200, 400, 300
    b = '<rect x="80" y="30" width="640" height="540" rx="40" fill="#232a52"/>' + ''.join(f'<circle cx="{110 + (k * 197) % 580}" cy="{55 + (k * 131) % 490}" r="{2 + k % 2}" fill="#fff6e0"/>' for k in range(22) if (110 + (k * 197) % 580 - cx) ** 2 + (55 + (k * 131) % 490 - cy) ** 2 > (r + 25) ** 2)
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4a5280"/>'
    th = 2 * math.pi * age / 29.53
    waning = age > 14.8
    if age == 15: lit = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff1b8"/>'
    else:
        a = age if not waning else 29.53 - age
        k = math.cos(2 * math.pi * a / 29.53); rx = r * abs(k)
        sw = 0 if k > 0 else 1
        lit = f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{rx:.1f},{r} 0 0 {sw} {cx},{cy - r}Z" fill="#fff1b8"' + (f' transform="translate({2 * cx} 0) scale(-1 1)"' if waning else '') + '/>'
    b += lit
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#d9c58a" opacity=".55"/>' for x, y, rr in ((470, 220, 24), (500, 330, 16), (430, 400, 20), (440, 290, 12)) if not waning) if False else ''
    return b + f'<circle class="o n" cx="{cx}" cy="{cy}" r="{r}" style="stroke:#fff6e0;stroke-width:4"/>'
for a in list(range(1, 19)) + [20, 22, 24, 26, 27, 28]: D[f'moon{a}'] = moon(a)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(v))
    print(len(D))

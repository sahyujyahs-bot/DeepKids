"""Code-drawn diagrams for Science units: space-time dimensions L4, relativity L4, space L4, time L4.
python3 app/build/drawings_py/l45_h527.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, NIGHT = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#1d2347'
D, R, SP, TM = 'sci.space-time.dimensions.L4', 'sci.space-time.relativity.L4', 'sci.space-time.space.L4', 'sci.space-time.time.L4'
def put(uid, key, body, bg=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle', col=None):
    t = text(x, y, s, c, a)
    return t.replace('<text ', f'<text style="fill:{col};stroke:{NIGHT}" ', 1) if col else t
def title(s, col=None): return T(400, 52, s, 't', col=col)
def dbl(x1, y1, x2, y2): return arrow((x1 + x2) / 2, (y1 + y2) / 2, x1, y1) + arrow((x1 + x2) / 2, (y1 + y2) / 2, x2, y2)
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def stars(n=40, seed=1):
    return ''.join(f'<circle cx="{(k*173+seed*37)%790+5}" cy="{(k*97+seed*53)%590+5}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def table(y=440, f='#c99a5b'): return rect(-10, y, 820, 640 - y, f, 0)
def earth(cx, cy, r):
    return circ(cx, cy, r, BLUE) + path(f'M{cx-r*.5},{cy-r*.3} q{r*.3},-{r*.3} {r*.5},-{r*.05} q{r*.1},{r*.4} -{r*.3},{r*.5} q-{r*.3},-{r*.1} -{r*.2},-{r*.45}z', GREEN, 3) + path(f'M{cx+r*.2},{cy+r*.35} q{r*.3},-{r*.2} {r*.45},{r*.05} q-{r*.1},{r*.3} -{r*.4},{r*.25}z', GREEN, 3)
def sunball(x, y, r=30): return circ(x, y, r, '#ffd84a')
def clock(x, y, r, ang=None, ang2=None, face='#fff'):
    b = circ(x, y, r, face)
    for k in range(12):
        a = k * 30; x1, y1 = pol(x, y, r - 4, a); x2, y2 = pol(x, y, r - 11, a)
        b += thin(round(x1), round(y1), round(x2), round(y2), INK, 3)
    mx, my = pol(x, y, r * .72, ang if ang is not None else 60); b += thin(x, y, round(mx), round(my), INK, 5)
    hx, hy = pol(x, y, r * .5, ang2 if ang2 is not None else 300); b += thin(x, y, round(hx), round(hy), INK, 6)
    return b + dot(x, y, 5, RED)
def cubef(x, y, s, d=.4, col=INK, w=4, hl=None, fills=False):
    """cube frame; front square top-left (x,y) size s; back square shifted right and up by d*s"""
    o = d * s
    f = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    b_ = [(px + o, py - o) for px, py in f]
    b = ''
    if fills: b += poly(b_, '#e9f3fb') 
    for i in range(4): b += thin(f[i][0], f[i][1], b_[i][0], b_[i][1], col, w)
    for i in range(4): b += thin(*b_[i], *b_[(i + 1) % 4], col, w)
    for i in range(4): b += thin(*f[i], *f[(i + 1) % 4], col, w)
    return b, f + b_
def vdots(vs, r=7, f=RED): return ''.join(dot(round(a), round(b), r, f) for a, b in vs)
def solidcube(x, y, s, d=.4, fr='#e0c28a', top='#f0d9a8', side='#c9a766'):
    o = d * s
    return poly([(x, y), (x + o, y - o), (x + s + o, y - o), (x + s, y)], top) + poly([(x + s, y), (x + s + o, y - o), (x + s + o, y + s - o), (x + s, y + s)], side) + rect(x, y, s, s, fr, 0)
def ball(x, y, r, f=ORG): return circ(x, y, r, f) + f'<path d="M{x-r*.6},{y-r*.3} q{r*.3},-{r*.4} {r*.7},-{r*.5}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'

# ================= DIMENSIONS =================
# term.0 train / ship / plane
b = title('How many numbers to say where?')
b += rect(0, 300, 270, 8, STEEL, 0) + ''.join(thin(x, 300, x, 316, INK, 5) for x in range(10, 270, 40))
b += rect(40, 238, 120, 56, RED) + rect(160, 258, 60, 36, ORG) + circ(70, 304, 12, INK) + circ(130, 304, 12, INK) + circ(190, 304, 12, INK)
b += rect(54, 250, 28, 22, SKY, 3) + rect(94, 250, 28, 22, SKY, 3)
b += arrow(60, 360, 220, 360) + T(135, 410, '1 number', 's') + T(135, 450, '1 dimension', 's')
b += rect(280, 330, 250, 8, '#7cc4ee', 0) + rect(280, 338, 250, 110, '#7cc4ee', 0, 'opacity=".5"')
for x in range(300, 520, 40): b += thin(x, 360, x + 20, 360, '#fff', 4) + thin(x + 10, 390, x + 30, 390, '#fff', 4)
b += poly([(340, 320), (480, 320), (460, 350), (360, 350)], RED) + rect(390, 270, 40, 50, '#fff') + thin(410, 215, 410, 270, INK, 5) + poly([(410, 215), (445, 235), (410, 255)], YEL)
b += arrow(310, 480, 390, 480) + arrow(310, 480, 310, 410)
b += T(405, 520, '2 numbers', 's') + T(405, 556, '2 dimensions', 's')
b += poly([(640, 168), (700, 100), (725, 100), (700, 168)], STEEL) + poly([(735, 150), (765, 100), (782, 100), (772, 150)], STEEL) + el(700, 170, 82, 24, '#fff') + poly([(630, 168), (670, 168), (655, 190)], STEEL) + ''.join(circ(660 + k * 28, 166, 6, SKY) for k in range(4))
b += arrow(700, 225, 700, 290) + arrow(700, 225, 770, 225) + arrow(700, 225, 660, 262)
b += T(700, 335, '3 numbers', 's') + T(700, 371, '3 dimensions', 's')
put(D, 'term.0', b)

# term.1 room corner, three arrows
b = poly([(120, 120), (380, 200), (380, 470), (120, 540)], '#f6e7c1') + poly([(380, 200), (700, 110), (700, 440), (380, 470)], '#efd9a6') + poly([(120, 540), (380, 470), (700, 440), (500, 580), (200, 600)], '#c99a5b')
b += thin(380, 200, 380, 470, INK, 4)
ox, oy = 400, 380
b += dot(ox, oy, 9, RED) + arrow(ox, oy, 560, 350) + arrow(ox, oy, 240, 420) + arrow(ox, oy, 400, 190)
b += T(600, 345, 'forward', 's') + T(210, 470, 'left', 's') + T(450, 205, 'up', 's')
b += title('Three directions from one point')
put(D, 'term.1', b)

# term.2 right angle
b = rect(90, 90, 620, 440, '#fff', 4) + ''.join(thin(90, y, 710, y, '#cfe3f2', 2) for y in range(130, 530, 40))
b += thin(130, 90, 130, 530, '#e8938b', 3)
b += arrow(150, 470, 650, 470) + arrow(150, 470, 150, 130)
b += f'<path d="M150,430 L190,430 L190,470" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>' + T(400, 515, 'right angle', 't') 
put(D, 'term.2', b)

# term.3 point
b = rect(100, 90, 600, 420, '#fff', 6) + dot(400, 300, 12, RED)
b += circ(640, 440, 44, '#fff6e0') + dot(640, 440, 12, RED) + thin(672, 472, 700, 500, INK, 6)
b += T(400, 420, 'point, no size', 't')
put(D, 'term.3', b)

# term.4 string A-B
b = table(430) + dashed([(180, 290), (620, 290)], 'none', 1)
b += thin(180, 300, 620, 300, '#c0392b', 7) + circ(180, 300, 14, INK) + circ(620, 300, 14, INK)
b += T(180, 270, 'A', 't') + T(620, 270, 'B', 't') + T(400, 345, 'line, one dimension', 't') + T(400, 385, 'only length', 's')
put(D, 'term.4', b)

# term.5 sheet above table
b = table(430) + poly([(200, 420), (600, 420), (700, 470), (300, 470)], '#d9c3a0') 
b += poly([(220, 300), (580, 300), (660, 380), (300, 380)], '#fff') + ''.join(thin(220 + k * 20, 300 + k * 20, 580 + k * 20 - 0, 300 + k * 20, '#cfe3f2', 2) for k in range(0))
b += arrow(300, 395, 650, 395).replace('y1="395"', 'y1="395"') + arrow(240, 290, 330, 380) if False else ''
b += dbl(310, 340, 560, 340) + T(435, 330, 'length', 's') + dbl(235, 310, 285, 370) + T(215, 330, 'width', 's', 'end')
b += T(400, 520, 'surface, two dimensions', 't') + T(400, 556, 'flat, no thickness to speak of', 's')
b = b.replace(T(400, 556, 'flat, no thickness to speak of', 's'), '')
put(D, 'term.5', b)

# term.6 cube and ball
b = table(380)
b += solidcube(150, 250, 150, .35) + ball(560, 305, 75, '#4aa3df')
b += dbl(150, 420, 300, 420) + T(225, 455, 'length', 's') + dbl(120, 250, 120, 400) + T(105, 335, 'height', 's', 'end') + dbl(310, 255, 370, 200) + T(400, 190, 'width', 's')
b += T(400, 540, 'solids: real things you can hold', 't') + title('A cube and a ball')
put(D, 'term.6', b)

# term.7 pencil + ruler
b = table(250, '#c99a5b')
b += rect(80, 330, 640, 60, '#f6e7a1', 4) + ''.join(thin(100 + k * 20, 330, 100 + k * 20, 345 + (8 if k % 5 == 0 else 0), INK, 2) for k in range(0, 31))
b += poly([(120, 150), (640, 150), (700, 180), (640, 210), (120, 210)], '#f6c744') + poly([(640, 150), (700, 180), (640, 210)], '#f1d3a5') + poly([(680, 170), (700, 180), (680, 190)], INK) + rect(90, 150, 40, 60, PINK, 6)
b += dbl(110, 250, 700, 250) + T(400, 240, 'length', 't') if False else ''
b = table(300) + poly([(130, 200), (610, 200), (690, 230), (610, 260), (130, 260)], YEL) + poly([(610, 200), (690, 230), (610, 260)], '#f1d3a5') + poly([(670, 222), (690, 230), (670, 238)], INK) + rect(100, 200, 40, 60, PINK, 6)
b += rect(90, 400, 620, 60, '#f6e7a1', 4) + ''.join(thin(110 + k * 20, 400, 110 + k * 20, 417 + (10 if k % 5 == 0 else 0), INK, 2) for k in range(0, 30))
b += dbl(100, 335, 690, 335) + T(400, 372, 'length', 't')
put(D, 'term.7', b)

# term.8 page width
b = table(300)
b += poly([(250, 80), (550, 80), (590, 330), (210, 330)], '#fff') if False else ''
b = table(250) + rect(220, 100, 360, 260, '#fff', 4) + ''.join(thin(220, y, 580, y, '#cfe3f2', 2) for y in range(140, 360, 30)) + thin(260, 100, 260, 360, '#e8938b', 3)
b += rect(190, 400, 420, 60, '#f6e7a1', 4) + ''.join(thin(220 + k * 20, 400, 220 + k * 20, 417 + (10 if k % 5 == 0 else 0), INK, 2) for k in range(0, 19))
b += dbl(220, 385, 580, 385) + T(400, 500, 'width', 't') + T(400, 540, 'across the short side', 's')
put(D, 'term.8', b)

# term.10 cube vertices
cu, vs = cubef(250, 250, 200, .45, INK, 5)
b = title('A cube has 8 corners') + cu + vdots(vs, 11)
b += T(630, 130, 'corner (vertex)', 's') + arrow(640, 142, 560, 190)
put(D, 'term.10', b)
# term.11 one edge bold
cu, vs = cubef(250, 230, 200, .45, '#8a8fa8', 3)
b = title('A cube has 12 edges') + cu + thin(250, 430, 450, 430, RED, 12) 
b += arrow(300, 520, 330, 442) + T(300, 555, 'edge', 't')
put(D, 'term.11', b)

# term.13 square tile
b = rect(250, 110, 300, 300, '#6fb7c8', 4)
for (x, y, dx, dy) in ((250, 110, 1, 1), (550, 110, -1, 1), (550, 410, -1, -1), (250, 410, 1, -1)):
    b += f'<path d="M{x+dx*34},{y} L{x+dx*34},{y+dy*34} L{x},{y+dy*34}" fill="none" stroke="#fff" stroke-width="5"/>'
for (mx, my, hor) in ((400, 110, 1), (400, 410, 1), (250, 260, 0), (550, 260, 0)):
    b += thin(mx, my - 12, mx, my + 12, '#fff', 6) if hor else thin(mx - 12, my, mx + 12, my, '#fff', 6)
b += T(400, 480, '4 equal sides', 't') + T(400, 528, '4 right angles', 't')
put(D, 'term.13', b)

# term.14 cube faces/edges/corners
cu, vs = cubef(110, 270, 170, .45, INK, 5)
b = title('A cube') + poly([(110, 270), (187, 193), (357, 193), (280, 270)], '#cfe6f7') + poly([(280, 270), (357, 193), (357, 363), (280, 440)], '#9ec9e8') + rect(110, 270, 170, 170, '#e4f1fa', 0) + cu
b += T(195, 355, 'face', 's')
b += solidcube(480, 300, 90, .4, '#fff', '#eee', '#ddd') + ''.join(circ(480 + 25 + 40 * (k % 2), 325 + 40 * (k // 2) if False else 0, 0, 'none') for k in range(0))
b += circ(505, 325, 6, INK) + circ(545, 365, 6, INK) + circ(525, 345, 6, INK) + T(520, 475, 'die', 's')
b += solidcube(650, 340, 50, .4, '#fffdf5', '#f4efe0', '#e3dcc8') + T(675, 475, 'sugar cube', 's')
b += T(400, 520, '6 faces, 12 edges, 8 corners', 't')
put(D, 'term.14', b)

# term.15 small cube inside big cube (tesseract shadow)
c2, v2 = cubef(190, 190, 280, .35, INK, 5)
c1, v1 = cubef(300, 280, 100, .35, '#c26a00', 5)
b = title('Shadow of a tesseract') + c2 + ''.join(thin(*v1[i], *v2[i], RED, 4) for i in range(8)) + c1 + vdots(v2 + v1, 7, YEL).replace(f'fill="{YEL}"', f'fill="{YEL}" stroke="{INK}" stroke-width="2"')
b += T(400, 560, 'each corner joined to its matching corner', 's')
put(D, 'term.15', b)

# term.16 square, cube, cube in cube
b = title('Shapes in more dimensions')
b += rect(60, 200, 150, 150, '#cfe6f7', 0)
c, _ = cubef(300, 220, 120, .4, INK, 5); b += c
c2, v2 = cubef(520, 210, 170, .35, INK, 4); c1, v1 = cubef(575, 255, 70, .35, '#c26a00', 4)
b += c2 + ''.join(thin(*v1[i], *v2[i], RED, 3) for i in range(8)) + c1
b += T(135, 410, '2 dimensions', 's') + T(375, 410, '3 dimensions', 's') + T(640, 410, '4 dimensions', 's')
b += path('M60,450 L60,475 L710,475 L710,450', 'none', 4) + T(385, 520, 'polytopes', 't')
put(D, 'term.16', b)

# term.17 kolam
b = table(480, '#d9c3a0') if False else ''
b = rect(0, 0, 800, 600, '#c9b08a', 0)
for gx in range(-3, 4):
    for gy in range(-2, 3):
        b += dot(400 + gx * 70, 300 + gy * 70, 4, '#fff')
b += f'<circle cx="400" cy="300" r="150" fill="none" stroke="#fff" stroke-width="10"/>' + dot(400, 300, 9, '#fff')
b += thin(400, 300, 550, 300, INK, 4) + T(400, 530, 'every point on the ring is the same', 't') + T(400, 570, 'distance from the centre', 't')
put(D, 'term.17', b)

# term.18 cricket ball radius
b = title('A sphere')
b += circ(400, 310, 200, RED) + path('M270,170 Q330,310 270,450', 'none', 3, '#fff', 'stroke-dasharray="10 8"') + path('M530,170 Q470,310 530,450', 'none', 3, '#fff', 'stroke-dasharray="10 8"')
for a in (20, 100, 160, 230, 300):
    x, y = pol(400, 310, 200, a); b += thin(400, 310, round(x), round(y), '#fff', 4)
b += dot(400, 310, 11, INK) + T(400, 560, 'equal distance from the centre', 't')
put(D, 'term.18', b)

# term.19 nested circles
b = title('Slices of a hypersphere')
b += circ(400, 300, 235, '#e6eef8').replace('class="o"', 'class="o" stroke-dasharray="10 8" opacity=".6"')
for r, f in ((185, '#d9dde6'), (140, '#c5ccd9'), (95, '#aeb7c9'), (50, '#98a3bb')): b += circ(400, 300, r, f)
b += dot(400, 310, 9, INK) + T(400, 575, 'slices of a hypersphere are spheres', 't') if False else dot(400, 300, 9, INK) + T(400, 580, 'each slice is a sphere', 't')
put(D, 'term.19', b)

# term.20 bullock cart wheel
b = circ(400, 300, 230, '#8b5a2b') + circ(400, 300, 200, CREAM)
for a in range(0, 360, 30):
    x, y = pol(400, 300, 205, a); b += thin(400, 300, round(x), round(y), '#6b4a2b', 11)
b += circ(400, 300, 40, '#6b4a2b') + dot(400, 300, 16, RED) + T(400, 590, 'centre', 't') + arrow(400, 570, 400, 500) if False else circ(400, 300, 230, '#8b5a2b') + circ(400, 300, 200, CREAM)
for a in range(0, 360, 30):
    x, y = pol(400, 300, 205, a); b += thin(400, 300, round(x), round(y), '#6b4a2b', 11)
b += circ(400, 300, 40, '#6b4a2b') + dot(400, 300, 16, RED) + T(690, 300, 'centre', 't', 'start') if False else ''
b = circ(340, 300, 230, '#8b5a2b') + circ(340, 300, 200, CREAM)
for a in range(0, 360, 30):
    x, y = pol(340, 300, 205, a); b += thin(340, 300, round(x), round(y), '#6b4a2b', 11)
b += circ(340, 300, 40, '#6b4a2b') + dot(340, 300, 16, RED) + T(680, 270, 'centre', 't') + arrow(630, 285, 360, 300)
put(D, 'term.20', b)

# term.21 laddu halves
b = table(430, '#d9c3a0')
b += circ(230, 320, 110, '#f2a516') + ''.join(dot(180 + (k * 37) % 100, 270 + (k * 53) % 120, 3, '#d98b0a') for k in range(18))
b += circ(520, 320, 110, '#f2a516')
b += el(520, 320, 40, 105, '#fbd45e', 0) if False else path('M520,210 A40,110 0 0 0 520,430 A40,110 0 0 0 520,210z', '#ffe08a')
b += ''.join(dot(500 + (k * 29) % 36, 250 + (k * 47) % 140, 3, '#e0a030') for k in range(14))
b += poly([(640, 140), (700, 100), (720, 130), (660, 170)], STEEL) + thin(700, 110, 750, 60, BROWN, 14) if False else ''
b += poly([(650, 230), (770, 200), (790, 215), (690, 270)], STEEL) + rect(740, 130, 40, 90, BROWN, 6).replace('<rect', '<rect transform="rotate(20 760 175)"')
b += T(230, 480, 'half', 's') + T(520, 480, 'cut face: a slice', 't') if False else T(520, 485, 'slice', 't')
b += title('Cutting a laddu')
put(D, 'term.21', b)

# term.22 cube shadow
b = rect(560, 60, 260, 460, '#ddd0b8', 4) + table(520, '#c99a5b')
b += poly([(610, 240), (770, 240), (770, 400), (610, 400)], '#4a4660') .replace('class="o"', 'class="o" opacity=".55"')
b += solidcube(300, 260, 120, .35)
b += poly([(70, 330), (170, 290), (170, 380)], '#555') + rect(40, 320, 40, 50, STEEL, 4) if False else rect(40, 290, 90, 70, STEEL, 8) + poly([(130, 290), (170, 265), (170, 385), (130, 360)], YEL)
for dy in (-45, 0, 45): b += arrow(180, 325 + dy, 285, 325 + dy * .6)
b += T(690, 450, 'shadow', 't') + title('A shadow is flat')
put(D, 'term.22', b)

# term.25 flatland
b = title('Flatland')
b += poly([(80, 400), (720, 400), (780, 470), (20, 470)], '#fff') + poly([(80, 400), (720, 400), (780, 470), (20, 470)], 'none')
b += poly([(150, 425), (190, 425), (170, 455)], RED) + rect(300, 425, 40, 30, GREEN, 3) + el(560, 440, 28, 14, BLUE)
b += circ(400, 250, 70, ORG).replace('class="o"', 'class="o" opacity=".55"')
b += path('M330,250 A70,70 0 0 1 470,250', 'none', 4) 
b += el(400, 435, 14, 6, ORG) 
b += arrow(400, 130, 400, 170) + T(400, 100, 'ball passing through', 's') + T(400, 545, 'the flat world sees only a circle that grows', 's')
put(D, 'term.25', b)

# term.30 clock and arrow
b = clock(300, 300, 170, 80, 300) + arrow(520, 300, 700, 300) + T(610, 270, 'time', 't') 
put(D, 'term.30', b)

# term.31 box of space with three arrows
cu, vs = cubef(220, 250, 260, .4, '#8a8fa8', 4)
b = cu
ox, oy = 220, 510
b += dot(ox, oy, 9, RED) + arrow(ox, oy, 560, oy) + arrow(ox, oy, ox, 150) + arrow(ox, oy, 330, 400) + title('Space has three directions')
put(D, 'term.31', b)

# term.32 gravity: ball falling
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + circ(400, 780, 330, BLUE) + path('M250,520 q60,-40 120,-30 q30,40 -30,60z', GREEN, 3) + path('M470,500 q60,-20 110,10 q-20,40 -80,30z', GREEN, 3)
b += thin(400, 180, 400, 180, INK, 1) + ball(400, 190, 44, RED) + path('M340,320 L340,330', 'none', 1) if False else ball(400, 190, 44, RED)
b += arrow(480, 150, 480, 330) + T(560, 250, 'a pull', 't') 
b += path('M610,90 q-40,-10 -30,-40 q10,-30 50,-25 q40,-5 55,25 q20,30 -15,45 q-30,10 -60,-5z', '#fff') + T(633, 85, '?', 't')
b += T(250, 100, 'gravity pulls the ball down', 't') if False else T(180, 120, 'gravity', 't')
put(D, 'term.32', b)

# term.34 hosepipe from afar and up close
b = title('The same hosepipe')
b += rect(30, 170, 340, 260, '#fff', 8) + thin(60, 300, 340, 300, '#2f7d4a', 3) + el(200, 288, 12, 7, INK, 0) + thin(194, 281, 190, 272, INK, 2) + thin(206, 281, 210, 272, INK, 2)
b += T(200, 465, 'from afar: a line', 't')
b += rect(430, 170, 340, 260, '#fff', 8)
b += rect(430, 240, 340, 130, '#3fa66a', 0) + thin(430, 240, 770, 240, INK, 4) + thin(430, 370, 770, 370, INK, 4)
for x in range(460, 770, 70): b += path(f'M{x},242 q-15,64 0,126', 'none', 3, '#2f7d4a')
b += el(600, 220, 30, 18, INK) + circ(630, 215, 3, '#fff') if False else el(600, 218, 36, 16, INK) + ''.join(thin(580 + 14 * k, 232, 574 + 14 * k, 246, INK, 3) for k in range(3))
b += T(600, 465, 'up close: a tube', 't')
put(D, 'term.34', b)

# term.35 tiny vibrating loop and atom
b = title('Tiny vibrating strings: an idea, not proven')
b += circ(220, 320, 90, '#e6eef8').replace('class="o"', 'class="o" stroke-dasharray="10 8"') + dot(220, 320, 18, INK) + circ(220, 320, 55, 'none').replace('fill="none"', 'fill="none" opacity=".3"')
b += T(220, 450, 'an atom', 's')
b += path('M560,320 q30,-70 70,-20 q40,60 -10,70 q-60,10 -60,-50z', 'none', 6, RED)
for a in range(0, 360, 45):
    x, y = pol(600, 320, 78, a); x2, y2 = pol(600, 320, 98, a); b += thin(round(x), round(y), round(x2), round(y2), '#e8938b', 4)
b += T(600, 450, 'a loop of string', 's') + T(600, 490, '(much smaller than an atom)', 's')
put(D, 'term.35', b)

# term.38 DNA stretched vs folded
b = title('DNA is very long')
b += circ(250, 330, 160, '#cfe6f7') + circ(250, 330, 80, '#9ec9e8') 
import random
rnd = random.Random(4)
for k in range(3):
    b += path('M%d,%d' % (190 + k * 5, 290 + k * 20) + ''.join(f' q{rnd.randint(-25,25)},{rnd.randint(-25,25)} {rnd.randint(15,35)},{rnd.randint(-8,8)}' for _ in range(5)), 'none', 5, ORG) if False else ''
b += path('M190,320 q30,-50 60,-10 q40,50 70,-10 q-20,-40 -60,-30 q-50,10 -20,50 q30,30 50,10 q-30,-30 -60,0 q-20,30 20,30', 'none', 5, RED)
b += T(250, 530, 'folded in a cell', 's') + T(250, 160, 'inside the nucleus', 's')
b += path('M440,200 L760,200', 'none', 6, RED) + path('M440,250 L760,250', 'none', 6, RED) + path('M440,300 L760,300', 'none', 6, RED) if False else ''
b += path('M440,230 Q600,190 760,230', 'none', 6, RED) + path('M440,230 Q600,270 760,230', 'none', 6, '#4aa3df')
for k in range(0, 17): 
    x = 450 + k * 19; b += thin(x, 230 + 0, x, 230, INK, 1)
b += T(600, 330, 'stretched out', 's') + T(600, 370, 'one thread, metres long', 's')
put(D, 'term.38', b)

# term.39 protein chain folding
cols = [RED, ORG, YEL, GREEN, BLUE, '#9b6fd0']
b = title('A chain folds into a protein')
for k in range(12):
    b += circ(60 + k * 30, 200, 15, cols[k % 6])
b = b.replace('', '')
b += arrow(200, 270, 200, 340) + T(200, 385, 'chain', 't')
b += arrow(420, 200, 480, 200)
pts = [(560, 140), (610, 120), (660, 150), (690, 200), (660, 250), (610, 240), (570, 200), (590, 170), (630, 190), (640, 215), (610, 215), (590, 235)]
b += path('M' + ' L'.join(f'{x},{y}' for x, y in pts), 'none', 5, '#aab')
b += ''.join(circ(x, y, 15, cols[k % 6]) for k, (x, y) in enumerate(pts))
b += T(620, 385, 'folded protein', 't')
put(D, 'term.39', b)

# term.43 atom and chip (dimensions) / relativity term.39 (shared)
def atom_chip(extra):
    b = circ(230, 300, 110, '#e6eef8').replace('class="o"', 'class="o" stroke-dasharray="10 8"')
    b += ''.join(dot(230 + int(70 * math.cos(k * 2.4) * (k % 3 + 1) / 3), 300 + int(70 * math.sin(k * 2.4) * (k % 3 + 1) / 3), 3, '#6f8fc0') for k in range(24)) + dot(230, 300, 9, INK)
    b += rect(470, 190, 220, 220, '#2f5d46', 12)
    for k in range(6):
        b += thin(500 + k * 32, 175, 500 + k * 32, 190, INK, 6) + thin(500 + k * 32, 410, 500 + k * 32, 425, INK, 6) + thin(455, 220 + k * 32, 470, 220 + k * 32, INK, 6) + thin(690, 220 + k * 32, 705, 220 + k * 32, INK, 6)
    b += rect(520, 240, 120, 120, '#222', 6) + ''.join(thin(535, 262 + k * 24, 625, 262 + k * 24, '#6f8fc0', 3) for k in range(4))
    return b + T(230, 450, 'an atom', 's') + T(580, 470, 'a phone chip', 's') + extra
put(D, 'term.43', atom_chip(T(400, 545, 'quantum physics describes atoms and chips', 's')))
put(R, 'term.39', atom_chip(T(400, 545, 'quantum physics', 't')))

# ================= RELATIVITY =================
def sat(x, y, s=1, rot=0):
    return g(rect(-22, -18, 44, 36, '#d9dde6', 4) + rect(-92, -10, 60, 20, '#3d74b8', 2) + rect(32, -10, 60, 20, '#3d74b8', 2) + thin(-32, 0, -22, 0, INK, 4) + thin(22, 0, 32, 0, INK, 4) + circ(0, 0, 6, RED), x, y, s, rot)
def carcar(x, y, s=1, col=RED):
    return g(path('M-80,0 L-80,-28 Q-70,-34 -40,-36 L-20,-62 L40,-62 L65,-36 Q85,-32 85,-10 L85,0z', col) + poly([(-14, -56), (36, -56), (54, -38), (-26, -38)], SKY) + circ(-45, 4, 18, INK) + circ(45, 4, 18, INK) + circ(-45, 4, 7, STEEL) + circ(45, 4, 7, STEEL), x, y, s)

# term.0 two clocks
b = title('Time on a moving clock')
b += clock(220, 300, 130, 50, 300) + clock(580, 300, 130, 80, 300)
b += ''.join(thin(20, 270 + 30 * k, 60, 270 + 30 * k, STEEL, 5) for k in range(3)) + arrow(120, 500, 330, 500)
b += T(220, 545, 'moving', 't') + T(580, 545, 'still', 't') + T(220, 100, 'the hand is a little behind', 's') if False else T(220, 480, 'moving', 't') + T(580, 480, 'still', 't')
b += T(220, 540, 'ticks a little slower', 's') + T(580, 540, 'ticks as usual', 's')
put(R, 'term.0', b)

# term.2 speed of light
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(50, 2)
b += circ(90, 300, 55, '#ffd84a') + earth(700, 300, 55)
b += rect(150, 280, 470, 40, '#fff2a8', 6).replace('class="o"', 'class="o" opacity=".9"') + poly([(620, 270), (660, 300), (620, 330)], '#fff2a8')
b += T(400, 230, 'light', 't', col='#fff6e0') + T(400, 430, 'the fastest speed there is', 's', col='#fff6e0') + T(400, 470, 'Sun to Earth: about 8 minutes', 's', col='#fff6e0')
put(R, 'term.2', b, NIGHT)

# term.3 light-year
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(30, 3) + earth(80, 300, 50) + circ(720, 300, 14, '#ffd84a') + dot(720, 300, 24, '#ffd84a').replace('fill="#ffd84a"', 'fill="#ffd84a" opacity=".3"')
b += rect(130, 292, 560, 16, '#fff2a8', 4)
for k in range(5):
    x = 130 + k * 140; b += thin(x, 270, x, 330, '#fff6e0', 4)
    if k: b += T(x, 370, f'{k} year' + ('s' if k > 1 else ''), 's', col='#fff6e0')
b += T(400, 160, 'a light-year: how far light goes in one year', 't', col='#fff6e0')
b += T(400, 500, 'about 9,500,000,000,000 km', 's', col='#fff6e0')
put(R, 'term.3', b, NIGHT)

# term.4 wristwatch and heart
b = title('Both count time')
b += rect(120, 250, 160, 40, '#6b4a2b', 8) if False else rect(165, 120, 70, 130, '#6b4a2b', 8) + rect(165, 350, 70, 130, '#6b4a2b', 8)
b += clock(200, 300, 100, 120, 300, '#fff')
hx = 580
b += path(f'M{hx},430 C{hx-170},300 {hx-120},170 {hx},250 C{hx+120},170 {hx+170},300 {hx},430z', RED)
b += path(f'M{hx-80},300 l30,0 l15,-35 l25,80 l20,-45 l50,0', 'none', 6, '#fff')
b += T(200, 540, 'a watch ticks', 's') + T(580, 540, 'a heart beats', 's')
put(R, 'term.4', b)

# term.5 atomic clock box + term.28 style
b = title('An atomic clock')
b += rect(200, 170, 400, 280, STEEL, 16) + rect(240, 210, 200, 200, '#223', 12)
b += circ(340, 310, 70, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 8"')
for k in range(10): 
    x, y = pol(340, 310, 70, k * 36); b += dot(round(x), round(y), 6, '#9ec9e8')
b += dot(340, 310, 14, '#ffd84a') + circ(340, 310, 26, 'none').replace('fill="none"', 'fill="#ffd84a" opacity=".25"')
b += circ(520, 270, 40, '#fff') + thin(520, 270, 520, 240, INK, 5) + thin(520, 270, 540, 280, INK, 4) + rect(470, 340, 90, 30, '#334', 4)
b += T(400, 520, 'atoms vibrate at a fixed rate: a steady beat', 's')
put(R, 'term.5', b)

# term.8 two trains
b = title('Who is moving?')
b += rect(0, 260, 800, 8, STEEL, 0) + rect(0, 460, 800, 8, STEEL, 0)
for (y, c) in ((180, RED), (380, BLUE)):
    b += rect(200, y, 300, 70, c, 10) + ''.join(rect(220 + k * 70, y + 14, 50, 28, SKY, 4) for k in range(4)) + circ(250, y + 78, 12, INK) + circ(450, y + 78, 12, INK)
b += curve('M640,300 q40,60 0,120') + curve('M640,420 q-40,-60 0,-120') + T(560, 370, '?', 't') if False else arrow(600, 300, 600, 430) + arrow(600, 430, 600, 300) if False else ''
b += dbl(620, 250, 620, 400) + T(700, 330, 'who is', 's') + T(700, 358, 'moving?', 's')
put(R, 'term.8', b)

# term.10 space-time chart: two paths
b = title('Two paths from start to end')
b += arrow(120, 520, 700, 520) + arrow(120, 520, 120, 100) + T(700, 560, 'space', 't', 'end') + T(100, 90, 'time', 't', 'start')
b += path('M200,470 C250,330 350,380 400,230 C440,130 520,170 580,150', 'none', 6, '#9b6fd0').replace('class="o"', 'class="o"') + path('M200,470 C220,260 480,380 580,150', 'none', 6, ORG) if False else path('M200,470 L580,150', 'none', 6, GREEN) + path('M200,470 C300,420 160,300 330,300 C460,300 380,200 580,150', 'none', 6, '#9b6fd0')
b += circ(200, 470, 12, RED) + circ(580, 150, 12, RED)
b += T(465, 305, 'path A', 's') + T(300, 245, 'path B', 's') if False else T(500, 270, 'path A', 's') + T(250, 340, 'path B', 's')
put(R, 'term.10', b)

# term.12 particle vs atom
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(20, 4)
b += circ(560, 300, 150, '#6f8fc0').replace('class="o"', 'class="o" opacity=".35"') + dot(560, 300, 10, '#fff6e0')
b += thin(100, 300, 260, 300, '#fff2a8', 10) + thin(150, 300, 260, 300, '#fff', 4) + dot(280, 300, 16, '#fff6e0') if False else ''
b += thin(60, 300, 220, 300, '#ffb347', 6).replace('stroke-linecap="round"', 'stroke-linecap="round" opacity=".6"') + dot(240, 300, 14, '#fff6e0')
b += T(240, 360, 'a particle', 's', col='#fff6e0') + T(560, 500, 'an atom: far bigger', 's', col='#fff6e0')
put(R, 'term.12', b, NIGHT)

# term.17 gravity and clocks
b = earth(400, 820, 360).replace('r="360"', 'r="360"') + rect(0, 0, 800, 330, '#cfe9f7', 0) if False else rect(0, 0, 800, 600, '#cfe9f7', 0) + circ(400, 880, 420, BLUE)
b += ball(250, 170, 36, '#8f8f98') + arrow(250, 220, 250, 340) + T(250, 130, 'stone', 's')
b += clock(560, 170, 60, 100, 300) + clock(560, 360, 60, 85, 300) + T(670, 170, 'higher', 's', 'start') + T(670, 365, 'lower: a little behind', 's', 'start') if False else clock(520, 150, 55, 100, 300) + clock(520, 320, 55, 85, 300) + T(600, 160, 'higher', 's', 'start') + T(600, 330, 'lower: ticks', 's', 'start') + T(600, 358, 'a little slower', 's', 'start')
b += T(250, 460, 'gravity', 't') + T(400, 560, 'Earth', 't', col='#fff6e0')
put(R, 'term.17', b)

# term.18 balance car vs bicycle
def balance(l, r_, lt, rt, ldrop=60):
    b = thin(400, 190, 400, 440, INK, 8) + rect(320, 440, 160, 30, BROWN, 6) + thin(220, 190 + ldrop * .0, 580, 190, INK, 0)
    return b
b = title('More mass, less mass')
b += thin(400, 200, 400, 440, INK, 8) + rect(330, 440, 140, 30, BROWN, 6)
b += path('M200,300 L600,240', 'none', 8) 
b += thin(200, 300, 150, 400, INK, 3) + thin(200, 300, 250, 400, INK, 3) + el(200, 405, 80, 14, '#d9a441')
b += thin(600, 240, 550, 300, INK, 3) + thin(600, 240, 650, 300, INK, 3) + el(600, 305, 80, 14, '#d9a441')
b += carcar(200, 392, .7)
bk = circ(560, 290, 24, 'none') + circ(640, 290, 24, 'none') + thin(560, 290, 600, 250, INK, 5) + thin(600, 250, 640, 290, INK, 5) + thin(560, 290, 595, 290, INK, 5) + thin(595, 290, 600, 250, INK, 5) + thin(595, 290, 640, 290, INK, 5) + thin(600, 250, 585, 240, INK, 5)
b += bk
b += T(200, 520, 'more mass', 't') + T(600, 380, 'less mass', 't')
put(R, 'term.18', b)

# term.19 satellite orbit
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(40, 5) + circ(400, 640, 330, BLUE) + path('M200,470 q60,-40 110,-20 q-20,40 -70,35z', GREEN, 3)
b += f'<ellipse cx="400" cy="640" rx="400" ry="400" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 8"/>'
b += sat(400, 240, .9) + T(400, 160, 'satellite', 't', col='#fff6e0') + T(400, 560, 'Earth', 't', col='#fff6e0')
put(R, 'term.19', b, NIGHT)

# term.22 radio tower and waves
def tower(x, y, h=260):
    return poly([(x - 30, y), (x + 30, y), (x + 6, y - h), (x - 6, y - h)], STEEL) + ''.join(thin(x - 26 + k * 4, y - k * h / 5, x + 26 - k * 4, y - k * h / 5 + 0, INK, 3) for k in range(1, 5)) + circ(x, y - h - 8, 10, RED)
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(-10, 520, 820, 100, '#7ab648', 0)
b += tower(230, 520)
for r in (50, 100, 150, 200, 250):
    b += f'<path d="M{230+r*.5},{252-r*.85} A{r},{r} 0 0 1 {230+r*.5},{252+r*.85}" fill="none" stroke="#e8593b" stroke-width="5" stroke-linecap="round"/>'
b += rect(630, 470, 40, 70, '#334', 8) + rect(636, 478, 28, 40, '#9ec9e8', 3)
b += T(400, 580, 'radio waves', 't') if False else T(520, 90, 'radio waves', 't') + title('')
put(R, 'term.22', b)

# term.23 satellite - phone travel time
b = sat(400, 120, 1) + rect(370, 440, 60, 100, '#334', 10) + rect(378, 452, 44, 66, '#9ec9e8', 3)
b += arrow(400, 190, 400, 420) + circ(520, 300, 50, '#fff') + thin(520, 300, 520, 270, INK, 5) + thin(520, 300, 540, 310, INK, 4) + rect(508, 235, 24, 12, INK, 3)
b += T(400, 580, 'signal travel time', 't') + T(610, 305, 'a tiny', 's', 'start') + T(610, 333, 'fraction', 's', 'start') if False else T(400, 580, 'signal travel time', 't')
put(R, 'term.23', b)

# term.24 ruler and flash
b = title('Light in a billionth of a second')
b += rect(60, 320, 680, 70, '#f6e7a1', 4) + ''.join(thin(80 + k * 22.5, 320, 80 + k * 22.5, 340 + (14 if k % 5 == 0 else 0), INK, 2) for k in range(0, 30))
b += T(400, 430, '30 centimetres', 't')
b += path('M70,250 L170,230 L130,260 L260,230 L200,262 L400,225 L330,255 L520,225 L470,255 L700,230', 'none', 8, '#f6c744') 
b += T(400, 150, 'a flash crosses it', 's') + T(400, 520, 'in one billionth of a second', 't')
put(R, 'term.24', b)

# term.25 300 m line, flag
b = title('Light in a millionth of a second')
b += rect(0, 400, 800, 200, '#7ab648', 0) + rect(40, 330, 700, 24, '#fff2a8', 6) + poly([(740, 322), (780, 342), (740, 362)], '#fff2a8')
b += thin(60, 300, 740, 300, INK, 4) + thin(60, 285, 60, 315, INK, 5) + thin(740, 285, 740, 315, INK, 5) + T(400, 280, '300 metres', 't')
b += thin(760, 330, 760, 200, '#6b4a2b', 6) + poly([(760, 200), (730, 215), (760, 230)], RED) if False else thin(770, 400, 770, 230, '#6b4a2b', 6) + poly([(770, 230), (735, 245), (770, 260)], RED)
b += T(400, 500, 'a millionth of a second', 't')
put(R, 'term.25', b)

# term.27 NavIC fishing boat
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + thin(0, 380, 800, 380, INK, 4)
b += sat(600, 110, .8)
b += path('M260,420 L560,420 L520,480 L300,480z', '#e8593b') + rect(380, 350, 60, 70, '#fff', 3) + thin(420, 290, 420, 350, INK, 5) + poly([(420, 290), (470, 320), (420, 340)], YEL)
b += thin(560, 170, 430, 330, '#f2a516', 5).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="10 8"')
for x in range(40, 760, 80): b += thin(x, 520, x + 40, 520, '#fff', 4)
b += T(180, 100, 'NavIC', 't')
put(R, 'term.27', b)

# term.28 rubidium atom clock
b = title('A tiny atomic clock')
b += circ(400, 310, 200, '#d9dde6') + circ(400, 310, 160, '#fff') + circ(400, 310, 70, 'none').replace('fill="none"', 'fill="#e6eef8" stroke-dasharray="8 8"')
b += ''.join(thin(*[round(v) for v in (pol(400, 310, 150, a) + pol(400, 310, 135, a))], INK, 4) for a in range(0, 360, 30))
b += dot(400, 310, 14, RED) + circ(400, 310, 34, 'none').replace('fill="none"', 'fill="none"')
b += T(400, 560, 'rubidium atoms keep the beat', 't')
put(R, 'term.28', b)

# term.29 gold bangle zoomed
b = title('Gold bangle')
b += circ(240, 330, 150, '#f6c744') + circ(240, 330, 110, CREAM)
b += path('M150,250 A110,110 0 0 1 330,250', 'none', 4, '#fff', 'opacity=".7"')
b += circ(610, 330, 150, '#fff6e0')
for r_ in range(4):
    for c_ in range(5):
        b += circ(520 + c_ * 45 + (22 if r_ % 2 else 0), 260 + r_ * 45, 15, '#f6c744')
b += thin(340, 260, 470, 250, INK, 3).replace('stroke-linecap', 'stroke-dasharray="8 7" stroke-linecap') + T(610, 540, 'gold atoms: far too small to see', 's')
put(R, 'term.29', b)

# term.30 electron streaks
b = rect(0, 0, 800, 600, '#223', 0) + circ(400, 300, 230, '#6f8fc0').replace('class="o"', 'class="o" opacity=".3"') + dot(400, 300, 12, '#fff6e0')
b += path('M440,300 A40,40 0 1 1 400,260', 'none', 5, '#ffb347').replace('class="o"', 'class="o" opacity=".8"') + dot(440, 300, 10, '#fff')
for r_, a in ((130, 40), (170, 200), (200, 300)):
    x, y = pol(400, 300, r_, a); b += dot(round(x), round(y), 8, '#fff')
b += T(520, 130, 'electron', 't', col='#fff6e0') + arrow(520, 150, 445, 285)

# term.31 toy car pushed
b = table(430) + carcar(300, 420, .9, YEL)
b += poly([(40, 300), (140, 300), (140, 270), (220, 340), (140, 410), (140, 380), (40, 380)], RED) if False else ''
b += path('M30,330 L130,330 L130,290 L230,350 L130,410 L130,370 L30,370z', RED)
for k in range(3): b += thin(470 + k * 40, 330 + k * 4, 550 + k * 40, 330 + k * 4, STEEL, 6)
b += T(400, 540, 'near the speed of light, a huge push', 't') if False else T(400, 540, 'a huge push needed', 't')
put(R, 'term.31', b)

# term.32 key and lock
def lock(x, y, opened):
    sh = path(f'M{x-45},{y} L{x-45},{y-55} A45,45 0 0 1 {x+45},{y-55} L{x+45},{y}' if not opened else f'M{x-45},{y-30} L{x-45},{y-60} A45,45 0 0 1 {x+45},{y-60} L{x+45},{y-100}', 'none', 14)
    return sh + rect(x - 70, y, 140, 110, '#f6c744', 12) + circ(x, y + 45, 14, INK) + rect(x - 5, y + 50, 10, 35, INK, 2)
b = lock(200, 240, False) + lock(600, 240, True) + arrow(310, 300, 490, 300)
b += T(200, 90, '1', 't') + T(600, 90, '2', 't') + T(400, 540, 'cause first, effect after', 't')
b += path('M120,500 q80,-30 160,0', 'none', 5, RED, 'marker-end="url(#a)"') if False else ''
put(R, 'term.32', b)

# term.34 time loop chart
b = title('A time loop')
b += arrow(120, 520, 700, 520) + arrow(120, 520, 120, 100) + T(700, 560, 'space', 't', 'end') + T(100, 90, 'time', 't', 'start')
b += path('M300,480 C500,430 560,300 420,260 C300,230 220,340 300,480', 'none', 6, '#9b6fd0')
b += circ(300, 480, 14, RED) + T(300, 530, 'start = end', 's')
b += T(570, 330, 'goes round and', 's', 'start') + T(570, 358, 'back to its start', 's', 'start')
put(R, 'term.34', b)

# term.36 plates
b = title('Two plates, very close')
b += rect(250, 160, 40, 300, STEEL, 6) + rect(480, 160, 40, 300, STEEL, 6) if False else rect(250, 150, 50, 300, STEEL, 6) + rect(500, 150, 50, 300, STEEL, 6)
b += arrow(180, 300, 245, 300) + arrow(620, 300, 555, 300)
b += T(400, 300, 'tiny gap', 's') + dbl(305, 340, 495, 340) if False else T(400, 270, 'tiny gap', 's') + dbl(305, 300, 495, 300)
b += T(400, 520, 'tiny negative energy in the gap', 't') if False else T(400, 520, 'a tiny push together', 't')
put(R, 'term.36', b)

# term.37 black hole bending light
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(45, 6)
b += circ(400, 300, 80, '#000')
for off in (-140, -190, 140, 190):
    b += path(f'M0,{300+off} C250,{300+off} 330,{300+off*.55} 400,{300+off*.55} C470,{300+off*.55} 550,{300+off} 800,{300+off}', 'none', 3, '#fff2a8') if abs(off) > 0 else ''
b += path('M0,300 L318,300', 'none', 6, '#ffd84a') + T(400, 560, 'black hole: light that falls in does not come out', 's', col='#fff6e0')
put(R, 'term.37', b, NIGHT)

# term.38 singularity
b = rect(0, 0, 800, 600, '#161a30', 0) + circ(400, 300, 150, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="10 8"')
for a in range(0, 360, 30):
    x, y = pol(400, 300, 260, a); x2, y2 = pol(400, 300, 50, a); b += arrow(round(x), round(y), round(x2), round(y2)).replace('stroke:#1f2440', '') if False else ''
for a in range(0, 360, 30):
    x, y = pol(400, 300, 280, a); x2, y2 = pol(400, 300, 30, a)
    b += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#fff2a8" stroke-width="4" stroke-linecap="round"/>'
b += dot(400, 300, 12, '#fff')
b += T(400, 570, 'singularity: where our rules stop working', 's', col='#fff6e0')
put(R, 'term.38', b, '#161a30')

# term.43/44 reuse (relativity)
b = clock(300, 300, 170, 80, 300) + arrow(520, 300, 700, 300) + T(610, 270, 'time', 't')
put(R, 'term.43', b)
cu, vs = cubef(220, 250, 260, .4, '#8a8fa8', 4)
ox, oy = 220, 510
put(R, 'term.44', cu + dot(ox, oy, 9, RED) + arrow(ox, oy, 560, oy) + arrow(ox, oy, ox, 150) + arrow(ox, oy, 330, 400) + title('Space has three directions'))

# ================= SPACE =================
# term.1 fly in a room
b = poly([(120, 120), (380, 200), (380, 470), (120, 540)], '#f6e7c1') + poly([(380, 200), (700, 110), (700, 440), (380, 470)], '#efd9a6') + poly([(120, 540), (380, 470), (700, 440), (500, 580), (200, 600)], '#c99a5b')
b += thin(380, 200, 380, 470, INK, 4)
fx, fy = 400, 330
b += arrow(fx, fy, 400, 180) + arrow(fx, fy, 600, 300) + arrow(fx, fy, 240, 370)
b += el(fx, fy, 22, 10, INK) + el(fx - 8, fy - 14, 14, 7, '#cfe6f7', -30) + el(fx + 8, fy - 14, 14, 7, '#cfe6f7', 30)
b += T(455, 190, 'up', 's') + T(620, 290, 'out', 's') + T(230, 420, 'along', 's')
b += title('Three directions from the fly')
put(SP, 'term.1', b)

# term.3 light year
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(30, 7) + circ(70, 250, 36, '#ffd84a') + circ(730, 250, 12, '#fff6e0')
b += rect(120, 242, 570, 16, '#fff2a8', 4) + rect(100, 380, 600, 20, '#f6e7a1', 3)
for k in range(5):
    x = 110 + k * 145; b += thin(x, 380, x, 415, '#fff6e0', 4) + T(x, 455, str(k) + (' years' if k != 1 else ' year'), 's', col='#fff6e0')
b += T(400, 150, 'a light-year', 't', col='#fff6e0') + T(400, 540, 'the distance light goes in one year', 's', col='#fff6e0')
put(SP, 'term.3', b, NIGHT)

# term.4 pins thread
b = rect(40, 100, 720, 440, '#d9a441', 12) + ''.join(thin(40, 140 + k * 60, 760, 140 + k * 60, '#c28d2f', 2) for k in range(7))
b += circ(150, 250, 14, RED) + circ(650, 250, 14, RED)
b += thin(150, 250, 650, 250, '#fff', 5) + path('M150,250 C250,420 550,420 650,250', 'none', 5, '#fff') if False else thin(150, 250, 650, 250, '#fff', 5) + path('M150,250 C250,430 550,430 650,250', 'none', 5, '#fff', 'stroke-dasharray="4 0"')
b += T(400, 225, 'straight line: shortest', 't') + T(400, 485, 'looser thread: a longer path', 't')
put(SP, 'term.4', b)

# term.5 rails
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(0, 250, 800, 350, '#9bbf6a', 0) + thin(0, 250, 800, 250, INK, 3)
b += poly([(250, 600), (340, 250), (460, 250), (550, 600)], '#b8a182')
for k in range(9):
    y = 600 - k * (350 / 9) * (1 - k * .06); t = (600 - y) / 350
    xl = 250 + 90 * t; xr = 550 - 90 * t
    b += thin(xl - 25 * (1 - t), y, xr + 25 * (1 - t), y, '#6b4a2b', 6 * (1 - t) + 2)
b += thin(250, 600, 340, 250, INK, 7) + thin(550, 600, 460, 250, INK, 7)
b += T(400, 175, 'parallel lines stay the same distance apart', 't') if False else T(400, 130, 'parallel lines', 't') + T(400, 165, 'always the same distance apart', 's')
b += dbl(300, 520, 500, 520) + dbl(331, 400, 468, 400)
put(SP, 'term.5', b)

# term.7 two right angles make a straight line
b = title('Two right angles = a straight line')
b += thin(100, 400, 700, 400, INK, 5) + thin(400, 400, 400, 180, INK, 5)
for (x0, d) in ((400, 1), (400, -1)):
    b += f'<path d="M{x0+d*50},400 L{x0+d*50},350 L{x0},350" fill="none" stroke="{RED}" stroke-width="6"/>'
b += T(450, 320, '90', 't') + T(350, 320, '90', 't') + T(400, 470, 'together 180 degrees', 't')
put(SP, 'term.7', b)

# term.8 triangles: samosa, roof, pizza
b = title('Triangles all around')
b += poly([(100, 400), (260, 400), (180, 250)], '#d9a441') + vdots([(100, 400), (260, 400), (180, 250)], 9) + T(180, 460, 'samosa', 's')
b += poly([(330, 400), (500, 400), (415, 280)], '#e8593b') + rect(345, 400, 140, 20, '#8b5a2b', 0) + vdots([(330, 400), (500, 400), (415, 280)], 9) + T(415, 465, 'roof frame', 's')
b += poly([(580, 270), (720, 270), (650, 420)], '#f6c744') + path('M580,270 Q650,240 720,270', '#e8a43b', 6) + vdots([(580, 270), (720, 270), (650, 420)], 9) + T(650, 465, 'pizza slice', 's')
b += T(400, 540, 'three corners, three sides: a triangle', 't')
put(SP, 'term.8', b)

# term.12 flat vs curved
b = table(420) + poly([(60, 440), (360, 440), (400, 390), (100, 390)], '#fff') + circ(580, 340, 80, '#4aa3df')
b += thin(120, 410, 390, 410, '#8f8f98', 3) + thin(180, 395, 340, 435, '#8f8f98', 3) if False else thin(80, 415, 380, 415, '#8f8f98', 3)
b += path('M500,340 Q580,400 660,340', 'none', 3, '#fff') + thin(500, 340, 660, 340, '#fff', 3)
b += T(230, 520, 'flat', 't') + T(580, 520, 'curved', 't') + title('Flat and curved surfaces')
put(SP, 'term.12', b)

# term.13 flat triangle 180
b = title('Triangle on a flat sheet')
b += poly([(100, 440), (700, 440), (760, 520), (40, 520)], '#e6eef8') if False else poly([(130, 200), (670, 200), (740, 460), (60, 460)], '#e6eef8')
tri = [(200, 400), (560, 410), (400, 240)]
b += poly(tri, '#f6c744')
for (x, y), a0, a1 in ((tri[0], -10, -50), ):
    pass
b += path('M240,396 A40,40 0 0 0 226,367', 'none', 4, RED) + path('M520,407 A40,40 0 0 1 538,372', 'none', 4, RED) + path('M385,285 A40,40 0 0 0 424,284', 'none', 4, RED)
b += T(400, 540, 'corners add up to 180 degrees', 't')
put(SP, 'term.13', b)

# term.17 balance buckets
def bucket(x, y, full):
    b = poly([(x - 45, y - 60), (x + 45, y - 60), (x + 32, y + 20), (x - 32, y + 20)], STEEL) + path(f'M{x-45},{y-60} Q{x},{y-110} {x+45},{y-60}', 'none', 5)
    if full: b += poly([(x - 43, y - 50), (x + 43, y - 50), (x + 31, y + 18), (x - 31, y + 18)], BLUE)
    return b
b = title('More mass, less mass') + thin(400, 190, 400, 470, INK, 8) + rect(320, 470, 160, 30, BROWN, 6)
b += thin(200, 330, 600, 260, INK, 8) + thin(200, 330, 160, 400, INK, 3) + thin(200, 330, 240, 400, INK, 3) + thin(600, 260, 560, 300, INK, 3) + thin(600, 260, 640, 300, INK, 3)
b += bucket(200, 440, True) + bucket(600, 360, False)
b += T(200, 540, 'full: more mass', 's') + T(600, 440, 'empty: less mass', 's')
put(SP, 'term.17', b)

# term.18 mango falling
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(-10, 520, 820, 100, '#7ab648', 0)
b += rect(210, 190, 50, 340, '#8b5a2b', 6) + circ(235, 150, 120, '#3f8f3a') + circ(160, 200, 70, '#3f8f3a') + circ(310, 200, 70, '#3f8f3a')
b += el(330, 290, 24, 32, YEL, 20) + path('M325,262 q-4,-14 6,-22', 'none', 4, '#5a9a3a')
b += arrow(360, 260, 360, 470) + T(560, 300, 'gravity pulls it down', 't') + el(420, 490, 24, 32, YEL, 20) if False else arrow(330, 330, 330, 500) + T(600, 330, 'gravity pulls', 't') + T(600, 365, 'it down', 't')
put(SP, 'term.18', b)

# term.19 earth moon orbit
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(40, 8) + earth(400, 310, 90)
b += '<circle cx="400" cy="310" r="220" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 8"/>'
b += circ(620, 310, 36, '#c9ced8') + circ(610, 300, 7, '#aab') + circ(632, 322, 5, '#aab')
b += path('M620,250 A220,220 0 0 0 580,160', 'none', 5, '#ffb347') if False else ''
b += T(400, 580, 'the Moon orbits the Earth', 't', col='#fff6e0')
put(SP, 'term.19', b, NIGHT)

# term.20 rubber sheet bent space
b = title('Mass bends space')
b += poly([(60, 330), (740, 330), (780, 400), (20, 400)], '#cfe6f7') if False else ''
sheet = ''.join(path(f'M{80 + k * 90},300 Q{80 + k * 90 + (400 - (80 + k * 90)) * .1},{300 + 120 * math.exp(-((80 + k * 90 - 400) / 140) ** 2)} {80 + k * 90},300', 'none', 1) for k in range(0)) 
pts = [(x, 300 + 170 * math.exp(-((x - 400) / 110) ** 2)) for x in range(60, 741, 10)]
b += f'<polygon class="o" points="{" ".join(f"{x},{y:.0f}" for x, y in pts)} 740,440 60,440" fill="#cfe6f7"/>'
for dy in (30, 70):
    b += f'<polyline points="{" ".join(f"{x},{y + dy:.0f}" for x, y in pts)}" fill="none" stroke="#7aa8cf" stroke-width="3"/>'
b += circ(400, 430, 60, '#555') if False else circ(400, 410, 50, '#555') + circ(560, 345, 20, GREEN) if False else circ(400, 400, 55, '#555') + circ(560, 292, 20, GREEN)
b += path('M520,260 Q440,360 360,380', 'none', 4, '#fff', 'stroke-dasharray="8 8"') if False else ''
b += T(400, 520, 'a heavy ball makes a dip; the marble curves round it', 's')
put(SP, 'term.20', b)

# term.23 two black holes spiral
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(40, 9)
for r in (110, 160, 210, 260):
    b += f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#6f8fc0" stroke-width="3" opacity=".6"/>'
b += circ(350, 300, 40, '#000') + circ(450, 300, 30, '#000')
b += path('M350,230 A70,70 0 0 1 470,260', 'none', 4, '#ffb347') + T(400, 560, 'two black holes spiralling together', 't', col='#fff6e0')
put(SP, 'term.23', b, NIGHT)

# term.25 laser in tube
b = title('A laser beam in a straight tube')
b += rect(120, 250, 560, 100, '#e6eef8', 40) + rect(60, 270, 80, 60, '#6b4a2b', 10) + rect(670, 260, 30, 80, '#c9ced8', 4)
b += rect(140, 296, 530, 8, RED, 4)
b += T(100, 360, 'laser', 's') + T(690, 380, 'mirror', 's')
b += T(400, 470, 'a straight line in space, as straight as it gets', 's')
put(SP, 'term.25', b)

# term.26 hydrogen
b = rect(0, 0, 800, 600, '#223', 0) + circ(400, 300, 250, '#6f8fc0').replace('class="o"', 'class="o" opacity=".3"') + dot(400, 300, 5, '#fff6e0')
b += thin(560, 130, 410, 290, '#ffb347', 5) + dot(400, 300, 8, '#ffb347') + T(600, 110, 'proton', 't', col='#fff6e0') + T(400, 580, 'a hydrogen atom: the proton is tiny in a huge cloud', 's', col='#fff6e0')
put(SP, 'term.26', b, '#223')

# term.28 long and short waves
b = title('Longer and shorter waves')
pts = lambda y, wlen, amp: [(x, y + amp * math.sin(2 * math.pi * x / wlen)) for x in range(60, 741, 4)]
b += f'<polyline points="{" ".join(f"{x},{y:.0f}" for x, y in pts(210, 200, 50))}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
b += dbl(110, 140, 310, 140) + T(210, 120, 'longer, red', 's') if False else ''
b += dbl(110, 140, 310, 140) + T(210, 120, 'longer: red', 's')
b += f'<polyline points="{" ".join(f"{x},{y:.0f}" for x, y in pts(440, 100, 40))}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
b += dbl(110, 515, 210, 515) + T(160, 560, 'shorter: blue', 's')
b += thin(110, 395, 110, 530, '#cfd', 1) if False else ''
put(SP, 'term.28', b)

# term.29 stretching strip
b = title('Space stretches')
b += rect(120, 150, 240, 60, '#f6e7a1', 6) + ''.join(dot(150 + k * 50, 180, 9, RED) for k in range(5))
b += rect(60, 340, 680, 60, '#f6e7a1', 6) + ''.join(dot(100 + k * 150, 370, 9, RED) for k in range(5))
b += arrow(400, 235, 400, 320) + T(400, 460, 'the dots stay put; the gaps grow', 't') + T(520, 180, 'before', 's', 'start') + T(520, 290, 'after', 's', 'start') if False else arrow(400, 235, 400, 320) + T(400, 460, 'the gaps between dots grow', 't') + T(520, 188, 'before', 's', 'start') + T(780, 440, '', 's')
put(SP, 'term.29', b)

# term.30 what we can see
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(60, 10)
b += '<circle cx="400" cy="300" r="270" fill="#6f8fc0" opacity=".12"/><circle cx="400" cy="300" r="200" fill="#6f8fc0" opacity=".2"/><circle cx="400" cy="300" r="130" fill="#6f8fc0" opacity=".3"/>'
b += earth(400, 300, 28) + circ(400, 300, 92, 'none').replace('class="o"', 'class="o" style="stroke:#fff6e0"') if False else earth(400, 300, 28) + '<circle cx="400" cy="300" r="90" fill="none" stroke="#fff6e0" stroke-width="4"/>'
b += T(400, 420, 'what we can see', 's', col='#fff6e0') + T(400, 105, 'more we cannot yet see', 's', col='#fff6e0')
put(SP, 'term.30', b, NIGHT)

# term.31 puzzle pieces
b = title('Two ideas that do not yet fit')
b += path('M80,200 L300,200 L300,270 Q340,270 340,300 Q340,330 300,330 L300,400 L80,400z', '#4aa3df') + path('M470,200 L700,200 L700,400 L470,400 L470,330 Q430,330 430,300 Q430,270 470,270z', '#f28c28')
b += T(190, 310, 'bent space', 't') + T(590, 300, 'the very', 't') + T(590, 335, 'small', 't') if False else T(190, 310, 'bent space', 't') + T(590, 295, 'the very', 't') + T(590, 330, 'small', 't')
b += T(400, 500, 'the edges do not fit (yet)', 't')
put(SP, 'term.31', b)

# term.32 tiny dot beside speck
b = title('Far too small to see')
b += circ(220, 320, 50, '#a9794a') + ''.join(dot(200 + k * 17, 305 + (k % 3) * 15, 4, '#6b4a2b') for k in range(4)) + T(220, 420, 'a speck of dust', 's')
b += circ(580, 280, 90, '#fff') + dot(580, 280, 7, INK) + thin(644, 344, 690, 400, INK, 8) + T(580, 450, 'the dot, magnified', 's')
b += T(400, 540, 'far too small to see', 't') if False else ''
put(SP, 'term.32', b)

# term.33 akasha pot
b = rect(0, 0, 800, 600, '#9ec9e8', 0) + rect(-10, 500, 820, 120, '#d9c3a0', 0)
b += path('M280,500 C200,500 190,360 260,310 L280,270 L520,270 L540,310 C610,360 600,500 520,500z', '#c1662f') + el(400, 270, 130, 24, '#8a3f1a')
b += el(400, 270, 108, 16, '#9ec9e8')
b += path('M80,120 q20,-18 40,0 q20,-18 40,0', 'none', 4) + path('M600,170 q20,-18 40,0 q20,-18 40,0', 'none', 4) + path('M450,100 q15,-14 30,0 q15,-14 30,0', 'none', 3)
b += T(400, 570, 'akasha: the same space inside and outside', 's')
put(SP, 'term.33', b)

# term.35 guitar string
b = title('A vibrating string')
b += rect(60, 270, 40, 100, '#8b5a2b', 6) + rect(700, 270, 40, 100, '#8b5a2b', 6)
for amp, op in ((60, .25), (45, .4), (30, .6)):
    b += f'<path d="M100,320 Q400,{320-2*amp} 700,320 Q400,{320+2*amp} 100,320z" fill="#f6c744" opacity="{op}"/>'
b += dashed([(100, 320), (700, 320)], INK, 3) + thin(100, 320, 700, 320, '#c0c0c0', 3) if False else dashed([(100, 320), (700, 320)], INK, 3)
b += T(400, 470, 'vibration: moving to and fro', 't')
put(SP, 'term.35', b)

# term.36 water molecule vs sand grain
b = title('A water molecule')
b += circ(220, 310, 130, '#fff') + circ(220, 310, 40, RED) + circ(165, 360, 24, '#e6eef8') + circ(275, 360, 24, '#e6eef8') + T(220, 295, 'O', 't') if False else ''
b += circ(220, 310, 130, '#fff') + circ(220, 290, 36, RED) + circ(170, 350, 22, '#e6eef8') + circ(270, 350, 22, '#e6eef8') + T(220, 460, 'water molecule', 's') + T(220, 160, 'magnified', 's')
b += circ(600, 330, 80, '#e8c98a') + ''.join(dot(560 + (k * 29) % 80, 300 + (k * 41) % 60, 4, '#c9a766') for k in range(10)) + T(600, 460, 'a grain of sand', 's') + T(600, 160, 'much bigger', 's')
put(SP, 'term.36', b)

# term.22 etc skipped. flat-lay for the ant problem
b = title('For: the ant on the stretching band')
b += rect(60, 110, 300, 400, '#fff', 4) + ''.join(thin(60, y, 360, y, '#cfe3f2', 2) for y in range(150, 510, 30)) + T(210, 320, 'A4 paper', 's')
b += rect(420, 130, 330, 50, '#f6e7a1', 4) + ''.join(thin(440 + k * 20, 130, 440 + k * 20, 146 + (10 if k % 5 == 0 else 0), INK, 2) for k in range(0, 16)) + T(585, 215, 'ruler', 's')
b += poly([(430, 290), (720, 290), (740, 310), (720, 330), (430, 330)], YEL) + rect(405, 290, 30, 40, PINK, 6) + T(585, 360, 'pencil and rubber', 's')
b += rect(440, 400, 90, 110, '#334', 10) + rect(448, 410, 74, 36, '#9ec9e8', 3) + ''.join(rect(452 + (k % 3) * 24, 456 + (k // 3) * 18, 18, 12, STEEL, 2) for k in range(9)) + T(485, 540, 'phone calculator', 's') if False else rect(440, 400, 90, 110, '#334', 10) + rect(448, 410, 74, 36, '#9ec9e8', 3) + ''.join(rect(452 + (k % 3) * 24, 456 + (k // 3) * 14, 18, 10, STEEL, 2) for k in range(9)) + T(485, 540, 'phone calculator', 's')
b += circ(650, 450, 18, RED) + T(650, 500, 'a bindi', 's')
put(SP, 'flow.e2', b)

# ================= TIME =================
# term.0 clock and sand timer
b = title('A minute is sixty seconds')
b += clock(230, 290, 130, 0, 300) + thin(230, 290, 230, 175, RED, 3)
b += poly([(520, 170), (640, 170), (590, 290), (640, 410), (520, 410), (570, 290)], '#e6eef8') + poly([(540, 390), (620, 390), (580, 330)], '#f6c744') + poly([(538, 178), (622, 178), (580, 240)], '#f6c744') + thin(580, 240, 580, 330, '#f6c744', 4)
b += rect(505, 150, 150, 20, BROWN, 6) + rect(505, 410, 150, 20, BROWN, 6)
b += T(230, 480, '60 seconds', 't') + T(580, 480, '1 minute', 't') + T(400, 540, '60 seconds = 1 minute', 's') if False else T(230, 480, '60 seconds', 't') + T(580, 480, '1 minute', 't') + dbl(300, 480, 500, 480) if False else T(230, 480, '60 seconds', 't') + T(580, 480, '1 minute', 't')
b += T(400, 545, 'the same stretch of time', 's')
put(TM, 'term.0', b)

# term.3 key pendulum
b = rect(0, 0, 800, 600, CREAM, 0) + rect(340, 70, 120, 14, BROWN, 4) + thin(400, 84, 400, 330, INK, 3)
b += dashed([(400, 84), (240, 390)], GREY, 3) + dashed([(400, 84), (560, 390)], GREY, 3)
b += thin(400, 84, 400, 330, INK, 3) 
# key
b += circ(400, 345, 22, '#f6c744') + circ(400, 345, 9, CREAM) + rect(394, 365, 12, 80, '#f6c744', 3) + rect(406, 405, 22, 10, '#f6c744', 2) + rect(406, 425, 18, 10, '#f6c744', 2)
b += path('M250,300 A180,180 0 0 0 290,380', 'none', 4, RED) if False else curve('M270,430 Q400,490 530,430')
b += T(400, 540, 'pendulum: it swings, and each swing takes the same time', 's')
put(TM, 'term.3', b)

# term.4 atom cloud
b = title('An atom')
b += rect(0, 0, 800, 600, '#e6eef8', 0).replace('class="o"', '') if False else ''
for r_, op in ((230, .15), (190, .2), (150, .25), (110, .3), (70, .35)):
    b += f'<circle cx="400" cy="310" r="{r_}" fill="#6f8fc0" opacity="{op}"/>'
b += dot(400, 310, 8, INK) + T(400, 560, 'the dot at the centre is far smaller than the cloud', 's') + arrow(560, 150, 410, 300) if False else dot(400, 310, 8, INK) + T(400, 565, 'the dot at the centre is far smaller than the cloud', 's')
put(TM, 'term.4', b)

# term.13 light round Earth 7.5 laps
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(30, 11) + earth(400, 300, 90)
for r_ in range(120, 120 + 7 * 14, 14): b += f'<circle cx="400" cy="300" r="{r_}" fill="none" stroke="#fff2a8" stroke-width="3" opacity=".8"/>'
b += T(400, 120, 'light goes round the Earth', 't', col='#fff6e0') if False else T(400, 540, 'about 7 and a half times in one second', 't', col='#fff6e0')
b += T(400, 85, 'light round the Earth', 't', col='#fff6e0')
put(TM, 'term.13', b, NIGHT)

# term.14 mirrors zigzag
b = title('A light clock')
b += rect(150, 140, 500, 30, STEEL, 4) + rect(150, 430, 500, 30, STEEL, 4) + T(700, 160, 'mirror', 's', 'start') + T(700, 455, 'mirror', 's', 'start')
pts = [(220, 430), (300, 170), (380, 430), (460, 170), (540, 430), (620, 170)]
b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#f6c744" stroke-width="6" stroke-linejoin="round"/>'
b += T(400, 540, 'each bounce is one tick', 't')
put(TM, 'term.14', b)

# term.15 two clocks rocket / table
b = title('Speed changes how a clock runs')
b += g(poly([(0, -90), (45, -30), (45, 70), (-45, 70), (-45, -30)], '#d9dde6') + poly([(-45, 40), (-80, 90), (-45, 70)], RED) + poly([(45, 40), (80, 90), (45, 70)], RED) + circ(0, -20, 18, SKY) + poly([(-30, 70), (30, 70), (0, 130)], ORG), 190, 270, 1) 
b += ''.join(thin(270, 200 + 25 * k, 330, 200 + 25 * k, STEEL, 5) for k in range(0, 0))
b += clock(190, 290, 0, 0, 0) if False else ''
b += clock(480, 180, 60, 70, 300) if False else ''
b += g(clock(0, 0, 55, 60, 300), 190, 265, 1)
b += rect(480, 380, 220, 20, BROWN, 4) + clock(590, 300, 70, 80, 300)
b += T(190, 480, 'in the rocket', 't') + T(590, 480, 'on the table', 't') + T(400, 545, 'the rocket clock ticks a little slower', 's')
put(TM, 'term.15', b)

# term.17 muon racing down
b = rect(0, 0, 800, 600, '#223', 0) + stars(0)
b += path('M180,70 q60,-40 140,-10 q60,-40 130,0 q70,0 60,40 q-30,40 -130,30 q-80,30 -170,-10 q-70,0 -30,-50z', '#666') 
b += poly([(0, 600), (200, 470), (330, 360), (400, 310), (520, 390), (640, 470), (800, 600)], '#6b6f80') + poly([(400, 310), (360, 355), (400, 345), (440, 360)], '#fff')
b += thin(320, 170, 520, 470, '#ffd84a', 6) + dot(520, 470, 10, '#fff')
b += T(620, 300, 'muon', 't', col='#fff6e0') + T(400, 570, 'a muon racing down to the ground', 's', col='#fff6e0')
put(TM, 'term.17', b, '#223')

# term.20 two lamps simultaneous
def lamp(x):
    b = rect(x - 40, 440, 80, 20, BROWN, 4) + thin(x, 440, x, 300, INK, 6) + poly([(x - 40, 300), (x + 40, 300), (x + 25, 250), (x - 25, 250)], '#f6c744')
    for a in range(-60, 61, 30): 
        ex, ey = pol(x, 250, 70, a); b += thin(x + round((ex - x) * 0.7), 250 + round((ey - 250) * .7), round(ex), round(ey), '#f2a516', 5)
    return b + '<ellipse cx="%d" cy="470" rx="100" ry="14" fill="#fff2a8" opacity=".7"/>' % x
b = title('Simultaneous: at the same moment') + lamp(160) + lamp(640) + clock(400, 300, 70, 100, 300) + T(400, 540, 'one clock, both lamps lit together', 's')
put(TM, 'term.20', b)

# term.21 balance stone vs earth
b = title('More mass') + thin(400, 190, 400, 470, INK, 8) + rect(320, 470, 160, 30, BROWN, 6)
b += thin(180, 380, 620, 250, INK, 8)
b += thin(180, 380, 140, 450, INK, 3) + thin(180, 380, 220, 450, INK, 3) + el(180, 455, 70, 12, '#d9a441')
b += thin(620, 250, 580, 310, INK, 3) + thin(620, 250, 660, 310, INK, 3) + el(620, 315, 70, 12, '#d9a441')
b += earth(180, 380, 60).replace('', '') if False else ''
b += circ(180, 425, 28, '#555') if False else ''
b += earth(180, 392, 52) + circ(620, 295, 16, '#8f8f98')
b += T(180, 530, 'the Earth: huge mass', 's') + T(620, 400, 'a small stone', 's')
put(TM, 'term.21', b)

# term.22 water glass with zoom
b = title('Water is made of tiny parts')
b += poly([(90, 220), (270, 220), (245, 430), (115, 430)], '#cfe9f7') + poly([(95, 260), (265, 260), (245, 430), (115, 430)], '#7cc4ee') + T(180, 480, 'a glass of water', 's')
b += circ(580, 320, 150, '#fff') + ''.join(circ(480 + (k % 5) * 50 + (20 if (k // 5) % 2 else 0), 240 + (k // 5) * 45, 14, '#7cc4ee') for k in range(20))
b += thin(260, 330, 440, 320, INK, 3).replace('stroke-linecap', 'stroke-dasharray="8 7" stroke-linecap') + T(580, 520, 'zoom in: a crowd of tiny parts', 's')
put(TM, 'term.22', b)

# term.23 ball falls
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + circ(400, 880, 420, BLUE) + path('M250,500 q60,-40 120,-30 q30,30 -30,50z', GREEN, 3)
b += ball(400, 170, 40, RED) + arrow(400, 230, 400, 400) + arrow(400, 230, 400, 300) if False else ball(400, 170, 40, RED) + arrow(400, 230, 400, 420)
b += T(560, 280, 'gravity', 't') + T(560, 315, 'pulls it down', 's')
put(TM, 'term.23', b)

# term.25 GPS satellite
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(30, 12) + circ(400, 780, 400, BLUE) + path('M200,470 q60,-40 110,-20 q-20,40 -70,35z', GREEN, 3)
b += sat(400, 150, .9) + clock(520, 110, 24, 100, 300) 
b += thin(400, 190, 300, 380, '#ffd84a', 4) + thin(400, 190, 560, 380, '#ffd84a', 4)
b += rect(280, 380, 28, 50, '#334', 4) + path('M540,420 L600,420 L585,445 L555,445z', RED) + T(400, 80, 'GPS satellite', 't', col='#fff6e0')
put(TM, 'term.25', b, NIGHT)

# term.27 black hole ring
b = rect(0, 0, 800, 600, '#0a0a18', 0) + stars(45, 13)
b += circ(400, 300, 150, 'none').replace('class="o" ', 'class="o" ').replace('fill="none"', 'fill="#ff9a1f"').replace('class="o"', 'class="o" style="stroke:#ffd84a;stroke-width:6"') if False else '<circle cx="400" cy="300" r="140" fill="#ff9a1f" stroke="#ffd84a" stroke-width="3"/>' + '<circle cx="400" cy="300" r="115" fill="#000"/>'
b += T(400, 540, 'black hole', 't', col='#fff6e0')
put(TM, 'term.27', b, '#0a0a18')

# term.28 event horizon
b = rect(0, 0, 800, 600, '#0a0a18', 0) + stars(40, 14) + circ(400, 300, 130, '#000').replace('class="o"', 'class="o" style="stroke:#ffd84a;stroke-width:5"')
b += arrow(600, 160, 500, 240).replace('stroke:', '') if False else thin(600, 150, 510, 225, '#ffd84a', 5)
b += T(620, 135, 'event horizon', 't', col='#fff6e0') + T(400, 560, 'the edge: nothing comes back from inside', 's', col='#fff6e0')
b += clock(590, 400, 30, 100, 300)
put(TM, 'term.28', b, '#0a0a18')

# term.29 rubber sheet, deep dip
b = title('Mass bends spacetime')
pts = [(x, 270 + 160 * math.exp(-((x - 400) / 100) ** 2)) for x in range(60, 741, 10)]
b += f'<polygon class="o" points="{" ".join(f"{x},{y:.0f}" for x, y in pts)} 740,500 60,500" fill="#cfe6f7"/>'
for dy in (25, 55): b += f'<polyline points="{" ".join(f"{x},{y + dy:.0f}" for x, y in pts)}" fill="none" stroke="#7aa8cf" stroke-width="3"/>'
b += circ(400, 395, 36, '#555') + circ(570, 272, 16, GREEN)
b += T(400, 560, 'a marble rolls round the dip', 's') if False else T(400, 560, 'a marble curves round the dip', 's')
put(TM, 'term.29', b)

# term.31 egg whole and broken
b = title('Time runs one way') + el(160, 330, 60, 80, '#fff') + arrow(300, 330, 500, 330)
b += path('M590,380 Q600,330 650,340 Q710,330 710,390 Q700,430 640,430 Q580,430 590,380z', '#fff') + circ(650, 385, 30, '#f6c744') + path('M560,300 l30,-30 l20,25 l25,-30 l22,30', 'none', 5) if False else ''
b += path('M590,390 Q585,340 650,345 Q715,340 715,395 Q705,435 645,435 Q590,435 590,390z', '#fff') + circ(650, 390, 30, '#f6c744') + path('M520,420 Q540,370 590,380 Q585,420 520,420z', '#fff') + path('M720,420 Q760,370 740,350 Q700,380 720,420z', '#fff')
b += T(160, 450, 'whole egg', 's') + T(650, 480, 'broken egg', 's') + T(400, 540, 'we never see it jump back together', 's')
put(TM, 'term.31', b)

# term.32 ink spreading, three views
b = title('Ink spreads out')
for i, x in enumerate((140, 400, 660)):
    b += poly([(x - 80, 170), (x + 80, 170), (x + 65, 400), (x - 65, 400)], '#cfe9f7')
    if i == 0: b += circ(x, 220, 12, '#333')
    if i == 1:
        b += circ(x, 300, 42, '#6b6ba8').replace('class="o"', 'class="o" opacity=".5" style="stroke:none"') + ''.join(path(f'M{x},230 q{dx},50 {dx*.4},100', 'none', 4, '#333', 'opacity=".6"') for dx in (-30, 0, 30))
    if i == 2: b += poly([(x - 80, 170), (x + 80, 170), (x + 65, 400), (x - 65, 400)], '#9aa0d6').replace('class="o"', 'class="o" opacity=".75"')
b += arrow(235, 290, 305, 290) + arrow(495, 290, 565, 290)
b += T(400, 470, 'once spread out, it never gathers back', 's')
put(TM, 'term.32', b)

# term.33 rasam cup
b = table(450, '#c99a5b') + path('M280,320 L520,320 L490,440 Q400,470 310,440z', '#fff') + path('M520,350 Q580,350 570,395 Q560,420 495,415', 'none', 12) + el(400, 320, 120, 18, '#e8933b')
for x in (350, 400, 450): b += path(f'M{x},290 q-25,-40 0,-75 q25,-35 0,-70', 'none', 5, GREY)
b += arrow(560, 250, 700, 230) + arrow(240, 250, 100, 230) + T(400, 540, 'heat moves to the cooler air', 't') + title('A cup of hot rasam')
put(TM, 'term.33', b)

# term.34 battery to clock
b = title('Energy keeps it going')
b += rect(100, 240, 160, 110, '#4a8f3a', 10) + rect(260, 275, 20, 40, '#4a8f3a', 4) + T(180, 310, '+  -', 't', col=None) if False else rect(100, 240, 160, 110, '#4a8f3a', 10) + rect(260, 275, 20, 40, '#4a8f3a', 4) + rect(125, 265, 80, 60, '#f6c744', 4)
b += arrow(320, 295, 470, 295) + clock(600, 295, 90, 60, 300) + path('M180,330 l-12,-30 l24,0 l-12,30', '#fff', 1) if False else arrow(320, 295, 470, 295) + clock(600, 295, 90, 60, 300)
b += T(190, 410, 'battery', 's') + T(600, 440, 'ticking clock', 's') + T(400, 540, 'the battery gives it the energy to tick', 's')
put(TM, 'term.34', b)

# term.35 big bang cone
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(25, 15)
b += poly([(100, 300), (700, 120), (700, 480)], '#3a4a8a').replace('class="o"', 'class="o" style="stroke:#fff6e0"')
for k in range(1, 6):
    x = 100 + k * 100; h = k * 30; b += thin(x, 300 - h, x, 300 + h, '#6f8fc0', 2) if True else ''
b += circ(100, 300, 16, '#fff2a8') + T(100, 360, 'Big Bang', 't', 'start', col='#fff6e0') if False else circ(100, 300, 16, '#fff2a8') + T(120, 360, 'Big Bang', 't', 'start', col='#fff6e0')
b += arrow(300, 560, 700, 560).replace('stroke', 'stroke') if False else thin(300, 560, 690, 560, '#fff6e0', 4) + poly([(700, 560), (680, 548), (680, 572)], '#fff6e0') + T(500, 540, 'time', 's', col='#fff6e0')
b += T(580, 90, 'space keeps growing', 's', col='#fff6e0')
put(TM, 'term.35', b, NIGHT)

# term.37 apple wormhole
b = title('A wormhole picture')
b += circ(400, 320, 190, '#e8593b') + path('M400,140 q-10,-50 30,-70', 'none', 8, '#6b4a2b') + poly([(420, 110), (470, 80), (480, 120), (440, 130)], GREEN)
b += path('M260,320 C330,230 470,230 540,320', 'none', 26, INK) if False else ''
b += thin(260, 320, 540, 320, '#222', 22) if False else ''
b += path('M270,350 C330,260 470,260 530,350', 'none', 18, '#000') 
b += dot(270, 350, 12, '#ffd84a') + dot(530, 350, 12, '#ffd84a') + T(400, 540, 'a short tunnel joining two far points', 's') + T(270, 400, 'A', 't') + T(530, 400, 'B', 't')
put(TM, 'term.37', b)

# term.38 pulsar
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(35, 16) + '<circle cx="400" cy="300" r="190" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 8"/>'
b += poly([(400, 300), (640, 250), (640, 350)], '#fff2a8').replace('class="o"', 'class="o" opacity=".7" style="stroke:none"') + poly([(400, 300), (160, 250), (160, 350)], '#fff2a8').replace('class="o"', 'class="o" opacity=".7" style="stroke:none"')
b += circ(400, 300, 20, '#fff') + T(400, 560, 'pulsar: a beam that sweeps round like a lighthouse', 's', col='#fff6e0')
put(TM, 'term.38', b, NIGHT)

# term.42 laser chip
b = title('Quantum physics at work') + rect(60, 250, 100, 50, '#6b4a2b', 8) + thin(160, 275, 300, 275, RED, 5) + dot(400, 275, 12, INK) + circ(400, 275, 36, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:6 6"')
b += rect(520, 190, 200, 200, '#2f5d46', 12) + rect(560, 230, 120, 120, '#222', 6) + ''.join(thin(500, 220 + k * 40, 520, 220 + k * 40, INK, 6) for k in range(4))
b += arrow(440, 275, 470, 275) + T(110, 330, 'laser', 's') + T(400, 345, 'atom', 's') + T(620, 430, 'chip', 's') + T(400, 520, 'quantum physics', 't')
put(TM, 'term.42', b)

# term.43 satellite orbit
b = rect(0, 0, 800, 600, NIGHT, 0) + stars(30, 17) + earth(400, 330, 90) + '<circle cx="400" cy="330" r="200" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="8 8"/>'
b += sat(400, 130, .7) + thin(500, 115, 600, 150, '#fff6e0', 5) + poly([(610, 154), (588, 156), (596, 136)], '#fff6e0') + T(400, 570, 'an orbit: round and round again', 's', col='#fff6e0')
put(TM, 'term.43', b, NIGHT)

# term.44 reflection
b = title('Reflection') + thin(120, 400, 680, 400, INK, 10) + rect(120, 400, 560, 30, '#cfe6f7', 0)
b += dashed([(400, 400), (400, 160)], INK, 3)
b += arrow(150, 190, 390, 392).replace('marker-end="url(#a)"', '') if False else thin(190, 190, 392, 392, '#f6c744', 7) + thin(408, 392, 610, 190, '#f6c744', 7)
b += poly([(392, 392), (372, 380), (380, 372)], '#f6c744') if False else ''
b += T(260, 160, 'light in', 's') + T(560, 160, 'light out', 's') + T(400, 520, 'same angle in and out', 't') + T(400, 140, '', 's')
put(TM, 'term.44', b)

# term.45 electron in atom, electron in wire
b = title('Electrons')
b += circ(200, 310, 120, '#e6eef8').replace('class="o"', 'class="o" style="stroke-dasharray:8 8"') + dot(200, 310, 12, RED) + dot(320, 310, 10, BLUE) + T(200, 470, 'in an atom', 's')
b += path('M440,310 L640,310', 'none', 14, STEEL) + ''.join(dot(470 + k * 40, 310, 9, BLUE) for k in range(5)) + circ(700, 310, 40, YEL) + path('M690,350 l0,30 l20,0 l0,-30', 'none', 6)
b += arrow(470, 260, 620, 260) + T(540, 420, 'in a wire', 's')
put(TM, 'term.45', b)

# term.46 water tank pressure
b = title('Deeper, stronger push')
b += rect(220, 110, 360, 400, '#cfe9f7', 4) + rect(220, 150, 360, 360, '#7cc4ee', 4) + thin(220, 150, 580, 150, INK, 4) + circ(400, 490, 14, '#8f8f98')
for y, L in ((200, 25), (290, 60), (380, 100), (460, 140)):
    b += arrow(222, y, 222 - L - 20, y).replace('x2="', 'x2="') if False else ''
    b += arrow(160 + (140 - L) // 2 + 0, y, 160 + (140 - L) // 2 - L, y) if False else arrow(212, y, 212 - L - 20, y) + arrow(588, y, 588 + L + 20, y)
b += T(400, 570, 'deeper water pushes harder', 't')
put(TM, 'term.46', b)

# term.30 dark box with star and ?
b = rect(120, 100, 560, 400, '#222744', 16) + '<polygon points="400,200 418,262 482,262 430,300 450,362 400,325 350,362 370,300 318,262 382,262" fill="#fff2a8" stroke="#1f2440" stroke-width="4"/>'
b += T(520, 370, '?', 't', col='#fff6e0')
b += T(400, 560, 'what is inside the box?', 't')
put(TM, 'term.30', b)

# flow.p1 flat-lay
b = title('For: do two clocks stay together?')
b += rect(60, 130, 200, 320, '#334', 24) + rect(76, 160, 168, 260, '#9ec9e8', 6) + T(160, 270, '10:42', 't') + T(160, 310, '17 s', 's') + T(160, 500, 'phone', 's')
b += clock(400, 270, 95, 60, 300) + thin(400, 270, 400, 190, RED, 3) + T(400, 420, 'clock with', 's') + T(400, 448, 'second hand', 's')
b += rect(560, 150, 190, 270, '#fff', 4) + ''.join(thin(560, y, 750, y, '#cfe3f2', 2) for y in range(190, 420, 30)) + T(655, 480, 'paper', 's')
b += poly([(530, 520), (740, 520), (755, 535), (740, 550), (530, 550)], YEL) + rect(505, 520, 28, 30, PINK, 5) + T(630, 585, 'pencil', 's') if False else poly([(570, 515), (740, 515), (755, 530), (740, 545), (570, 545)], YEL) + rect(545, 515, 28, 30, PINK, 5)
put(TM, 'flow.p1', b)

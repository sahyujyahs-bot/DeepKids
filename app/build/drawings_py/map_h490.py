"""Code-drawn pictures (batch h490) for Science units: 'Spot it around you' objects and activity set-up cards.
Flat everyday objects and plain diagrams; nothing here is a map or a real place.
python3 app/build/drawings_py/map_h490.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap

INK, W, CREAM, PAPER = '#1f2440', '#ffffff', '#fff6e0', '#fffdf5'
RED, ORG, YEL, BLUE, GREEN, BROWN, TAN, GREY, LGREY, SKY = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#a0693a', '#e3d3a0', '#9aa0b4', '#d9dce6', '#bfe3f5'
TICK, CROSS = '#2a9d5c', '#d7263d'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra='', col=INK): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=22, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=22, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return txt(400, 44, s, 26, w=800)
def tick(x, y, s=1): return f'<path d="M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}" fill="none" stroke="{TICK}" stroke-width="{7*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, s=1): return ln(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, CROSS, 7 * s) + ln(x + 12 * s, y - 12 * s, x - 12 * s, y + 12 * s, CROSS, 7 * s)
def g(body, x=0, y=0, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pencil(x, y, ang=0, L_=110):
    return g(rect(0, -9, L_, 18, YEL, 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5) + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(L_, -9, 16, 18, '#e8798a', 3.5), x, y, 1, ang)
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 24, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def card(x, y, w=100, h=140, fill=PAPER, rot=0, inner=''):
    return g(rect(-w / 2, -h / 2, w, h, fill, 3.5, 8) + inner, x, y, 1, rot)
def bg(col): return f'<rect width="800" height="600" fill="{col}"/>'
def ground(y, col): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{col}"/>'

# ======================= spot it around you =======================
U = 'sci.materials.testing-materials.L3'
# coir rope coil
P = []; N = 900
for i in range(N + 1):
    t = i / N; r = 36 + 150 * t; a = t * 3.1 * 2 * math.pi
    P.append((400 + r * math.cos(a), 300 + r * .8 * math.sin(a)))
d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in P)
body = ground(0, '#efe2c3') + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#b98a52" stroke-width="35" stroke-linecap="round" stroke-linejoin="round"/>'
for i in range(0, N, 7):
    x, y = P[i]; x2, y2 = P[min(i + 1, N)]; a = math.atan2(y2 - y, x2 - x) + 1.0
    body += ln(x - 9 * math.cos(a), y - 9 * math.sin(a), x + 9 * math.cos(a), y + 9 * math.sin(a), '#7a5330', 2.5)
x, y = P[-1]; body += pth(f'M{x},{y} q18,-6 30,10 M{x},{y} q14,10 26,22 M{x+2},{y-4} q20,-18 34,-6', 'none', 3, '', '#7a5330')
put(U, 'spot.6', body)

# milk packet with a notch
body = ground(0, '#e9f1fa')
body += poly([(250, 110), (550, 110), (572, 300), (550, 490), (250, 490), (228, 300)], '#ffffff', 5, '')
body += rect(250, 110, 300, 34, '#cfe6f7', 4) + rect(250, 456, 300, 34, '#cfe6f7', 4)
for x in range(262, 548, 22): body += ln(x, 118, x + 8, 138, '#9bc3e0', 2.5) + ln(x, 464, x + 8, 484, '#9bc3e0', 2.5)
body += pth('M250,300 Q300,270 350,300 T450,300 T550,300', 'none', 3, '', BLUE)
body += txt(400, 255, 'MILK', 54, BLUE, w=800).replace('stroke:#fff6e0;stroke-width:5px', 'stroke:#fff;stroke-width:0px')
# the notch: a small triangle cut into the top seal on the right
body += poly([(500, 110), (540, 110), (520, 134)], '#e9f1fa', 4)
body += arr(640, 80, 540, 116, INK, 5) + txt(660, 74, 'notch', 26, a='start')
put(U, 'spot.4', body)

# old cracked rubber band
body = ground(0, '#efe2c3')
body += '<ellipse cx="400" cy="300" rx="230" ry="150" fill="none" stroke="#1f2440" stroke-width="62"/>'
body += f'<ellipse cx="400" cy="300" rx="230" ry="150" fill="none" stroke="#c98a4b" stroke-width="52"/>'
rnd = random.Random(4)
for k in range(15):
    a = k / 15 * 2 * math.pi + .2; cx, cy = 400 + 230 * math.cos(a), 300 + 150 * math.sin(a)
    nx, ny = math.cos(a) / 230, math.sin(a) / 150; nn = math.hypot(nx, ny); nx /= nn; ny /= nn
    px, py = cx - nx * 22, cy - ny * 22; qx, qy = cx + nx * (6 + 10 * (k % 3) / 2), cy + ny * (6 + 10 * (k % 3) / 2)
    body += pth(f'M{px:.0f},{py:.0f} L{(px+qx)/2+5:.0f},{(py+qy)/2-4:.0f} L{qx:.0f},{qy:.0f}', 'none', 3.5, '', '#5a3a1a')
body += arr(640, 130, 590, 178, INK, 5) + txt(650, 124, 'cracks', 26, a='start')
put(U, 'spot.7', body)

# silver drops on a lotus leaf
body = ground(0, '#cfe9f5')
body += pth('M400,70 C560,60 700,170 690,300 C680,440 540,540 400,530 C250,540 110,440 110,300 C100,170 250,60 400,70Z', '#6fb26a', 4)
for k in range(14):
    a = k / 14 * 2 * math.pi; body += ln(400, 300, 400 + 270 * math.cos(a), 300 + 210 * math.sin(a), '#4d8f4a', 2.5)
body += circ(400, 300, 12, '#4d8f4a', 2)
for x, y, r in ((300, 220, 34), (470, 200, 22), (520, 330, 40), (360, 380, 26), (250, 330, 16), (440, 440, 18), (580, 240, 14), (400, 290, 14)):
    body += circ(x, y, r, '#e6edf2', 3.5) + f'<ellipse cx="{x-r*.35:.0f}" cy="{y-r*.4:.0f}" rx="{r*.28:.0f}" ry="{r*.18:.0f}" fill="#fff" transform="rotate(-30 {x-r*.35:.0f} {y-r*.4:.0f})"/>'
put(U, 'spot.2', body)

# coir doormat at a doorstep
U = 'sci.materials.using-materials.L3'
body = ground(0, '#d9d4c8') + rect(40, 420, 720, 150, '#b9b3a4', 4) + rect(40, 30, 720, 392, '#c98a4b', 4)
body += rect(160, 60, 480, 360, '#a96f3a', 4) + ln(400, 60, 400, 420, INK, 3) + circ(380, 250, 10, YEL, 3) + circ(420, 250, 10, YEL, 3)
body += rect(40, 400, 720, 36, '#8f897c', 4)
body += poly([(220, 470), (580, 470), (630, 560), (170, 560)], '#a8763f', 5)
body += poly([(236, 480), (564, 480), (604, 550), (196, 550)], '#bf8a52', 3)
rnd = random.Random(2)
for k in range(150):
    t, u = rnd.random(), rnd.random(); y = 484 + u * 62; xl = 236 - 40 * u; xr = 564 + 40 * u; x = xl + t * (xr - xl)
    body += ln(x, y, x + rnd.uniform(-7, 7), y + rnd.uniform(4, 9), '#6b4421', 2)
put(U, 'spot.4', body)

# salt cubes under a magnifier
U = 'sci.the-very-small.atoms.L3'
def cube3(x, y, s, f=('#ffffff', '#e8eef5', '#cdd7e3'), sw=3):
    t, r, l = f
    return poly([(x, y - s), (x + s * .87, y - s * .5), (x, y), (x - s * .87, y - s * .5)], t, sw) + poly([(x - s * .87, y - s * .5), (x, y), (x, y + s), (x - s * .87, y + s * .5)], l, sw) + poly([(x + s * .87, y - s * .5), (x, y), (x, y + s), (x + s * .87, y + s * .5)], r, sw)
body = ground(0, '#d9c6a6')
for x, y, s in ((120, 440, 14), (160, 500, 12), (230, 540, 15), (90, 340, 12), (330, 520, 11), (520, 540, 13), (640, 470, 14), (700, 540, 12), (80, 160, 13), (700, 130, 12), (640, 580, 10)):
    body += cube3(x, y, s, sw=2.5)
body += ln(520, 380, 660, 540, INK, 40) + ln(520, 380, 660, 540, '#7a5330', 30)
body += circ(400, 270, 190, '#f3f8fb', 14, 'style="stroke:#8d93a8"') + circ(400, 270, 197, 'none', 4)
body += '<clipPath id="lens"><circle cx="400" cy="270" r="180"/></clipPath><g clip-path="url(#lens)">'
for x, y, s in ((330, 220, 62), (450, 250, 54), (380, 340, 58), (500, 350, 36), (300, 330, 30)):
    body += cube3(x, y, s)
body += '</g>'
put(U, 'spot.2', body)

# comb over paper scraps
U = 'sci.electricity.storing-charge.L5'
body = ground(0, '#f1e6cf') + ground(430, '#c99a62') + ln(0, 430, 800, 430, INK, 4)
body += rect(140, 120, 520, 56, '#e8793b', 4, 12)
for x in range(160, 650, 22): body += rect(x, 176, 12, 60, '#e8793b', 3, 4)
for x, y, rot, s in ((200, 300, 15, 1), (320, 330, -20, .9), (420, 280, 30, 1.1), (520, 320, -10, .9), (590, 290, 25, .8)):
    body += g(rect(-14, -10, 28, 20, W, 3, 2), x, y, s, rot)
for x, y, rot in ((240, 410, 20), (340, 420, -15), (460, 414, 40), (560, 418, -30), (160, 418, 0), (640, 420, 10)):
    body += g(rect(-14, -9, 28, 18, W, 3, 2), x, y, 1, rot)
put(U, 'spot.5', body)

# torch beside camera on a shelf
body = ground(0, '#f1e6cf') + rect(40, 420, 720, 30, '#c99a62', 4) + rect(40, 450, 720, 24, '#a9793f', 4) + ground(474, '#f1e6cf')
# torch lying on the shelf
body += rect(80, 358, 210, 54, '#e8793b', 4, 14) + rect(290, 346, 40, 78, '#c9ced9', 4, 6) + rect(330, 338, 40, 94, '#e6edf2', 4, 6) + ln(100, 385, 270, 385, '#f6c744', 3)
body += circ(350, 385, 18, '#fff3a0', 3)
# camera
body += rect(430, 270, 280, 150, '#2b2f45', 4, 16) + rect(450, 252, 70, 26, '#5a5f7a', 4, 6) + circ(570, 345, 62, '#5a5f7a', 5) + circ(570, 345, 42, '#1f2440', 4) + circ(570, 345, 20, '#4aa3df', 3) + circ(555, 330, 6, W, 0)
body += rect(660, 285, 30, 20, YEL, 3, 4)
put(U, 'spot.2', body)

# a long spring on a wooden door
U = 'sci.forces.measuring-forces.L3'
body = ground(0, '#d9d4c8') + rect(0, 0, 300, 600, '#b9b3a4', 4) + rect(300, 30, 440, 560, '#c98a4b', 5) + rect(300, 30, 40, 560, '#8f5a2c', 4)
for x in (440, 540, 640): body += ln(x, 30, x, 590, '#a9733a', 3)
body += rect(332, 130, 18, 80, GREY, 3, 4) + rect(332, 400, 18, 80, GREY, 3, 4) + circ(660, 330, 12, YEL, 3) + rect(630, 316, 50, 28, '#c9ced9', 3, 8)
sx0, sx1, sy, n = 70, 330, 300, 26
d = 'M' + ' L'.join(f'{sx0 + (sx1 - sx0) * k / n:.1f},{sy + (-34 if k % 2 else 34)}' for k in range(n + 1))
body += circ(54, 300, 12, GREY, 4) + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#c9ced9" stroke-width="4" stroke-linejoin="round"/>' + circ(336, 300, 10, GREY, 4)
put(U, 'spot.3', body)

# a well with a bucket on a rope
U = 'sci.forces.push-and-pull.L3'
body = ground(0, '#cfe9f5') + ground(420, '#b7c98a')
body += elp(400, 400, 210, 54, '#a89c82', 5) + rect(190, 400, 420, 100, '#c9b99a', 0) + ln(190, 400, 190, 500, INK, 5) + ln(610, 400, 610, 500, INK, 5)
for y in (432, 466): body += pth(f'M190,{y} Q400,{y+40} 610,{y}', 'none', 2.5, '', '#8f8470')
for x in range(230, 590, 60): body += ln(x, 420 + (x % 120) / 6, x, 495 + (x % 120) / 6, '#8f8470', 2.5)
body += pth('M190,500 Q400,560 610,500', 'none', 5) + elp(400, 400, 210, 54, 'none', 5) + elp(400, 404, 176, 38, '#27333f', 0)
body += rect(205, 150, 24, 250, BROWN, 4) + rect(571, 150, 24, 250, BROWN, 4) + poly([(190, 150), (400, 70), (610, 150)], '#c0584a', 5) + rect(205, 150, 390, 18, BROWN, 4)
body += rect(205, 220, 390, 22, '#8f5a2c', 4) + rect(380, 168, 40, 58, '#c9ced9', 4, 6)
body += ln(400, 236, 400, 296, INK, 6) + ln(400, 236, 400, 296, '#d9b46a', 3)
body += pth('M366,330 L434,330 L424,392 L376,392Z', '#c9ced9', 5) + ln(366, 330, 400, 296, INK, 4) + ln(434, 330, 400, 296, INK, 4)
put(U, 'spot.2', body)

# a cut log showing growth rings
U = 'sci.plants.water-transport.L3'
body = ground(0, '#cfd9b0')
body += f'<ellipse cx="400" cy="300" rx="250" ry="245" fill="#6b4421" stroke="{INK}" stroke-width="5"/>'
rnd = random.Random(5)
for i, r in enumerate(range(236, 8, -17)):
    jx, jy = rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2)
    P = [(400 + 14 - r * .06 + (r) * math.cos(a) * (1 + .03 * math.sin(3 * a + i)), 300 + r * math.sin(a) * (1 + .03 * math.cos(2 * a + i))) for a in [k * math.pi / 30 for k in range(61)]]
    body += f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in P)}Z" fill="{["#e6c28a", "#d9a866"][i % 2]}" stroke="#8f5a2c" stroke-width="2.5"/>'
body += circ(412, 300, 7, '#6b4421', 0)
body += pth('M412,300 L560,250', 'none', 3, '', '#6b4421') + pth('M412,300 L600,330', 'none', 3, '', '#6b4421')
put(U, 'spot.5', body)

# a sprouting potato in a basket
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L3'
body = ground(0, '#efe2c3')
def potato(x, y, rx, ry, rot, sprouts=()):
    b = elp(x, y, rx, ry, '#c9a06a', 4, rot) + ''.join(circ(x + dx, y + dy, 3.5, '#7a5330', 0) for dx, dy in ((-rx * .3, -ry * .3), (rx * .35, ry * .2), (0, ry * .45)))
    for sx, sy, ex, ey in sprouts:
        b += ln(sx, sy, ex, ey, INK, 13) + ln(sx, sy, ex, ey, '#e8f2c0', 7)
    return b
body += potato(330, 340, 100, 70, -10) + potato(480, 330, 95, 64, 12, ((470, 280, 500, 190), (500, 292, 560, 220), (455, 282, 430, 205))) + potato(400, 380, 90, 56, 0)
body += potato(290, 300, 60, 44, 20, ((280, 262, 250, 190), (300, 262, 320, 190)))
body += ''.join(elp(x, y, 11, 6, '#a6c85a', 2.5, r) for x, y, r in ((500, 190, 0), (562, 220, 40), (430, 205, -40), (250, 190, -30), (321, 190, 30)))
# the basket: woven
body += poly([(150, 380), (650, 380), (600, 560), (200, 560)], '#c98a4b', 5)
for y in range(410, 560, 30): body += ln(160 + (y - 380) / 6, y, 640 - (y - 380) / 6, y, '#8f5a2c', 3)
body += ''.join(ln(160 + k * 48, 380, 205 + k * 39, 560, '#8f5a2c', 2.5) for k in range(11))
body += rect(140, 368, 520, 26, '#a9733a', 5, 12)
put(U, 'spot.3', body)

# an orange street light at dusk
U = 'sci.the-very-small.atoms.L3'
body = f'<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f66"/><stop offset=".6" stop-color="#8a5a8c"/><stop offset="1" stop-color="#f0a070"/></linearGradient><radialGradient id="gl"><stop offset="0" stop-color="#ffb347" stop-opacity=".9"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient></defs><rect width="800" height="600" fill="url(#dk)"/>'
body += ground(520, '#3a3550') + rect(0, 520, 800, 8, '#57506e', 0)
body += circ(470, 170, 190, 'url(#gl)', 0)
body += rect(392, 160, 16, 380, '#2b2f45', 4) + pth('M400,200 Q400,150 460,140', 'none', 12, '', INK) + pth('M400,200 Q400,150 460,140', 'none', 6, '', '#4a4f6a')
body += pth('M430,150 L520,140 Q500,176 470,178 Q440,170 430,150Z', '#3a3f5a', 4) + pth('M444,164 Q480,190 512,160 Q490,172 444,164Z', '#ffb347', 3)
body += rect(374, 540, 52, 14, '#2b2f45', 3, 4)
for x, y, r in ((90, 120, 3), (200, 70, 2.5), (620, 90, 3), (700, 160, 2.5), (300, 150, 2)): body += circ(x, y, r, '#fff6e0', 0)
put(U, 'spot.3', body)

# amber drops of gum on tree bark
U = 'sci.body.immune-system.L3'
body = ground(0, '#d6e2c0') + rect(150, 0, 500, 600, '#7a5330', 5)
rnd = random.Random(8)
for k in range(9):
    x = 180 + k * 55 + rnd.uniform(-8, 8); body += pth(f'M{x},0 Q{x+rnd.uniform(-20,20)},300 {x+rnd.uniform(-14,14)},600', 'none', 7, '', '#4d3319')
for k in range(14):
    x, y = rnd.uniform(170, 630), rnd.uniform(20, 580); body += ln(x, y, x + rnd.uniform(-6, 6), y + 26, '#a9784a', 4)
def gum(x, y, r, drip):
    d = f'M{x-r},{y} Q{x-r},{y-r*1.3} {x},{y-r*1.3} Q{x+r},{y-r*1.3} {x+r},{y} Q{x+r*.9},{y+drip*.4} {x+r*.3},{y+drip*.7} Q{x},{y+drip*1.1} {x-r*.3},{y+drip*.7} Q{x-r*.9},{y+drip*.4} {x-r},{y}Z'
    return pth(d, '#f0a128', 4) + f'<ellipse cx="{x-r*.35:.0f}" cy="{y-r*.6:.0f}" rx="{r*.22:.0f}" ry="{r*.34:.0f}" fill="#ffe8a8" transform="rotate(20 {x-r*.35:.0f} {y-r*.6:.0f})"/>'
body += gum(330, 150, 34, 90) + gum(470, 300, 42, 130) + gum(360, 440, 26, 50) + gum(540, 130, 20, 40) + gum(260, 320, 18, 30)
put(U, 'spot.5', body)

# a dosa browning on a black tava
U = 'sci.chemistry.bonds.L3'
body = ground(0, '#c99a62') + rect(0, 0, 800, 600, '#d9b27a', 0)
body += rect(560, 276, 230, 48, '#7a5330', 5, 22) + rect(500, 285, 70, 30, '#2b2f45', 4)
body += circ(310, 300, 270, '#2b2f45', 5) + circ(310, 300, 252, '#3a3f58', 3)
body += circ(310, 300, 215, '#f0c26a', 4)
rnd = random.Random(3)
for k in range(46):
    a = rnd.uniform(0, 2 * math.pi); r = 200 * math.sqrt(rnd.random()); x, y = 310 + r * math.cos(a), 300 + r * math.sin(a)
    body += elp(x, y, rnd.uniform(8, 20), rnd.uniform(6, 12), '#c07a2a', 0, rnd.uniform(0, 180))
for r in (60, 120, 180): body += f'<circle cx="310" cy="300" r="{r}" fill="none" stroke="#e0a64a" stroke-width="3" opacity=".7"/>'
put(U, 'spot.5', body)

# a steel bowl of thick white curd
U = 'sci.chemistry.bonds.L3'
body = ground(0, '#efe2c3') + ground(420, '#c99a62')
body += pth('M120,260 Q130,470 400,480 Q670,470 680,260Z', '#c9ced9', 5)
body += elp(400, 260, 280, 60, '#e6edf2', 5) + elp(400, 266, 252, 44, '#fffdf5', 3)
body += pth('M160,262 Q250,200 400,206 Q550,200 640,262 Q520,300 400,302 Q280,300 160,262Z', '#fffdf5', 3)
body += pth('M240,250 Q320,230 400,240', 'none', 3, '', '#d9d4c8') + pth('M450,246 Q520,236 580,254', 'none', 3, '', '#d9d4c8')
body += pth('M180,320 Q190,420 330,440', 'none', 9, '', '#f4f6fa')
put(U, 'spot.6', body)

# a pressure cooker on a gas stove
U = 'sci.materials.using-materials.L3'
body = ground(0, '#efe2c3') + rect(60, 480, 680, 120, '#2b2f45', 5, 6) + rect(60, 470, 680, 22, '#5a5f7a', 4, 4)
def cooker(x, y):
    b = rect(x - 130, y - 150, 260, 150, '#c9ced9', 5, 10) + rect(x - 140, y - 190, 280, 46, '#a8aebf', 5, 12) + rect(x - 14, y - 222, 28, 36, '#2b2f45', 4, 6) + rect(x - 8, y - 244, 16, 24, '#e8593b', 3, 4)
    b += rect(x - 210, y - 130, 82, 24, '#2b2f45', 4, 10) + rect(x + 128, y - 130, 82, 24, '#2b2f45', 4, 10) + rect(x - 40, y - 210, 80, 16, '#2b2f45', 4, 8)
    b += ln(x - 100, y - 120, x - 100, y - 20, W, 6) + ln(x - 100, y - 120, x - 100, y - 20, '#e6edf2', 3)
    return b
body += cooker(400, 392)
# burner and flame
body += rect(240, 450, 320, 14, '#5a5f7a', 3, 6) + rect(250, 436, 20, 14, '#5a5f7a', 3, 3) + rect(530, 436, 20, 14, '#5a5f7a', 3, 3)
for fx in (290, 340, 400, 460, 510): body += pth(f'M{fx-12},450 Q{fx-10},430 {fx},414 Q{fx+10},430 {fx+12},450Z', '#6fb8ee', 3)
body += pth('M392,150 q-14,-24 6,-44 M410,130 q22,-18 4,-46 M376,120 q-24,-12 -10,-40', 'none', 6, '', '#9aa0b4')
put(U, 'spot.2', body)

# a pale daytime Moon over rooftops
U = 'sci.forces.four-forces.L5'
body = f'<defs><linearGradient id="dsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb7e6"/><stop offset="1" stop-color="#d6ecf7"/></linearGradient><clipPath id="mn"><circle cx="540" cy="190" r="70"/></clipPath></defs><rect width="800" height="600" fill="url(#dsk)"/>'
body += '<circle cx="540" cy="190" r="70" fill="#dbe4ee"/><g clip-path="url(#mn)"><rect x="540" y="110" width="90" height="160" fill="#f7f9fc"/><ellipse cx="540" cy="190" rx="38" ry="70" fill="#f7f9fc"/></g>' + circ(540, 190, 70, 'none', 3)
body += '<g opacity=".7"><circle cx="170" cy="140" r="34" fill="#fff"/><circle cx="215" cy="130" r="42" fill="#fff"/><circle cx="265" cy="145" r="30" fill="#fff"/><rect x="150" y="140" width="140" height="36" fill="#fff"/></g>'
body += rect(0, 420, 800, 180, '#b9b3a4', 5)
for x, y, w, h, c in ((-10, 380, 220, 220, '#d98e6a'), (190, 410, 200, 190, '#e6c28a'), (370, 370, 230, 230, '#9cc2d6'), (580, 400, 240, 200, '#d9a0b0')):
    body += rect(x, y, w, h, c, 5)
body += rect(40, 340, 54, 44, '#2b2f45', 4, 8) + rect(60, 330, 14, 12, '#2b2f45', 3, 2)
body = body.replace(rect(40, 340, 54, 44, '#2b2f45', 4, 8) + rect(60, 330, 14, 12, '#2b2f45', 3, 2), elp(110, 344, 38, 40, '#2b2f45', 4) + rect(100, 300, 20, 10, '#2b2f45', 3, 2))
body += rect(430, 330, 40, 42, '#e6edf2', 4, 4) + ln(500, 330, 500, 372, INK, 4) + ln(480, 330, 520, 330, INK, 4) + ln(500, 330, 500, 300, INK, 4)
for x, y in ((230, 470), (400, 450), (520, 470), (640, 480)): body += rect(x, y, 46, 60, '#fff6e0', 3.5, 4)
put(U, 'spot.2', body)

# a honeycomb hanging from a branch
U = 'sci.making-things.biomimicry.L3'
body = ground(0, '#cfe9f5')
body += pth('M0,90 Q200,70 400,86 Q600,100 800,70', 'none', 40, '', INK) + pth('M0,90 Q200,70 400,86 Q600,100 800,70', 'none', 30, '', '#8f5a2c')
body += pth('M270,92 Q250,260 340,430 Q400,520 470,430 Q560,260 530,96Z', '#f2b83a', 5)
def hexc(x, y, r, f='#ffd566'): return poly([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], f, 2.5)
r = 24; dx, dy = r * 1.732, r * 1.5
body += '<clipPath id="cmb"><path d="M270,92 Q250,260 340,430 Q400,520 470,430 Q560,260 530,96Z"/></clipPath><g clip-path="url(#cmb)">'
for j in range(14):
    for i in range(10):
        x = 250 + i * dx + (dx / 2 if j % 2 else 0); y = 100 + j * dy
        body += hexc(x, y, r - 1, '#ffd566' if (i + j) % 7 else '#e89a2a')
body += '</g>' + pth('M270,92 Q250,260 340,430 Q400,520 470,430 Q560,260 530,96Z', 'none', 5)
put(U, 'spot.7', body)

# a tray of colourful glass bangles
U = 'sci.materials.properties.L3'
body = ground(0, '#f1e6cf') + rect(90, 90, 620, 430, '#8f5a2c', 5, 18) + rect(112, 112, 576, 386, '#7a1f3a', 4, 10)
cols = ['#e8593b', '#4aa3df', '#5fae4a', '#8a4fb3', '#f6c744', '#e8798a', '#2a9d9d']
k = 0
for row in range(3):
    for c in range(4):
        x, y = 190 + c * 140, 190 + row * 110; col = cols[k % 7]; k += 1
        for dd in (0, 10, 20):
            body += f'<circle cx="{x+dd}" cy="{y+dd*.4:.0f}" r="52" fill="none" stroke="{INK}" stroke-width="16"/><circle cx="{x+dd}" cy="{y+dd*.4:.0f}" r="52" fill="none" stroke="{col}" stroke-width="9"/>'
        body += f'<path d="M{x-40},{y-26} A48,48 0 0 1 {x-8},{y-50}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".8"/>'
put(U, 'spot.5', body)

# a steel bowl of risen idli batter
U = 'sci.what-is-life.inside-a-cell.L4'
body = ground(0, '#efe2c3') + ground(430, '#c99a62')
body += pth('M110,250 Q120,450 400,460 Q680,450 690,250Z', '#c9ced9', 5)
body += pth('M120,264 C140,60 660,60 680,264 Q520,300 400,300 Q280,300 120,264Z', '#fffdf5', 5)
rnd = random.Random(11)
for i in range(40):
    x = rnd.uniform(190, 610); y = rnd.uniform(110, 260)
    if ((x - 400) / 230) ** 2 + ((y - 270) / 170) ** 2 < 1: body += circ(x, y, rnd.uniform(4, 11), '#f1eadb', 2)
body += pth('M110,250 Q400,330 690,250', 'none', 6, '', INK) + rect(100, 236, 600, 22, '#e6edf2', 5, 10)
body += pth('M140,320 Q150,420 300,445', 'none', 9, '', '#f4f6fa')
put(U, 'spot.4', body)

# a glass bottle with a cork stopper
U = 'sci.what-is-life.cells.L3'
body = ground(0, '#efe2c3') + ground(500, '#c99a62')
body += pth('M330,500 Q310,500 310,470 L310,300 Q310,250 350,230 L350,130 L450,130 L450,230 Q490,250 490,300 L490,470 Q490,500 470,500Z', '#bfe3d0', 5)
body += pth('M330,480 L470,480', 'none', 3, '', '#8fc3ab') + rect(322, 330, 156, 120, '#fffdf5', 3, 4)
body += poly([(344, 86), (456, 86), (448, 150), (352, 150)], '#d9a866', 5)
for x, y in ((380, 104), (420, 120), (400, 138), (364, 128), (436, 100)): body += circ(x, y, 3, '#8f5a2c', 0)
body += pth('M332,300 Q330,260 350,240', 'none', 6, '', '#e6f6ee') + pth('M326,380 L326,470', 'none', 6, '', '#e6f6ee')
put(U, 'spot.5', body)

# a cut apple with a brown surface
U = 'sci.changes.reversible-and-irreversible.L5'
body = ground(0, '#efe2c3') + ground(470, '#c99a62') + elp(400, 480, 220, 24, '#a9793f', 0)
body += pth('M400,150 C300,90 130,130 130,300 C130,430 260,500 340,490 Q400,470 460,490 C540,500 670,430 670,300 C670,130 500,90 400,150Z', '#d63a3a', 5)
body += pth('M400,170 C310,125 170,160 170,300 C170,410 280,462 340,452 Q400,436 460,452 C520,462 630,410 630,300 C630,160 490,125 400,170Z', '#fff2cf', 3)
body += pth('M240,230 C300,200 380,260 360,340 C350,400 280,420 230,380 C190,340 200,260 240,230Z', '#b9783c', 0, 'opacity=".75"') + pth('M470,300 C520,250 590,290 580,350 C570,400 500,410 480,370 C460,340 450,320 470,300Z', '#b9783c', 0, 'opacity=".65"')
body += elp(400, 300, 38, 74, '#e8d9a8', 3) + elp(400, 300, 20, 54, '#f7efd0', 0)
body += elp(386, 310, 7, 12, '#4d3319', 2.5, -15) + elp(414, 310, 7, 12, '#4d3319', 2.5, 15)
body += pth('M400,150 Q404,100 440,72', 'none', 8, '', '#7a5330')
put(U, 'spot.5', body)

# a cart with heaps of vegetables
def cart(heaps, wheelcol='#5a3a1a', body_col='#c98a4b'):
    b = ln(560, 330, 740, 290, BROWN, 14) + ln(560, 330, 740, 290, '#c98a4b', 7)
    b += poly([(120, 330), (600, 330), (570, 440), (150, 440)], body_col, 5) + ''.join(ln(130 + k * 64 + k * 0, 330, 160 + k * 60, 440, '#8f5a2c', 3) for k in range(8))
    b += rect(110, 322, 500, 16, '#8f5a2c', 4, 6)
    b += circ(240, 490, 62, '#2b2f45', 5) + circ(240, 490, 50, '#c9ced9', 3) + circ(240, 490, 8, INK, 0) + ''.join(ln(240, 490, 240 + 50 * math.cos(a * math.pi / 4), 490 + 50 * math.sin(a * math.pi / 4), '#8d93a8', 3) for a in range(8))
    b += rect(150, 436, 180, 12, '#8f5a2c', 4, 4) + ln(500, 440, 500, 540, INK, 7) + ln(560, 440, 560, 540, INK, 7) + ln(470, 540, 590, 540, INK, 7)
    return b
U = 'sci.materials.sorting-materials.L3'
body = ground(0, '#efe2c3') + ground(540, '#c9b99a')
def heap(x, y, n, r, cols, seed):
    rnd = random.Random(seed); b = ''
    for row in range(n):
        for c in range(n - row):
            cx = x + (c - (n - row - 1) / 2) * r * 1.9 + rnd.uniform(-3, 3); cy = y - row * r * 1.6
            b += circ(cx, cy, r, cols[(row + c) % len(cols)], 3)
    return b
body += cart(None)
body += heap(220, 318, 5, 26, ['#e8393b', '#d63a3a'], 1) + heap(380, 318, 5, 24, ['#9b4fa8', '#b565c0'], 2) + heap(530, 318, 4, 28, ['#c9a06a', '#d9b27a'], 3)
body = body.replace(ln(560, 330, 740, 290, BROWN, 14) + ln(560, 330, 740, 290, '#c98a4b', 7), '')
body = ln(570, 330, 740, 290, INK, 14) + ln(570, 330, 740, 290, '#c98a4b', 7) + body
put(U, 'spot.3', body)

# crates of graded mangoes: three crates, one size of mango in each
body = ground(0, '#efe2c3') + ground(520, '#c9b99a')
def mango(x, y, s, col):
    return g(pth('M-32,0 C-34,-26 -10,-36 14,-30 C38,-24 42,2 28,22 C14,40 -22,36 -32,0Z', col, 4) + pth('M-8,-30 Q-4,-42 8,-46', 'none', 4, '', '#4d8f4a') + '<path d="M-18,-12 Q-10,-24 4,-24" fill="none" stroke="#fff" stroke-width="3" opacity=".6" stroke-linecap="round"/>', x, y, s)
def crate(x, y, s, cols):
    w, h = 230, 150
    per = int((w - 20) // (62 * s)); b = ''
    step = (w - 28) / per
    for row in range(3):
        for c in range(per - (row % 2)):
            b += mango(x + 14 + (c + .5 + (row % 2) * .5) * step, y + 14 - row * 34 * s, s, cols[(c + row) % len(cols)])
    b += rect(x, y + 20, w, h - 20, '#c98a4b', 5) + ''.join(ln(x + 8, y + 20 + k * (h - 20) / 3, x + w - 8, y + 20 + k * (h - 20) / 3, '#8f5a2c', 3) for k in (1, 2))
    return b
body += crate(30, 400, 1.15, ['#f2b83a', '#e8793b']) + crate(285, 400, .85, ['#f2b83a', '#a6c85a']) + crate(540, 400, .6, ['#f2b83a', '#e8793b', '#a6c85a'])
put(U, 'spot.6', body)

# a cart piled with metal things
U = 'sci.materials.magnetic-materials.L3'
body = ground(0, '#efe2c3') + ground(540, '#c9b99a')
def pot(x, y, s=1): return g(pth('M-46,0 L-52,-70 L52,-70 L46,0Z', '#b9bdc9', 4) + rect(-60, -82, 120, 14, '#9aa0b4', 4, 6) + rect(-72, -50, 22, 10, '#9aa0b4', 3, 4) + rect(50, -50, 22, 10, '#9aa0b4', 3, 4), x, y, s)
def tin(x, y, s=1): return g(rect(-26, -64, 52, 64, '#e8793b', 4, 4) + ln(-26, -48, 26, -48, INK, 3) + ln(-26, -16, 26, -16, INK, 3), x, y, s)
def bucket(x, y, s=1): return g(pth('M-50,-80 L50,-80 L38,0 L-38,0Z', '#9aa0b4', 4) + pth('M-52,-80 Q0,-150 52,-80', 'none', 4) + rect(-54, -88, 108, 12, '#c9ced9', 4, 5), x, y, s)
body += ln(570, 330, 740, 290, INK, 14) + ln(570, 330, 740, 290, '#c98a4b', 7)
body += bucket(210, 330, 1.15) + pot(370, 330) + tin(470, 330) + tin(535, 330, .85)
body += rect(150, 190, 12, 120, '#9aa0b4', 3, 5).replace('<rect', '<rect transform="rotate(25 156 250)"', 1) + g(rect(-4, -90, 8, 100, '#7a7f94', 3, 3), 300, 250, 1, -15)
body += poly([(120, 330), (600, 330), (570, 440), (150, 440)], '#c98a4b', 5) + ''.join(ln(130 + k * 62, 330, 160 + k * 58, 440, '#8f5a2c', 3) for k in range(8))
body += rect(110, 322, 500, 16, '#8f5a2c', 4, 6)
body += circ(240, 490, 62, '#2b2f45', 5) + circ(240, 490, 50, '#c9ced9', 3) + circ(240, 490, 8, INK, 0) + ''.join(ln(240, 490, 240 + 50 * math.cos(a * math.pi / 4), 490 + 50 * math.sin(a * math.pi / 4), '#8d93a8', 3) for a in range(8))
body += rect(150, 436, 180, 12, '#8f5a2c', 4, 4) + ln(500, 440, 500, 540, INK, 7) + ln(560, 440, 560, 540, INK, 7) + ln(470, 540, 590, 540, INK, 7)
put(U, 'spot.5', body)

# a row of shops with wavy tin roofs
U = 'sci.forces.changing-motion.L3'
body = ground(0, '#bfe3f5') + ground(470, '#b9b3a4') + rect(0, 462, 800, 12, '#8f897c', 4)
def wavyroof(x, w, y, col):
    d = f'M{x-14},{y+34}'
    n = int((w + 28) // 28)
    d = f'M{x-14},{y}' + ''.join(f' q7,-14 14,0 t14,0' for _ in range(n)) + f' L{x-14+28*n},{y+34} L{x-14},{y+34}Z'
    return pth(d, col, 4) + ''.join(ln(x - 14 + 28 * k + 14, y - 8, x - 14 + 28 * k + 14, y + 32, '#7a5330', 2) for k in range(n))
for x, w, wall, shut in ((20, 240, '#e6c28a', '#e8593b'), (260, 250, '#9cc2d6', '#f6c744'), (510, 270, '#d9a0b0', '#5fae4a')):
    body += rect(x, 230, w, 232, wall, 5) + wavyroof(x, w, 200, '#9aa0b4')
    body += rect(x + 24, 290, w - 48, 172, shut, 4) + ''.join(ln(x + 24, 290 + k * 22, x + w - 24, 290 + k * 22, INK, 2) for k in range(1, 8))
    body += rect(x + 20, 252, w - 40, 30, W, 4, 4)
put(U, 'spot.5', body)

# a duck's webbed foot on soft mud
U = 'sci.animals.animal-bodies.L4'
body = ground(0, '#8a6a4a') + '<rect width="800" height="600" fill="#7a5a3c"/>'
rnd = random.Random(6)
for i in range(30): body += elp(rnd.uniform(0, 800), rnd.uniform(0, 600), rnd.uniform(20, 50), rnd.uniform(6, 14), '#6b4e33', 0)
def footprint(x, y, rot, s, col='#5a3f26'):
    return g(pth('M0,60 L-20,0 L-80,-70 Q-50,-90 -22,-72 Q-6,-92 0,-96 Q6,-92 22,-72 Q50,-90 80,-70 L20,0Z', col, 3, '', '#4a321d'), x, y, s, rot)
body += footprint(170, 470, -20, .7) + footprint(610, 130, 15, .6)
# the foot itself, seen from above: three long toes with rounded tips, joined by a web with scooped edges
web = 'M-20,60 L-110,-60 Q-120,-80 -100,-86 Q-60,-70 -48,-96 Q-30,-108 -20,-96 Q-8,-70 0,-76 Q8,-70 20,-96 Q30,-108 48,-96 Q60,-70 100,-86 Q120,-80 110,-60 L20,60Z'
foot = pth('M-24,40 Q-26,110 -20,150 L20,150 Q26,110 24,40Z', '#f2a34a', 5) + pth(web, '#f28c28', 5)
foot += ''.join(pth(f'M0,40 L{tx},{ty}', 'none', 15, '', INK) + pth(f'M0,40 L{tx},{ty}', 'none', 8, '', '#e8793b') for tx, ty in ((-96, -66), (0, -84), (96, -66)))
body += g(foot, 400, 300, 1.5, 0)
put(U, 'spot.7', body)

# a bowl of curd in a kitchen corner
U = 'sci.habitats.habitats.L3'
body = rect(0, 0, 800, 600, '#f1e6cf', 0) + rect(0, 0, 330, 600, '#e8d8b5', 0) + ln(330, 0, 330, 380, '#b9a784', 4) + rect(330, 0, 470, 380, '#dfe8d0', 0)
body += rect(0, 380, 800, 40, '#a9793f', 5) + rect(0, 420, 800, 180, '#8f5a2c', 5) + ln(260, 420, 260, 600, INK, 4) + ln(540, 420, 540, 600, INK, 4) + circ(240, 470, 7, YEL, 3) + circ(280, 470, 7, YEL, 3)
body += ln(0, 380, 330, 380, INK, 5)
body += pth('M290,300 Q296,384 400,386 Q504,384 510,300Z', '#c0584a', 5) + elp(400, 300, 110, 24, '#e8b0a4', 5) + elp(400, 302, 94, 17, '#fffdf5', 3)
body += rect(560, 240, 150, 140, '#c9ced9', 5, 6) + elp(635, 240, 75, 16, '#e6edf2', 5) + rect(70, 210, 80, 100, '#c0584a', 5, 4)
put(U, 'spot.8', body)

# a green crack in an old wall
U = 'sci.habitats.habitats.L3'
body = rect(0, 0, 800, 600, '#c9b99a', 0)
bw, bh = 130, 60
for r in range(10):
    for c in range(-1, 7):
        x = c * bw + (bw / 2 if r % 2 else 0); body += rect(x, r * bh, bw, bh, ['#d98e6a', '#cf7f5a', '#e09a78'][(r * 3 + c) % 3], 3.5)
crack = 'M430,0 L400,90 L440,170 L396,260 L430,330 L390,420 L420,520 L400,600'
body += f'<path d="{crack}" fill="none" stroke="#2a2018" stroke-width="30" stroke-linejoin="round"/><path d="{crack}" fill="none" stroke="#5fae4a" stroke-width="16" stroke-linejoin="round"/>'
rnd = random.Random(4)
for k in range(26):
    y = 20 + k * 22; x = 415 + (-14 if k % 2 else 14) + rnd.uniform(-8, 8)
    body += elp(x, y, rnd.uniform(9, 16), rnd.uniform(5, 8), ['#6fbf5a', '#3f8f3a', '#8fd06a'][k % 3], 2.5, rnd.uniform(-60, 60))
put(U, 'spot.1', body)

# layered hills seen from a road
U = 'sci.sky.moons-asteroids-comets.L5'
body = '<defs><linearGradient id="hs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ec9e8"/><stop offset="1" stop-color="#f8e4c0"/></linearGradient></defs><rect width="800" height="600" fill="url(#hs)"/>'
for i, (y, col, amp) in enumerate(((250, '#9fb4d0', 30), (290, '#86a0c0', 36), (330, '#6f8fa8', 40), (370, '#5f8a6a', 44), (410, '#4f7a55', 40))):
    d = f'M0,{y} ' + ' '.join(f'Q{x+50},{y-amp*(1 if (x//100+i)%2 else .4)} {x+100},{y+(i%3)*4}' for x in range(0, 800, 100)) + f' L800,600 L0,600Z'
    body += pth(d, col, 3.5)
body += poly([(260, 600), (540, 600), (430, 440), (390, 440)], '#8f897c', 5) + ln(400, 450, 400, 480, YEL, 5) + ln(401, 505, 402, 545, YEL, 6) + ln(405, 565, 408, 600, YEL, 7)
put(U, 'spot.4', body)

# ======================= set-up cards =======================
def table(x, y, colw, rowh, nrows, head_fill='#dfe9f7'):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x; cols = []
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cols.append(cx + cw / 2); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b, (lambda r, c: (cols[c], y + r * rowh + rowh / 2))

# Leave or Stay: sixteen cards in a pile
U = 'sci.animal-behaviour.foraging-and-survival.L5'
body = ground(0, '#c99a62')
rnd = random.Random(9)
for k in range(16):
    body += card(400 + rnd.uniform(-48, 48), 300 + rnd.uniform(-34, 34) - k * 2.5, 220, 300, PAPER if k % 2 else '#fff', rnd.uniform(-12, 12))
body += card(400, 262, 220, 300, PAPER, 3, ln(-80, -100, 80, -100, '#c9d8ee', 3) + ''.join(ln(-80, -50 + j * 34, 80, -50 + j * 34, '#c9d8ee', 3) for j in range(6)) + rect(-80, -125, 160, 14, '#e8793b', 0, 4))
body += txt(400, 560, '16 cards', 28, w=800)
put(U, 'setup.g1.0', body)

# a marble on a tray on a table
U = 'sci.motion.newtons-laws.L5'
body = ground(0, '#f1e6cf') + rect(40, 380, 720, 34, '#c99a62', 5) + rect(80, 414, 28, 170, '#a9793f', 5) + rect(692, 414, 28, 170, '#a9793f', 5)
body += poly([(180, 340), (620, 340), (590, 380), (210, 380)], '#c9ced9', 5) + poly([(180, 340), (620, 340), (610, 352), (190, 352)], '#e6edf2', 3)
body += circ(400, 322, 18, '#4aa3df', 4) + f'<path d="M388,314 A14,14 0 0 1 400,306" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
body += txt(400, 250, 'marble', 26) + arr(400, 262, 400, 296, INK, 3) + txt(300, 450, 'tray', 26) + arr(330, 436, 350, 392, INK, 3) + txt(400, 540, 'table', 26)
put(U, 'setup.a4.0', body)

# a bowl with beans being doubled
U = 'sci.animal-behaviour.foraging-and-survival.L5'
def bowl(x, y, nb, s=1, seed=1):
    r = random.Random(seed); b = pth('M-110,-30 Q-100,70 0,74 Q100,70 110,-30Z', '#c9ced9', 4.5) + ''
    pile = ''
    for i in range(nb):
        a, rr = r.uniform(0, 6.28), 70 * math.sqrt(r.random()); pile += elp(rr * math.cos(a) * 1.2, -34 + rr * math.sin(a) * .22 - r.random() * 8, 9, 5.5, '#c9805a' if i % 3 else '#e0a878', 2, r.uniform(0, 180))
    b += elp(0, -30, 112, 22, '#e6edf2', 4.5) + elp(0, -30, 96, 15, '#8d93a8', 0) + pile
    return g(b, x, y, s)
body = ground(0, '#f1e6cf') + ground(420, '#c99a62')
body += bowl(200, 360, 10, 1, 1) + bowl(600, 360, 20, 1, 2) + arr(340, 300, 460, 300, INK, 6) + txt(400, 270, 'doubles', 28) + txt(200, 480, 'some beans', 26) + txt(600, 480, 'twice as many', 26)
put(U, 'setup.a2.1', body)

# a ruler laid along a steel tray (seen from above)
U = 'sci.weather.natural-events.L4'
body = ground(0, '#c99a62')
body += rect(110, 150, 580, 330, '#c9ced9', 5, 26) + rect(140, 180, 520, 270, '#e6edf2', 3.5, 14)
rl = rect(150, 190, 500, 56, YEL, 4, 4)
for k in range(0, 51): rl += ln(160 + k * 9.6, 190, 160 + k * 9.6, 190 + (30 if k % 10 == 0 else 20 if k % 5 == 0 else 13), INK, 2)
body += rl + txt(400, 330, 'ruler along the long side', 26)
body += ln(150, 520, 650, 520, INK, 4) + ln(150, 508, 150, 532, INK, 4) + ln(650, 508, 650, 532, INK, 4) + txt(400, 566, 'length of the flat bottom', 24)
put(U, 'setup.a3.0', body)

# a table of burn rates and thrust (the headings only: the numbers are for the child to work out)
U = 'sci.motion.newtons-laws.L5'
body = notebook(60, 70, 680, 440)
tb, c = table(90, 110, [140, 140, 140, 140], 66, 6)
body += tb
for i, h in enumerate(('burn rate', 'thrust', 'weight', 'net force')): body += plain(*c(0, i), h, 22, w=700).replace('<text', '<text dy="8"')
body += pencil(690, 470, -35, 80)
put(U, 'setup.a3.1', body)

# the six cards shuffled in a pile
U = 'sci.the-very-small.light-as-particles.L5'
body = ground(0, '#c99a62')
rnd = random.Random(12)
for k, col in enumerate(('#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#9aa0b4', '#fff6e0')):
    inner = rect(-38, -50, 76, 50, col, 3, 4) + ''.join(ln(-38, 14 + j * 22, 38, 14 + j * 22, '#c9d8ee', 3) for j in range(2))
    body += card(230 + (k % 3) * 170 + rnd.uniform(-20, 20), 220 + (k // 3) * 190 + rnd.uniform(-15, 15), 150, 190, PAPER, rnd.uniform(-20, 20), inner)
body += txt(400, 560, 'six cards, shuffled', 28, w=800)
put(U, 'setup.a3.1', body)

# a tally chart with three rows
U = 'sci.frontiers.medicine-of-tomorrow.L4'
body = notebook(80, 70, 640, 440)
tb, c = table(120, 120, [300, 260], 80, 4)
body += tb
for r, h in enumerate(('3 dots match', '2 dots match', '1 dot matches'), 1): body += plain(*c(r, 0), h, 26, w=700).replace('<text', '<text dy="9"')
body += plain(*c(0, 0), 'cards that match', 24, w=700).replace('<text', '<text dy="8"') + plain(*c(0, 1), 'tally', 24, w=700).replace('<text', '<text dy="8"')
body += pencil(660, 470, -35, 80)
put(U, 'setup.a1.2', body)

# a finished chart pinned on a wall
U = 'sci.light.lasers.L4'
body = ground(0, '#e8d8b5')
tb, c = table(110, 150, [180, 200, 220], 60, 5, '#fff3c4')
body += rect(90, 100, 620, 390, PAPER, 4, 6) + tb
body += ''.join(plain(*c(0, i), h, 20, w=700).replace('<text', '<text dy="7"') for i, h in enumerate(('place', 'what the light does', 'which difference')))
for x, y in ((100, 108), (700, 108)): body += circ(x, y, 9, RED, 3)
for r in range(1, 5):
    for i in range(3): body += ln(c(r, i)[0] - 60, c(r, i)[1], c(r, i)[0] + 60, c(r, i)[1], '#c9d8ee', 5)
put(U, 'setup.p1.2', body)

# a drawing of the boat with arrows
U = 'sci.motion.newtons-laws.L5'
body = ground(0, '#f1e6cf') + rect(60, 330, 680, 230, '#7fb7e6', 5, 14)
body += pth('M60,350 Q130,334 200,350 T340,350 T480,350 T620,350 T740,350', 'none', 3, '', '#e6f1fb')
body += poly([(250, 300), (550, 300), (530, 350), (270, 350)], '#e8793b', 5) + poly([(250, 300), (550, 300), (545, 312), (255, 312)], '#f0a064', 3)
body += rect(200, 240, 10, 130, '#8f5a2c', 4, 3) + poly([(205, 360), (160, 380), (200, 412)], '#e6c28a', 4)
body += arr(230, 430, 120, 430, RED, 7) + txt(240, 480, 'paddle pushes water back', 21, RED)
body += arr(330, 260, 430, 260, BLUE, 7) + txt(380, 232, 'water pushes boat forward', 21, '#2a6fa8')
put(U, 'setup.a2.2', body)

# eight paper clues laid on a table
U = 'sci.sky.moons-asteroids-comets.L5'
body = ground(0, '#c99a62')
for k in range(8):
    x, y = 150 + (k % 4) * 166, 190 + (k // 4) * 200; r = [-5, 4, -3, 6, 3, -6, 5, -4][k]
    body += card(x, y, 140, 160, PAPER, r, ''.join(ln(-50, -40 + j * 26, 50, -40 + j * 26, '#c9d8ee', 3) for j in range(5)) + plain(0, -52, str(k + 1), 24, w=800).replace('<text', '<text fill="#e8793b"', 1))
body += txt(400, 560, 'one clue on each paper', 26, w=800)
put(U, 'setup.a3.0', body)

# a plate with four large dough eggs
U = 'sci.animals.animal-life-cycles.L5'
body = ground(0, '#c99a62') + elp(400, 330, 290, 190, '#f4f6fa', 5) + elp(400, 330, 230, 138, '#e6edf2', 3)
for x, y in ((320, 290), (470, 285), (330, 380), (480, 375)):
    body += elp(x, y, 46, 56, '#f0d9a0', 4, 0) + elp(x - 14, y - 20, 10, 16, '#fff3d0', 0, 20)
body += txt(400, 560, 'four big eggs', 28, w=800)
put(U, 'setup.a3.1', body)

# two sentences in a box with arrows (a force pair)
U = 'sci.motion.newtons-laws.L5'
body = notebook(70, 60, 660, 470)
body += rect(120, 110, 560, 150, W, 4, 10) + rect(120, 310, 560, 150, W, 4, 10)
body += plain(400, 160, 'The foot pushes', 28, w=700) + plain(400, 205, 'on the floor.', 28, w=700) + plain(400, 360, 'The floor pushes', 28, w=700) + plain(400, 405, 'on the foot.', 28, w=700)
body += arr(300, 268, 300, 302, INK, 6) + arr(500, 302, 500, 268, INK, 6) + plain(400, 292, 'a pair', 22, w=700)
put(U, 'setup.p1.1', body)

# the column of answers with one circled (the problem and its whys)
U = 'sci.order-chaos.cause-and-effect.L4'
body = notebook(150, 40, 500, 530)
body += rect(200, 70, 400, 56, '#fff3c4', 4, 8) + plain(400, 108, 'the problem', 26, w=700)
for k in range(5):
    y = 160 + k * 80
    body += rect(220, y, 360, 48, W, 4, 8) + plain(400, y + 32, f'answer {k + 1}', 24, w=600)
    if k < 4: body += arr(400, y + 50, 400, y + 78, INK, 4)
body += '<ellipse cx="400" cy="424" rx="190" ry="31" fill="none" stroke="#d7263d" stroke-width="6"/>'
put(U, 'setup.a3.2', body)

# a table with ten guesses and ticks
U = 'sci.sound.sound-moves.L5'
body = notebook(150, 30, 500, 550)
tb, c = table(190, 60, [90, 130, 100], 46, 11)
body += tb + plain(*c(0, 0), 'try', 20, w=700).replace('<text', '<text dy="7"') + plain(*c(0, 1), 'my guess', 20, w=700).replace('<text', '<text dy="7"') + plain(*c(0, 2), 'right?', 20, w=700).replace('<text', '<text dy="7"')
for r in range(1, 11):
    body += plain(*c(r, 0), str(r), 22, w=600).replace('<text', '<text dy="8"')
    body += tick(*c(r, 2), .7) if r in (1, 2, 4, 5, 7, 8, 10) else cross(*c(r, 2), .7)
    body += ln(c(r, 1)[0] - 36, c(r, 1)[1] + 6, c(r, 1)[0] + 36, c(r, 1)[1] + 6, '#c9d8ee', 4)
put(U, 'setup.a2.2', body)

# a page with three columns of notes
U = 'sci.what-is-real.consciousness.L4'
body = notebook(50, 50, 700, 500)
tb, c = table(80, 90, [210, 210, 210], 88, 5)
body += tb
for i, (a, b2) in enumerate((('what I saw it', 'sense or respond to'), ('signs that might', 'suggest feeling'), ('what I cannot', 'tell'))):
    x, y = c(0, i); body += plain(x, y - 6, a, 21, w=700) + plain(x, y + 22, b2, 21, w=700)
for r in range(1, 5):
    for i in range(3): body += ln(c(r, i)[0] - 70, c(r, i)[1] + 4, c(r, i)[0] + 70, c(r, i)[1] + 4, '#c9d8ee', 5)
put(U, 'setup.a3.1', body)

#MORE
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

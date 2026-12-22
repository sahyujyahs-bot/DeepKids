"""Code-drawn single objects, set-ups and plans (batch h513): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h513.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

W, CREAM, RED, ORG, YEL, BLUE, GREEN = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
STEEL, WOOD, SKY, NIGHT, GLASS, PAPER = '#aeb6c2', '#c9a36a', '#bfe3f5', '#1f2a5c', '#dff1fa', '#fbf3e0'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=None, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {"style=%sstroke-width:%s%s" % (chr(34), sw, chr(34)) if sw else ""} {extra}/>'
def C(x, y, r, f, extra=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def E(x, y, rx, ry, f, rot=0, extra=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, extra=''): return f'<polygon class="o" points="{pts(ps)}" fill="{f}" {extra}/>'
def Pa(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def L(x1, y1, x2, y2, w=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); n = 12 + w
    h = [(x2, y2), (x2 - n * math.cos(a - .45), y2 - n * math.sin(a - .45)), (x2 - n * math.cos(a + .45), y2 - n * math.sin(a + .45))]
    return L(x1, y1, x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a), w, col) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 44, s, 't')
def bg(col, y0=0, y1=600): return f'<rect x="0" y="{y0}" width="800" height="{y1 - y0}" fill="{col}"/>'
def table(y=470, col='#d9b887'): return R(0, y, 800, 600 - y, col, 0)
def glass(x, y, w, h, fill=None, lvl=.65, col='#f6c744'):
    """tumbler from above-front: top width w, bottom narrower"""
    b = w * .78; yl = y + h * (1 - lvl)
    body = f'<polygon points="{x},{y} {x + w},{y} {x + w - (w - b) / 2},{y + h} {x + (w - b) / 2},{y + h}" fill="{GLASS}" fill-opacity=".7"/>'
    if fill is not False:
        k = (yl - y) / h; xl = x + (w - b) / 2 * k; xr = x + w - (w - b) / 2 * k
        body += f'<polygon points="{xl:.1f},{yl:.1f} {xr:.1f},{yl:.1f} {x + w - (w - b) / 2},{y + h} {x + (w - b) / 2},{y + h}" fill="{fill or col}"/>'
    body += f'<polygon class="o n" points="{x},{y} {x + w},{y} {x + w - (w - b) / 2},{y + h} {x + (w - b) / 2},{y + h}" fill="none"/>'
    return body
def bowl(x, y, w, h, f='#e9c27a'):
    return f'<path class="o" d="M{x - w / 2},{y} L{x + w / 2},{y} C{x + w / 2},{y + h * 1.1} {x - w / 2},{y + h * 1.1} {x - w / 2},{y}Z" fill="{f}"/>'
def phone(x, y, w, h, screen=SKY):
    return R(x, y, w, h, '#2b2f45', 18) + R(x + 10, y + 22, w - 20, h - 44, screen, 4, 2.5) + C(x + w / 2, y + h - 11, 5, '#6b7088', 'style="stroke-width:1.5"')
def phone_sm(x, y, w, h): return phone(x, y, w, h)
def lamp(x, y, hgt=300, glow=True):
    s = ''
    s += R(x - 7, y, 14, hgt, '#55607a', 3) + R(x - 22, y + hgt - 10, 44, 14, '#55607a', 3)
    s += Pa(f'M{x},{y + 10} C{x},{y - 20} {x + 60},{y - 30} {x + 70},{y - 15}', 'none', 'style="stroke-width:10"')
    s += E(x + 78, y - 8, 22, 12, '#fff3b0') + P([(x + 52, y - 14), (x + 104, y - 14), (x + 94, y - 24), (x + 62, y - 24)], '#55607a')
    return s

# ---------- microbes: two covered cups wrapped in a towel in a steel box ----------
def cup(x, y, w=70, h=72, fill='#e9c27a'):
    return (f'<polygon class="o" points="{x},{y} {x + w},{y} {x + w - 10},{y + h} {x + 10},{y + h}" fill="{fill}"/>' + E(x + w / 2, y, w / 2, 8, '#f5ddb0'))
b = bg('#e8ecef') + table(470, '#d9b887')
b += R(130, 250, 540, 230, '#c6cdd6', 14) + R(130, 250, 540, 36, '#aeb6c2', 14) + R(110, 244, 580, 14, '#8f98a6', 6)
b += R(150, 300, 500, 170, '#e4505f', 20, extra='fill-opacity=".9"')
for i in range(5): b += Pa(f'M{175 + i * 100},308 L{175 + i * 100},462', 'none', 'style="stroke:#fff;stroke-width:7;opacity:.55"')
for x in (230, 400):
    b += cup(x, 335, 90, 90, '#f6e7c6') + E(x + 45, 335, 45, 10, '#fff') + R(x - 2, 322, 94, 14, '#7fc4a4', 6)
b += T(400, 120, 'Two covered cups in a towel, inside a steel box', 's') + T(400, 560, 'The towel and the box keep the warmth in', 's')
put('sci.microorganisms.microbes-everywhere.L4', 'setup.p1.1', b + title('A warm place'))

# ---------- sense of self: tally of wrong beans ----------
b = bg('#e7efe0') + table(430, '#d9b887')
b += R(250, 90, 300, 330, PAPER, 6) + T(400, 135, 'Wrong beans', 't')
for g_ in range(2):
    x0 = 285 + g_ * 130
    for k in range(4): b += L(x0 + k * 18, 175, x0 + k * 18, 235, 6)
    b += L(x0 - 8, 225, x0 + 62, 185, 6)
for k in range(3): b += L(290 + k * 18, 290, 290 + k * 18, 350, 6)
b += bowl(130, 380, 150, 70, '#d96f5a') + bowl(670, 380, 150, 70, '#7fb7a0')
for x, y in ((100, 372), (130, 380), (160, 372), (120, 360), (150, 358), (135, 345)): b += E(x, y, 11, 7, '#b5651d', 20)
for x, y in ((645, 372), (670, 380), (700, 372), (660, 358), (685, 360)): b += E(x, y, 11, 7, '#f1e3b5', -20)
b += T(130, 480, 'Bowl 1', 's') + T(670, 480, 'Bowl 2', 's')
put('sci.mind.sense-of-self.L4', 'setup.ch1.2', b + title('Count each wrong bean'))

# ---------- Newton: balloon zipping with a stream of air ----------
b = bg('#dff1fa')
for i, (y, l) in enumerate(((300, 200), (330, 240), (360, 190), (390, 160))):
    b += Pa(f'M{360 - l},{y} q40,-18 80,0 t80,0', 'none', 'style="stroke:#fff;stroke-width:8;opacity:.9"')
b += Pa('M290,330 C230,300 170,360 100,320', 'none', 'style="stroke:#9fcbe0;stroke-width:6;stroke-dasharray:3 14"')
b += f'<g transform="rotate(-8 520 270)">' + E(535, 270, 80, 62, RED) + P([(458, 272), (420, 252), (420, 292)], RED) + E(540, 245, 30, 14, '#fff', -10, 'style="opacity:.45;stroke:none"') + '</g>'
b += arrow(660, 160, 730, 120, INK, 6) + T(660, 200, 'moves this way', 's') + arrow(300, 460, 230, 500, '#4a8fb0', 6) + T(250, 540, 'air goes this way', 's')
put('sci.motion.newtons-laws.L5', 'spot.1', b + title('A balloon let go'))

# ---------- soil: three pinches on paper squares with labels ----------
b = bg('#efe6d2') + table(120, '#d9b887')
for i, (x, col, lab) in enumerate(((130, '#8a5a34', 'A'), (350, '#c79a62', 'B'), (570, '#4a3426', 'C'))):
    b += R(x, 190, 190, 190, PAPER, 4)
    for k, (dx, dy, r) in enumerate(((95, 150, 40), (70, 160, 22), (125, 162, 24), (95, 125, 22), (60, 140, 12), (135, 140, 14))):
        b += E(x + dx, 190 + dy - 20, r * 1.15, r * .7, col, 0, 'style="stroke-width:3"')
    b += T(x + 95, 230, lab, 't') + R(x + 40, 420, 110, 36, W, 6) + T(x + 95, 447, f'Soil {lab}', 's')
put('sci.planet-earth.soil-and-crops.L5', 'setup.a1.0', b + title('Three soils, side by side'))

# ---------- tomato in a pan with oil turning orange ----------
b = bg('#f0e4cf') + R(0, 420, 800, 180, '#6b6f7a', 0)
b += R(560, 330, 210, 34, '#3a3d4a', 16) + E(330, 360, 250, 100, '#4a4d5a') + E(330, 345, 232, 85, '#2f323d')
b += E(330, 350, 205, 70, '#e8883a') + E(330, 350, 205, 70, 'none', 0, 'style="stroke:none"')
for x, y, r in ((250, 340, 38), (350, 370, 34), (430, 335, 30), (310, 320, 26)):
    b += E(x, y, r, r * .6, '#d8402f', 12) + E(x + 3, y - 2, r * .45, r * .25, '#f4846a', 12, 'style="stroke:none"')
for x, y in ((280, 365), (405, 360), (210, 350)): b += E(x, y, 14, 7, '#f6a33a', 0, 'style="stroke-width:2"')
b += T(330, 520, 'Oil in the pan turns orange around the tomato', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'spot.2', b + title('Orange oil'))

# ---------- same bowl on a phone in black and white ----------
b = bg('#e9eef3')
b += phone(260, 70, 280, 470, '#ffffff') + R(280, 100, 240, 410, '#e8e8e8', 4, 2.5)
b += bowl(400, 290, 180, 100, '#bdbdbd')
for x, y, g_ in ((350, 280, '#777'), (400, 270, '#444'), (450, 282, '#999'), (375, 255, '#555'), (425, 252, '#8a8a8a')): b += C(x, y, 24, g_)
b += T(400, 440, 'Black and white', 's') + T(400, 572, 'The same bowl, seen with no colour', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.a3.1', b + title('Colour switched off'))

# ---------- solar panels beside a green tree ----------
b = bg(SKY) + C(690, 100, 44, YEL) + R(0, 480, 800, 120, '#c9bfa9', 0) + R(0, 470, 800, 16, '#a89d86', 0)
for k in range(8): b += L(690 + 62 * math.cos(k * .785), 100 + 62 * math.sin(k * .785), 690 + 78 * math.cos(k * .785), 100 + 78 * math.sin(k * .785), 5, '#f2a900')
b += P([(60, 470), (60, 470), (380, 470), (380, 470)], '#c9bfa9')
for i in range(3):
    x = 70 + i * 100
    b += P([(x, 440), (x + 90, 440), (x + 80, 390), (x - 10, 390)], '#2c5aa0') + L(x + 35, 390, x + 40, 440, 2.5, '#9fc2f0') + L(x - 5, 415, x + 85, 415, 2.5, '#9fc2f0')
b += L(60, 440, 360, 440, 6) + R(40, 440, 340, 30, '#a89d86', 2)
b += R(585, 290, 26, 190, '#8a5a34', 4) + C(598, 250, 85, '#4aa04a') + C(550, 285, 55, '#4aa04a') + C(646, 285, 55, '#4aa04a')
b += T(220, 530, 'Solar panels', 's') + T(598, 560, 'Tree', 's')
put('sci.plants.photosynthesis.L3', 'spot.7', b + title('Two ways to catch sunlight'))

# ---------- street lamp at dusk with moths ----------
def moth(x, y, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r})">' + P([(0, 0), (-20, -12), (-24, 6), (-6, 8)], '#b9a38a', 'style="stroke-width:2.5"') + P([(0, 0), (20, -12), (24, 6), (6, 8)], '#b9a38a', 'style="stroke-width:2.5"') + E(0, 3, 4, 10, '#7a6650', 0, 'style="stroke-width:2.5"') + '</g>')
b = f'<defs><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d3a7a"/><stop offset="1" stop-color="#e8885a"/></linearGradient></defs><rect width="800" height="600" fill="url(#d)"/>'
b += R(0, 520, 800, 80, '#3a3f55', 0) + C(520, 150, 120, '#fff3b0', 'style="stroke:none;opacity:.35"') + C(520, 150, 70, '#fff3b0', 'style="stroke:none;opacity:.4"')
b += R(293, 150, 14, 380, '#55607a', 3) + R(278, 515, 44, 14, '#55607a', 3) + Pa('M300,160 C300,100 420,60 500,110', 'none', 'style="stroke-width:12;stroke:#55607a"') + E(520, 130, 38, 16, '#fff7c8') + P([(480, 118), (560, 118), (545, 98), (495, 98)], '#55607a')
for x, y, r in ((470, 200, 20), (580, 190, -15), (520, 235, 5), (440, 150, -30), (610, 140, 25), (560, 100, 0)): b += moth(x, y, r)
b += T(400, 580, 'Moths circle round the lamp at dusk', 's')
put('sci.senses.more-senses.L5', 'spot.5', b + T(400, 44, 'A lamp at dusk', 't'))

# ---------- dark room with stars on the ceiling ----------
import random
rn = random.Random(3)
b = bg('#1a2147') + P([(0, 0), (800, 0), (680, 140), (120, 140)], '#0f1530') + P([(0, 0), (120, 140), (120, 520), (0, 600)], '#161c3d') + P([(800, 0), (680, 140), (680, 520), (800, 600)], '#161c3d') + R(120, 140, 560, 380, '#1c2350', 0) + P([(0, 600), (120, 520), (680, 520), (800, 600)], '#2a2f58')
b = bg('#10162f') + P([(0, 0), (800, 0), (640, 190), (160, 190)], '#1b2250') + P([(0, 0), (160, 190), (160, 470), (0, 600)], '#151b3c') + P([(800, 0), (640, 190), (640, 470), (800, 600)], '#151b3c') + R(160, 190, 480, 280, '#1a2147', 0) + P([(0, 600), (160, 470), (640, 470), (800, 600)], '#262c5a')
def star(x, y, r, col=YEL): return P([(x + r * math.sin(k * math.pi / 5) * (1 if k % 2 == 0 else .42), y - r * math.cos(k * math.pi / 5) * (1 if k % 2 == 0 else .42)) for k in range(10)], col, 'style="stroke-width:2.5"')
for x, y, r in ((150, 60, 12), (260, 100, 9), (380, 50, 14), (330, 130, 8), (470, 95, 12), (560, 55, 9), (640, 120, 11), (220, 40, 7), (520, 150, 8), (420, 160, 7)): b += star(x, y, r)
b += T(400, 262, 'Stars stuck on the ceiling', 's') + T(400, 570, 'The room is dark', 's')
put('sci.sky.stars-and-galaxies.L4', 'setup.ch1.1', b + T(400, 330, 'A dark room', 't') * 0)

# ---------- low orange Sun behind haze over a skyline ----------
b = f'<defs><linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b27a"/><stop offset="1" stop-color="#f7d9a8"/></linearGradient></defs><rect width="800" height="600" fill="url(#h)"/>'
b += C(420, 380, 78, '#f26a2a', 'style="stroke:none"') + C(420, 380, 120, '#f26a2a', 'style="stroke:none;opacity:.25"')
b += '<rect x="0" y="300" width="800" height="300" fill="#e9c9a4" opacity=".5"/>'
bl = [(40, 100, 270), (110, 70, 320), (170, 90, 240), (250, 60, 300), (300, 100, 200), (520, 80, 280), (590, 60, 330), (640, 110, 220), (730, 80, 300)]
for x, w, y in bl: b += R(x, y + 60, w, 600 - y - 60, '#6a5a6e', 0)
for x, w, y in bl:
    for yy in range(y + 80, 520, 40):
        for xx in range(x + 12, x + w - 12, 24): b += f'<rect x="{xx}" y="{yy}" width="10" height="14" fill="#f0d8a8" opacity=".8"/>'
b += '<rect x="0" y="560" width="800" height="40" fill="#4a3f55"/>'
b += T(400, 140, 'A low orange Sun behind the haze', 's')
put('sci.sky.stars-and-galaxies.L5', 'spot.5', b + title('Sunset over a city'))

# ---------- street lamp in mist with fading round glow ----------
b = bg('#c9d1d6')
for r, o in ((250, .12), (200, .16), (150, .22), (100, .3), (60, .5)): b += C(400, 200, r, '#fff6c8', f'style="stroke:none;opacity:{o}"')
b += R(393, 190, 14, 360, '#55607a', 3) + E(400, 180, 30, 16, '#fffbe0') + P([(366, 170), (434, 170), (420, 150), (380, 150)], '#55607a') + R(375, 545, 50, 14, '#55607a', 3)
b += T(400, 100, 'A bright centre that fades outwards', 's') + T(400, 585, 'A lamp seen through mist', 's')
put('sci.sky.the-sun.L4', 'spot.6', b + title('A glow in the mist'))

# ---------- soap bubble with bands of colour ----------
b = f'<defs><radialGradient id="sb" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff" stop-opacity=".5"/><stop offset="1" stop-color="#ffffff" stop-opacity=".1"/></radialGradient><clipPath id="bc"><circle cx="400" cy="320" r="190"/></clipPath></defs>'
b += bg('#a9d4ec') + C(660, 90, 50, YEL, 'style="stroke:none"') + L(610, 130, 560, 175, 6, '#f2a900', '8 12')
b += '<g clip-path="url(#bc)"><rect x="200" y="130" width="400" height="380" fill="#dff1fa" opacity=".6"/>'
for i, col in enumerate(('#e86ab0', '#a06ad8', '#4aa3df', '#4ac8a8', '#f6c744', '#f28c28', '#e8593b')):
    b += f'<ellipse cx="400" cy="{150 + i * 36}" rx="260" ry="12" fill="{col}" opacity=".55"/>'
b += '</g>' + C(400, 320, 190, 'url(#sb)') + E(330, 230, 36, 16, '#fff', -35, 'style="stroke:none;opacity:.85"')
b += T(400, 560, 'Bands of colour on a soap bubble in sunlight', 's')
put('sci.sound.adding-waves.L5', 'spot.5', b + title('A soap bubble'))

# ---------- a sum on paper ----------
b = bg('#efe6d2') + R(110, 110, 580, 360, PAPER, 6)
for y in range(170, 460, 40): b += L(130, y, 670, y, 2, '#b8d0e6')
b += f'<text x="400" y="250" text-anchor="middle" style="font:700 44px sans-serif;fill:#1f2440">343 ÷ (2 × 2.0)</text>'
b += f'<text x="400" y="330" text-anchor="middle" style="font:700 44px sans-serif;fill:#1f2440">= 343 ÷ 4</text>'
b += f'<text x="400" y="410" text-anchor="middle" style="font:700 44px sans-serif;fill:#1f2440">≈ 86</text>' + L(300, 420, 500, 420, 5, RED)
b += T(400, 530, 'The sum written out, line by line', 's')
put('sci.sound.adding-waves.L5', 'setup.a3.2', b + title('Work it out on paper'))

# ---------- phone paused on a frame with stopwatch overlay ----------
b = bg('#e9eef3') + phone(250, 60, 300, 480, '#2b3a55')
b += R(270, 120, 260, 300, '#6d86a8', 4, 2.5) + R(270, 120, 260, 300, 'none', 4)
b += R(290, 160, 120, 60, '#2b2f45', 8) + f'<text x="350" y="205" text-anchor="middle" style="font:700 34px monospace;fill:#7ae0a8">0:00.0</text>'
b += L(290, 440, 510, 440, 8, '#cfd6e2') + C(400, 440, 11, RED) + R(385, 458, 30, 20, '#2b2f45', 4) + L(380, 468, 420, 468, 0)
b += P([(380, 476), (380, 506), (404, 491)], '#cfd6e2', 'style="stroke-width:2"') + L(418, 478, 418, 504, 6, '#cfd6e2') + L(432, 478, 432, 504, 6, '#cfd6e2')
b += T(660, 280, 'Paused on', 's') + T(660, 308, 'one frame', 's') + arrow(600, 290, 540, 290, INK, 4)
put('sci.sound.waves.L5', 'setup.a3.2', b + title('Pause the video'))

# ---------- phone with a blue dot and lines up to satellites ----------
def sat(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect class="o" x="-44" y="-9" width="28" height="18" fill="#7fb7e6" style="stroke-width:3"/><rect class="o" x="16" y="-9" width="28" height="18" fill="#7fb7e6" style="stroke-width:3"/><rect class="o" x="-16" y="-14" width="32" height="28" rx="3" fill="{YEL}" style="stroke-width:3.5"/></g>')
b = bg('#0f1530')
for x, y in ((60, 40), (740, 60), (700, 300), (80, 260), (420, 30), (250, 60)): b += C(x, y, 2.5, '#fff', 'style="stroke:none"')
sats = [(130, 110, 12), (400, 80, -5), (670, 120, -15), (730, 270, -25)]
ph = (400, 440)
for x, y, r in sats: b += L(x, y + 14, ph[0], ph[1] - 150, 4, '#7ae0a8', '10 8')
for x, y, r in sats: b += sat(x, y, 1.0, r)
b += phone(300, 330, 200, 250, '#e8f1e0') + C(400, 440, 46, '#bfe3b0') + C(400, 440, 14, BLUE, 'style="stroke:#fff;stroke-width:5"')
b += T(650, 470, 'Blue dot: where', 's') + T(650, 498, 'the phone is', 's')
put('sci.space-time.time.L4', 'spot.3', b + title('A phone listens to satellites'))

# ---------- stone with glittering mica flakes ----------
b = bg('#e6d8b8') + table(420, '#cdb88c')
b += Pa('M150,420 C120,330 200,230 330,215 C470,195 640,250 660,350 C672,410 600,440 500,445 L230,445 C180,445 160,440 150,420Z', '#8f8a86')
for x, y, w in ((230, 330, 22), (310, 270, 18), (420, 255, 26), (520, 300, 20), (580, 370, 22), (350, 380, 24), (250, 400, 16), (470, 395, 18), (400, 320, 14)):
    b += P([(x, y - w * .5), (x + w, y - w * .2), (x + w * .8, y + w * .45), (x - w * .2, y + w * .4)], '#e8e2c8', 'style="stroke-width:2.5"')
for x, y in ((230, 330), (420, 255), (580, 370), (350, 380)): b += L(x - 20, y, x + 20, y, 3, '#fff') + L(x, y - 20, x, y + 20, 3, '#fff')
b += C(680, 110, 46, YEL, 'style="stroke:none"') + L(640, 150, 590, 200, 6, '#f2a900', '8 12')
b += T(400, 520, 'Flat flakes of mica catch the sunlight', 's')
put('sci.states.crystals.L5', 'spot.5', b + title('A glittering stone'))

# ---------- dark shirt with white salt lines on the back ----------
b = bg('#e9eef3')
b += Pa('M260,120 L340,90 C370,125 430,125 460,90 L540,120 L640,230 L580,285 L540,240 L540,520 L260,520 L260,240 L220,285 L160,230Z', '#2e3550')
b += Pa('M340,90 C370,125 430,125 460,90', 'none', 'style="stroke-width:5"')
for pts_ in (('M285,225 C340,205 420,245 515,215'), ('M280,285 C350,265 430,305 520,275'), ('M278,350 C350,330 440,370 522,340'), ('M300,420 C360,400 430,440 505,415')):
    b += f'<path d="{pts_}" fill="none" stroke="#f1f1ea" stroke-width="9" stroke-linecap="round" opacity=".9"/>'
b += Pa('M185,235 C200,225 215,230 225,245', 'none', 'style="stroke:#f1f1ea;stroke-width:7;opacity:.9"') + Pa('M605,235 C590,225 575,230 570,245', 'none', 'style="stroke:#f1f1ea;stroke-width:7;opacity:.9"')
b += T(400, 570, 'White lines of dried salt across the back', 's')
put('sci.states.dissolving.L5', 'spot.0', b + title('A dark shirt, back view'))

# ---------- water beads on a big leaf ----------
b = bg('#dce8d0')
b += Pa('M120,300 C180,120 560,70 700,260 C610,470 260,540 120,300Z', '#4a9a48') + Pa('M120,300 C300,290 500,270 690,262', 'none', 'style="stroke:#2f7a35;stroke-width:6"')
for k, (dx, dy) in enumerate(((220, 240), (300, 200), (400, 190), (500, 205), (590, 240), (250, 360), (340, 380), (440, 360), (540, 340), (200, 300), (630, 290))):
    pass
for x, y, r in ((230, 240, 18), (310, 195, 26), (410, 185, 14), (510, 205, 22), (600, 245, 16), (250, 365, 24), (350, 385, 15), (450, 360, 28), (550, 345, 18), (190, 310, 12), (640, 300, 12), (390, 320, 10), (480, 270, 12)):
    b += C(x, y, r, '#cfeaf7', 'style="stroke-width:2.5;fill-opacity:.8"') + E(x - r * .3, y - r * .35, r * .3, r * .18, '#fff', -30, 'style="stroke:none"')
b += T(400, 570, 'Round beads of water on a leaf after rain', 's')
put('sci.states.properties-of-water.L5', 'spot.1', b + title('Rain on a leaf'))

# ---------- glass of juice with three ice cubes floating low ----------
b = bg('#fbefd6') + table(500, '#d9b887')
b += glass(260, 140, 280, 350, '#f2a33a', .72)
yl = 140 + 350 * .28
for x, ang in ((330, -8), (420, 6), (490, -4)):
    b += f'<g transform="rotate({ang} {x} {yl + 18})">' + R(x - 32, yl - 14, 64, 56, '#e4f4fb', 8, 3, 'fill-opacity=".85"') + '</g>'
b += L(350, yl + 6, 400, yl + 6, 3, '#9fcbe0') + L(250, yl, 270, yl, 0)
b += T(400, 100, 'Three ice cubes float low in the juice', 's') + T(400, 560, 'Most of each cube sits under the surface', 's')
put('sci.states.properties-of-water.L5', 'spot.3', b + title('Ice in juice'))

# ---------- bar chart of four heights beside four strips ----------
b = bg('#efe6d2') + table(470, '#d9b887')
hs = (240, 170, 110, 60)
cols = ('#e8593b', '#f28c28', '#f6c744', '#5fae4a')
for i, h in enumerate(hs):
    x = 70 + i * 55
    b += R(x, 470 - h, 40, h, W, 2) + R(x, 470 - h, 40, 14, cols[i], 2) + T(x + 20, 500, f'{i + 1}', 's')
b += T(180, 548, 'Four strips', 's') + L(420, 100, 420, 470, 4, '#9b9484', '8 8')
b += L(470, 100, 470, 470, 5) + L(470, 470, 740, 470, 5)
for i, h in enumerate(hs):
    x = 500 + i * 62
    b += R(x, 470 - h, 46, h, cols[i], 3)
for y in range(150, 470, 60): b += L(462, y, 478, y, 3)
b += T(605, 548, 'Bar chart: one bar per strip', 's') + T(430, 90, 'Height of the wet part', 's', 'start') * 0
b += T(600, 110, 'Height reached', 's')
put('sci.states.properties-of-water.L5', 'setup.a2.2', b + title('Strips and their chart'))

# ---------- foggy street ----------
b = '<defs><radialGradient id="fg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e3e7e8" stop-opacity="1"/><stop offset=".45" stop-color="#e3e7e8" stop-opacity=".95"/><stop offset="1" stop-color="#e3e7e8" stop-opacity="0"/></radialGradient></defs>' + bg('#d3d8db')
b += P([(0, 600), (800, 600), (470, 300), (330, 300)], '#9ea5ab')
for y, w in ((560, 30), (480, 20), (410, 12)): b += R(400 - w / 2, y, w, 40 * (w / 30) + 10, '#e9e6d8', 0, 2)
for side in (-1, 1):
    for x, h, w, col in ((0, 380, 170, '#7f858e'), (170, 300, 120, '#9aa0a8'), (290, 220, 70, '#b4babf')):
        bx = x if side == -1 else 800 - x - w
        b += R(bx, 440 - h, w, h + 160, col, 0)
b += '<ellipse cx="400" cy="320" rx="260" ry="200" fill="url(#fg)"/>'
b += T(400, 570, 'The far end of the road is hidden in fog', 's')
put('sci.story-of-universe.big-bang.L4', 'spot.1', b + title('A foggy street'))

# ---------- ruler measuring depth of rava in a tumbler ----------
b = bg('#efe6d2') + table(500, '#d9b887')
b += glass(300, 140, 200, 360, '#f0dfae', .45)
b += R(402, 100, 40, 400, '#f6e08a', 3) * 0
b += R(520, 270, 36, 230, '#f6e08a', 3)
for k in range(0, 11): b += L(520, 500 - k * 22, 520 + (24 if k % 5 == 0 else 14), 500 - k * 22, 3)
for k in (0, 5, 10): b += T(580, 506 - k * 22, f'{k}', 's', 'start')
b += L(300, 500 - 160, 520, 500 - 160, 4, RED, '10 6') + arrow(480, 330, 480, 460, RED, 4) * 0
b += T(150, 340, 'Rava', 's') + L(190, 336, 330, 380, 3)
b += T(400, 570, 'A ruler measures how deep the rava is', 's')
put('sci.story-of-universe.big-bang.L4', 'setup.ch1.1', b + title('How deep is the rava?'))

# ---------- notebook with two columns for / against ----------
b = bg('#e7efe0') + R(110, 70, 580, 470, PAPER, 8) + R(110, 70, 36, 470, '#c9553a', 8)
for k in range(8): b += C(128, 110 + k * 55, 7, '#e7efe0', 'style="stroke-width:3"')
b += L(420, 150, 420, 520, 4) + L(160, 150, 670, 150, 4)
for y in range(190, 520, 40): b += L(165, y, 405, y, 2, '#b8d0e6') + L(435, y, 665, y, 2, '#b8d0e6')
b += T(290, 128, 'For', 't') + T(545, 128, 'Against', 't')
b += T(400, 575, 'One column for, one column against', 's')
put('sci.the-very-small.nucleus.L4', 'setup.p1.0', b)

# ---------- wavelength ladder, longest to shortest ----------
b = bg('#eef3f7')
def wave(x0, x1, y, wl, amp, col):
    d = f'M{x0},{y}'; x = x0
    while x < x1: d += f' q{wl / 4},{-amp} {wl / 2},0 t{wl / 2},0'; x += wl
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
for i, (wl, col, lab) in enumerate(((160, '#e8593b', 'longest wavelength'), (100, '#f28c28', ''), (60, '#5fae4a', ''), (36, '#4aa3df', 'shortest wavelength'))):
    y = 140 + i * 112
    b += R(60, y - 50, 680, 100, W, 10, 3) + wave(90, 600, y, wl, 26, col)
    b += L(90, y + 40, 90 + wl, y + 40, 3) + L(90, y + 33, 90, y + 47, 3) + L(90 + wl, y + 33, 90 + wl, y + 47, 3)
    if lab: b += T(720, y + 40, lab, 's', 'end')
b += T(690, 400, 'Rungs from top to bottom', 's') * 0
b += arrow(30, 130, 30, 480, INK, 4) + T(400, 580, 'Each rung: a shorter wavelength than the one above', 's')
put('sci.the-very-small.waves-of-matter.L5', 'setup.a3.3', b + title('The wavelength ladder'))

# ---------- bowl of rinse water tipped into a bucket ----------
b = bg('#e3edf2') + table(500, '#d9b887')
b += Pa('M450,300 L650,300 L630,500 L470,500Z', '#4a8fb0') + E(550, 300, 100, 14, '#6fb0d0') + Pa('M452,300 C440,300 430,290 440,285', 'none', 'style="stroke-width:6"') + Pa('M648,300 C660,300 670,290 660,285', 'none', 'style="stroke-width:6"')
b += E(550, 303, 92, 10, '#3a7a9a', 0, 'style="stroke:none"')
b += f'<g transform="rotate(40 250 180)">' + bowl(250, 180, 200, 100, '#e9c27a') + '</g>'
b += Pa('M330,248 C380,250 440,260 480,320', 'none', 'style="stroke:#6fb0d0;stroke-width:12"')
b += T(400, 560, 'Rinse water goes into the bucket, not down the drain', 's')
put('sci.water.saving-water.L5', 'setup.p1.1', b + title('Keep the rinse water'))

# ---------- road in rain with water rushing into a drain ----------
b = bg('#aeb9c4')
for x in range(30, 800, 52): b += L(x, 0, x - 24, 70, 3, '#e8f1f7') + L(x + 20, 120, x - 4, 190, 3, '#e8f1f7')
b += P([(0, 600), (800, 600), (800, 250), (0, 250)], '#6b707a') + R(0, 250, 800, 40, '#c9bfa9', 0) + R(0, 290, 800, 24, '#a89d86', 0)
b += R(0, 314, 800, 286, '#5a5f69', 0)
for x in range(30, 800, 140): b += R(x, 450, 70, 8, '#e8e0c8', 2, 0)
b += R(560, 306, 150, 32, '#2f323d', 4)
for x in range(575, 700, 22): b += L(x, 310, x, 334, 4, '#555a66')
for y in (350, 380, 410): b += Pa(f'M60,{y} C200,{y - 14} 340,{y + 14} 540,{y - 4}', 'none', 'style="stroke:#9fd0ea;stroke-width:6;opacity:.9"')
b += arrow(260, 370, 540, 340, '#2c7ab0', 6) + T(300, 440, 'Rainwater runs along the road', 's') * 0
b += T(400, 560, 'Rainwater rushes along the road into the drain', 's')
put('sci.water.water-sources-and-uses.L3', 'spot.6', b + title('A road in the rain'))

# ---------- foil on two books sloping down to a cup ----------
b = bg('#efe6d2') + table(470, '#d9b887')
b += R(80, 380, 150, 90, '#4a6fa5', 4) + R(80, 345, 150, 35, '#c9553a', 4) + R(80, 310, 150, 35, '#5fae4a', 4)
b += R(180, 470, 0, 0, '#fff')
b += P([(110, 306), (150, 286), (560, 420), (520, 440)], '#d5dbe3', 'style="stroke-width:4"')
b += L(135, 295, 540, 430, 3, '#fff')

b += f'<polygon class="o" points="540,415 640,415 630,490 550,490" fill="#f6e7c6"/>' + E(590, 415, 50, 8, '#fff')
b += Pa('M512,420 C525,445 545,440 555,418', 'none', 'style="stroke:#6fb0d0;stroke-width:6"')
b += T(200, 270, 'Foil', 's') + T(155, 520, 'Two books', 's') + T(590, 540, 'Cup', 's')
b += arrow(300, 330, 420, 375, INK, 4)
put('sci.weather.clouds-and-rain.L3', 'setup.ch1.0', b + title('A foil slope'))

# ---------- ribbon on a stick streaming in the wind ----------
b = bg('#dff1fa')
for y in (200, 260, 340, 400): b += Pa(f'M60,{y} q30,-14 60,0 t60,0', 'none', 'style="stroke:#fff;stroke-width:7;opacity:.9"')
b += R(150, 100, 14, 440, WOOD, 3) + C(157, 100, 12, '#e8c070') + R(100, 530, 114, 20, '#7a6a52', 4)
b += Pa('M165,120 C260,90 330,160 420,120 C500,90 570,150 650,125 L650,175 C570,200 500,140 420,170 C330,205 260,140 165,170Z', RED)
b += arrow(330, 330, 480, 330, '#4a8fb0', 6) + T(430, 370, 'wind', 's')
b += T(400, 570, 'The ribbon streams out steadily, one way', 's')
put('sci.weather.monsoon-and-oceans.L5', 'spot.4', b + title('A ribbon in the wind'))

# ---------- blue gas flame ring and cylinder regulator knob ----------
b = bg('#efe6d2') + R(0, 400, 800, 200, '#8a8f9a', 0)
b += R(60, 380, 400, 40, '#5a5f6a', 8) + E(260, 380, 150, 34, '#3a3d4a') + E(260, 380, 90, 20, '#2a2c36') + E(260, 380, 40, 9, '#55586a')
for k in range(16):
    a = k * 2 * math.pi / 16; x, y = 260 + 112 * math.cos(a), 380 + 26 * math.sin(a)
    b += Pa(f'M{x - 7:.0f},{y:.0f} C{x - 7:.0f},{y - 22:.0f} {x:.0f},{y - 30:.0f} {x:.0f},{y - 40:.0f} C{x + 2:.0f},{y - 26:.0f} {x + 8:.0f},{y - 20:.0f} {x + 7:.0f},{y:.0f}Z', '#4aa3df', 'style="stroke-width:2.5"') + Pa(f'M{x - 3:.0f},{y:.0f} C{x - 3:.0f},{y - 10:.0f} {x:.0f},{y - 14:.0f} {x:.0f},{y - 20:.0f} C{x + 2:.0f},{y - 12:.0f} {x + 4:.0f},{y - 8:.0f} {x + 3:.0f},{y:.0f}Z', '#cfeaff', 'style="stroke:none"')
b += R(560, 180, 150, 300, '#c9553a', 30) + R(610, 130, 50, 56, '#8a8f9a', 6) + R(590, 100, 90, 36, '#aeb6c2', 8) + C(635, 118, 22, '#e8c070') + L(635, 100, 635, 134, 4)
b += L(590, 120, 500, 150, 10, '#3a3d4a') + L(500, 150, 410, 400, 0)
b += T(260, 470, 'Gas flame ring', 's') + T(635, 520, 'Cylinder', 's') + T(635, 80, 'Regulator knob', 's')
put('sci.changes.fire.L3', 'spot.0', b + title('The kitchen stove'))

# ---------- both glasses stirred with different teaspoons ----------
def spoon(x, y, rot, col):
    return f'<g transform="rotate({rot} {x} {y})">' + R(x - 5, y, 10, 150, col, 4) + E(x, y - 4, 14, 20, col) + '</g>'
b = bg('#fbefd6') + table(500, '#d9b887')
b += glass(130, 180, 220, 320, '#f6e08a', .6) + glass(450, 180, 220, 320, '#f6e08a', .6)
b += spoon(250, 250, 15, '#aeb6c2') + spoon(570, 250, -15, '#c98a3a')
b += T(240, 120, 'Steel teaspoon', 's') + T(560, 120, 'Wooden teaspoon', 's') + T(400, 560, 'Stir both the same way, for the same time', 's')
put('sci.changes.kitchen-science.L5', 'setup.a1.1', b + title('Same stirring'))

# ---------- tap with a worn patch and a magnet ----------
b = bg('#e3edf2') + R(0, 460, 800, 140, '#c9bfa9', 0) + R(0, 450, 800, 14, '#a89d86', 0)
b += R(330, 150, 90, 28, '#aeb6c2', 6) * 0
b += Pa('M300,420 L300,230 C300,150 460,150 460,230 L460,260 L420,260 L420,235 C420,205 340,205 340,235 L340,420Z', STEEL) + R(280, 420, 200, 36, STEEL, 6)
b += R(330, 110, 80, 22, '#c9553a', 8) + R(364, 130, 12, 40, STEEL, 2)
b += E(320, 330, 20, 34, '#8a6a4a', 0, 'style="stroke-width:2.5"') + E(320, 330, 12, 22, '#b08a60', 0, 'style="stroke:none"')
b += Pa('M460,260 L420,260', 'none') + R(425, 260, 30, 18, '#8a8f9a', 2)
b += R(560, 310, 40, 100, '#e8593b', 4) + R(560, 310, 40, 40, '#4a6fa5', 4) + T(580, 342, 'N', 's') + T(580, 400, 'S', 's')
b += T(180, 330, 'Worn patch', 's') + L(250, 326, 296, 330, 3) + T(580, 450, 'Magnet', 's') + T(400, 560, 'Hold the magnet beside the worn patch', 's')
put('sci.chemistry.electrochemistry.L5', 'spot.5', b + title('A worn tap'))

# ---------- silk sarees folded in stacks on shelves ----------
b = bg('#efe6d2') + R(80, 70, 640, 470, '#b88a54', 6)
for y in (80, 240, 400): b += R(60, y + 150, 680, 14, '#8a6234', 3)
cols = ['#c9306b', '#2f8a5a', '#e8a31a', '#2b4aa0', '#8a3fa0', '#d9482e', '#1f7a8a', '#e86a9a']
import random as _r
rr = _r.Random(8)
for sh in range(3):
    y0 = 80 + sh * 160 + 150
    for st in range(4):
        x = 110 + st * 150; h = 0; n = rr.randint(3, 5)
        for k in range(n):
            c = cols[(sh * 3 + st + k) % 8]; hh = 24
            b += R(x, y0 - h - hh, 125, hh, c, 6) + R(x + 8, y0 - h - hh + 6, 109, 5, '#f6d98a', 2, 1.5)
            h += hh
b += T(400, 592, 'Bright silk sarees, folded in stacks on the shelves', 's')
put('sci.chemistry.polymers.L3', 'spot.1', b + title('A saree shop'))

# ---------- three bowls: cool, middle, warm ----------
b = bg('#fbefd6') + table(440, '#d9b887')
for i, (x, lab, col) in enumerate(((160, 'cool', '#bfe3f5'), (400, 'middle', '#d9e8c4'), (640, 'warm', '#f7c8a8'))):
    b += bowl(x, 330, 190, 95, '#f2f2f2') + E(x, 330, 95, 14, col) + T(x, 500, lab, 't')
b += E(160, 330, 95, 14, 'none') + T(160, 290, 'ice', 's') * 0
b += T(400, 570, 'The same amount in each bowl, set in a row', 's')
put('sci.chemistry.reaction-energy.L4', 'setup.a1.0', b + title('Three bowls in a row'))

# ---------- four nails on tissues in four cups on a shelf ----------
b = bg('#efe6d2') + R(40, 380, 720, 20, '#8a6234', 4) + R(40, 400, 720, 130, '#b88a54', 0)
for i in range(4):
    x = 70 + i * 175
    b += f'<polygon class="o" points="{x},260 {x + 130},260 {x + 112},380 {x + 18},380" fill="#f6e7c6"/>'
    b += P([(x + 12, 290), (x + 118, 290), (x + 108, 340), (x + 22, 340)], W, 'style="stroke-width:2.5"')
    b += R(x + 20, 304, 90, 8, '#9a8f86', 3, 3) + C(x + 110, 308, 6, '#9a8f86', 'style="stroke-width:3"')
    b += T(x + 65, 450, f'Cup {i + 1}', 's')
b += T(400, 150, 'Each nail lies on its own tissue in its own cup', 's') + T(400, 575, 'Four cups on a shelf', 's')
put('sci.chemistry.reaction-energy.L5', 'setup.p1.2', b + title('Four nails, four cups'))

# ---------- tide mark on a harbour wall with two water levels ----------
b = bg(SKY) + R(0, 110, 800, 30, '#a89d86', 0)
b += R(0, 140, 800, 260, '#9b958a', 0)
for y in (180, 230, 280, 330, 380): b += L(0, y, 800, y, 2.5, '#6f6a60')
for y, off in ((180, 0), (230, 60), (280, 0), (330, 60), (380, 0)):
    for x in range(off, 800, 120): b += L(x, y, x, y + 50 if y < 380 else y + 20, 2.5, '#6f6a60')
b += '<rect x="0" y="400" width="800" height="200" fill="#3d86b3"/><rect x="0" y="260" width="800" height="14" fill="#6e5a3a" opacity=".55"/>'
b += L(0, 268, 800, 268, 4, '#5a4a2a', '14 8') + L(0, 400, 800, 400, 5, '#fff')
b += T(160, 250, 'Old tide mark', 's') + L(160, 255, 160, 265, 3) + T(160, 440, 'Water now', 's') + T(400, 580, 'A tide mark high on the wall, the water now far below', 's')
b += Pa('M120,300 C130,330 180,330 190,300', 'none', 'style="stroke:none"')
put('sci.day-night-seasons.rhythms-of-nature.L5', 'spot.5', b + title('A harbour wall'))

# ---------- round pale-green lichen patch on a rough old wall ----------
b = bg('#9a9084')
for y in range(0, 600, 100):
    for x in range(-60 + (60 if (y // 100) % 2 else 0), 800, 160): b += R(x, y, 150, 90, ['#a89d90', '#8f8579', '#b0a59a'][(x // 160 + y // 100) % 3], 10, 3)
b += E(400, 300, 130, 118, '#cfe0b0') + E(400, 300, 92, 82, '#bcd49a', 0, 'style="stroke-width:2.5"') + E(400, 300, 48, 42, '#a9c585', 0, 'style="stroke-width:2.5"')
for x, y in ((360, 260), (440, 270), (380, 340), (450, 330), (330, 300), (480, 300), (410, 220)): b += C(x, y, 7, '#e3efca', 'style="stroke-width:2"')
b += T(400, 540, 'A round, pale-green lichen patch on an old wall', 's')
put('sci.ecology.levels-of-life.L4', 'spot.2', b + title('Lichen on a wall'))

# ---------- thermometer in the neck of one bottle, and a clock ----------
def bottle(x, y, col):
    return Pa(f'M{x - 25},{y} L{x - 25},{y + 40} C{x - 25},{y + 70} {x - 70},{y + 90} {x - 70},{y + 140} L{x - 70},{y + 300} C{x - 70},{y + 320} {x + 70},{y + 320} {x + 70},{y + 300} L{x + 70},{y + 140} C{x + 70},{y + 90} {x + 25},{y + 70} {x + 25},{y + 40} L{x + 25},{y}Z', col, 'fill-opacity=".85"')
b = bg('#fbefd6') + table(500, '#d9b887')
b += bottle(250, 150, '#cfeaf7') + R(228, 140, 44, 16, '#c9553a', 4)
b += R(244, 70, 12, 160, W, 4) + R(246, 150, 8, 80, RED, 2, 0) + C(250, 238, 10, RED) + L(256, 90, 266, 90, 3) + L(256, 110, 266, 110, 3) + L(256, 130, 266, 130, 3)
b += T(250, 560, 'Thermometer in the neck', 's')
b += bottle(480, 150, '#cfeaf7') + R(458, 140, 44, 16, '#c9553a', 4) + T(480, 625, '', 's')
cx, cy, r = 660, 300, 70
b += C(cx, cy, r, W) + ''.join(L(cx + r * .8 * math.sin(k * math.pi / 6), cy - r * .8 * math.cos(k * math.pi / 6), cx + r * .93 * math.sin(k * math.pi / 6), cy - r * .93 * math.cos(k * math.pi / 6), 3) for k in range(12))
b += L(cx, cy, cx + 30, cy - 20, 5) + L(cx, cy, cx, cy - 52, 4) + C(cx, cy, 4, INK) + T(cx, cy + 110, 'Clock', 's')
put('sci.energy.using-the-sun.L3', 'setup.ch2.2', b + title('Watch the temperature'))

# ---------- bamboo scaffolding tied with rope around a building ----------
b = bg(SKY) + R(0, 540, 800, 60, '#c9bfa9', 0)
b += R(230, 90, 340, 450, '#d9c8a6', 0)
for y in range(130, 520, 70):
    for x in (270, 350, 430, 510): b += R(x, y, 34, 44, '#6f8aa5', 3)
poles = [200, 320, 440, 560, 680]
for x in poles: b += R(x - 7, 70, 14, 475, '#c9b04a', 4)
for y in (500, 400, 300, 200, 110): b += R(180, y - 6, 520, 12, '#c9b04a', 4)
for (x0, y0, x1, y1) in ((200, 500, 320, 400), (320, 400, 440, 300), (440, 300, 560, 200), (560, 200, 680, 110), (680, 500, 560, 400), (560, 400, 440, 300)):
    b += L(x0, y0, x1, y1, 11, INK) + L(x0, y0, x1, y1, 7, '#c9b04a')
for x in poles:
    for y in (500, 400, 300, 200, 110): b += R(x - 11, y - 11, 22, 22, '#e8e0c8', 4, 2.5) + L(x - 9, y - 4, x + 9, y + 4, 2) + L(x - 9, y + 4, x + 9, y - 4, 2)
b += T(190, 580, 'Bamboo poles tied with rope', 's', 'start')
put('sci.forces.changing-motion.L3', 'spot.3', b + title('Scaffolding'))

# ---------- bright red weighing machine on a railway platform ----------
b = bg('#dfe6ea') + R(0, 400, 800, 200, '#b9b4a6', 0) + R(0, 392, 800, 12, '#f6c744', 0)
b += R(0, 470, 800, 8, '#e9e3d0', 0) * 0
b += R(250, 380, 300, 28, '#8a1f2a', 8) + R(270, 120, 260, 270, '#d9232d', 24) + R(300, 150, 200, 130, '#fff6e0', 100, 4) + C(400, 215, 54, W) + L(400, 215, 424, 180, 5, RED) + C(400, 215, 5, INK)
for k in range(12): b += L(400 + 44 * math.sin(k * math.pi / 6), 215 - 44 * math.cos(k * math.pi / 6), 400 + 52 * math.sin(k * math.pi / 6), 215 - 52 * math.cos(k * math.pi / 6), 3)
b += R(300, 300, 200, 60, '#8a1f2a', 6) + R(350, 312, 100, 14, '#2b2f45', 3) + C(330, 335, 8, YEL) + C(470, 335, 8, YEL)
b += L(0, 560, 800, 560, 0)
b += R(0, 430, 800, 10, '#6f6a60', 0) + R(0, 560, 800, 40, '#5a5f69', 0) + R(0, 575, 800, 6, '#aeb6c2', 0)
b += T(400, 100, 'A bright red weighing machine', 's') + T(400, 520, 'On the railway platform', 's')
put('sci.forces.measuring-forces.L3', 'spot.4', b + title('Weigh yourself'))

# ---------- truck full of sugarcane on a big flat weighbridge ----------
b = bg(SKY) + R(0, 440, 800, 160, '#9a9488', 0)
b += R(60, 480, 680, 40, '#5a5f69', 6) + R(60, 466, 680, 14, '#aeb6c2', 4)
for x in range(90, 720, 60): b += L(x, 478, x + 30, 466, 2.5)
b += R(110, 420, 580, 46, '#7a7f8a', 4)
b += R(150, 300, 400, 70, '#6f4f2a', 6) * 0
b += R(150, 240, 400, 150, '#c9a84a', 6)
for k in range(9): b += L(160 + k * 42, 240, 140 + k * 42 + 8, 200, 8, '#7fa84a') + L(160 + k * 42, 240, 150 + k * 42 + 6, 200, 0)
for k in range(10): b += L(165 + k * 38, 250, 165 + k * 38, 385, 3, '#8a6a2a')
b += R(560, 290, 120, 100, '#2f7a5a', 8) + P([(570, 296), (640, 296), (640, 336), (570, 336)], '#bfe3f5', 'style="stroke-width:3"') + R(150, 390, 530, 22, '#555a66', 4)
for x in (210, 290, 500, 620): b += C(x, 410, 34, '#2b2f45') + C(x, 410, 14, '#aeb6c2')
b += T(400, 560, 'The whole truck stands on a long flat weighbridge', 's') + T(400, 130, 'Sugarcane load', 's')
put('sci.forces.measuring-forces.L3', 'spot.5', b + title('A weighbridge'))

# ---------- DNA strip with a few boxes circled in red ----------
import itertools
seq = 'GATTACAGGCTAACGTTCAG'
copy = list(seq); bad = (3, 9, 15); alt = {3: 'C', 9: 'A', 15: 'G'}
for k in bad: copy[k] = alt[k]
b = bg('#eef3f7')
def strip(y, letters, mark=()):
    s_ = R(30, y, 740, 80, W, 6, 3)
    for k, ch in enumerate(letters):
        x = 38 + k * 36.4
        s_ += R(x, y + 8, 32, 64, '#e6efe0', 4, 2.5) + f'<text x="{x + 16}" y="{y + 52}" text-anchor="middle" style="font:700 30px sans-serif;fill:#1f2440">{ch}</text>'
        if k in mark: s_ += f'<ellipse cx="{x + 16}" cy="{y + 40}" rx="22" ry="40" fill="none" stroke="#e8593b" stroke-width="6"/>'
    return s_
b += T(400, 120, 'The original strip', 's') + strip(140, seq)
b += T(400, 300, 'The copy: wrong boxes circled in red', 's') + strip(320, copy, bad)
b += T(400, 520, 'Compare the two strips box by box', 's')
put('sci.genetics.dna-and-rna.L4', 'setup.ch1.2', b + title('Spot the copying mistakes'))

# ---------- tall waterfall into a pool with spray ----------
b = bg(SKY) + P([(0, 0), (800, 0), (800, 330), (0, 330)], SKY)
b += R(0, 120, 270, 350, '#7a6e60', 0) + R(530, 100, 270, 370, '#6f6458', 0)
for y in range(150, 460, 55): b += L(0, y, 270, y - 8, 2.5, '#5a5046') + L(530, y, 800, y + 8, 2.5, '#5a5046')
b += R(270, 120, 260, 350, '#cfe8f5', 0, 0, 'style="stroke:none"') * 0
b += P([(270, 120), (530, 120), (530, 470), (270, 470)], '#eaf6fc', 'style="stroke:none"')
for x in range(290, 520, 34): b += L(x, 125, x, 440, 9, '#fff') + L(x + 12, 135, x + 12, 400, 5, '#b9dcee')
b += R(270, 462, 260, 8, '#fff', 0, 0)
b += R(0, 470, 800, 130, '#3d86b3', 0)
for x, y, r in ((330, 470, 30), (400, 455, 40), (470, 470, 30), (260, 470, 22), (540, 465, 24)): b += C(x, y, r, '#f4fbfe', 'style="stroke:none;opacity:.9"')
for x, y in ((300, 420), (360, 400), (430, 395), (500, 420), (250, 440), (550, 435)): b += C(x, y, 5, '#fff', 'style="stroke-width:2"')
b += T(400, 575, 'Water falls and crashes into the pool, spray rising', 's')
put('sci.gravity.falling.L3', 'spot.4', b + title('A waterfall'))

# ---------- clay water pot with a steel plate on top ----------
b = bg('#efe6d2') + table(470, '#d9b887')
b += Pa('M300,250 C220,260 200,400 260,450 C300,480 500,480 540,450 C600,400 580,260 500,250 L470,200 L330,200Z', '#c9693a')
b += E(400, 200, 70, 14, '#b05a30') + Pa('M262,330 C340,350 460,350 538,330', 'none', 'style="stroke:#a0502a;stroke-width:5"')
b += E(400, 182, 120, 22, STEEL) + E(400, 174, 90, 13, '#c9d0da', 0, 'style="stroke-width:2.5"') + C(400, 150, 12, STEEL)
b += T(400, 100, 'Steel plate lid', 's') + L(400, 108, 400, 136, 3) + T(400, 530, 'Clay pot', 's') + T(400, 575, 'The plate covers the pot so nothing falls in', 's')
put('sci.health.hygiene.L3', 'spot.2', b + title('A covered water pot'))

# ---------- poster with a timetable pinned on a bus stop wall ----------
b = bg('#e9eef3') + R(0, 460, 800, 140, '#b9b4a6', 0) + R(120, 80, 560, 380, '#d9c8a6', 6)
for y in range(80, 460, 60): b += L(120, y, 680, y, 2, '#b9a888')
b += R(300, 130, 200, 260, W, 4) + C(310, 140, 6, RED) + C(490, 140, 6, RED) + R(300, 130, 200, 40, '#2b4aa0', 4) + T(400, 160, 'Bus times', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#2b4aa0"')
for r in range(5):
    y = 195 + r * 36
    b += L(315, y + 18, 485, y + 18, 2, '#b8d0e6') + R(320, y, 50, 12, '#cfd6e2', 2, 2) + R(400, y, 70, 12, '#cfd6e2', 2, 2)
b += R(40, 380, 80, 90, '#2b4aa0', 6) * 0
b += R(100, 460, 600, 26, '#7a6a52', 6) + R(140, 486, 14, 70, '#55607a', 3) + R(646, 486, 14, 70, '#55607a', 3)
b += T(400, 580, 'A timetable pinned on the bus stop wall', 's')
put('sci.health.safe-messages.L1', 'spot.3', b + title('A bus stop'))

# ---------- a line of ants going to a crumb of bread ----------
def ant2(x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale(1.6)">' + E(-9, 0, 6, 4, '#3a2a22', 0, 'style="stroke-width:1.6"') + E(0, 0, 4, 3.5, '#3a2a22', 0, 'style="stroke-width:1.6"') + E(8, 0, 5, 4, '#3a2a22', 0, 'style="stroke-width:1.6"') + L(-2, -3, -4, -9, 1.5) + L(2, 3, 4, 9, 1.5) + L(-2, 3, -4, 9, 1.5) + L(2, -3, 4, -9, 1.5) + L(0, -3, 0, -9, 1.5) + L(0, 3, 0, 9, 1.5) + '</g>'
b = bg('#e2d6bd')
for y in range(0, 600, 120):
    b += L(0, y, 800, y, 3, '#c9bca0')
for x in range(0, 800, 160): b += L(x, 0, x, 600, 3, '#c9bca0')
pts_ = [(90, 470, -30), (170, 435, -25), (250, 410, -20), (330, 385, -25), (400, 350, -35), (460, 310, -40), (520, 270, -30), (580, 250, -15)]
for x, y, r in pts_: b += ant2(x, y, r)
b += Pa('M610,240 C600,205 650,190 680,205 C710,200 730,230 710,255 C690,275 635,270 610,240Z', '#e9c27a') + C(640, 225, 4, '#c9a24a', 'style="stroke-width:2"') + C(680, 235, 3.5, '#c9a24a', 'style="stroke-width:2"')
b += T(400, 560, 'Ants walk in a line across the floor to a crumb of bread', 's') + T(660, 300, 'Crumb', 's')
put('sci.health.safe-messages.L1', 'spot.4', b + title('Ants on the floor'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

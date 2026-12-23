"""Code-drawn everyday objects, set-ups and diagrams (batch h630): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h630.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

W, CREAM, RED, ORG, YEL, BLUE, GREEN, BROWN = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#a0693a'
STEEL, STEEL2, TAN, SKY, GREY = '#c9d1d9', '#e4e9ee', '#e3d3a0', '#bfe3f5', '#b9b4a6'
out = {}
import re
def dedupe(svg):
    def fix(m):
        seen = {}
        for a in re.finditer(r'([\w:-]+)="([^"]*)"', m.group(2)): seen[a.group(1)] = a.group(2)
        return '<' + m.group(1) + ' ' + ' '.join(f'{k}="{v}"' for k, v in seen.items()) + m.group(3) + '>'
    return re.sub(r'<(circle|ellipse|rect|path|polygon|line|polyline)\s([^>]*?)(/?)>', fix, svg)
def put(uid, key, body): out[f'{uid}__{key}'] = dedupe(wrap(body))
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 40, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def rect(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def ell(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def poly(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def path(d, f='none', sw=4, extra=''):
    st = '' if 'stroke="' in extra else f'stroke="{INK}" '
    return f'<path d="{d}" fill="{f}" {st}stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, sw=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x1, y1, x2, y2, col=INK, sw=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 16
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), sw, col) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def ground(y, f='#d7ebb8'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + ln(0, y, 800, y, 4)
def clock(x, y, r, h, m):
    s = circ(x, y, r, W, 4)
    for k in range(12):
        a = math.radians(k * 30); s += ln(x + (r - 8) * math.sin(a), y - (r - 8) * math.cos(a), x + (r - 3) * math.sin(a), y - (r - 3) * math.cos(a), 2.5)
    ah, am = math.radians(h * 30 + m / 2), math.radians(m * 6)
    return s + ln(x, y, x + r * .5 * math.sin(ah), y - r * .5 * math.cos(ah), 5) + ln(x, y, x + r * .78 * math.sin(am), y - r * .78 * math.cos(am), 3.5) + circ(x, y, 4, INK, 1)
def sun(x, y, r=34):
    s = ''.join(ln(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
    return s + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, f=W):
    return f'<g transform="translate({x} {y}) scale({s})">' + path('M-40,16 C-62,16 -62,-14 -38,-14 C-34,-40 4,-44 12,-22 C34,-30 54,-10 44,10 C42,16 40,16 36,16Z', f) + '</g>'

# ============ train wheels over a rail join (music L2 spot.4, transport L4 spot.0) ============
def rail_join(carriage):
    s = f'<rect x="0" y="0" width="800" height="600" fill="{CREAM}"/>'
    s += rect(0, 450, 800, 150, '#cfc5a5', 0, 0)
    for x in range(10, 800, 70): s += rect(x, 438, 46, 28, '#8a6a4a', 3, 3)
    s += rect(0, 400, 380, 26, STEEL, 4, 4) + rect(420, 400, 380, 26, STEEL, 4, 4)
    s += rect(0, 426, 800, 10, '#8a6a4a', 0, 0) if False else ''
    s += rect(330, 436, 140, 14, '#9a9a9a', 3, 3)
    s += ln(380, 396, 420, 396, 0)
    # wheel
    wx, wy, R = 300, 330, 70
    s += f'<g>{circ(wx, wy, R, "#6b7280", 5)}{circ(wx, wy, R - 14, "#8d95a1", 3)}{circ(wx, wy, 14, "#4b5563", 4)}'
    s += ''.join(ln(wx, wy, wx + (R - 16) * math.cos(a), wy + (R - 16) * math.sin(a), 3, INK) for a in [k * math.pi / 3 for k in range(6)]) + '</g>'
    if carriage:
        s += rect(60, 90, 460, 190, '#e8593b', 14, 5) + rect(90, 125, 80, 60, SKY, 6, 4) + rect(200, 125, 80, 60, SKY, 6, 4) + rect(310, 125, 80, 60, SKY, 6, 4) + rect(420, 125, 70, 60, SKY, 6, 4)
        s += rect(60, 262, 460, 22, '#7a2f22', 6, 4) + rect(wx - 22, 270, 44, 24, '#4b5563', 4, 4)
        s += circ(wx, wy, R, '#6b7280', 5) + circ(wx, wy, R - 14, '#8d95a1', 3) + circ(wx, wy, 14, '#4b5563', 4)
        s += ''.join(ln(wx, wy, wx + (R - 16) * math.cos(a), wy + (R - 16) * math.sin(a), 3) for a in [k * math.pi / 3 for k in range(6)])
        s += circ(wx + 220, wy, R, '#6b7280', 5) + circ(wx + 220, wy, R - 14, '#8d95a1', 3) + circ(wx + 220, wy, 14, '#4b5563', 4) + ''.join(ln(wx + 220, wy, wx + 220 + (R - 16) * math.cos(a), wy + (R - 16) * math.sin(a), 3) for a in [k * math.pi / 3 for k in range(6)])
    # gap marker
    s += ln(380, 470, 420, 470, 4) + arrow(396, 475, 380, 440, INK, 3) if False else ''
    s += f'<rect x="380" y="396" width="40" height="30" fill="{CREAM}"/>' + ln(380, 400, 380, 426, 4) + ln(420, 400, 420, 426, 4)
    s += ln(380, 470, 420, 470, 4) + ln(380, 462, 380, 478, 4) + ln(420, 462, 420, 478, 4) if False else ''
    s += arrow(520, 520, 410, 440, RED, 5) + T(600, 530, 'A small gap', 's') + T(600, 556, 'where two rails meet', 's')
    return s
put('sci.sound.music.L2', 'spot.4', rail_join(True) + title('Click-clack over the join'))
put('sci.community.transport-and-communication.L4', 'spot.0', rail_join(False) + title('The gap between two rails'))

# ============ paper strip with marks (music L5 a2.0) ============
x0, k = 40, 12.0
s = rect(x0, 250, 720, 90, '#fffdf2', 0, 4)
s += ln(x0, 205, x0, 395, 5, RED) + ln(x0 + 720, 205, x0 + 720, 395, 5, RED)
for cm, hi in ((50.5, 0), (53.5, 1), (56.6, 0)):
    x = x0 + cm * k
    s += ln(x, 250, x, 340, 5, BLUE) + ln(x, 340 if hi == 0 else 340, x, 360 if hi == 0 else 380, 2.5)
    s += T(x, 392 if hi == 0 else 425, f'{cm}', 's')
s += T(x0 + 5, 190, '0') + T(x0 + 720 - 10, 190, '60')
s += T(400, 295, '60 centimetres', 't') if False else T(260, 306, 'paper string, 60 centimetres long', 't')
s += T(60, 470, 'bridge end', 's', 'start') + T(740, 470, 'nut end', 's', 'end')
put('sci.sound.music.L5', 'setup.a2.0', s + title('Mark the first three steps') + T(400, 560, 'measured in centimetres from the left end', 's'))

# ============ six straws (music L5 ch1.0) ============
lens = [20.0, 17.8, 15.8, 13.3, 11.8, 9.9]
cols = ['#f6c744', '#7ac0e8', '#f28c28', '#8fd06a', '#e98aa8', '#b79be0']
s = rect(40, 470, 720, 24, '#c9a36a', 6, 4)
for i, (L, c) in enumerate(zip(lens, cols)):
    x, h = 80 + i * 112, L * 17
    s += rect(x, 470 - h, 44, h, c, 8, 4) + ln(x + 11, 470 - h + 8, x + 11, 462, 3, W)
    s += T(x + 22, 524, f'{L}', 's') + T(x + 22, 470 - h - 12, '')
s += T(400, 570, 'centimetres', 's')
put('sci.sound.music.L5', 'setup.ch1.0', s + title('Six straws, longest on the left'))

# ============ bucket filling from a tap (sources-of-sound L4 spot.0) ============
s = ground(500, '#e3d3a0')
s += rect(130, 70, 300, 44, STEEL, 10, 4) + rect(390, 100, 40, 60, STEEL, 6, 4)
s += rect(404, 160, 14, 190, '#8ec9ee', 0, 0, 'opacity=".9"')
s += path('M240,300 L260,490 L440,490 L460,300Z', STEEL2, 5) + ell(350, 300, 110, 18, '#f4f6f8', 4)
s += path('M246,390 L260,490 L440,490 L454,390Z', '#8ec9ee', 4, 'opacity=".9"') + ell(350, 390, 104, 14, '#6bb4e0', 4)
s += path('M250,300 C300,200 400,200 450,300', 'none', 5)
s += arrow(530, 470, 530, 190, RED, 6) + T(640, 160, 'higher and higher', 's') + T(640, 188, 'note as it fills', 's') + T(560, 500, 'low note', 's', 'start') if False else ''
s += arrow(560, 480, 560, 210, RED, 6) + T(660, 190, 'higher note', 's') + T(660, 400, 'lower note', 's')
put('sci.sound.sources-of-sound.L4', 'spot.0', s + title('A bucket filling from a tap'))

# ============ round no-horn sign (volume-and-pitch L5 spot.3) ============
s = ground(470, '#d7ebb8')
s += rect(80, 180, 40, 290, '#d9c6a0', 4, 4) + rect(480, 180, 40, 290, '#d9c6a0', 4, 4) + rect(60, 160, 80, 28, '#c9b48a', 4, 4) + rect(460, 160, 80, 28, '#c9b48a', 4, 4)
s += rect(120, 100, 360, 110, W, 8, 4) + rect(290, 120, 20, 70, RED, 3, 3) + rect(265, 145, 70, 20, RED, 3, 3) if False else ''
s += rect(120, 250, 360, 220, '#f2e4c8', 6, 4) + rect(150, 270, 300, 50, W, 6, 4) + rect(280, 280, 40, 30, RED, 3, 0) if False else ''
s += rect(130, 120, 340, 80, W, 8, 4) + rect(288, 132, 24, 56, RED, 3, 3) + rect(272, 148, 56, 24, RED, 3, 3)
s += ln(130, 470, 470, 470, 4) + ln(140, 400, 460, 400, 4) + ln(140, 330, 460, 330, 4) + ln(140, 260, 460, 260, 4)
for x in range(160, 460, 40): s += ln(x, 260, x, 470, 3)
s += rect(660, 150, 14, 330, '#8d95a1', 0, 4)
s += circ(667, 220, 78, W, 6) + circ(667, 220, 60, W, 12, f'stroke="{RED}"')
s += path('M630,228 L650,228 L680,200 L680,256 L650,232 L630,232Z', INK, 3) + path('M690,206 C705,220 705,236 690,250', 'none', 4)
s += ln(620, 270, 714, 170, 9, RED)
s += T(300, 235, 'Hospital gate', 's') if False else T(300, 225, 'Hospital', 's') if False else ''
put('sci.sound.volume-and-pitch.L5', 'spot.3', s + title('The no-horn sign at a hospital gate'))

# ============ biscuit tin (dimensions L2 spot.1) ============
s = ground(420, '#d9c6a0')
s += rect(60, 400, 680, 36, '#a97c50', 4, 4) + rect(60, 436, 680, 14, '#8a6238', 0, 3)
cx = 400
s += path(f'M{cx-150},210 L{cx-150},390 C{cx-150},430 {cx+150},430 {cx+150},390 L{cx+150},210Z', '#e8593b', 5)
s += ell(cx, 210, 150, 36, '#f4806a', 5) + ell(cx, 200, 158, 38, '#f4a090', 5)
s += path(f'M{cx-150},300 C{cx-150},336 {cx+150},336 {cx+150},300', 'none', 3, f'stroke="{W}" opacity=".6"')
s += T(640, 150, 'flat round lid', 's', 'start') + arrow(630, 160, 540, 200, INK, 4)
s += T(640, 340, 'curved side', 's', 'start') + arrow(630, 340, 566, 340, INK, 4)
put('sci.space-time.dimensions.L2', 'spot.1', s + title('A biscuit tin on a shelf'))

# ============ paper over a ball (space L4 ch1.0) ============
s = ground(500, '#e3d3a0')
s += circ(400, 360, 130, '#f28c28', 5) + path('M320,300 C330,260 370,240 400,238', 'none', 6, f'stroke="{W}" opacity=".5"')
zz = ''.join(f' L{400 + 138 * math.cos(math.radians(t)):.0f},{360 - 138 * math.sin(math.radians(t)) + (14 if k % 2 else -4):.0f}' for k, t in enumerate(range(200, 341, 10)[::-1][::-1]))
cap = 'M' + f'{400 + 138 * math.cos(math.radians(200)):.0f},{360 - 138 * math.sin(math.radians(200)):.0f}'
cap = 'M262,400 C250,300 330,215 400,215 C470,215 550,300 538,400 L512,374 L486,402 L460,372 L434,404 L408,374 L382,404 L356,372 L330,402 L304,374Z'
s += path(cap, '#fffdf2', 5)
for x0, x1, y1 in ((400, 400, 380), (350, 340, 372), (450, 460, 372), (310, 295, 375), (490, 505, 375)): s += path(f'M{x0},235 L{x1},{y1}', 'none', 3)
s += path('M300,300 L270,350 M500,300 L530,350 M360,260 L330,310 M440,260 L470,310', 'none', 3)
s += T(660, 220, 'flat paper', 's') + arrow(620, 226, 560, 250, INK, 4)
s += T(660, 330, 'wrinkles', 's') + arrow(620, 336, 540, 330, INK, 4)
put('sci.space-time.space.L4', 'setup.ch1.0', s + title('A sheet pressed over a ball'))

# ============ stone sundial wall (time L2 spot.1) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>' + ground(470, '#d9c6a0') + sun(130, 110)
s += poly([(270, 470), (270, 130), (410, 470)], '#d8a874', 5)
for i in range(1, 8):
    t = i / 8; s += ln(270, 130 + t * 340, 270 + 140 * t, 130 + t * 340, 2.5, '#a97c50')
s += rect(250, 120, 20, 350, '#c68e57', 4, 4) if False else ''
s += path('M410,470 L440,470 C440,400 420,320 402,310', 'none', 0) if False else ''
# curved quadrants (steps) on each side
for side in (1, -1):
    bx = 410 if side == 1 else 270
    s += path(f'M{bx},470 L{bx+side*130},470 A130,130 0 0 {0 if side==1 else 1} {bx},340Z' if False else f'M{bx},470 L{bx+side*130},470 Q{bx+side*100},380 {bx},340 Z', '#e0b07a', 4)
    for r in (.25, .5, .75): s += path(f'M{bx+side*130*r},470 Q{bx+side*100*r},{470-130*r/1.0} {bx},{470-130*r}', 'none', 2.5, 'stroke="#a97c50"')
# long shadow
s += poly([(410, 470), (700, 470), (760, 520), (470, 520)], '#7b6a55', 0, 'opacity=".55"')
s += T(600, 560, 'long shadow', 's') + T(130, 190, 'Sun', 's')
put('sci.space-time.time.L2', 'spot.1', s + title('A huge stone wall that tells time'))

# ============ tent stack (crystals L5 ch1.1) ============
s = rect(80, 480, 640, 24, '#c9a36a', 6, 4)
for layer in range(3):
    n = 6 - layer if False else 5
    off = 0 if layer % 2 == 0 else 52
    for i in range(5 if layer % 2 == 0 else 4):
        x = 130 + i * 104 + off
        y = 480 - layer * 110
        s += poly([(x - 52, y), (x, y - 110), (x + 52, y)], ['#7ac0e8', '#f6c744', '#e98aa8'][(i + layer) % 3], 4, 'fill-opacity=".92"')
        s += ln(x, y - 110, x, y - 40, 2.5, W) if False else ''
s += T(400, 570, 'cards folded into tents, each layer resting between the tents below', 's')
put('sci.states.crystals.L5', 'setup.ch1.1', s + title('A stack of folded tents'))

# ============ tray with dal spread wide (expanding-when-hot L3 a2.2) ============
random.seed(7)
s = rect(70, 100, 660, 440, STEEL, 40, 6) + rect(110, 140, 580, 360, STEEL2, 24, 3)
s += circ(400, 320, 56, 'none', 4, f'stroke="{RED}" stroke-dasharray="10 8" stroke-width="5"')
for _ in range(90):
    a, r = random.random() * 6.283, 40 + random.random() ** .8 * 220
    x, y = 400 + r * math.cos(a) * 1.25, 320 + r * math.sin(a) * .8
    if 130 < x < 670 and 160 < y < 480: s += ell(round(x), round(y), 8, 6, '#e0a526', 2.5, random.randint(0, 180))
s += T(400, 575, 'dal spread far past the string', 's')
put('sci.states.expanding-when-hot.L3', 'setup.a2.2', s + title('Shaken harder') + T(400, 92, '', 's'))

# ============ honey in fridge and in warm water (liquids L5 a2.0) ============
s = rect(40, 100, 330, 400, '#e9f2f7', 14, 5) + ln(40, 360, 370, 360, 6) + ln(40, 240, 370, 240, 4, '#b8c8d4')
s += ell(205, 330, 70, 14, '#f4f6f8', 3) + path('M135,300 L145,350 C170,372 240,372 265,350 L275,300Z', W, 4) + path('M138,325 L146,348 C170,368 240,368 264,348 L272,325Z', '#e8a323', 3)
s += ell(205, 325, 66, 11, '#f0b840', 3)
s += T(205, 140, 'Fridge shelf', 's') + ''.join(T(x, y, '*', 't') if False else '' for x, y in [])
for x, y in ((90, 195), (320, 200), (100, 430)): s += ln(x - 12, y, x + 12, y, 3, BLUE) + ln(x, y - 12, x, y + 12, 3, BLUE) + ln(x - 8, y - 8, x + 8, y + 8, 3, BLUE) + ln(x - 8, y + 8, x + 8, y - 8, 3, BLUE)
s += T(205, 540, 'cold honey', 's')
s += path('M420,300 L440,470 C470,500 690,500 720,470 L740,300Z', '#bfe3f5', 5) + ell(580, 300, 160, 20, '#d9effa', 4)
s += path('M520,330 L528,370 C545,388 615,388 632,370 L640,330Z', W, 4) + ell(580, 330, 60, 11, '#f0b840', 3)
s += path('M524,350 L530,368 C545,384 615,384 630,368 L636,350Z', '#e8a323', 2)
for x in (500, 580, 660): s += path(f'M{x},255 c-10,-14 10,-24 0,-42 M{x+14},262 c-10,-14 10,-24 0,-42', 'none', 3, 'stroke="#e06a3b"')
s += T(580, 130, 'Bowl of tap-warm water', 's') if False else T(580, 150, 'Tap-warm water', 's') + T(580, 540, 'honey in a bowl in warm water', 's')
put('sci.states.liquids-up-close.L5', 'setup.a2.0', s + title('Cold honey and warm honey'))

# ============ ants heading to a sticky ring (particles L3 spot.5) ============
def ant(x, y, rot=0, sc=1):
    b = f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">'
    for dx in (-9, 0, 9): b += ln(dx, -10, dx + 2, -17, 2.5) + ln(dx, 10, dx + 2, 17, 2.5)
    b += ell(-14, 0, 10, 7, '#2b2b2b', 2.5) + ell(2, 0, 6, 5, '#2b2b2b', 2.5) + ell(14, 0, 7, 6, '#2b2b2b', 2.5) + ln(18, -4, 26, -10, 2.5) + ln(18, 4, 26, 10, 2.5)
    return b + '</g>'
s = rect(0, 60, 800, 540, '#d9d4c4', 0, 0) + ln(0, 480, 800, 480, 6) + rect(0, 480, 800, 120, '#c9b9a0', 0, 0)
s += ell(660, 270, 70, 44, '#f3d27a', 4, 0, 'fill-opacity=".55"') + ell(660, 270, 44, 24, '#d9d4c4', 3)
s += ''.join(ant(80 + i * 70, 450 - i * 22 * (1 if i < 4 else .8) - (0 if i < 4 else 0), -18 + (i % 3) * 4) for i in range(5))
s += ant(400, 360, -35) + ant(460, 330, -32) + ant(520, 300, -28) + ant(580, 285, -20)
s += T(660, 190, 'faint sticky ring', 's') + arrow(660, 200, 660, 225, INK, 3) + T(400, 560, 'kitchen platform, seen from above', 's')
put('sci.states.particles.L3', 'spot.5', s + title('Ants in a line'))

# ============ dry patch and wet patch on tiled floor (particles L5 spot.2) ============
s = ''
for i in range(10):
    for j in range(7):
        s += rect(40 + i * 72, 100 + j * 70, 72, 70, '#e8dcc0', 0, 2.5)
s += poly([(50, 100), (330, 100), (250, 260), (-30, 260)], '#fff2a0', 0, 'opacity=".75"') if False else ''
s += poly([(40, 100), (360, 100), (300, 290), (40, 290)], '#fff7b0', 0, 'opacity=".7"')
s += path('M470,330 C500,290 600,290 660,320 C720,350 700,440 620,470 C540,490 470,450 460,400 C455,370 455,345 470,330Z', '#8aa7bd', 4, 'fill-opacity=".65"')
s += T(200, 205, 'dry patch, in the sun', 's') + T(565, 505, 'wet patch, in the shade', 's')
s += rect(20, 60, 340, 24, '#d9c6a0', 0, 4) + rect(30, 66, 320, 12, SKY, 0, 2) + T(380, 82, 'window', 's', 'start')
s += T(190, 580, 'floor seen from above', 's')
put('sci.states.particles.L5', 'spot.2', s + title('Where the floor stays wet'))

# ============ cone of ice in a valley (solids-liquids-gases L2 spot.3) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>'
s += poly([(0, 400), (130, 190), (230, 320), (330, 150), (470, 400)], '#9aa9c9', 5) + poly([(330, 150), (300, 210), (330, 200), (360, 230), (380, 200)], W, 3)
s += poly([(330, 400), (520, 230), (640, 330), (720, 210), (800, 340), (800, 400)], '#8b9bbd', 5) + poly([(720, 210), (690, 262), (720, 250), (750, 270)], W, 3)
s += rect(0, 400, 800, 200, '#b99468', 0, 0) + ln(0, 400, 800, 400, 4)
s += poly([(400, 510), (340, 510), (400, 190), (460, 510)], '#f4fbff', 5) if False else path('M300,520 C320,470 360,360 400,170 C440,360 480,470 500,520Z', '#f4fbff', 5)
s += path('M400,170 C390,300 360,430 320,515 L360,520 C380,420 396,300 400,170Z', '#cfe6f2', 0)
s += path('M300,520 C320,470 360,360 400,170 C440,360 480,470 500,520Z', 'none', 5)
for y in (260, 340, 420): s += path(f'M{400-(y-170)*.25:.0f},{y} Q400,{y+14} {400+(y-170)*.25:.0f},{y}', 'none', 2.5, 'stroke="#9fc6dc"')
s += T(400, 570, 'a tall cone of ice', 's') if False else T(650, 520, 'cold, dry valley', 's') + T(150, 520, 'a tall cone of ice', 's') + arrow(250, 500, 320, 460, INK, 4)
put('sci.states.solids-liquids-gases.L2', 'spot.3', s + title('Ice standing in a cold valley'))

# ============ well from above (black-holes L3 spot.1) ============
s = rect(0, 60, 800, 540, '#e8dcb0', 0, 0)
s += circ(400, 330, 230, '#c8c0b0', 5) + circ(400, 330, 200, '#b5ac9a', 4)
for a in range(0, 360, 24):
    r = math.radians(a); s += ln(400 + 200 * math.cos(r), 330 + 200 * math.sin(r), 400 + 230 * math.cos(r), 330 + 230 * math.sin(r), 3)
s += circ(400, 330, 150, '#0b0d18', 5)
for a in range(0, 360, 360 // 10): r = math.radians(a)
s += T(400, 335, 'dark opening', 's', 'middle').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#0b0d18"')
s += T(400, 585, 'a stone well in bright sunlight, seen from above', 's')
s += sun(110, 130, 30)
put('sci.story-of-universe.black-holes.L3', 'spot.1', s + title('Looking down a well'))

# ============ newspaper with galaxy photo (galaxies L3 spot.4) ============
s = rect(110, 80, 580, 480, '#f1ead8', 4, 5)
s += T(400, 128, 'THE DAILY NEWS', 't') + ln(130, 148, 670, 148, 4)
s += T(400, 190, 'TELESCOPE SHOWS FAR-OFF GALAXY', 's') if False else T(400, 192, 'TELESCOPE SHOWS A GALAXY', 't')
s += rect(140, 215, 320, 250, '#0b1030', 0, 4)
for _ in range(40): s += circ(random.randint(150, 450), random.randint(225, 455), random.choice([1.5, 2, 2.5]), W, 0)
for t in range(0, 360, 6):
    for arm in (0, 180):
        a = math.radians(t * 2 + arm); r = 8 + t * .38
        s += circ(round(300 + r * math.cos(a) * 1.0), round(340 + r * math.sin(a) * .55), 3, '#ffe9a8' if r < 60 else '#9fc4ff', 0)
s += ell(300, 340, 18, 12, '#fff3c0', 0)
for i in range(11): s += ln(480, 225 + i * 22, 670, 225 + i * 22, 6, '#bdb59f')
for i in range(4): s += ln(140, 490 + i * 16, 670, 490 + i * 16, 5, '#bdb59f')
put('sci.story-of-universe.galaxies-and-big-bang.L3', 'spot.4', s + T(400, 585, 'a newspaper page', 's'))

# ============ beans (antimatter L5 spot.5) ============
def heap(cx, base, col, rows=(8, 7, 6, 5, 4), k=40, dy=30):
    b = ''
    for r, n in enumerate(rows):
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * k; y = base - r * dy
            b += ell(round(x), round(y), 20, 13, col, 3.5, (i * 37 + r * 11) % 40 - 20)
    return b
s = ground(430, '#e3d3a0') if False else rect(0, 300, 800, 300, '#e3d3a0', 0, 0) + ln(0, 300, 800, 300, 4)
s += heap(170, 520, '#4a3426') + heap(500, 520, '#f2e6c0') + ell(740, 520, 20, 13, '#f2e6c0', 3.5, 10)
s += T(170, 380, '30 dark beans', 's') + T(500, 380, '30 pale beans', 's') + T(735, 470, 'one left over', 's')
s += arrow(690, 480, 690, 505, INK, 3) if False else ''
put('sci.the-very-small.antimatter.L5', 'spot.5', s + title('Two heaps and one left over'))

# ============ anti slips (antimatter L5 a2.2) ============
s = ''
for i, (lab, ch) in enumerate((('anti-up', '−2/3'), ('anti-up', '−2/3'), ('anti-down', '+1/3'))):
    x = 90 + i * 230
    s += rect(x, 180, 200, 130, '#fff8d8', 8, 5, f'transform="rotate({(-3, 2, -2)[i]} {x+100} 245)"')
    s += T(x + 100, 240, lab, 't') + T(x + 100, 285, ch, 's')
s += ln(120, 380, 680, 380, 5) if False else ''
s += T(400, 430, '−2/3 + (−2/3) + 1/3 = −1', 't') + T(400, 480, 'the antiproton has charge −1', 's')
put('sci.the-very-small.antimatter.L5', 'setup.a2.2', s + title('Flip every slip'))

# ============ PET lines (antimatter L5 a3.2) ============
cx, cy, R = 400, 320, 210
def P(h, r=R): a = math.radians(90 - 30 * h); return cx + r * math.cos(a), cy - r * math.sin(a)
s = circ(cx, cy, R, '#fffdf2', 5)
for h in range(1, 13):
    x, y = P(h); s += circ(round(x), round(y), 9, YEL, 3); lx, ly = P(h, R + 36); s += T(round(lx), round(ly) + 8, str(h), 's')
for a, b, c in ((12, 4, BLUE), (1, 6, GREEN), (2, 9, ORG), (3, 11, '#8a4fb3')):
    (x1, y1), (x2, y2) = P(a), P(b); s += ln(x1, y1, x2, y2, 5, c)
sx, sy = cx + R * .366, cy - R * .366
star = [(sx + (24 if k % 2 == 0 else 10) * math.sin(k * math.pi / 5), sy - (24 if k % 2 == 0 else 10) * math.cos(k * math.pi / 5)) for k in range(10)]
s += poly(star, RED, 3)
put('sci.the-very-small.antimatter.L5', 'setup.a3.2', s + title('Four lines cross at one point'))

# ============ 24 cards pile (balls-and-ripples L3 g1.0) ============
random.seed(3)
s = ''
cols = ['#fff8d8', '#d8f0ff', '#ffe0d0', '#e4f6d0']
for i in range(24):
    x, y, a = 400 + random.randint(-110, 110), 310 + random.randint(-90, 90), random.randint(-40, 40)
    s += f'<g transform="rotate({a} {x} {y})">' + rect(x - 70, y - 48, 140, 96, cols[i % 4], 8, 3.5) + ln(x - 48, y - 18, x + 48, y - 18, 3, '#9a9a9a') + ln(x - 48, y + 4, x + 30, y + 4, 3, '#9a9a9a') + '</g>'
s += rect(330, 250, 140, 96, '#fff8d8', 8, 4) + T(400, 312, '?', 't').replace('26px', '60px')
s += T(400, 560, '24 cards, clue side up', 's')
put('sci.the-very-small.balls-and-ripples.L3', 'setup.g1.0', s + title('One shuffled pile'))

# ============ lamp through mosquito net (light-wave L4 spot.0) ============
s = rect(0, 60, 800, 540, '#10142e', 0, 0)
s += circ(400, 320, 46, '#fff6c0', 0, 'filter="none"') + circ(400, 320, 62, '#fff6c0', 0, 'opacity=".35"')
for i in (-3, -2, -1, 1, 2, 3):
    for (dx, dy) in ((i * 70, 0), (0, i * 70)):
        s += circ(400 + dx, 320 + dy, max(5, 14 - abs(i) * 3), '#fff6c0', 0, f'opacity="{.8 - abs(i) * .15:.2f}"')
for x in range(0, 800, 34): s += ln(x, 60, x, 600, 1.5, '#8a93b8')
for y in range(60, 600, 34): s += ln(0, y, 800, y, 1.5, '#8a93b8')
s += T(400, 585, 'a street lamp seen through a mosquito net', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10142e"')
s += T(640, 460, 'faint spots', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10142e"') + arrow(620, 440, 520, 340, '#fff6e0', 3)
put('sci.the-very-small.light-wave-or-packet.L4', 'spot.0', s + title('A lamp through a net'))

# ============ carbon-14 plate (nucleus L4 a1.1) ============
s = ell(330, 360, 260, 170, '#f4f6f8', 6) + ell(330, 360, 200, 120, '#e4e9ee', 3)
random.seed(11)
balls = [(RED)] * 6 + [BLUE] * 8
random.shuffle(balls)
ring = [(0, 0), (34, -6), (-34, 6), (16, 30), (-16, -30), (50, 26), (-50, -26), (18, -52), (-18, 52), (62, -22), (-62, 22), (0, 62), (0, -62), (40, 54)]
for (dx, dy), c in zip(ring, balls): s += circ(330 + dx * 1.35, 360 + dy * 1.15, 24, c, 3)
s += T(330, 508, 'carbon-14', 't') + T(700, 250, '6 red', 's', 'start') + T(700, 290, '8 blue', 's', 'start') + circ(670, 243, 12, RED, 3) + circ(670, 283, 12, BLUE, 3)
put('sci.the-very-small.nucleus.L4', 'setup.a1.1', s + title('A clump of 14 balls'))

# ============ flour plates and a bag (particle-zoo L5 ch1.0) ============
s = rect(0, 330, 800, 270, '#c9a36a', 0, 0) + ln(0, 330, 800, 330, 4)
for x in (110, 300, 490):
    s += ell(x, 450, 85, 40, W, 4) + ell(x, 442, 70, 28, '#f6f1e6', 3)
s += path('M630,470 L640,300 C660,285 720,285 740,300 L750,470 C700,490 660,490 630,470Z', '#8d6b4a', 5) + path('M640,300 C660,320 720,320 740,300', 'none', 4) + ln(690, 300, 690, 280, 5)
s += T(690, 520, 'bag of hidden things', 's') + T(300, 530, 'three plates of smooth flour', 's')
s += ell(690, 270, 18, 8, '#c9a36a', 4)
put('sci.the-very-small.particle-zoo.L5', 'setup.ch1.0', s + title('Smooth flour, hidden objects'))

# ============ coin, die, clock, sheet (quantum L5 ch1.0) ============
s = rect(0, 380, 800, 220, '#c9a36a', 0, 0) + ln(0, 380, 800, 380, 4)
s += rect(50, 90, 440, 270, W, 4, 4)
for r in range(4):
    for c in range(16): s += rect(64 + c * 26.5, 110 + r * 62, 24, 40, '#fffdf2', 2, 2)
s += circ(560, 140, 40, '#e8c24a', 4) + T(560, 148, '1', 's') + rect(640, 100, 80, 80, W, 12, 4)
for dx, dy in ((660, 120), (700, 120), (680, 140), (660, 160), (700, 160)): s += circ(dx, dy, 6, INK, 0)
s += clock(640, 300, 66, 4, 10) + T(560, 195, 'coin', 's') + T(680, 205, 'die', 's') + T(640, 395, 'clock', 's') if False else ''
s = rect(0, 280, 800, 320, '#c9a36a', 0, 0) + ln(0, 280, 800, 280, 4)
s += rect(40, 300, 440, 260, W, 4, 4)
for r in range(4):
    for c in range(16): s += rect(52 + c * 26.2, 316 + r * 59, 22, 44, '#fffdf2', 2, 2)
s += circ(560, 340, 40, '#e8c24a', 4) + ell(560, 340, 24, 24, 'none', 2) + rect(650, 300, 80, 80, W, 12, 4)
for dx, dy in ((672, 322), (708, 322), (690, 340), (672, 358), (708, 358)): s += circ(dx, dy, 6, INK, 0)
s += clock(650, 480, 66, 4, 10)
s += T(560, 410, 'coin', 's') + T(690, 405, 'die', 's') + T(560, 545, 'clock', 's') + T(260, 585, 'four rows of 16 boxes', 's')
put('sci.the-very-small.quantum.L5', 'setup.ch1.0', s.replace(rect(0, 280, 800, 320, '#c9a36a', 0, 0), rect(0, 280, 800, 320, '#c9a36a', 0, 0), 1) + title('Lay out the things'))

# ============ virus under the electron microscope (waves-of-matter L5 spot.4) ============
s = rect(100, 80, 600, 440, '#6b6f78', 10, 6)
random.seed(5)
for _ in range(400): s += circ(random.randint(110, 690), random.randint(90, 510), random.choice([1, 1.5, 2]), '#8a8e97', 0)
cx, cy, R = 400, 300, 120
for k in range(24):
    a = k * math.pi / 12; s += ln(cx + R * math.cos(a), cy + R * math.sin(a), cx + (R + 38) * math.cos(a), cy + (R + 38) * math.sin(a), 6, '#d9dce2') + circ(round(cx + (R + 42) * math.cos(a)), round(cy + (R + 42) * math.sin(a)), 8, '#d9dce2', 0)
s += circ(cx, cy, R, '#b9bcc4', 0) + circ(cx, cy, R - 30, '#9a9ea8', 0) + circ(cx, cy, R, 'none', 3, 'stroke="#f0f1f4"')
s += T(400, 560, 'a picture from an electron microscope', 's')
put('sci.the-very-small.waves-of-matter.L5', 'spot.4', s + title('A round virus with small spikes'))

# ============ block of flats with roof tank (water-at-home L1 spot.0) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>' + ground(540, '#d7ebb8') + sun(700, 110)
s += rect(200, 190, 360, 350, '#e8a07a', 4, 5) + rect(200, 175, 360, 18, '#c9825a', 0, 4)
for r in range(3):
    for c in range(4): s += rect(226 + c * 82, 215 + r * 90, 50, 56, SKY, 4, 4) + ln(251 + c * 82, 215 + r * 90, 251 + c * 82, 271 + r * 90, 3)
s += rect(380, 470, 50, 70, '#8a6238', 4, 4) if False else rect(350, 480, 60, 60, '#8a6238', 4, 4)
s += f'<rect x="330" y="124" width="80" height="14" fill="#555" stroke="{INK}" stroke-width="4"/>' if False else ''
s += rect(300, 115, 12, 62, '#555', 2, 3) + rect(398, 115, 12, 62, '#555', 2, 3)
s += rect(285, 70, 140, 72, '#2d3340', 14, 5) + rect(325, 58, 60, 16, '#1d222c', 4, 4) + ln(300, 90, 410, 90, 3, '#59606e')
s += rect(512, 140, 12, 70, '#8d95a1', 0, 3) if False else ''
s += rect(562, 150, 12, 390, '#8d95a1', 2, 3) + rect(426, 100, 148, 10, '#8d95a1', 0, 3) + rect(562, 140, 12, 20, '#8d95a1', 2, 3)
s += T(150, 100, 'black tank', 's') + arrow(200, 100, 280, 105, INK, 4) + T(660, 340, 'pipe down the wall', 's') + arrow(640, 350, 580, 380, INK, 4)
put('sci.water.water-at-home.L1', 'spot.0', s + title('Water on the roof'))

# ============ tree over damp shade (water-cycle L5 spot.3) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>' + sun(700, 120)
s += rect(0, 400, 800, 200, '#d9c6a0', 0, 0) + ln(0, 400, 800, 400, 4)
s += ell(220, 470, 200, 60, '#8a7a5a', 0, 0, 'fill-opacity=".6"')
s += path('M230,160 C230,260 214,330 200,440 L260,440 C246,330 234,260 230,160Z', '#8a6238', 5) if False else rect(205, 250, 50, 200, '#8a6238', 6, 5)
s += circ(230, 200, 100, '#4a9a3a', 5) + circ(160, 250, 70, '#5fae4a', 5) + circ(300, 250, 70, '#5fae4a', 5) + circ(230, 230, 60, '#6bbd54', 0)
s += T(220, 540, 'damp, in the shade', 's') + T(620, 470, 'dry, bare ground', 's')
for x in range(450, 780, 70): s += path(f'M{x},{500} l22,-8 l16,10', 'none', 2.5, 'stroke="#a98a62"')
put('sci.water.water-cycle.L5', 'spot.3', s + title('Under the tree, and beyond'))

# ============ dropper on last bowl (water-cycle L5 a1.2) ============
s = rect(0, 400, 800, 200, '#c9a36a', 0, 0) + ln(0, 400, 800, 400, 4)
for i, (x, f, lab) in enumerate(((130, 0.85, 'sea'), (370, 0.07, 'ice and ground'), (610, 0.0, 'the rest'))):
    bowl = f'M{x-100},360 C{x-100},470 {x+100},470 {x+100},360Z'
    s += f'<defs><clipPath id="bw{i}"><path d="{bowl}"/></clipPath></defs>'
    s += path(bowl, W, 5) + f'<g clip-path="url(#bw{i})"><rect x="{x-100}" y="{440 - 100 * f:.0f}" width="200" height="120" fill="#6bb4e0"/></g>' if f else path(bowl, W, 5)
    s += path(bowl, 'none', 5) + ell(x, 360, 100, 16, '#f4f6f8', 4)
    s += T(x, 520, lab, 's')
s += ell(610, 430, 8, 3, '#6bb4e0', 2) + ell(630, 436, 7, 3, '#6bb4e0', 2) + ell(590, 438, 6, 3, '#6bb4e0', 2)
s += path('M610,170 L610,300', 'none', 0)
s += rect(600, 140, 20, 120, '#e8f2f7', 8, 4) + path('M600,260 L610,300 L620,260Z', '#e8f2f7', 4) + circ(610, 110, 28, '#e8593b', 4)
s += ell(610, 318, 5, 8, '#6bb4e0', 2)
put('sci.water.water-cycle.L5', 'setup.a1.2', s + title('The rest: only a few drops'))

# ============ ice cube and wrapped cold box (climate L5 ch1.1) ============
s = rect(0, 400, 800, 200, '#c9a36a', 0, 0) + ln(0, 400, 800, 400, 4)
s += ell(150, 450, 110, 34, W, 4) + rect(115, 385, 70, 66, '#dff2fb', 8, 4) + path('M122,395 L145,395', 'none', 4, f'stroke="{W}"')
s += T(150, 520, 'bare cube', 's')
s += clock(400, 300, 70, 12, 0) + T(400, 400, 'one hour', 's') if False else clock(400, 280, 62, 12, 0) + T(400, 372, 'one hour', 's')
s += rect(560, 340, 180, 120, '#cfd6dd', 10, 5) + rect(550, 320, 200, 36, '#b8c0c8', 8, 5)
s += path('M560,360 C600,380 640,350 680,370 C710,380 730,365 740,372', 'none', 5, 'stroke="#e8593b"') + path('M560,420 C600,440 640,410 680,430 C710,440 730,425 740,432', 'none', 5, 'stroke="#e8593b"')
s += ln(650, 340, 650, 460, 7, '#f6c744') if False else ''
s += T(650, 520, 'wrapped cold box', 's')
put('sci.weather.climate-change.L5', 'setup.ch1.1', s + title('Bare cube beside the box'))

# ============ fogged mirror with a wiped stripe (clouds L4 spot.1) ============
s = rect(0, 60, 800, 540, '#e9d9bd', 0, 0) + rect(130, 90, 540, 440, '#a8b5bd', 12, 7)
s += rect(142, 102, 516, 416, '#e3ebee', 6, 0)
s += rect(142, 270, 516, 80, '#b8d8e6', 0, 0) + ln(142, 270, 658, 270, 3, '#e3ebee') + ln(142, 350, 658, 350, 3, '#e3ebee')
for x, y in ((220, 160), (330, 200), (460, 150), (560, 190), (250, 440), (400, 470), (520, 420), (600, 470), (180, 230), (610, 300)): s += ell(x, y, 22, 14, W, 0, 0, 'opacity=".7"')
s += T(400, 316, 'wiped stripe', 's') + T(400, 560, 'a bathroom mirror, fogged all round', 's')
put('sci.weather.clouds-and-rain.L4', 'spot.1', s + title('One wiped stripe'))

# ============ bar chart and five skies (clouds L4 p1.2) ============
s = ln(110, 90, 110, 380, 5) + ln(110, 380, 710, 380, 5)
hts = [90, 190, 140, 240, 60]
for i, h in enumerate(hts):
    x = 150 + i * 112
    s += rect(x, 380 - h, 80, h, ['#7ac0e8', '#8fd06a', '#f6c744', '#e98aa8', '#b79be0'][i], 4, 4) + T(x + 40, 410, f'Day {i+1}', 's')
s += T(70, 130, 'seconds', 's', 'middle').replace('<text', '<text transform="rotate(-90 52 235)" ') if False else ''
s += T(400, 70, 'Example: seconds to first fog', 's')
sky = [lambda x, y: sun(x, y, 14) if False else circ(x, y, 14, '#ffd84a', 3),
       lambda x, y: cloud(x, y + 6, .45) + circ(x + 24, y - 14, 10, '#ffd84a', 3),
       lambda x, y: cloud(x, y + 4, .6),
       lambda x, y: cloud(x, y - 6, .5, '#b8c0c8') + ''.join(ln(x - 20 + k * 14, y + 16, x - 26 + k * 14, y + 34, 4, BLUE) for k in range(4)),
       lambda x, y: circ(x, y, 14, '#ffd84a', 3)]
for i in range(5):
    x = 190 + i * 112
    s += rect(x - 46, 440, 92, 80, SKY, 6, 3) + sky[i](x, 482)
s += T(400, 570, 'five small sky drawings, one for each day', 's')
put('sci.weather.clouds-and-rain.L4', 'setup.p1.2', s + title('Fog times and skies'))

# ============ four dust cards (ice-ages L5 p1.1) ============
s = ''
for i in range(4):
    x = 50 + i * 180
    s += rect(x, 120, 160, 160, W, 4, 5) + rect(x + 20, 170, 120, 22, '#e8dcc0', 2, 3) + T(x + 80, 150, f'Card {i+1}', 's')
    s += T(x + 80, 320, 'Dates', 's') + T(x + 80, 356, 'Weather words', 's') + T(x + 80, 392, 'Dust note', 's')
    for k in range(3): s += ln(x + 15, 330 + k * 36, x + 145, 330 + k * 36, 2.5, '#b9b4a6') if False else ln(x + 10, 332 + k * 36, x + 150, 332 + k * 36, 2, '#b9b4a6')
s += T(400, 470, 'four cards in a row, notes under each', 's')
put('sci.weather.ice-ages.L5', 'setup.p1.1', s + title('Four cards, four sets of notes'))

# ============ rain water running to a drain (monsoon L4 spot.3) ============
s = rect(0, 60, 800, 540, '#d9d4c4', 0, 0) + rect(0, 110, 800, 280, '#9aa0a8', 0, 0)
s += rect(0, 390, 800, 40, '#7fb2cf', 0, 0) + ln(0, 390, 800, 390, 4) + ln(0, 430, 800, 430, 5)
s += rect(590, 394, 110, 32, '#4a4f58', 5, 4) + ''.join(ln(x, 398, x, 422, 4, '#1a1e26') for x in range(606, 690, 20))
for x, y in ((120, 190), (260, 250), (400, 200), (520, 270), (200, 330)): s += arrow(x, y, x + 20, y + 100, BLUE, 5)
for x in (80, 240, 400): s += arrow(x, 410, x + 120, 410, '#1f6aa8', 6)
s += T(645, 470, 'drain', 's') + arrow(645, 450, 645, 434, INK, 3) + T(400, 160, 'road, wet after rain', 's') + T(200, 470, 'water runs along the edge', 's') + T(400, 570, 'a street after rain, seen from above', 's')
put('sci.weather.monsoon-and-oceans.L4', 'spot.3', s + title('Water finds the low edge'))

# ============ balconies with clothes (wind L3 spot.0) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>' + rect(60, 70, 680, 470, '#e8c9a0', 0, 5)
cl = ['#e8593b', '#4aa3df', '#f6c744', '#8a4fb3', '#5fae4a', '#f28c28', '#e98aa8']
for r in range(3):
    y = 95 + r * 145
    for c in range(3):
        x = 90 + c * 218
        s += rect(x, y, 200, 120, '#d9b88a', 0, 3) + rect(x + 6, y + 40, 188, 80, '#a97c50', 0, 3, 'opacity=".25"') + rect(x, y + 96, 200, 24, '#c9a36a', 0, 4)
        for k in range(0, 200, 20): s += ln(x + k + 8, y + 96, x + k + 8, y + 120, 2.5)
        s += ln(x + 6, y + 30, x + 194, y + 30, 3)
        for k in range(4):
            gx = x + 22 + k * 44
            s += poly([(gx - 11, y + 30), (gx + 15, y + 30), (gx + 22, y + 66), (gx + 4, y + 70), (gx - 18, y + 62)], cl[(r * 3 + c + k) % 7], 3)
        s += path(f'M{x+10},{y+10} h30 M{x+70},{y+4} h40', 'none', 3, 'stroke="#fff6e0" opacity=".9"')
s += ''.join(path(f'M{x},{y} c20,-10 40,10 60,0 s20,-6 30,0', 'none', 3, 'stroke="#6a8aa8"') for x, y in ((8, 150), (8, 295), (8, 440), (744, 220), (744, 365)))
s += T(400, 575, 'clothes flapping on lines in the wind', 's')
put('sci.weather.wind-and-air.L3', 'spot.0', s + title('Wind on the balconies'))

# ============ mangrove breathing roots (air L3 spot.4) ============
s = rect(0, 60, 800, 540, SKY, 0, 0) + rect(0, 330, 800, 270, '#7a6a52', 0, 0) + ln(0, 330, 800, 330, 4)
s += path('M0,420 C120,400 200,440 330,420 C440,404 520,440 640,418 C720,404 780,430 800,424 L800,600 L0,600Z', '#5c4f3c', 0)
random.seed(2)
for x in range(30, 780, 36):
    h = random.randint(50, 110); y0 = 440 + random.randint(-14, 70) % 90
    s += path(f'M{x},{y0} L{x+2},{y0-h}', 'none', 12, 'stroke="#5a4a38"') + path(f'M{x},{y0} L{x+2},{y0-h}', 'none', 6, 'stroke="#8a7458"') + circ(x + 2, y0 - h, 4, '#6a5a44', 0)
for x in (150, 460, 700): s += rect(x - 16, 120, 32, 210, '#6a5238', 6, 5) + path(f'M{x-60},330 C{x-40},250 {x-16},230 {x-16},200', 'none', 5) + path(f'M{x+60},330 C{x+40},250 {x+16},230 {x+16},200', 'none', 5) + circ(x, 100, 50, '#4a9a3a', 5)
s += T(400, 585, 'many pencil-like roots standing up out of the mud at low tide', 's')
put('sci.air.air-around-us.L3', 'spot.4', s + title('Roots that come up for air'))

# ============ 10 x 10 square (air L5 a1.0) ============
s = ''
for r in range(10):
    for c in range(10): s += rect(170 + c * 46, 80 + r * 46, 46, 46, W, 0, 2.5)
s += rect(170, 80, 460, 460, 'none', 0, 6)
s += T(95, 340, '10 rows', 's') + T(400, 598, '10 squares in each row, 100 in all', 's') if False else T(120, 320, '10', 't') + T(400, 580, '10 rows of 10 small squares: 100 in all', 's')
put('sci.air.air-around-us.L5', 'setup.a1.0', s + title('A hundred empty squares'))

# ============ termite mound (animal-societies L4 spot.4) ============
s = rect(0, 60, 800, 540, SKY, 0, 0) + rect(0, 440, 800, 160, '#d9c68a', 0, 0) + ln(0, 440, 800, 440, 4)
for x in range(20, 800, 30): s += path(f'M{x},440 l-8,-40 M{x+8},440 l2,-52 M{x+14},440 l12,-34', 'none', 3, 'stroke="#c9a85a"')
s += path('M250,470 C270,430 300,380 330,300 C350,240 380,150 400,130 C420,150 450,240 470,300 C500,380 530,430 550,470Z', '#b0713c', 5)
for y, dx in ((200, 30), (270, 52), (340, 72), (400, 90)):
    s += path(f'M{400-dx},{y} q{dx*.25:.0f},-8 {dx*.5:.0f},0', 'none', 3, 'stroke="#7a4824"')
for x, y in ((380, 200), (430, 250), (350, 310), (460, 340), (320, 400), (480, 410)): s += ell(x, y, 10, 14, '#4a2c14', 3)
s += T(640, 250, 'holes in its sides', 's') + arrow(620, 260, 480, 335, INK, 4) + T(160, 250, 'dry grass', 's') + T(400, 585, 'a tall brown termite mound', 's')
put('sci.animal-behaviour.animal-societies.L4', 'spot.4', s + title('A mound built by termites'))

# ============ bamboo scaffolding (bones L5 spot.3) ============
s = rect(0, 60, 800, 540, SKY, 0, 0) + ground(540, '#d9c6a0') + rect(60, 100, 330, 440, '#d9d4c4', 0, 5)
for r in range(4):
    for c in range(4): s += rect(90 + c * 76, 130 + r * 100, 40, 54, '#bfe3f5', 3, 3)
for x in (50, 150, 250, 350, 400): s += rect(x, 90, 12, 454, '#c9a85a', 3, 4)
for y in (130, 260, 390, 520): s += rect(40, y, 372, 12, '#d9b86a', 3, 4)
for x, y in ((56, 90), (156, 90), (256, 90), (356, 90), (406, 90)): s += ell(x, y, 8, 5, '#6a5a2a', 3)
s += circ(600, 270, 130, '#fff6e0', 5) + circ(600, 270, 80, '#6a5a2a', 5) + circ(600, 270, 54, '#2a2a2a', 4)
s += T(600, 450, 'hollow end of a pole', 's') + ln(406, 90, 520, 180, 3, INK, '8 6') + ln(406, 90, 640, 150, 3, INK, '8 6') if False else T(600, 450, 'hollow end of a pole', 's') + ln(406, 90, 540, 160, 3, INK, '8 6')
s += T(225, 585, 'bamboo scaffolding on a building', 's')
put('sci.body.bones-and-joints.L5', 'spot.3', s + title('Bamboo that is hollow'))

# ============ two rulers with tape hinge (bones L5 ch1.0) ============
s = rect(0, 380, 800, 220, '#c9a36a', 0, 0) + ln(0, 380, 800, 380, 4)
def ruler(x, y, w, rot):
    b = f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -26, w, 52, '#f6e08a', 4, 4)
    for i in range(0, int(w), 18): b += ln(i, -26, i, -12 if i % 90 else -4, 3) if i % 90 == 0 or True else ''
    return b + '</g>'
s += ruler(120, 330, 280, 0) + ruler(400, 330, 280, -35)
s += rect(374, 296, 52, 76, '#e8e0cc', 4, 4, 'opacity=".9"') if False else path('M380,300 L430,306 L424,360 L376,360Z', '#eee6c8', 4, 'fill-opacity=".85"')
s += T(400, 250, 'tape hinge', 's') + arrow(400, 262, 402, 300, INK, 4) + T(400, 480, 'two rulers, joined at one end', 's')
put('sci.body.bones-and-joints.L5', 'setup.ch1.0', s + title('A bone with a break'))

# ============ shop shelf (how-babies-grow L5 spot.7) ============
s = rect(0, 60, 800, 540, '#d8c9a8', 0, 0) + rect(60, 160, 680, 24, '#a97c50', 4, 4) + rect(60, 380, 680, 24, '#a97c50', 4, 4)
s += rect(100, 100, 90, 60, '#7ac0e8', 6, 4) if False else ''
s += rect(120, 250, 130, 130, '#7ac0e8', 6, 5) + T(185, 300, 'SOAP', 's') + rect(145, 316, 80, 14, W, 3, 2)
s += rect(310, 220, 160, 160, '#f6c744', 8, 5) + T(390, 290, 'BISCUITS', 's') + circ(390, 335, 22, '#d9a05a', 3)
s += rect(540, 230, 150, 150, '#e98aa8', 8, 5) + T(615, 300, 'PADS', 's')
s += T(400, 440, 'soap, biscuits and packets of sanitary pads, side by side', 's') + T(400, 470, 'on a small shop shelf', 's')
put('sci.body.how-babies-grow.L5', 'spot.7', s + title('The shop shelf'))

# ============ banana plant new leaf (how-bodies-build L5 spot.4) ============
s = rect(0, 60, 800, 540, SKY, 0, 0) + ground(500, '#d7ebb8')
s += path('M370,500 C368,440 374,380 382,330 L428,330 C436,380 442,440 440,500Z', '#9ccf72', 5)
for y in (380, 430, 470): s += path(f'M{374 + (y-330)*.0:.0f},{y} h62', 'none', 3, 'stroke="#6aa04a"')
for rot in (-165, -140, -115, -65, -40, -15):
    s += f'<g transform="translate(405 330) rotate({rot})">' + path('M0,0 C40,-34 130,-34 170,0 C130,28 40,28 0,0Z', '#4a9a3a', 4) + ln(0, 0, 166, 0, 3, '#2e6a28') + '</g>'
s += path('M397,332 C394,260 396,190 405,140 C414,190 416,260 413,332Z', '#cdea9a', 4) + path('M405,160 C402,230 402,290 405,330', 'none', 2.5, 'stroke="#9bc470"')
s += T(640, 150, 'new pale green leaf', 's') + T(640, 178, 'still rolled into a tube', 's') + arrow(560, 160, 424, 160, INK, 4)
put('sci.body.how-bodies-build-themselves.L5', 'spot.4', s + title('A banana plant, new leaf at the centre'))

# ============ dark kitchen with humming fridge (keeping-balance L5 spot.3) ============
s = rect(0, 60, 800, 540, '#10142e', 0, 0) + rect(0, 440, 800, 160, '#1c2140', 0, 0) + ln(0, 440, 800, 440, 4, '#4a5380')
s += rect(260, 120, 240, 320, '#d9dce2', 10, 5) + ln(260, 250, 500, 250, 4) + rect(470, 150, 10, 70, '#8d95a1', 3, 3) + rect(470, 280, 10, 100, '#8d95a1', 3, 3)
for k in range(1, 4):
    r = 40 + k * 36
    s += path(f'M{500+r*.55:.0f},{300-r*.55:.0f} A{r},{r} 0 0 1 {500+r*.55:.0f},{300+r*.55:.0f}', 'none', 4, 'stroke="#f6c744"')
s += path('M260,440 L240,470 M500,440 L520,470', 'none', 4, 'stroke="#d9dce2"')
s += T(620, 130, 'faint hum from', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10142e"') + T(620, 160, 'the back of the fridge', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10142e"')
s += T(160, 560, 'night, lights off', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10142e"')
put('sci.body.keeping-balance.L5', 'spot.3', s + title('A quiet kitchen at night'))

# ============ iodised salt packet (messages-in-the-body L4 spot.3) ============
s = rect(0, 60, 800, 540, '#e8dcc0', 0, 0) + rect(60, 430, 680, 28, '#a97c50', 4, 4) + rect(60, 458, 680, 14, '#8a6238', 0, 3)
s += poly([(290, 430), (310, 130), (490, 130), (510, 430)], W, 5) + rect(300, 110, 200, 30, '#e8e8e8', 4, 4)
s += rect(310, 200, 180, 120, '#4aa3df', 8, 4) + T(400, 240, 'SALT', 't').replace('26px', '34px') if False else rect(318, 190, 164, 140, '#4aa3df', 10, 4)
s += T(400, 250, 'SALT', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440;font-size:34px"') + T(400, 300, 'iodised', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
s += T(640, 250, 'the word', 's') + T(640, 278, 'on the front', 's') + arrow(600, 290, 500, 290, INK, 4)
put('sci.body.messages-in-the-body.L4', 'spot.3', s + title('A packet of salt'))

# ============ kaju-katli-style sweet with silver sheet (bonds L4 spot.1) ============
s = rect(0, 60, 800, 540, '#e8dcc0', 0, 0) + ell(400, 330, 320, 190, STEEL, 6) + ell(400, 330, 270, 150, STEEL2, 3)
d = [(400, 190), (530, 330), (400, 470), (270, 330)]
s += poly(d, '#e8d29a', 5) + poly([(400, 215), (500, 330), (400, 445), (300, 330)], '#d9d9dc', 3)
s += path('M330,300 L400,235 L430,262', 'none', 5, 'stroke="#ffffff" opacity=".8"') + path('M360,380 L420,420', 'none', 4, 'stroke="#ffffff" opacity=".6"')
for _ in range(10): s += circ(random.randint(330, 470), random.randint(280, 390), 3, W, 0, 'opacity=".7"')
s += T(600, 104, 'thin silver sheet on top', 's') + arrow(560, 116, 460, 250, INK, 4)
s += T(400, 570, 'a diamond-shaped sweet on a steel plate', 's')
put('sci.chemistry.bonds.L4', 'spot.1', s + title('A sweet in silver'))

# ============ black sand streaks on a beach (chemistry-in-industry L4 spot.5) ============
s = rect(0, 60, 800, 200, SKY, 0, 0) + rect(0, 220, 800, 70, '#6fb4d8', 0, 0) + ln(0, 290, 800, 290, 3) + rect(0, 290, 800, 310, '#eadfb5', 0, 0)
s += path('M0,290 C150,310 250,280 400,300 C560,320 680,290 800,300', 'none', 4, f'stroke="{W}"')
for d in ('M60,360 C180,340 300,390 420,370 C500,360 560,380 640,370', 'M120,430 C240,410 330,460 460,440 C560,425 620,450 700,440', 'M30,500 C160,480 280,530 400,510 C500,495 600,520 760,510'):
    s += path(d, 'none', 14, 'stroke="#2a2a2a" opacity=".85"')
s += path('M80,400 C150,396 210,410 280,402', 'none', 10, 'stroke="#2a2a2a" opacity=".8"')
for x, ph in ((90, 0), (650, 1), (720, 0)):
    s += path(f'M{x},290 C{x+8},230 {x-4},180 {x+10},130', 'none', 12, 'stroke="#8a6238"')
    for a in (-70, -30, 20, 60): s += f'<g transform="translate({x+10} 130) rotate({a})">' + path('M0,0 C30,-24 80,-20 100,6 C70,0 30,6 0,0Z', '#4a9a3a', 3) + '</g>'
s += T(400, 585, 'a beach with streaks of black sand among the pale sand', 's')
put('sci.chemistry.chemistry-in-industry.L4', 'spot.5', s + title('Black streaks in the sand'))

# ============ NPK fertiliser bag at roadside nursery (elements L4 spot.0) ============
s = rect(0, 60, 800, 540, '#d8e8c0', 0, 0) + ground(480, '#d9c6a0')
for x, c in ((130, '#c9825a'), (260, '#d99468'), (570, '#c9825a'), (690, '#d99468')):
    s += path(f'M{x-50},400 L{x-38},480 L{x+38},480 L{x+50},400Z', c, 4) + rect(x - 56, 380, 112, 28, c, 4, 4) + path(f'M{x},380 C{x-30},330 {x+10},310 {x},270 C{x+30},310 {x+34},340 {x},380Z', '#5fae4a', 3)
    s += circ(x, 262, 16, ['#e8593b', '#f6c744', '#e98aa8', '#8a4fb3'][int(x) % 4], 3)
s += path('M340,490 L350,200 C400,185 460,185 500,205 L505,490Z', '#e8d9a0', 5) + rect(358, 280, 140, 130, '#4a9a3a', 8, 4)
s += T(428, 365, 'NPK', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440;font-size:40px"') + T(428, 395, 'fertiliser', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;font-size:17px"')
s += T(400, 570, 'a bag of fertiliser leaning on flower pots', 's')
put('sci.chemistry.elements.L4', 'spot.0', s + title('Roadside nursery'))

# ============ CO2 extinguisher (names-and-formulas L4 spot.1) ============
s = rect(0, 60, 800, 540, '#e8dcc0', 0, 0) + rect(0, 60, 800, 540, '#dcd2b8', 0, 0) + ln(0, 520, 800, 520, 4)
s += rect(310, 210, 150, 280, '#d93a2a', 24, 5) + rect(345, 170, 80, 50, '#8d95a1', 6, 5) + rect(300, 160, 100, 14, '#4a4f58', 4, 4)
s += path('M425,200 C470,200 500,240 510,330', 'none', 12, 'stroke="#1f2440"') + path('M510,330 L520,330 L545,360 L498,366Z', '#1f2440', 4)
s += rect(325, 280, 120, 100, W, 6, 4) + T(385, 335, 'CO₂', 't') + T(385, 365, 'carbon dioxide', 's').replace('class="s"', 'class="s" style="font-size:14px"') if False else rect(325, 280, 120, 100, W, 6, 4) + T(385, 340, 'CO₂', 't').replace('26px', '36px')
s += rect(180, 440, 12, 90, '#8d95a1', 2, 3) if False else ''
s += rect(200, 190, 24, 12, '#4a4f58', 3, 3) + path('M212,196 L300,196', 'none', 4) if False else ''
s += rect(300, 330, 170, 22, '#4a4f58', 4, 4) if False else ''
s += T(620, 250, 'black horn', 's') + arrow(600, 262, 546, 340, INK, 4) + T(150, 340, 'label', 's') + arrow(190, 335, 322, 335, INK, 4)
s += T(400, 570, 'a red extinguisher with a black horn', 's')
put('sci.chemistry.names-and-formulas.L4', 'spot.1', s + title('Fire extinguisher'))

# ============ ice bowl with cup of sugar water (reaction-energy L4 a3.0) ============
s = rect(0, 440, 800, 160, '#c9a36a', 0, 0) + ln(0, 440, 800, 440, 4)
s += path('M120,300 C120,490 680,490 680,300Z', STEEL, 6) + ell(400, 300, 280, 36, STEEL2, 5)
random.seed(4)
for _ in range(34):
    x, y = random.randint(170, 630), random.randint(300, 330)
    s += f'<g transform="rotate({random.randint(-30,30)} {x} {y})">' + rect(x - 20, y - 18, 40, 36, '#dff2fb', 6, 3) + '</g>'
s += path('M350,200 L358,330 L442,330 L450,200Z', W, 5) + ell(400, 200, 50, 10, '#f4f6f8', 4) + path('M353,250 L358,328 L442,328 L447,250Z', '#d9effa', 3)
s += T(400, 150, 'small cup of sugar water', 's') + T(400, 540, 'steel bowl of ice', 's') + arrow(400, 160, 400, 190, INK, 3)
put('sci.chemistry.reaction-energy.L4', 'setup.a3.0', s + title('A cup inside the ice'))

# ============ faded curtain stripe (reaction-speed L3 spot.5) ============
s = rect(0, 60, 800, 40, '#a97c50', 0, 4) + ln(0, 80, 800, 80, 8, '#6a4a28')
for x in range(0, 800, 80):
    s += path(f'M{x},100 C{x+30},300 {x-20},450 {x+10},600 L{x+80},600 C{x+50},450 {x+100},300 {x+80},100Z', '#c0394a', 3, 'stroke-opacity=".7"')
    s += path(f'M{x+38},100 C{x+55},300 {x+20},450 {x+44},600', 'none', 3, 'stroke="#7a1f2c" opacity=".7"')
s += poly([(0, 220), (800, 130), (800, 330), (0, 420)], '#f3d8d0', 0, 'opacity=".72"')
s += T(400, 510, 'pale stripe where the sun falls', 's') + T(400, 560, 'bright colour deep in the folds', 's')
put('sci.chemistry.reaction-speed.L3', 'spot.5', s + title('A faded curtain'))

# ============ mango pickle jar (reaction-speed L4 spot.4) ============
s = rect(0, 60, 800, 540, '#e8dcc0', 0, 0) + rect(60, 470, 680, 26, '#a97c50', 4, 4)
s += path('M270,200 L270,170 L430,170 L430,200 C470,220 470,250 470,280 L470,450 C470,480 430,480 400,480 L300,480 C270,480 240,480 240,450 L240,280 C240,250 240,220 270,200Z', '#e9f2f7', 5) if False else ''
s += rect(250, 200, 220, 270, '#e9f2f7', 18, 5) + rect(270, 160, 180, 50, '#c0394a', 8, 5)
s += rect(258, 300, 204, 162, '#e8a323', 14, 0, 'opacity=".85"') + path('M258,300 L462,300', 'none', 4, 'stroke="#d98c1a"')
for x, y in ((290, 340), (350, 380), (410, 340), (320, 430), (400, 420)): s += poly([(x, y - 20), (x + 28, y - 4), (x + 18, y + 22), (x - 14, y + 20), (x - 22, y - 2)], '#7aa23a', 3) + ell(x + 4, y, 6, 3, '#c0394a', 0)
for x, y in ((300, 320), (440, 360), (270, 400), (445, 440)): s += path(f'M{x},{y} c10,-6 22,-4 28,6', 'none', 5, 'stroke="#c0292a"')
s += rect(540, 470, 120, 12, '#c9d1d9', 5, 4) if False else rect(530, 400, 16, 76, STEEL, 6, 4) + ell(538, 380, 24, 30, STEEL, 4)
s += T(600, 250, 'oil, red chilli,', 's') + T(600, 278, 'salt and mango', 's') + arrow(550, 290, 472, 340, INK, 4) + T(400, 560, 'a jar of mango pickle, with a spoon beside it', 's')
put('sci.chemistry.reaction-speed.L4', 'spot.4', s + title('Mango pickle'))

# ============ water lorry and sump (community L3 spot.0) ============
s = f'<rect width="800" height="600" fill="{SKY}"/>' + ground(480, '#b9b4a6') + sun(700, 110, 28)
s += rect(480, 140, 280, 340, '#e8a07a', 4, 5)
for r in range(3):
    for c in range(3): s += rect(504 + c * 84, 168 + r * 100, 50, 56, SKY, 4, 4)
s += rect(40, 340, 150, 100, '#2e5fa8', 8, 5) + rect(60, 360, 50, 40, SKY, 4, 4) + rect(190, 330, 270, 120, '#4aa3df', 40, 5) if False else ''
s += rect(220, 320, 250, 120, '#3b82c4', 50, 5) + rect(60, 350, 150, 90, '#2e5fa8', 10, 5) + rect(76, 366, 54, 40, SKY, 4, 4)
s += circ(130, 450, 30, '#2a2a2a', 5) + circ(130, 450, 12, '#8d95a1', 3) + circ(380, 450, 30, '#2a2a2a', 5) + circ(380, 450, 12, '#8d95a1', 3) + circ(310, 450, 30, '#2a2a2a', 5) + circ(310, 450, 12, '#8d95a1', 3)
s += rect(380, 500, 100, 40, '#6a5a44', 4, 4) + rect(392, 504, 76, 12, '#2a2a2a', 3, 3)
s += path('M450,400 C480,420 470,470 430,480 C400,490 420,510 440,505', 'none', 9, 'stroke="#1f2440"')
s += T(300, 570, 'long hose into the sump', 's') + T(300, 295, 'water lorry', 's')
put('sci.community.community-and-helpers.L3', 'spot.0', s + title('Water arrives by lorry'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

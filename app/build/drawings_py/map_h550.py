"""Code-drawn set-up pictures and 'spot it' pictures (batch h550) for Science units: single objects, simple tools, diagrams.
Everything is a flat, made-up illustration (no real photographs, no people).
python3 app/build/drawings_py/map_h550.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pts, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from map_h443 import Fmap, region
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, PAPER, STEEL, LGREY, GREY, GREEN, BROWN, WATER = '#ffffff', '#fffdf5', '#c9ced9', '#e6e8ef', '#9aa0b4', '#5fae4a', '#a0693a', '#9fcdf0'
TICK, CROSS = '#2a9d5c', '#d7263d'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK if sw else "none"}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK if sw else "none"}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def tick(x, y, s=1): return ln(x - 14 * s, y, x - 4 * s, y + 11 * s, TICK, 7 * s) + ln(x - 4 * s, y + 11 * s, x + 16 * s, y - 14 * s, TICK, 7 * s)
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 24, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def ruler_h(x, y, cm, step, h=56, num_from=0, ticks_mm=True):
    w = cm * step + 30; b = rect(x, y, w, h, '#f6d98a', 4, 4)
    for i in range(cm * 10 + 1):
        xx = x + 15 + i * step / 10
        L = 22 if i % 10 == 0 else 14 if i % 5 == 0 else 8
        if i % 10 == 0 or ticks_mm: b += ln(xx, y, xx, y + L, INK, 2.5 if i % 10 == 0 else 1.5)
    for i in range(0, cm + 1): b += plain(x + 15 + i * step, y + 44, str(i + num_from), 17, w=700)
    return b
def ruler_v(x, y, cm, step, w=56):
    h = cm * step + 30; b = rect(x, y, w, h, '#f6d98a', 4, 4)
    for i in range(cm * 10 + 1):
        yy = y + h - 15 - i * step / 10
        L = 22 if i % 10 == 0 else 14 if i % 5 == 0 else 8
        b += ln(x + w, yy, x + w - L, yy, INK, 2.5 if i % 10 == 0 else 1.5)
    for i in range(0, cm + 1): b += plain(x + 12, y + h - 15 - i * step + 6, str(i), 17, w=700)
    return b
def table(x, y, colw, rowh, nrows, heads, head_fill='#dfe9f7', size=21):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        b += plain(cx + cw / 2, y + rowh / 2 + 7, heads[i], size, w=700); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b
def stopwatch(x, y, r):
    b = rect(x - 9, y - r - 20, 18, 12, STEEL, 3) + circ(x, y, r, W)
    b += ''.join(ln(x + math.sin(k * math.pi / 6) * r * .78, y - math.cos(k * math.pi / 6) * r * .78, x + math.sin(k * math.pi / 6) * r * .92, y - math.cos(k * math.pi / 6) * r * .92, INK, 2.5) for k in range(12))
    return b + ln(x, y, x + r * .5, y - r * .45, RED, 4) + circ(x, y, 4, INK, 1)
def ground(y, col='#e8dcaa'): return rect(-10, y, 820, 620 - y, col, 4)
def glass(x, y, w, h, water=None, wfrac=.7, wcol=WATER):
    """straight tumbler seen from the side; x,y = top-left"""
    b = ''
    if water is not None:
        wh = h * wfrac; b += f'<rect x="{x + 3}" y="{y + h - wh}" width="{w - 6}" height="{wh - 3}" fill="{wcol}"/>'
    return b + f'<path d="M{x},{y} L{x + 4},{y + h} L{x + w - 4},{y + h} L{x + w},{y} " fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'

# ============ entropy L4 spot.5: salt on a steel plate ============
U = 'sci.order-chaos.entropy.L4'
body = elp(330, 330, 270, 150, STEEL) + elp(330, 330, 215, 110, LGREY, 3)
rn = random.Random(3)
for k in range(44):
    a = k / 44 * 6.2832; r = 1 - (rn.random() * .06)
    x, y = 330 + 242 * r * math.cos(a), 330 + 130 * r * math.sin(a)
    s = 11 + rn.random() * 3
    body += rect(x - s / 2, y - s / 2, s, s, W, 2.5, 1)
body += circ(640, 300, 92, W, 4) + rect(600, 262, 68, 68, W, 4, 3) + poly([(600, 262), (620, 240), (688, 240), (668, 262)], '#eef1f8', 4) + poly([(668, 262), (688, 240), (688, 308), (668, 330)], '#d9dce6', 4)
body += ln(640, 210, 560, 250, INK, 3, '6 6') + txt(660, 440, 'one crystal, close up', 21) + txt(330, 520, 'steel plate, salt in a white rim')
put(U, 'spot.5', body + title('Salt crystals are tiny cubes'))

# ============ entropy L4 setup.ch1.1: sieve over bowl ============
body = ground(470, '#f0e4bd')
body += pth('M180,420 L220,500 L580,500 L620,420Z', '#e8a07a', 4) + elp(400, 420, 220, 26, '#f4c9a8', 4)
body += pth('M240,300 Q400,430 560,300Z', '#d9dce6', 4) + elp(400, 300, 160, 22, '#eef1f8', 4)
for k in range(-6, 7):
    body += ln(400 + k * 22, 306, 400 + k * 20, 345 + 14 * (1 - abs(k) / 7) * 2, GREY, 1.5)
body += rect(550, 285, 190, 22, '#d9dce6', 4, 8, 'transform="rotate(-12 550 296)"')
for x, y in [(380, 275), (410, 282), (440, 276), (395, 294), (425, 296), (360, 292)]: body += circ(x, y, 5, '#f6f1e3', 2)
for x, y in [(375, 380), (405, 400), (435, 372), (415, 345)]: body += circ(x, y, 5, '#f6f1e3', 2)
for x, y in [(380, 440), (420, 450), (400, 470), (450, 455)]: body += circ(x, y, 5, '#f6f1e3', 2)
body += txt(150, 250, 'sieve', 24, a='start') + txt(150, 560, 'bowl', 24, a='start') + txt(640, 380, 'a few grains fall through', 20)
put(U, 'setup.ch1.1', body + title('Sieve over a bowl'))

# ============ plant leaning towards the window (symmetry a6.1, the-sun a3.2) ============
def lean(name, label):
    b = rect(520, 60, 30, 440, '#e9d9b0', 4) + rect(550, 100, 200, 380, '#cfeaff', 4)
    b += ln(650, 100, 650, 480, INK, 4) + ln(550, 290, 750, 290, INK, 4)
    b += circ(690, 150, 36, '#ffd84a', 0) + ''.join(ln(690 + 46 * math.cos(a), 150 + 46 * math.sin(a), 690 + 62 * math.cos(a), 150 + 62 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
    b += ground(500, '#d9c08a') + rect(250, 440, 110, 90, '#c0584a', 4, 6) + rect(240, 428, 130, 22, '#d46a58', 4, 4)
    b += pth('M305,430 C305,350 330,300 420,230', 'none', 9, f'style="stroke:#3f8a3a"')
    for (x, y, rot) in [(330, 360, -35), (365, 300, -20), (405, 248, 0), (310, 390, 150)]:
        b += elp(x, y, 40, 17, GREEN, 3.5, rot - 20)
    b += elp(440, 218, 42, 18, GREEN, 3.5, -30)
    b += ln(490, 215, 520, 200, ORG, 5) + poly([(518, 190), (540, 198), (522, 214)], ORG, 3)
    return b + txt(630, 530, 'window glass, sunlight outside', 20) + txt(290, 580, label, 24) + title(name)
put('sci.patterns-symmetry.symmetry-in-nature.L3', 'setup.a6.1', lean('Seen from the room side', 'plant leans towards the glass'))
put('sci.sky.the-sun.L3', 'setup.a3.2', lean('Money plant on the windowsill', 'money plant in a pot, leaning to the light'))

# ============ landforms L5 spot.0: soil from a train window ============
U = 'sci.planet-earth.landforms.L5'
body = rect(60, 80, 680, 440, '#dbe9f5', 0)
body += rect(90, 110, 620, 380, '#bfe3f5', 0) + f'<clipPath id="tw"><rect x="90" y="110" width="620" height="380"/></clipPath><g clip-path="url(#tw)">'
# three soil fields in perspective, left to right wedges
body += poly([(90, 250), (330, 250), (200, 490), (90, 490)], '#b5533a', 0) + poly([(330, 250), (470, 250), (560, 490), (200, 490)], '#3d3535', 0) + poly([(470, 250), (710, 250), (710, 490), (560, 490)], '#e8dcb4', 0)
body += ln(90, 250, 710, 250, '#3f8a3a', 5) + '</g>'
body += rect(90, 110, 620, 380, 'none', 8) + rect(60, 80, 680, 440, 'none', 6, 14)
body += txt(160, 420, 'red', 22, '#8a2f1a', w=700) + txt(380, 420, 'black', 22, '#1f2440', w=700) + txt(630, 420, 'pale', 22, '#6b5a2a', w=700)
body += rect(40, 530, 720, 36, '#a0693a', 4, 4)
put(U, 'spot.0', body + title('Soil colours from a train window') + txt(400, 592, 'fields of three soil colours, drawn as an example', 20))

# ============ landforms L5 setup.ch1.0: sand groove, water vanishes ============
body = rect(40, 120, 720, 380, '#ecd9a0', 4, 12)
body += pth('M80,310 L720,310', 'none', 40, 'style="stroke:#d4bb80"') + pth('M80,310 L720,310', 'none', 30, 'style="stroke:#e0c98a"')
body += poly([(80, 296), (210, 298), (330, 304), (410, 310), (330, 316), (210, 322), (80, 324)], BLUE, 3)
body += elp(440, 310, 50, 15, '#c8a964', 0) + elp(480, 310, 28, 10, '#d4bb80', 0)
body += rect(10, 255, 74, 56, W, 4, 6) + poly([(84, 262), (112, 290), (84, 296)], W, 3)
for k, x in enumerate((130, 170, 215, 270, 330, 390)): body += circ(x, 308 + (k % 2) * 3, 2.5, W, 0)
body += txt(150, 215, 'water poured in here', 21) + txt(480, 400, 'wet patch: the water has vanished', 21) + txt(400, 540, 'sand tray, seen from above, with a plain groove', 21)
put(U, 'setup.ch1.0', body + title('Water in a sand groove'))

# ============ structure-of-earth L5 setup.a2.0: paper strip and ruler ============
body = rect(40, 160, 720, 80, '#f8f3e4', 4, 2) + ruler_h(40, 300, 14, 49, 66)
for i in range(15):
    x = 55 + i * 49
    body += ln(x, 160, x, 240, INK, 3) + ln(x, 240, x, 300, '#c9a778', 1.5, '5 5')
body += txt(400, 140, 'paper strip, marked at each centimetre', 22) + txt(400, 410, 'ruler, 0 to 14 cm', 22) + txt(400, 500, 'line the 0 up with one end of the strip, then mark every cm', 20)
put('sci.planet-earth.structure-of-earth.L5', 'setup.a2.0', body + title('Strip and ruler'))

# ============ colours-of-fruit-and-flowers L4 setup.a6.1: notebook circle with dots ============
body = notebook(150, 70, 500, 470) + circ(400, 300, 150, 'none', 5)
rn = random.Random(7)
for c, n in (('#f6c744', 9), ('#ee7fa8', 8)):
    for _ in range(n):
        a, r = rn.random() * 6.28, rn.random() ** .5 * 118
        body += circ(400 + r * math.cos(a), 300 + r * math.sin(a), 11, c, 2.5)
body += circ(250, 520, 11, '#f6c744', 2.5) + plain(268, 527, 'yellow', 19, a='start') + circ(400, 520, 11, '#ee7fa8', 2.5) + plain(418, 527, 'pink', 19, a='start')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.a6.1', body + title('Dots in a circle'))

# ============ photosynthesis L4 spot.6: diya soot ============
body = ground(430, '#d9c08a') + pth('M270,400 Q400,500 530,400 Q530,370 270,370Z', '#c0584a', 4) + pth('M270,370 Q250,360 235,342 Q270,350 290,362Z', '#c0584a', 4)
body += pth('M400,372 C380,340 382,312 400,285 C418,312 420,340 400,372Z', '#ffb02e', 3) + pth('M400,368 C390,350 392,332 400,318 C408,332 410,350 400,368Z', '#ffe27a', 2)
body += pth('M400,282 C370,250 430,230 400,195 C370,160 430,140 400,100', 'none', 9, 'style="stroke:#2a2a33"')
body += txt(570, 140, 'thin black soot', 22, a='start') + ln(566, 140, 450, 150, INK, 2.5) + txt(590, 330, 'flame', 22, a='start') + ln(586, 330, 428, 330, INK, 2.5) + txt(400, 520, 'a clay lamp (diya)', 22)
put('sci.plants.photosynthesis.L4', 'spot.6', body + title('Soot rising from a diya flame'))

# ============ birth-of-solar-system L4 setup.a3.2: crater with ruler ============
body = circ(400, 280, 190, '#f4f1ea', 5) + circ(400, 280, 140, '#8a8790', 4)
body += elp(400, 250, 120, 70, '#9d9aa4', 0)
body += rect(180, 255, 440, 50, '#f6d98a', 4, 4)
for i in range(0, 111):
    xx = 190 + i * 4
    if xx > 610: break
    L = 22 if i % 10 == 0 else 14 if i % 5 == 0 else 8
    body += ln(xx, 255, xx, 255 + L, INK, 2.5 if i % 10 == 0 else 1.5)
body += ''.join(plain(190 + i * 40, 297, str(i), 15, w=700) for i in range(0, 11))
body += txt(400, 505, 'white rim, darker floor: lay the ruler across the middle', 21) + txt(130, 160, 'rim', 22) + ln(160, 170, 240, 200, INK, 2.5) + plain(400, 385, 'floor', 22, '#ffffff', w=700)
put('sci.sky.birth-of-solar-system.L4', 'setup.a3.2', body + title('Measuring across a crater') + txt(400, 570, 'a drawn crater, seen from above', 19))

# ============ TV with a cyclone swirl (exploring-space L3 spot.1, L4 spot.4) ============
def tv():
    f = Fmap(160, 90, 380, 76, 96, 5, 25)
    body = rect(110, 70, f.w + 100, 420, '#2a2f45', 5, 22) + region(f, '#a8d07f', '#7fb7e6') + f.end()
    cx, cy = f.P(88, 14)
    sp = ''
    for arm in range(3):
        d = ''
        for k in range(0, 70):
            t = k / 69; a = arm * 2.094 + t * 7.0; r = 8 + t * 120
            d += ('M' if k == 0 else 'L') + f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a) * .8:.1f} '
        sp += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round" opacity=".85"/>'
    sp += circ(cx, cy, 9, '#7fb7e6', 0)
    body += f'<clipPath id="tvc"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath><g clip-path="url(#tvc)">{sp}</g>'
    body += rect(f.x, f.y, f.w, f.h, 'none', 4) + rect(330, 490, 140, 26, '#2a2f45', 4, 6) + rect(270, 516, 260, 18, '#2a2f45', 4, 6)
    return body + txt(f.x + 40, f.y + 40, 'India', 20) + txt(cx + 6, f.y + f.h - 12, 'Bay of Bengal', 20) + title('A cyclone on the TV weather map') + txt(400, 580, 'a swirl of white cloud over the Bay of Bengal', 20)
put('sci.sky.exploring-space.L3', 'spot.1', tv())
put('sci.sky.exploring-space.L4', 'spot.4', tv())

# ============ moon-phases L4 spot.1: half Moon in blue afternoon sky above apartment block ============
body = f'<rect x="0" y="0" width="800" height="600" fill="#9fd0f0"/>'
body += f'<defs><clipPath id="hm"><rect x="560" y="60" width="100" height="200"/></clipPath></defs>'
body += circ(560, 160, 90, '#eaf3fb', 0) + f'<circle cx="560" cy="160" r="90" fill="#f7f3e4" clip-path="url(#hm)"/>'
body += f'<path d="M560,70 A90,90 0 0 1 560,250" fill="none" stroke="{INK}" stroke-width="4"/>' + ln(560, 70, 560, 250, '#a8c3da', 2, '6 6')
body += elp(300, 120, 90, 24, '#ffffff', 0) + elp(350, 105, 60, 22, '#ffffff', 0) + elp(150, 200, 70, 18, '#ffffff', 0)
body += rect(170, 280, 260, 320, '#e8a07a', 5) + rect(430, 360, 190, 240, '#d98c7a', 5) + rect(80, 400, 90, 200, '#e9b58f', 5)
for r in range(6):
    for c in range(4): body += rect(195 + c * 58, 300 + r * 46, 34, 28, '#fff2c4', 3)
for r in range(4):
    for c in range(3): body += rect(450 + c * 56, 380 + r * 48, 34, 28, '#fff2c4', 3)
body += txt(640, 290, 'half Moon, in daylight', 22)
put('sci.sky.moon-phases.L4', 'spot.1', body + title('The Moon by day') + txt(400, 585, 'a made-up apartment block', 19))

# ============ moon-phases L4 spot.6: ploughed field at sunrise ============
body = '<rect x="0" y="0" width="800" height="600" fill="#ffd9a0"/><rect x="0" y="0" width="800" height="200" fill="#f9b27a"/>'
body += '<rect x="0" y="120" width="800" height="100" fill="#fbc58d"/>'
body += f'<clipPath id="sr"><rect x="0" y="0" width="800" height="250"/></clipPath><circle cx="560" cy="250" r="70" fill="#ffd84a" clip-path="url(#sr)"/>'
body += poly([(0, 250), (800, 250), (800, 600), (0, 600)], '#a0693a', 4)
for i in range(-10, 18):
    x1 = 400 + i * 20; x2 = 400 + i * 130
    body += poly([(x1, 250), (x1 + 12, 250), (x2 + 52, 600), (x2 - 22, 600)], '#5a3b22', 0)
    body += poly([(x1 + 12, 250), (x1 + 20, 250), (x2 + 100, 600), (x2 + 52, 600)], '#d49a5a', 0)
body += ln(0, 250, 800, 250, INK, 4)
body += txt(200, 340, 'dark shadows in the furrows', 22, a='start') + txt(110, 120, 'low Sun at sunrise', 22, a='start')
put('sci.sky.moon-phases.L4', 'spot.6', body + title('A ploughed field at sunrise'))

# ============ other-worlds L5 setup.ch1.1: plates, stopwatch, chart ============
body = ground(420, '#f0e4bd')
for i in range(4):
    x = 120 + i * 130
    body += elp(x, 360, 60, 22, W, 4) + elp(x, 356, 42, 13, '#eef1f8', 2.5) + txt(x, 405, 'Plate ' + 'ABCD'[i], 20)
body += stopwatch(690, 330, 55) + txt(690, 420, 'stopwatch', 21)
body += table(160, 90, [160, 200], 44, 5, ['Plate', 'Time (s)'])
for r, n in enumerate('ABCD'): body += plain(240, 90 + 44 * (r + 1) + 30, n, 21, w=700)
body += txt(400, 520, 'time each plate, write the times in the chart', 22)
put('sci.sky.other-worlds.L5', 'setup.ch1.1', body + title('Plates, stopwatch and chart'))

# ============ doppler L5 setup.ch1.1: phone on stand above tray ============
body = ground(430, '#f0e4bd') + rect(280, 470, 280, 12, STEEL, 3) + rect(180, 395, 460, 60, '#cfe6f6', 4, 6) + rect(190, 425, 440, 30, WATER, 0)
body += rect(660, 150, 14, 330, '#8a8f9e', 4) + rect(620, 480, 100, 14, '#8a8f9e', 4, 4) + rect(380, 138, 296, 14, '#8a8f9e', 4) + rect(330, 110, 70, 100, '#2a2f45', 4, 8) + rect(338, 120, 54, 70, '#4a5a8a', 2, 3)
body += circ(365, 205, 3, W, 0) + ln(365, 210, 365, 232, GREY, 2, '4 4')
body += circ(300, 425, 8, RED, 3) + txt(300, 385, 'tap point', 21) + rect(530, 440, 40, 30, '#f6a8c0', 3, 2) + ln(565, 470, 590, 520, INK, 2.5) + txt(600, 535, 'tape mark', 21)
put('sci.sound.doppler-and-shock.L5', 'setup.ch1.1', body + title('Phone above the tray') + txt(400, 570, 'the phone listens from its stand while you tap the water', 20))

# ============ sound-moves L2 setup.g1.2: tricky pile ============
def pile(x, y, n, label, col):
    b = ''
    for k in range(n): b += rect(x + k * 3, y - k * 7, 190, 120, W if k < n - 1 else col, 4, 10)
    return b + plain(x + 95 + 3 * n, y - 7 * n + 70, label, 26, w=800)
body = pile(100, 330, 7, 'cards', '#dfe9f7') + pile(520, 360, 2, 'tricky', '#ffe0a8')
body += txt(205, 500, 'main pile', 22) + txt(620, 530, 'tricky pile, set apart', 22)
put('sci.sound.sound-moves.L2', 'setup.g1.2', body + title('A separate tricky pile'))

# ============ sources-of-sound L4 spot.2: pressure cooker ============
body = ground(470, '#d9c08a') + rect(240, 440, 320, 24, '#3a3a44', 4, 4)
body += pth('M270,300 L270,440 L530,440 L530,300Z', STEEL, 4) + pth('M250,300 Q400,240 550,300Z', '#dfe3ec', 4)
body += rect(205, 330, 70, 24, '#2a2f45', 4, 6) + rect(525, 330, 70, 24, '#2a2f45', 4, 6)
body += rect(385, 238, 30, 30, '#8a8f9e', 4, 4) + rect(378, 218, 44, 22, '#8a8f9e', 4, 4)
body += pth('M380,205 C360,185 400,170 380,150 C360,130 400,115 380,95', 'none', 7, 'style="stroke:#cfd7e6"') + pth('M420,205 C440,185 400,170 430,150 C455,130 410,115 440,95', 'none', 7, 'style="stroke:#cfd7e6"')
body += txt(570, 200, 'whistle', 22, a='start') + ln(566, 200, 424, 226, INK, 2.5) + txt(570, 120, 'steam', 22, a='start') + txt(160, 290, 'handle', 22) + txt(400, 510, 'pressure cooker on the stove', 22)
put('sci.sound.sources-of-sound.L4', 'spot.2', body + title('Steam through a whistle'))

# ============ waves L3 spot.5: curtain with waves under a ceiling fan ============
body = rect(0, 0, 800, 90, '#e8e8f0', 0) + ln(400, 0, 400, 40, INK, 6) + rect(380, 36, 40, 22, '#8a8f9e', 3, 4)
body += pth('M240,66 L560,66', 'none', 14, 'style="stroke:#8a8f9e"')
for r in (-1, 1): body += elp(400 + r * 120, 70, 100, 12, '#7a6ac0', 4, r * 4)
body += rect(120, 130, 560, 10, '#8a5a2a', 3, 4)
body += f'<path d="M130,140 L670,140 L670,500 ' + ''.join(f'Q{670 - 35 - k * 80:.0f},{500 + (30 if k % 2 == 0 else -30)} {670 - 70 - k * 80:.0f},500 ' for k in range(7)) + 'Z" fill="#8cc7e8" stroke="#1f2440" stroke-width="4" stroke-linejoin="round"/>'
for k in range(1, 14): body += ln(130 + k * 40, 142, 130 + k * 40 + 3 * math.sin(k), 495, '#6aaed4', 3)
body += pth('M130,560 Q200,520 270,560 T410,560 T550,560 T690,560', 'none', 5, f'style="stroke:{RED}"')
body += txt(400, 595, 'a ripple travelling along the curtain', 20, a='middle')
body += txt(130, 36, 'fan turning', 20, a='start') + pth('M300,32 q40,-26 80,0', 'none', 4, f'style="stroke:{RED}"')
put('sci.sound.waves.L3', 'spot.5', body)

# ============ relativity L4 setup.a1.2: 3-4-5 triangle ============
body = rect(80, 70, 640, 470, PAPER, 4, 6)
for i in range(1, 16): body += ln(80 + i * 40, 70, 80 + i * 40, 540, '#d5e2f3', 1.5)
for i in range(1, 12): body += ln(80, 70 + i * 40, 720, 70 + i * 40, '#d5e2f3', 1.5)
body += poly([(200, 470), (440, 470), (200, 230)], '#fff0b8', 5) if False else ''
body += poly([(200, 470), (440, 470), (200, 290)], '#fff0b8', 5)
body += rect(200, 440, 30, 30, 'none', 3) if False else ''
body += pth('M200,440 L230,440 L230,470', 'none', 3)
body += txt(320, 505, '4', 28) + txt(165, 385, '3', 28) + txt(345, 365, '5', 28)
body += txt(400, 595, 'a right-angled triangle, sides 3, 4 and 5', 21)
put('sci.space-time.relativity.L4', 'setup.a1.2', body + title('The 3, 4, 5 triangle'))

# ============ relativity L4 setup.a3.0: clock-error / distance table ============
body = table(150, 110, [250, 250], 56, 7, ['Clock error', 'Distance'], size=24)
body += txt(400, 560, 'one row for each satellite-clock example you work out', 21) if False else ''
body += txt(400, 540, 'fill in a row for each case: error first, then the distance', 21)
put('sci.space-time.relativity.L4', 'setup.a3.0', body + title('Clock errors and distances'))

# ============ time L2 spot.2: calendar above a steel water pot ============
body = rect(0, 0, 800, 600, '#f3e6c4', 0) + rect(0, 470, 800, 130, '#b98a5a', 4)
body += rect(220, 70, 360, 300, W, 5, 8) + rect(220, 70, 360, 70, '#e8593b', 5, 8) + circ(300, 70, 8, INK, 0) + circ(500, 70, 8, INK, 0)
for r in range(5):
    for c in range(7):
        body += plain(250 + c * 50, 180 + r * 38, str(r * 7 + c + 1) if r * 7 + c < 30 else '', 18, w=600)
body += txt(400, 100, 'calendar', 26, W, w=800) if False else plain(400, 118, 'calendar', 28, W, w=800)
body += pth('M600,470 C585,430 600,420 625,412 L695,412 C720,420 735,430 720,470Z', STEEL, 4) + elp(660, 412, 36, 9, '#dfe3ec', 4) + pth('M628,430 Q660,445 692,430', 'none', 3)
body += txt(660, 515, 'steel water pot', 21)
put('sci.space-time.time.L2', 'spot.2', body + title('A calendar and a water pot'))

# ============ dissolving L5 spot.2: steel coffee filter ============
body = ground(480, '#d9c08a') + '<g transform="translate(-110 0)">'
body += pth('M270,300 L280,400 L520,400 L530,300Z', STEEL, 4) + pth('M280,400 L290,470 L510,470 L520,400Z', '#dfe3ec', 4) + elp(400, 300, 130, 14, '#dfe3ec', 4)
body += pth('M300,240 L300,290 L500,290 L500,240Z', '#dfe3ec', 4) + elp(400, 240, 100, 10, STEEL, 4) + circ(400, 222, 12, '#8a8f9e', 3) + rect(380, 232, 40, 6, '#8a8f9e', 2)
for x, y in [(345, 280), (375, 276), (420, 282), (450, 277), (400, 284)]: body += circ(x, y, 4, '#5a3b22', 0)
body += rect(380, 470, 40, 0, W, 0) + pth('M370,520 L376,570 L424,570 L430,520Z', '#d9dce6', 4) + rect(372, 540, 52, 28, '#5a3b22', 2, 2)
body += circ(400, 490, 6, '#5a3b22', 0) + circ(400, 512, 6, '#5a3b22', 0)
body += '</g>' + txt(440, 270, 'ground coffee in the filter', 21, a='start') + txt(440, 330, 'hot water goes in at the top', 21, a='start') + txt(440, 550, 'dark coffee drips below', 21, a='start')
put('sci.states.dissolving.L5', 'spot.2', body.replace('<rect x="380" y="470" width="40" height="0"', '<rect x="0" y="0" width="0" height="0"') + title('A steel coffee filter'))

# ============ dissolving L5 setup.p1.1: ruler measuring water drop in narrow glass ============
body = ground(520, '#f0e4bd') + glass(300, 110, 90, 400, True, .55) + rect(300, 110, 0, 0, 'none', 0)
body += ln(285, 220, 420, 220, GREY, 3, '8 6') + ln(285, 290, 420, 290, RED, 4)
body += f'<path d="M300,110 L304,510 L386,510 L390,110" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += ruler_v(440, 150, 6, 57, 56) if False else ''
body += rect(445, 180, 52, 330, '#f6d98a', 4, 4)
for i in range(0, 34):
    yy = 505 - i * 9.4
    if yy < 185: break
    body += ln(497, yy, 497 - (22 if i % 10 == 0 else 14 if i % 5 == 0 else 8), yy, INK, 2.5 if i % 10 == 0 else 1.5)
body += txt(550, 225, 'water level at the start', 21, a='start') if False else txt(240, 222, 'start', 21, a='end') + txt(240, 296, 'now', 21, a='end', col=RED) if False else ''
body += txt(250, 225, 'level at the start', 20, a='end') + txt(250, 294, 'level now', 20, a='end', col=RED)
body += ln(362, 228, 362, 282, RED, 4) + poly([(362, 284), (354, 266), (370, 266)], RED, 2) + txt(520, 250, 'the drop is what you', 21, a='start') + txt(520, 280, 'read on the ruler', 21, a='start')
put('sci.states.dissolving.L5', 'setup.p1.1', body + title('How far did the level drop?'))

# ============ phase-maps L5 spot.3: camphor tablets ============
body = ground(430, '#d9c08a') + elp(210, 430, 140, 42, W, 4) + elp(210, 420, 100, 22, '#eef1f8', 3)
body += circ(210, 405, 18, W, 3) + elp(210, 405, 18, 8, '#eef1f8', 0)
body += rect(430, 300, 290, 140, '#e8a07a', 4, 6) + elp(575, 300, 145, 20, '#f2c4a0', 4)
body += elp(575, 360, 46, 30, W, 4) + elp(575, 352, 46, 12, '#eef1f8', 3)
body += txt(210, 500, 'saucer: a small tablet', 21) + txt(575, 500, 'box: a larger tablet', 21) + txt(400, 570, 'camphor tablets', 21)
put('sci.states.phase-maps.L5', 'spot.3', body + title('Camphor, small and large'))

# ============ properties-of-water L5 setup.p1.1: celery with ruler ============
body = ground(540, '#f0e4bd')
body += pth('M330,520 C320,360 340,200 360,110 L420,110 C410,210 400,370 400,520Z', '#b7dc8a', 4)
for k in (345, 365, 385): body += pth(f'M{k},512 C{k-8},360 {k+4},220 {k+14},120', 'none', 2.5, 'style="stroke:#8cbf5a"')
body += pth('M380,512 C372,400 375,300 386,250', 'none', 8, 'style="stroke:#e0306a"')
body += rect(480, 80, 56, 460, '#f6d98a', 4, 4)
for i in range(0, 41):
    yy = 530 - i * 11
    body += ln(536, yy, 536 - (22 if i % 10 == 0 else 14 if i % 5 == 0 else 8), yy, INK, 2.5 if i % 10 == 0 else 1.5)
body += ln(400, 250, 540, 250, RED, 3, '8 6') + txt(560, 245, 'top of the', 20, a='start') + txt(560, 270, 'coloured line', 20, a='start')
body += txt(180, 300, 'celery stalk', 22) + ln(250, 305, 345, 330, INK, 2.5) + txt(400, 590, 'measure from the cut end up to the top of the colour', 20) + txt(560, 120, 'ruler', 22, a='start')
put('sci.states.properties-of-water.L5', 'setup.p1.1', body + title('How far has the colour climbed?'))

# ============ solids-liquids-gases L4 setup.p1.1: dough ball with ruler ============
body = ground(430, '#f0e4bd') + pth('M250,430 C240,320 300,250 400,250 C500,250 560,320 550,430Z', '#f3dcae', 4)
body += ln(235, 250, 235, 430, GREEN, 5) + ln(225, 250, 245, 250, GREEN, 5) + ln(225, 430, 245, 430, GREEN, 5) + txt(200, 350, 'height', 22, a='end')
body += ln(250, 470, 550, 470, GREEN, 5) + ln(250, 460, 250, 480, GREEN, 5) + ln(550, 460, 550, 480, GREEN, 5) + txt(400, 505, 'width across', 22)
body += rect(140, 520, 520, 46, '#f6d98a', 4, 4)
for i in range(0, 51):
    xx = 155 + i * 10
    body += ln(xx, 520, xx, 520 + (22 if i % 10 == 0 else 14 if i % 5 == 0 else 8), INK, 2.5 if i % 10 == 0 else 1.5)
body += txt(400, 595, 'measure the height and the width with the ruler', 20)
put('sci.states.solids-liquids-gases.L4', 'setup.p1.1', body.replace(f'{ln(140,520,140,520)}', '') + title('A ball of dough'))

# ============ fate-of-universe L5 setup.c1.1: sticky notes around a question ============
body = rect(60, 80, 680, 460, W, 5, 6) + txt(400, 330, '?', 120, w=800) if False else rect(60, 80, 680, 460, W, 5, 6)
body += plain(400, 345, '?', 130, INK, w=800)
cols = ['#ffe27a', '#ffb3c6', '#a8e0a0', '#a8d4f6', '#ffd0a0', '#e0c0f0']
pos = [(100, 120, -4), (300, 105, 3), (540, 120, -3), (90, 380, 4), (330, 410, -3), (560, 385, 4), (630, 250, -6), (100, 250, 5)]
for k, (x, y, r) in enumerate(pos):
    body += f'<g transform="rotate({r} {x + 60} {y + 55})">' + rect(x, y, 120, 110, cols[k % 6], 3.5, 2) + ln(x + 16, y + 38, x + 100, y + 38, '#8a7a50', 2) + ln(x + 16, y + 62, x + 90, y + 62, '#8a7a50', 2) + ln(x + 16, y + 86, x + 70, y + 86, '#8a7a50', 2) + '</g>'
put('sci.story-of-universe.fate-of-universe.L5', 'setup.c1.1', body + title('Ideas around one big question'))

# ============ light-as-particles L5 spot.5: barcode scanner ============
body = ground(470, '#d9c08a') + rect(200, 360, 400, 110, '#f6ecd0', 4, 6) + rect(250, 390, 300, 60, W, 3)
rn = random.Random(11); x = 262
while x < 538:
    w = rn.choice((3, 5, 8)); body += rect(x, 398, w, 44, INK, 0); x += w + rn.choice((3, 5, 7))
body += rect(520, 130, 150, 80, '#3a3f55', 4, 14) + rect(580, 205, 40, 110, '#3a3f55', 4, 10) + rect(500, 160, 24, 22, '#8a8f9e', 3, 4)
body += poly([(500, 171), (300, 420), (460, 420)], RED, 0, 'opacity=".22"') + ln(300, 420, 460, 420, RED, 5)
body += txt(120, 300, 'red beam', 21, a='start') + txt(120, 328, 'sweeps across', 21, a='start') + txt(120, 356, 'the barcode', 21, a='start') + txt(300, 510, 'barcode on a packet', 21)
put('sci.the-very-small.light-as-particles.L5', 'spot.5', body + title('A barcode scanner at a till'))

# ============ light-as-particles L5 setup.p1.2: 6x6 grid, diagonal coloured ============
body = ''
x0, y0, s = 190, 110, 66
for r in range(6):
    for c in range(6):
        body += rect(x0 + c * s, y0 + r * s, s, s, '#ffd36a' if r == c else W, 3)
        if r == c: body += plain(x0 + c * s + s / 2, y0 + r * s + s / 2 + 8, str((r + 1) ** 2), 24, w=800)
for i in range(6): body += plain(x0 + i * s + s / 2, y0 - 12, str(i + 1), 22, w=700) + plain(x0 - 22, y0 + i * s + s / 2 + 8, str(i + 1), 22, w=700)
body += txt(610, 250, 'the doubles:', 22, a='start') + txt(610, 282, '1 × 1, 2 × 2 ...', 22, a='start') + txt(610, 330, 'coloured in', 22, a='start')
put('sci.the-very-small.light-as-particles.L5', 'setup.p1.2', body + title('A 6 by 6 multiplication grid') + txt(400, 585, 'row number × column number', 20))

# ============ light-as-particles L5 setup.ch1.1: phone with white screen and sticker ============
body = ground(540, '#f0e4bd') + rect(260, 60, 280, 470, '#2a2f45', 5, 36) + rect(280, 100, 240, 390, '#ffffff', 3, 8) + rect(370, 76, 60, 8, '#4a5070', 0, 4)
body += rect(375, 250, 50, 50, '#ffb3c6', 3, 6) + circ(400, 275, 6, INK, 0)
body += txt(570, 270, 'sticker on', 21, a='start') + txt(570, 296, 'the glass', 21, a='start') + ln(562, 275, 430, 275, INK, 2.5) + txt(130, 280, 'bright white screen', 21, a='middle')
put('sci.the-very-small.light-as-particles.L5', 'setup.ch1.1', body + title('A phone showing white'))

# ============ light-wave-or-packet L4 setup.a1.2: gap narrower, lines further apart ============
body = ''
rows = [('wide gap', 70, 12), ('narrower gap', 34, 26), ('narrowest gap', 14, 50)]
for k, (nm, g, sp) in enumerate(rows):
    y = 160 + k * 150
    body += rect(200, y - 66, 22, 66 - g / 2, '#8a8f9e', 3) + rect(200, y + g / 2, 22, 66 - g / 2, '#8a8f9e', 3)
    body += ln(80, y, 200, y, YEL, 6) + ln(222, y, 540, y, YEL, 3, '10 8')
    body += rect(560, y - 66, 24, 132, '#f0f0f6', 3)
    for j in range(-3, 4):
        yy = y + j * sp
        if abs(yy - y) < 60: body += rect(562, yy - 4, 20, 8, '#f2a516', 0)
    body += txt(300, y - 74, nm, 19)
body += txt(572, 590, 'screen', 21) + txt(211, 590, 'barrier with a gap', 21) + txt(690, 300, 'bright lines', 20) + txt(690, 326, 'further apart', 20)
put('sci.the-very-small.light-wave-or-packet.L4', 'setup.a1.2', body + title('A narrower gap spreads the lines'))

# ============ molecules L4 spot.3: ice cube floating ============
body = glass(250, 120, 300, 380, True, .8, WATER) + rect(262, 230, 276, 8, '#bfe3f5', 0)
body += rect(340, 215, 120, 120, '#e9f6fd', 4, 8) + f'<clipPath id="ic"><rect x="340" y="238" width="120" height="97"/></clipPath>' + f'<rect x="340" y="238" width="120" height="97" fill="#c8e7f7" opacity=".75"/>'
body += pth('M262,238 L538,238', 'none', 3, 'style="stroke:#3a79b8"') + ln(560, 238, 640, 238, INK, 2.5) + txt(650, 244, 'water level', 21, a='start')
body += ln(470, 224, 530, 150, INK, 2.5) + txt(540, 140, 'small part above', 21, a='start') + ln(470, 300, 600, 330, INK, 2.5) + txt(610, 340, 'most of the cube', 21, a='start') + txt(610, 368, 'is under the water', 21, a='start')
put('sci.the-very-small.molecules.L4', 'spot.3', body + title('An ice cube floats low') + txt(400, 560, 'a made-up drawing: ice floats with most of it below the surface', 19))

# ============ particle-zoo L5 setup.a3.2: two bumps meet and pass ============
def bump(cx, h, w=45): return [(x, -h * math.exp(-((x - cx) / w) ** 2)) for x in range(60, 741, 4)]
def wave(y, centres, hs, sign=(1, 1)):
    ps = []
    for x in range(60, 741, 4):
        v = sum(-s * h * math.exp(-((x - c) / 45) ** 2) for c, h, s in zip(centres, hs, sign)); ps.append((x, y + v))
    return ps
def line_of(ps, col=INK): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
body = ''
for y, cs, nm in ((150, (200, 600), 'moving towards each other'), (330, (400, 400), 'meeting in the middle'), (510, (600, 200), 'passing on, unchanged')):
    body += line_of(wave(y + 30, cs, (45, 45)), '#2a6eaf') + txt(400, y - 55, nm, 21)
body += arrowl_h(215, 105, 1) if False else ''
body += ln(150, 175, 250, 175, RED, 4) + poly([(262, 175), (244, 167), (244, 183)], RED, 2) + ln(650, 175, 550, 175, ORG, 4) + poly([(538, 175), (556, 167), (556, 183)], ORG, 2)
put('sci.the-very-small.particle-zoo.L5', 'setup.a3.2', body + title('Two bumps pass through each other'))

# ============ quantum L5 setup.a2.1: tally table ============
body = table(60, 150, [200, 120, 120, 120, 120], 80, 3, ['', 'Round 1', 'Round 2', 'Round 3', 'Round 4'], size=20)
body += plain(160, 270 + 8, 'Heads', 24, w=800) + plain(160, 350 + 8, 'Tails', 24, w=800)
body += txt(400, 480, 'make a tally mark in the box each time', 22)
put('sci.the-very-small.quantum.L5', 'setup.a2.1', body + title('A tally table'))

# ============ reduce-reuse-recycle L4 spot.2: tea-stall counter ============
body = rect(0, 430, 800, 170, '#b98a5a', 4) + rect(0, 400, 800, 40, '#d4a870', 4)
def tumbler(x, y): return pth(f'M{x-28},{y-80} L{x-22},{y} L{x+22},{y} L{x+28},{y-80}Z', STEEL, 4) + elp(x, y - 80, 28, 7, '#dfe3ec', 3) + ln(x - 24, y - 50, x + 24, y - 50, GREY, 2)
def tglass(x, y): return pth(f'M{x-24},{y-70} L{x-18},{y} L{x+18},{y} L{x+24},{y-70}', 'none', 4) + f'<rect x="{x-20}" y="{y-34}" width="40" height="30" fill="#e8a550" opacity=".75"/>'
for x in (90, 160, 230): body += tumbler(x, 400)
for x in (330, 400, 470): body += tglass(x, 400)
def cup(x, y): return pth(f'M{x-22},{y-34} L{x-15},{y} L{x+15},{y} L{x+22},{y-34}Z', W, 3.5) + elp(x, y - 34, 22, 5, '#eef1f8', 3)
for i, (x, y) in enumerate([(630, 400), (680, 400), (730, 400), (655, 370), (705, 370), (680, 340)]): body += cup(x, y)
body += txt(160, 450, 'steel tumblers', 21) + txt(400, 450, 'glasses', 21) + txt(680, 450, 'a heap of paper cups', 21) + txt(400, 150, 'tea stall counter', 24) if False else txt(160, 470, 'steel tumblers', 21) + txt(400, 470, 'glasses', 21) + txt(680, 470, 'a heap of paper cups', 21)
put('sci.waste.reduce-reuse-recycle.L4', 'spot.2', body + title('Cups on a tea stall counter'))

# ============ saving-water L5 setup.a5.1: paper towel under a pipe joint ============
body = ground(480, '#d9c08a') + rect(40, 150, 300, 60, '#8a8f9e', 4, 4) + rect(460, 150, 300, 60, '#8a8f9e', 4, 4) + rect(320, 140, 160, 80, '#6a6f80', 4, 6)
body += pth('M400,224 C395,250 405,260 400,280', 'none', 0) + pth('M400,226 C390,240 410,244 400,256 C390,270 408,274 400,290', 'none', 5, 'style="stroke:#4aa3df"') if False else ''
body += pth('M400,222 C388,240 412,244 400,262Z', BLUE, 3) + circ(400, 330, 8, BLUE, 3)
body += poly([(180, 440), (620, 440), (680, 480), (120, 480)], '#f4f0e0', 4)
body += elp(330, 460, 70, 12, '#ece8d4', 0) + elp(430, 460, 60, 10, '#7fb7e6', 0)
body += txt(330, 520, 'dry patch', 21) + txt(440, 520, 'wet patch', 21) if False else txt(260, 520, 'dry patch', 21) + txt(500, 520, 'wet patch', 21)
body += txt(400, 120, 'pipe joint', 22) + txt(160, 400, 'paper towel', 22) + ln(210, 408, 250, 440, INK, 2.5)
put('sci.water.saving-water.L5', 'setup.a5.1', body + title('A paper towel under the joint'))

# ============ ice-ages L5 spot.0: ice cube at a window ============
body = rect(80, 60, 640, 480, '#cfeaff', 5) + ln(400, 60, 400, 540, INK, 5) + ln(80, 300, 720, 300, INK, 5)
cx, cy = 400, 300
body += poly([(300, 200), (480, 200), (500, 220), (500, 400), (320, 400), (300, 380)], '#e9f6fd', 5) + poly([(300, 200), (480, 200), (500, 220), (320, 220)], '#f8fcff', 4) + poly([(480, 200), (500, 220), (500, 400), (480, 380)], '#c8e7f7', 4)
body += elp(405, 305, 45, 55, W, 0) + elp(405, 305, 45, 55, W, 0).replace('stroke="none"', '') if False else elp(405, 305, 48, 56, W, 0, 0).replace('fill="#ffffff"', 'fill="#ffffff" opacity=".8"')
for x, y, r in [(395, 285, 5), (418, 300, 4), (400, 320, 6), (385, 305, 3), (422, 330, 4), (410, 275, 3)]: body += circ(x, y, r, '#f3f9fd', 2, 'opacity=".95"')
body += txt(400, 100, 'window light behind', 21) + txt(560, 160, 'cloudy centre,', 21, a='start') + txt(560, 188, 'clear edges', 21, a='start') + ln(500, 230, 555, 180, INK, 2.5)
put('sci.weather.ice-ages.L5', 'spot.0', body + title('An ice cube against the window'))

# ============ weather L1 spot.1: street stall with blue plastic sheet, rain ============
body = '<rect x="0" y="0" width="800" height="600" fill="#c9d4e0"/>' + rect(0, 470, 800, 130, '#8f8f98', 4)
body += rect(190, 220, 10, 250, '#7a5a3a', 3) + rect(600, 220, 10, 250, '#7a5a3a', 3)
body += rect(180, 360, 440, 28, '#a0693a', 4, 3) + rect(200, 388, 400, 82, '#c58a52', 4, 3)
body += poly([(140, 240), (660, 240), (700, 190), (100, 190)], '#3a7fd0', 4) if False else poly([(150, 250), (650, 250), (700, 180), (100, 180)], '#3a7fd0', 4)
for x in (180, 270, 360, 450, 540, 630): body += ln(x, 250 if x > 150 else 250, x - 8, 258, INK, 3)
body += pth('M150,250 q-10,30 -22,62', 'none', 3) + pth('M650,250 q10,30 22,62', 'none', 3)
body += circ(300, 335, 24, '#f6c744', 3.5) + circ(360, 338, 20, '#e8593b', 3.5) + circ(420, 335, 24, '#9ad07a', 3.5) + circ(490, 338, 20, '#f28c28', 3.5)
rn = random.Random(5)
for _ in range(60):
    x, y = rn.randint(20, 780), rn.randint(20, 440)
    if 100 < x < 700 and 180 < y < 380: continue
    body += ln(x, y, x - 8, y + 26, '#4a78b0', 3)
for x in (130, 400, 670): body += ln(x, 262, x - 6, 280, '#4a78b0', 3)
body += txt(400, 160, 'blue plastic sheet, tied over the stall', 22) + txt(400, 560, 'a street stall in the rain, with no one at it', 20)
put('sci.weather.weather.L1', 'spot.1', body + title('Keeping dry in the rain'))

# ============ signs-of-life L3 spot.6: seed packet ============
body = ground(520, '#e8dcaa') + pth('M250,80 L550,80 L560,500 L240,500Z', '#f6e6b0', 4) + pth('M240,80 L560,80 L560,120 L240,120Z', '#e8593b', 4)
body += plain(400, 112, 'SEEDS', 30, W, w=800)
body += rect(290, 160, 220, 170, '#cfeaff', 3, 6) + ground(300, '#a0693a').replace('<rect x="-10"', '<rect x="290"').replace('width="820"', 'width="220"').replace('height="320"', 'height="30"')
body += pth('M400,300 C400,260 400,250 400,232', 'none', 6, 'style="stroke:#3f8a3a"') + elp(372, 228, 28, 14, GREEN, 3.5, -25) + elp(430, 222, 28, 14, GREEN, 3.5, 25)
body += plain(400, 390, '85 %', 60, w=800) + txt(400, 430, 'will sprout', 22) + txt(400, 580, 'a paper seed packet (an example number)', 20)
put('sci.what-is-life.signs-of-life.L3', 'spot.6', body + title('A seed packet'))

# ============ perception L4 setup.p1.2: upside-down window and tree on paper screen ============
body = rect(120, 60, 560, 470, '#fffdf5', 5, 6)
# window upside down: sill at top, glass below
body += rect(190, 120, 180, 220, '#cfeaff', 4) + ln(280, 120, 280, 340, INK, 4) + ln(190, 230, 370, 230, INK, 4) + rect(180, 100, 200, 20, '#e9d9b0', 4)
# tree upside down: trunk at top, crown below
body += rect(520, 120, 24, 130, '#8a5a2a', 4) + circ(532, 310, 70, GREEN, 4)
body += ln(150, 450, 650, 450, '#8a7a50', 2.5) + txt(400, 495, 'both are upside down on the paper screen', 21)
body += txt(280, 395, 'window, sill at the top', 20) + txt(532, 395, 'tree, roots end at top', 20) if False else txt(280, 380, 'window', 22) + txt(532, 410, 'tree', 22)
put('sci.what-is-real.perception-and-reality.L4', 'setup.p1.2', body + title('The picture on the screen') + txt(400, 580, 'turned upside down', 20))

# ============ air-around-us L3 spot.3: lotus stems ============
body = ground(430, '#d9c08a')
for k, (x1, y1, x2, y2) in enumerate([(120, 400, 480, 330), (130, 360, 500, 290), (140, 440, 520, 380), (120, 320, 470, 255), (150, 400, 520, 330)]):
    body += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#c9b27a" stroke-width="32" stroke-linecap="round"/>'
body += circ(640, 300, 90, '#f3ecd0', 5)
body += circ(640, 300, 12, '#ffffff', 3)
for k in range(7): body += circ(640 + 52 * math.cos(k * 6.2832 / 7), 300 + 52 * math.sin(k * 6.2832 / 7), 15, '#ffffff', 3)
body += ln(515, 280, 552, 290, INK, 2.5, '5 5') + txt(640, 430, 'cut end: tiny air holes', 21) + txt(300, 470, 'a pile of lotus stems', 22)
put('sci.air.air-around-us.L3', 'spot.3', body + title('A lotus stem, cut open') + txt(400, 570, 'the holes are drawn as an example', 19))

# ============ animal-minds L5 setup.g1.3: score sheet ============
body = notebook(190, 70, 420, 460) + plain(400, 130, 'Score', 34, w=800) + plain(400, 270, '4 × 4 + 5 = 21', 42, w=800) + ln(250, 295, 550, 295, '#e8593b', 4)
body += txt(400, 360, 'four fours (16), then five more', 21)
put('sci.animals.animal-minds.L5', 'setup.g1.3', body + title('A score sheet'))

# ============ insects L3 spot.2: cabbage leaf with round holes, light through them ============
body = '<rect x="0" y="0" width="800" height="600" fill="#cfeaff"/>' + circ(680, 90, 50, '#ffd84a', 0) + ''.join(ln(680 + 64 * math.cos(a), 90 + 64 * math.sin(a), 680 + 84 * math.cos(a), 90 + 84 * math.sin(a), '#f2a516', 6) for a in [k * math.pi / 5 for k in range(10)])
body += pth('M400,520 C300,520 190,420 200,300 C210,170 320,90 420,90 C540,90 620,190 610,310 C600,430 520,520 400,520Z', '#7cc15a', 5)
body += pth('M400,520 L400,150', 'none', 6, 'style="stroke:#d6efb4"') + ''.join(pth(f'M400,{y} L{400 + s * 130},{y - 60}', 'none', 4, 'style="stroke:#d6efb4"') for y in (230, 330, 420) for s in (-1, 1))
for x, y, r in [(300, 250, 20), (480, 200, 14), (460, 360, 24), (330, 400, 16), (520, 290, 11)]: body += circ(x, y, r, '#ffe98a', 4)
body += rect(380, 515, 40, 70, '#d6efb4', 4, 6)
body += txt(210, 520, 'cabbage leaf', 22) + txt(640, 400, 'light shines through', 21, a='middle') + txt(640, 428, 'each round hole', 21, a='middle')
put('sci.animals.insects.L3', 'spot.2', body + title('A leaf with round holes'))

# ============ staying-safe L1 spot.0: pan handle turned inward ============
body = ground(430, '#bfc4d0') + rect(120, 330, 560, 100, '#8a8f9e', 4, 6) + rect(120, 330, 560, 30, '#3a3a44', 4, 6) + rect(120, 430, 560, 40, '#6a6f80', 4)
body += rect(220, 310, 160, 20, '#2a2f45', 3, 4) + rect(540, 310, 90, 20, '#2a2f45', 3, 4)
body += pth('M240,310 L250,230 L430,230 L440,310Z', STEEL, 4) + elp(340, 230, 90, 10, '#dfe3ec', 4)
body += rect(430, 215, 150, 20, '#6a3a1a', 4, 8)
body += ln(120, 495, 680, 495, GREY, 3, '8 6') + plain(120, 540, 'front edge', 21, a='start') + txt(660, 540, 'back of the stove', 21, a='end')
body += txt(500, 190, 'handle turned inward', 22) + tick(600, 262, 1.2)
put('sci.basic-needs.staying-safe.L1', 'spot.0', body + title('Pan handle turned inward') + txt(400, 590, 'the handle points over the stove, not out over the front edge', 19))

# ============ growing-old A1.2: beans on damage plate + tally notebook ============
body = ground(430, '#f0e4bd') + elp(250, 400, 180, 60, W, 5) + elp(250, 392, 130, 36, '#eef1f8', 3)
rn = random.Random(2)
for _ in range(34):
    a, r = rn.random() * 6.28, rn.random() ** .5 * 100
    body += elp(250 + r * math.cos(a), 385 + r * math.sin(a) * .5, 14, 8, '#a0502a', 2.5, rn.randint(0, 170))
body += txt(250, 480, 'the damage plate', 22) + notebook(480, 120, 260, 330)
body += plain(610, 165, 'Tally', 24, w=800)
for r in range(3):
    for k in range(4): body += ln(520 + k * 14, 200 + r * 46, 520 + k * 14, 226 + r * 46, INK, 3)
    body += ln(512, 224 + r * 46, 574, 202 + r * 46, INK, 3)
put('sci.body.growing-old.L5', 'setup.a1.2', body + title('Beans and a tally'))

# ============ inside-a-tooth ch1.0: shell in vinegar ============
body = ground(520, '#f0e4bd') + glass(250, 200, 300, 320, True, .75, '#e8efc0')
body += pth('M330,380 Q360,330 430,340 Q470,370 440,420 Q380,450 330,380Z', '#f6f1e3', 4) + pth('M350,375 Q390,355 430,365', 'none', 2.5, 'style="stroke:#c9c1a8"')
rn = random.Random(4)
for _ in range(22):
    a = rn.random() * 6.28; r = 60 + rn.random() * 30
    body += circ(390 + r * math.cos(a) * 1.0, 385 + r * math.sin(a) * .7, rn.choice((4, 5, 7)), '#ffffff', 2.5)
body += txt(620, 300, 'vinegar', 22, a='middle') + ln(560, 305, 500, 305, INK, 2.5) + txt(160, 420, 'bare shell piece', 22, a='middle') + ln(250, 410, 335, 395, INK, 2.5) + txt(630, 400, 'bubbles all over', 22)
put('sci.body.inside-a-tooth.L4', 'setup.ch1.0', body + title('Shell in vinegar'))

# ============ chemical-reactions L5 spot.0: two pots, one sooty base ============
def pot(x, sooty):
    b = pth(f'M{x-100},300 L{x-90},420 L{x+90},420 L{x+100},300Z', STEEL, 4) + elp(x, 300, 100, 14, '#dfe3ec', 4) + rect(x - 130, 320, 36, 14, '#6a6f80', 3, 5) + rect(x + 94, 320, 36, 14, '#6a6f80', 3, 5)
    if sooty: b += pth(f'M{x-93},375 L{x-90},420 L{x+90},420 L{x+93},375 Q{x},395 {x-93},375Z', '#2a2a33', 3)
    return b
body = ground(440, '#d9c08a') + pot(220, True) + pot(580, False)
body += txt(220, 480, 'black base', 22) + txt(580, 480, 'clean base', 22) + txt(400, 560, 'two cooking pots side by side', 21)
put('sci.changes.chemical-reactions.L5', 'spot.0', body + title('Soot on a pot'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

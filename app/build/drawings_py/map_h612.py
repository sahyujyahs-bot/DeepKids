"""Code-drawn set-up cards and 'spot it' pictures (batch h612) for Science units: flat objects, tools and diagrams, no people.
python3 app/build/drawings_py/map_h612.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, CREAM, PAPER, WATER, GREY, LGREY, SKIN = '#ffffff', '#fff6e0', '#fffdf5', '#7fb7e6', '#9aa0b4', '#d9dce6', '#e9b48a'
RED, ORG, YEL, BLUE, GREEN, BROWN, TAN, NIGHT = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#a0693a', '#e3d3a0', '#1f2a5c'
TICK, CROSS = '#2a9d5c', '#d7263d'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def title(s): return f'<text class="t" x="400" y="40" text-anchor="middle">{s}</text>'
def arrow(ps, col=INK, w=4, dash=None):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 11 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    line = f'<polyline points="{pts(ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    return line + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def darrow(x1, y1, x2, y2, col=INK, w=4): return arrow([((x1 + x2) / 2, (y1 + y2) / 2), (x1, y1)], col, w) + arrow([((x1 + x2) / 2, (y1 + y2) / 2), (x2, y2)], col, w)
def tick(x, y, s=1): return pth(f'M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}', 'none', 7 * s, TICK)
def cross(x, y, s=1): return ln(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, CROSS, 7 * s) + ln(x + 12 * s, y - 12 * s, x - 12 * s, y + 12 * s, CROSS, 7 * s)
def sunball(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 10, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def slip(x, y, w, h, label, rot=0, fill='#fffdf5', size=22):
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">' + rect(x, y, w, h, fill, 3.5, 4) + txt(x + w / 2, y + h / 2 + size * .35, label, size) + '</g>'
def clockface(x, y, r, h, m):
    a, b = math.radians((h % 12 + m / 60) * 30), math.radians(m * 6)
    ticks = ''.join(ln(x + math.sin(k * math.pi / 6) * r * .8, y - math.cos(k * math.pi / 6) * r * .8, x + math.sin(k * math.pi / 6) * r * .92, y - math.cos(k * math.pi / 6) * r * .92, INK, 3) for k in range(12))
    return (circ(x, y, r, W) + ticks + ln(x, y, x + math.sin(a) * r * .5, y - math.cos(a) * r * .5, INK, 5) + ln(x, y, x + math.sin(b) * r * .78, y - math.cos(b) * r * .78, INK, 3.5) + circ(x, y, 4, INK, 1))
def ruler_h(x, y, cm, scale, h=46, numbers=True, fill='#f6e2a0'):
    """horizontal ruler, left edge at x, top at y, `scale` px per cm"""
    b = rect(x, y, cm * scale + 24, h, fill, 4, 3)
    for k in range(cm * 2 + 1):
        xx = x + 12 + k * scale / 2; tl = 18 if k % 2 == 0 else 10
        b += ln(xx, y, xx, y + tl, INK, 2.5)
        if k % 2 == 0 and numbers: b += f'<text x="{xx}" y="{y+40}" text-anchor="middle" style="font:600 16px sans-serif;fill:{INK}">{k//2}</text>'
    return b
def tape_h(x1, x2, y):
    return rect(x1 - 8, y - 18, 16, 36, '#f0d46a', 2.5, 2)

# ---------- Spot it / set-up pictures ----------
def blob(parts, fill, sw=4):
    """merged outline: circles (dx, dy, r) drawn fat in ink, then filled over the top"""
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="{INK}" stroke-width="{sw*2}"/>' for x, y, r in parts) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' for x, y, r in parts)
def crumple(x, y, r, seed=0):
    a = [(.9, 0), (1, .5), (.8, 1.1), (1, 1.7), (.85, 2.3), (1, 2.9), (.8, 3.6), (1, 4.2), (.85, 4.9), (1, 5.5)]
    ps = [(x + math.cos(t + seed) * r * k, y + math.sin(t + seed) * r * k) for k, t in a]
    b = poly(ps, '#f4f1e8', 3.5)
    for i in range(0, 10, 3): b += ln(ps[i][0] * .55 + x * .45, ps[i][1] * .55 + y * .45, ps[(i + 4) % 10][0] * .6 + x * .4, ps[(i + 4) % 10][1] * .6 + y * .4, '#b9b6aa', 2)
    return b

# --- birth of the solar system: biscuit capsule
b = rect(110, 80, 580, 400, '#d6edf8', 5, 46) + rect(140, 108, 520, 344, '#eef8fd', 3, 30)
for cx_, cy_ in ((200, 170), (600, 170), (200, 390), (600, 390)): b += crumple(cx_, cy_, 52, cx_ % 5)
ring = [(400 + math.cos(k * math.pi / 7) * 118, 280 + math.sin(k * math.pi / 7) * 100, 44) for k in range(14)]
b += blob(ring + [(400, 280, 90)], W)
b += circ(400, 280, 54, '#d9a65c', 4) + ''.join(circ(400 + math.cos(k * math.pi / 3) * 30, 280 + math.sin(k * math.pi / 3) * 30, 4, '#8a5a24', 1.5) for k in range(6)) + circ(400, 280, 6, '#8a5a24', 1.5)
b += txt(400, 366, 'biscuit', 22) + txt(400, 196, 'cotton wool', 22) + txt(200, 250, 'paper', 20) + txt(600, 250, 'paper', 20)
b += txt(400, 530, 'a plastic tub, seen from above; the paper is crumpled', 21)
put('sci.sky.birth-of-solar-system.L4', 'setup.ch1.1', b + title('Pad the biscuit in a tub'))

# --- other worlds: slips of beings and worlds
b = rect(50, 70, 700, 480, '#e3c9a0', 5, 14)
for k in range(0, 700, 70): b += ln(50 + k, 72, 50 + k, 548, '#d3b588', 2)
b += txt(400, 125, 'five beings', 28, w=700) + txt(400, 345, 'five worlds', 28, w=700)
for i in range(5):
    b += slip(66 + i * 133, 160, 112, 80, '', (-3, 2, -1, 3, -2)[i]) + slip(66 + i * 133, 380, 112, 80, '', (2, -3, 1, -2, 3)[i], '#e8f3fb')
put('sci.sky.other-worlds.L4', 'setup.a3.0', b + title('Slips laid in two rows'))

# --- other worlds L5: three discs at one scale (diameters 12,104 / 12,742 / 6,779 km)
b = notebook(40, 70, 720, 480)
for x, r, col, name, km in ((175, 95, '#f0d9a0', 'Venus', '12,100 km'), (430, 100, '#4aa3df', 'Earth', '12,700 km'), (650, 53, '#d9694a', 'Mars', '6,800 km')):
    b += circ(x, 290, r, col, 4) + txt(x, 440, name, 28, w=700) + txt(x, 472, km + ' across', 19)
b += txt(400, 520, 'all three drawn at the same scale', 18)
put('sci.sky.other-worlds.L5', 'setup.a1.0', b + title('Three discs at one scale'))

# --- stars and galaxies L4: the rava grain and the speck 11 cm away
b = ruler_h(50, 330, 12, 55, 56)
b += ''.join(f'<text x="{62+k*55}" y="{330+46}" text-anchor="middle" style="font:600 17px sans-serif;fill:{INK}">{k}</text>' for k in range(0)) + txt(400, 520, 'centimetres', 20)
gx, sx = 62, 62 + 11 * 55
b += circ(gx, 308, 11, '#e8c37a', 3) + txt(gx + 4, 270, 'rava grain', 21, a='start') + txt(gx + 4, 294 - 50, '(the Sun)', 20, a='start') if False else ''
b += circ(gx, 316, 11, '#e8c37a', 3) + txt(gx + 6, 430, 'rava grain', 22, a='middle') + txt(gx + 6, 456, '(the Sun)', 19) + arrow([(gx, 410), (gx, 392)], INK, 3)
b += circ(sx, 322, 3, '#2a6eaf', 1) + txt(sx - 6, 430, 'a tiny speck', 22) + txt(sx - 6, 456, '(the Earth)', 19) + arrow([(sx, 410), (sx, 392)], INK, 3)
b += darrow(gx, 222, sx, 222, '#2a6eaf', 4) + txt(400, 212, '11 centimetres', 24, '#2a6eaf', w=700)
b += ln(gx, 226, gx, 306, '#2a6eaf', 2, '5 5') + ln(sx, 226, sx, 312, '#2a6eaf', 2, '5 5')
put('sci.sky.stars-and-galaxies.L4', 'setup.a3.1', b + title('The Earth is a speck, 11 cm away'))

# --- stars and galaxies L5: Andromeda slip on a far wall, 25 metres away
b = rect(0, 440, 800, 160, '#e3c9a0', 0) + ln(0, 440, 800, 440, INK, 4)
b += rect(630, 80, 190, 360, '#f1e6cf', 4) + poly([(40, 440), (70, 410), (190, 410), (160, 440)], '#b5d3ea', 3.5)
b += txt(115, 392, 'bedsheet', 20) + txt(115, 366, 'the Milky Way', 19)
b += slip(655, 220, 140, 60, 'Andromeda', -3, '#fffdf5', 22) + rect(710, 208, 30, 12, '#f0d46a', 2, 1, 'transform="rotate(-3 725 214)"')
b += darrow(190, 480, 630, 480, '#2a6eaf', 4) + txt(410, 520, '25 metres', 26, '#2a6eaf', w=700) + ln(190, 452, 190, 494, '#2a6eaf', 2) + ln(630, 452, 630, 494, '#2a6eaf', 2)
b += txt(400, 580, 'a hall, seen from the side', 18)
put('sci.sky.stars-and-galaxies.L5', 'setup.p1.3', b + title('The Andromeda label, far away'))

# --- the Sun L3: solar water heater on a roof
b = rect(0, 480, 800, 120, '#9aa0b4', 0) + sunball(690, 120, 44)
b += rect(110, 360, 560, 190, '#efe0c4', 5) + rect(95, 340, 590, 26, '#c9c2b0', 5)
for r_ in range(2):
    for c_ in range(5): b += rect(150 + c_ * 105, 395 + r_ * 70, 60, 42, '#bfe3f5', 3.5)
b += '<g transform="translate(150 336) rotate(-22)">' + rect(0, -62, 250, 62, '#2b3355', 4, 3) + ''.join(ln(6, -52 + k * 11, 244, -52 + k * 11, '#6a78b0', 3) for k in range(5)) + '</g>'
b += ln(382, 246, 382, 340, INK, 5) + ln(266, 292, 266, 340, INK, 5) + rect(440, 222, 170, 58, W, 4, 29) + ln(470, 280, 470, 340, INK, 5) + ln(580, 280, 580, 340, INK, 5)
b += pth('M372,213 L408,213 L408,251 L442,251', 'none', 9, INK) + pth('M372,213 L408,213 L408,251 L442,251', 'none', 4, '#9aa0b4')
b += txt(525, 206, 'white tank', 22) + txt(130, 215, 'black pipes', 22) + arrow([(150, 226), (215, 262)], INK, 3)
b += arrow([(612, 168), (640, 150)], '#f2a516', 5) if False else ''
put('sci.sky.the-sun.L3', 'spot.1', b + title('A solar water heater'))

# --- the Sun L5: five imagined Suns with different numbers of spots
b = notebook(40, 70, 720, 480)
spots = {0: [(-30, -20, 7), (22, -34, 5), (-8, 18, 9)], 1: [(30, 20, 6), (-26, 28, 4), (10, -40, 8), (-34, -14, 5), (0, 4, 4), (38, -12, 4)], 2: [(-20, 10, 5)], 3: [(-30, -30, 6), (18, -24, 5), (30, 22, 7), (-22, 26, 5), (0, 0, 8), (-4, -44, 3), (44, -2, 4), (-44, 4, 4), (8, 40, 4), (24, 0, 3)], 4: [(-10, -22, 7), (20, 14, 5), (-26, 18, 6), (30, -20, 4)]}
for i, (x, y) in enumerate(((190, 220), (400, 220), (610, 220), (295, 420), (505, 420))):
    b += circ(x, y, 70, '#ffd84a', 4) + ''.join(circ(x + dx, y + dy, r, '#5a3a1a', 1.5) for dx, dy, r in spots[i]) + txt(x, y + 100 if y < 300 else y + 100, f'Sun {i+1}', 21, w=700)
put('sci.sky.the-sun.L5', 'setup.a1.0', b + title('Five paper Suns'))

# --- adding waves: the sum drawn point by point
b = rect(40, 70, 720, 480, PAPER, 4, 8)
x0, x1, ym = 80, 720, 320
for gx_ in range(x0, x1 + 1, 40): b += ln(gx_, 120, gx_, 520, '#c9d8ee', 1.5)
for gy_ in range(120, 521, 40): b += ln(x0, gy_, x1, gy_, '#c9d8ee', 1.5)
b += ln(x0, ym, x1 + 10, ym, INK, 3)
f1 = lambda x: 70 * math.sin(2 * math.pi * (x - x0) / 320)
f2 = lambda x: 40 * math.sin(2 * math.pi * (x - x0) / 160)
def curve(f, col, w, dy=0): return pth('M' + ' L'.join(f'{x},{ym - f(x):.1f}' for x in range(x0, x1 + 1, 4)), 'none', w, col)
b += curve(f1, '#2a6eaf', 4) + curve(f2, '#e8793b', 4) + curve(lambda x: f1(x) + f2(x), '#2e9d5c', 7)
for x in range(x0 + 20, x1, 40):
    b += ln(x, ym - f1(x), x, ym - f1(x) - f2(x), '#7a7f95', 2, '4 4') + circ(x, ym - f1(x) - f2(x), 6, '#2e9d5c', 2.5)
b += ln(80, 140, 120, 140, '#2a6eaf', 5) + txt(130, 147, 'wave 1', 20, a='start') + ln(250, 140, 290, 140, '#e8793b', 5) + txt(300, 147, 'wave 2', 20, a='start') + ln(420, 140, 460, 140, '#2e9d5c', 7) + txt(470, 147, 'the sum of the two', 20, a='start')
put('sci.sound.adding-waves.L5', 'setup.a2.2', b + title('Add the heights, point by point'))

# --- doppler and shock L5: tray of water, two tape marks 15 cm apart
b = rect(70, 100, 660, 400, '#b9bfce', 5, 40) + rect(110, 140, 580, 320, '#a8d4f0', 4, 20)
for yy in (190, 425): b += pth(f'M{170},{yy} q30,-14 60,0 t60,0 t60,0 t60,0 t60,0', 'none', 3, '#e6f3fb')
b += rect(80, 285, 26, 60, '#f0d46a', 3, 2) + rect(694, 285, 26, 60, '#f0d46a', 3, 2)
b += darrow(118, 315, 682, 315, INK, 4) + txt(400, 305, '15 centimetres', 24, w=700)
b += txt(400, 380, 'still water, about 1 cm deep', 21) + txt(400, 540, 'a tray from above, a paper tape mark on each rim', 19)
put('sci.sound.doppler-and-shock.L5', 'setup.ch1.0', b + title('Water in the tray, two marks'))

# --- sound moves L5: tape measure along one step
b = poly([(0, 600), (0, 470), (60, 470), (60, 420), (360, 420), (360, 360), (660, 360), (660, 300), (800, 300), (800, 600)], '#c9c2b0', 5)
b += rect(360, 340, 300, 20, '#f0d46a', 3, 2)
for k in range(26):
    xx = 360 + k * 12; b += ln(xx, 340, xx, 340 + (18 if k % 5 == 0 else 9), INK, 2)
for k in range(0, 26, 5): b += f'<text x="{360+k*12-(6 if k==25 else 0)}" y="{330}" text-anchor="{'end' if k==25 else 'middle'}" style="font:700 {22 if k==25 else 17}px sans-serif;fill:{RED if k==25 else INK}">{k}</text>'
b += ln(660, 336, 660, 360, RED, 4)
b += txt(510, 290, 'tape measure along the flat part of the step', 20)
b += darrow(360, 395, 660, 395, '#2a6eaf', 4) + txt(510, 440, '25 centimetres deep', 24, '#2a6eaf', w=700)
put('sci.sound.sound-moves.L5', 'setup.a4.1', b + title('Measure the depth of one step'))

# --- dimensions: a ball pushed under water; the ring shrinks
b = rect(60, 240, 420, 290, '#d6edf8', 5, 18) + rect(64, 262, 412, 264, WATER, 0, 14, 'fill-opacity=".7"') + ln(64, 262, 476, 262, '#1f5f99', 5)
b += circ(270, 322, 62, '#e8593b', 4) + elp(270, 262, 20, 6, 'none', 3.5)
b += txt(270, 420, 'ball', 24) + txt(110, 232, 'water surface', 21, a='start') + arrow([(380, 220), (300, 252)], INK, 3) + txt(386, 214, 'a tiny ring', 21, a='start')
b += rect(540, 240, 210, 210, '#a8d4f0', 5, 16) + elp(645, 345, 14, 14, 'none', 3.5) + circ(645, 345, 3, INK, 1)
b += txt(645, 225, 'seen from above', 21) + txt(645, 490, 'the ring is tiny', 20)
put('sci.space-time.dimensions.L4', 'setup.a3.2', b + title('Pushed fully under: a tiny ring'))

# --- relativity L4: the traveller's V-shaped path
b = rect(50, 70, 700, 450, PAPER, 4, 8)
gx0, gy0, c = 220, 450, 36
for k in range(0, 7): b += ln(gx0 + k * c, gy0 - 10 * c, gx0 + k * c, gy0, '#c9d8ee', 1.5)
for k in range(0, 11): b += ln(gx0, gy0 - k * c, gx0 + 6 * c, gy0 - k * c, '#c9d8ee', 1.5)
b += ln(gx0, gy0, gx0, gy0 - 10 * c, '#2a6eaf', 6) + pth(f'M{gx0},{gy0} L{gx0+4*c},{gy0-5*c} L{gx0},{gy0-10*c}', 'none', 6, '#e8793b')
b += circ(gx0, gy0, 8, INK, 1) + circ(gx0, gy0 - 10 * c, 8, INK, 1) + circ(gx0 + 4 * c, gy0 - 5 * c, 8, '#e8793b', 2)
b += txt(gx0 - 14, gy0 - 5 * c, 'the Earth', 21, '#2a6eaf', 'end', 700) + txt(gx0 + 4 * c + 18, gy0 - 5 * c - 14, 'out 4 squares', 21, '#e8793b', 'start', 700)
b += darrow(gx0, gy0 + 22, gx0 + 4 * c, gy0 + 22, INK, 3) + txt(gx0 + 2 * c, gy0 + 48, '4 across', 19) + txt(480, 380, '10 squares up', 21, a='start', w=700) + txt(480, 412, 'each square up: 1 year', 19, a='start') + txt(480, 440, 'each square across:', 19, a='start') + txt(480, 464, '1 light-year', 19, a='start')
put('sci.space-time.relativity.L4', 'setup.a1.1', b + title("The traveller's path"))

# --- relativity L4: a ten-year timeline with a flash every year
def star(x, y, r, col='#f6c744'):
    ps = [(x + (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 8 - math.pi / 2), y + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 8 - math.pi / 2)) for k in range(16)]
    return poly(ps, col, 3)
b = rect(40, 120, 720, 340, PAPER, 4, 8) + ln(80, 330, 730, 330, INK, 5) + arrow([(700, 330), (740, 330)], INK, 5)
for k in range(11):
    xx = 90 + k * 62; b += ln(xx, 318, xx, 342, INK, 4) + f'<text x="{xx}" y="372" text-anchor="middle" style="font:700 20px sans-serif;fill:{INK}">{k}</text>'
    if k: b += star(xx, 262, 22)
b += txt(400, 420, 'years', 22) + txt(400, 180, 'the stay-at-home twin sends a flash every year', 22)
put('sci.space-time.relativity.L4', 'setup.a2.0', b + title('A flash for each of the 10 years'))

STEEL, STEEL2 = '#c9ced9', '#a9b0c2'
def drop(x, y, s=1, col='#4aa3df'): return f'<path d="M{x},{y-14*s} q{11*s},{16*s} {11*s},{24*s} a{11*s},{11*s} 0 0 1 -{22*s},0 q0,-{8*s} {11*s},-{24*s}z" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
def bubble(x, y, r): return circ(x, y, r, '#e6f3fb', 2.5) + f'<path d="M{x-r*.5},{y-r*.1} a{r*.55},{r*.55} 0 0 1 {r*.5},-{r*.5}" fill="none" stroke="#fff" stroke-width="2"/>'
def steam(x, y, h=70): return pth(f'M{x},{y} q-14,-{h*.25} 0,-{h*.5} t0,-{h*.5}', 'none', 5, '#c3c9d8')

# --- dissolving: rasam in a pot, a ladle, a salt dabba
b = ln(0, 500, 800, 500, INK, 4) + rect(0, 500, 800, 100, '#e3c9a0', 0) + ln(0, 500, 800, 500, INK, 4)
b += rect(130, 300, 320, 190, STEEL, 4.5, 30) + elp(290, 300, 160, 26, STEEL2, 4.5) + elp(290, 304, 148, 19, '#c9772e', 3.5) + rect(100, 340, 34, 14, STEEL, 4, 7) + rect(446, 340, 34, 14, STEEL, 4, 7)
b += ln(160, 330, 160, 460, '#eef0f6', 6)
b += pth('M270,214 L560,90', 'none', 14, INK) + pth('M270,214 L560,90', 'none', 7, STEEL) + f'<path d="M222,222 a58,40 0 0 0 116,0 z" fill="{STEEL}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + f'<path d="M230,222 a50,30 0 0 0 100,0 z" fill="#c9772e" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
b += drop(280, 276, .9, '#c9772e') + drop(292, 296, .7, '#c9772e')
b += rect(540, 400, 140, 96, STEEL, 4.5, 14) + rect(534, 380, 152, 28, STEEL2, 4.5, 12) + circ(610, 372, 9, STEEL2, 4) + txt(610, 456, 'salt', 28, w=700)
b += txt(290, 560, 'rasam', 24) + txt(610, 540, 'salt dabba', 22)
put('sci.states.dissolving.L3', 'spot.0', b + title('Rasam in the pot, salt beside it'))

# --- evaporation L5: idli steamer lid with drops
b = rect(0, 500, 800, 100, '#e3c9a0', 0) + ln(0, 500, 800, 500, INK, 4)
b += rect(190, 340, 420, 160, STEEL, 4.5, 24) + elp(400, 340, 210, 28, STEEL2, 4.5) + elp(400, 344, 196, 20, '#8e97ad', 3) + rect(150, 380, 40, 16, STEEL, 4, 8) + rect(610, 380, 40, 16, STEEL, 4, 8)
b += ln(220, 380, 220, 470, '#eef0f6', 6)
b += '<g transform="rotate(-9 400 190)">' + f'<path d="M205,200 q10,-80 195,-80 q185,0 195,80z" fill="{STEEL}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + rect(205, 196, 390, 14, STEEL2, 4, 6) + rect(386, 92, 28, 26, INK, 3, 8) + circ(400, 90, 16, '#7a5a3a', 4) + '</g>'
for x, y, s_ in ((268, 262, 1), (330, 290, .9), (418, 270, 1), (480, 306, .9), (350, 236, .8), (540, 262, 1)): b += drop(x, y, s_)
b += steam(300, 330, 60) + steam(520, 330, 60)
b += txt(400, 560, 'drops run down inside the lid and fall back into the vessel', 21)
put('sci.states.evaporation-and-condensation.L5', 'spot.3', b + title('The lid of an idli steamer'))

# --- floating and sinking L5: katori full to the brim on a plate, a stone on a thread
b = rect(0, 400, 800, 200, '#e3c9a0', 0) + ln(0, 400, 800, 400, INK, 4)
b += elp(400, 480, 340, 76, W, 4.5) + elp(400, 484, 280, 50, '#eef0f6', 3)
b += f'<path d="M270,360 L270,410 q0,50 70,50 h60 q70,0 70,-50 L470,360z" fill="{STEEL}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + elp(370, 360, 100, 16, '#bfe3f5', 4) + elp(370, 355, 100, 10, '#e6f3fb', 0)
b += pth('M286,364 q84,-12 168,0', 'none', 5, '#e6f3fb')
b += pth('M600,462 q40,30 70,0 q30,-30 -10,-46', 'none', 4, INK) + poly([(574, 470), (592, 442), (632, 436), (650, 460), (632, 488), (590, 490)], '#8d8a86', 4) + ln(592, 454, 618, 452, '#b4b1ac', 3)
b += txt(370, 310, 'katori filled to the brim', 22) + txt(620, 372, 'stone on a thread', 22) + txt(400, 582, 'wide plate', 22)
put('sci.states.floating-and-sinking.L5', 'setup.a1.0', b + title('A full katori on a plate'))

# --- melting and solidifying L4: glass bangles on rods, a glowing furnace mouth
b = rect(0, 470, 800, 130, '#6b5a4a', 0) + rect(0, 0, 800, 470, '#4a4150', 0)
b += f'<path d="M230,470 v-170 a170,150 0 0 1 340,0 v170z" fill="#2a2430" stroke="{INK}" stroke-width="5"/>' + f'<path d="M270,470 v-150 a130,120 0 0 1 260,0 v150z" fill="#f28c28" stroke="{INK}" stroke-width="4"/>' + f'<path d="M310,470 v-120 a90,85 0 0 1 180,0 v120z" fill="#ffd84a"/>'
cols = ['#e8593b', '#2e9d5c', '#4aa3df', '#8a4fb3', '#f6c744', '#e87aa8']
for ri, yy in enumerate((200, 330, 460)):
    b += ln(30, yy, 770, yy, '#d9dce6', 7) + ln(30, yy, 770, yy, INK, 2)
    for k in range(14):
        xx = 60 + k * 50 + (25 if ri == 1 else 0)
        if xx > 760: continue
        b += f'<ellipse cx="{xx}" cy="{yy}" rx="9" ry="42" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="{xx}" cy="{yy}" rx="9" ry="42" fill="none" stroke="{cols[(k + ri) % 6]}" stroke-width="8"/>'
b += f'<text x="400" y="575" text-anchor="middle" style="font:600 21px sans-serif;fill:#fff6e0">bangles on rods; the furnace glows behind</text>'
put('sci.states.melting-and-solidifying.L4', 'spot.5', b + title('Glass bangles and a furnace', ).replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#4a4150"'))

# --- particles L5: a smell drifting from the kitchen into the living room
b = rect(60, 80, 680, 440, '#fffdf5', 6) + rect(60, 80, 340, 440, '#f6e8cf', 0) + ln(400, 80, 400, 230, INK, 10) + ln(400, 370, 400, 520, INK, 10)
b += rect(90, 225, 130, 100, STEEL2, 4, 6) + circ(155, 275, 36, STEEL, 4.5) + circ(155, 275, 26, '#c9772e', 3)
b += rect(570, 410, 150, 70, '#c9a5dc', 4, 12) + rect(570, 390, 150, 26, '#b087c9', 4, 10)
for k, yy in enumerate((255, 295, 335)):
    b += pth(f'M{200},{yy} q30,-22 60,0 t60,0 t60,0 t60,0 t60,0 t40,0', 'none', 5, '#e8793b') + arrow([(540, yy - 4), (556, yy)], '#e8793b', 4)
b += txt(230, 490, 'kitchen', 26, w=700) + txt(560, 130, 'living room', 26, w=700) + txt(400, 396, 'open door', 20) + txt(155, 205, 'pot of sambar', 20) + txt(645, 505, 'sofa', 20)
put('sci.states.particles.L5', 'spot.3', b + title('A smell drifts through the open door'))

# --- antimatter L5: six paper slips
b = rect(50, 80, 700, 440, '#e3c9a0', 5, 14)
for i, lab in enumerate(('up', 'up', 'down', 'down', 'down', 'anti-up')):
    x, y = 90 + (i % 3) * 220, 130 + (i // 3) * 200
    b += slip(x, y, 180, 130, lab, (-3, 2, -1, 3, -2, 2)[i], '#e8f3fb' if lab == 'anti-up' else '#fffdf5', 34)
b += txt(400, 560, 'six slips on the table', 20)
put('sci.the-very-small.antimatter.L5', 'setup.a2.0', b + title('Slips for the quark cards'))

# --- balls and ripples L3: a calm harbour with a sponge along the rim
b = rect(60, 100, 680, 400, '#b9bfce', 5, 30) + rect(90, 130, 620, 340, '#a8d4f0', 4, 16)
for r_ in (30, 62, 94): b += f'<path d="M{110+r_},{300-r_*1.4} q{r_*.5},{r_*1.4} 0,{r_*2.8}" fill="none" stroke="#e6f3fb" stroke-width="4" stroke-linecap="round"/>'
b += rect(640, 135, 62, 330, '#f0d46a', 4, 8) + ''.join(elp(650 + (k % 2) * 28, 165 + k * 40, 6, 5, '#c9a93a', 1.5) for k in range(8))
b += poly([(520, 300), (550, 276), (590, 276), (610, 300), (590, 324), (550, 324)], W, 4) + ln(536, 300, 596, 300, '#c9d8ee', 3)
b += txt(240, 168, 'ripples come from this end', 19, a='start') + txt(560, 245, 'boat', 22) + txt(600, 545, 'sponge along the rim', 20) + txt(220, 545, 'a tray from above', 20)
put('sci.the-very-small.balls-and-ripples.L3', 'setup.ch1.2', b + title('Soft edges: a sponge on the rim'))

# --- balls and ripples L3: the tricky pile at the side of the table
b = rect(40, 80, 720, 440, '#e3c9a0', 5, 14)
for i, (lab, n) in enumerate((('Ball-like', 4), ('Ripple-like', 3), ('Both', 2))):
    x = 90 + i * 190
    b += txt(x + 70, 150, lab, 24, w=700) + rect(x, 175, 140, 5, INK, 0)
    for k in range(n): b += rect(x + k * 4, 200 + k * 10 + (n - k) * 0, 140, 90, '#fffdf5', 3.5, 6)
b += rect(640, 340, 90, 56, '#fffdf5', 3.5, 6, 'transform="rotate(-6 685 368)"') + rect(646, 350, 90, 56, '#fffdf5', 3.5, 6, 'transform="rotate(4 690 378)"') + rect(642, 362, 90, 56, '#f9d9d2', 3.5, 6, 'transform="rotate(-2 687 390)"')
b += txt(685, 470, 'tricky pile', 24, w=700) + ln(520, 380, 620, 380, INK, 3, '6 6')
put('sci.the-very-small.balls-and-ripples.L3', 'setup.g1.3', b + title('Wrong answers go in a tricky pile'))

# --- molecules L4: the water sieve, cup covered with cloth
def cup(x, y, w=170, h=190, water=True):
    b = f'<path d="M{x-w/2},{y} h{w} l-18,{h} q-2,12 -14,12 h-{w-64} q-12,0 -14,-12z" fill="#dff1fb" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    if water: b += f'<path d="M{x-w/2+8},{y+34} h{w-16} l-14,{h-46} q-2,8 -10,8 h-{w-84} q-8,0 -10,-8z" fill="#7fb7e6" fill-opacity=".85"/>'
    return b
def cloth_band(x, y, w=170):
    return f'<path d="M{x-w/2-14},{y-8} q{w/2+14},-16 {w+28},0 l-8,24 q-{w/2+6},12 -{w+12},0z" fill="#f2c7d3" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(x - w / 2 - 2, y + 4, w + 4, 10, '#c0584a', 3, 5)
b = rect(0, 480, 800, 120, '#e3c9a0', 0) + ln(0, 480, 800, 480, INK, 4) + cup(400, 270) + cloth_band(400, 270)
for k in range(5): b += ln(335 + k * 32, 268, 335 + k * 32, 278, '#b7788a', 2)
b += txt(400, 240, 'cloth', 22) + txt(560, 285, 'rubber band', 22, a='start') + arrow([(556, 282), (500, 284)], INK, 3) + txt(400, 540, 'cup full of water', 22)
put('sci.the-very-small.molecules.L4', 'setup.c1.0', b + title('Cloth over the cup'))
b = rect(120, 400, 560, 170, '#d9dce6', 5, 30) + rect(160, 430, 480, 110, '#eef0f6', 4, 20) + elp(400, 490, 40, 12, '#9aa0b4', 3)
# inverted cup: base up, cloth at the bottom
b += f'<path d="M318,110 h164 l16,190 h-196z" fill="#dff1fb" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/><path d="M326,150 h148 l12,142 h-172z" fill="#7fb7e6" fill-opacity=".85"/>'
b += f'<path d="M300,300 q100,-16 200,0 l-8,24 q-92,12 -184,0z" fill="#f2c7d3" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(306, 296, 188, 9, '#c0584a', 3, 4)
b += txt(400, 384, 'sink', 22) + txt(560, 215, 'the water stays in', 22, a='start') + arrow([(556, 212), (500, 212)], INK, 3) + txt(250, 318, 'cloth', 22) + arrow([(290, 312), (330, 312)], INK, 3)
put('sci.the-very-small.molecules.L4', 'setup.c1.1', b + title('Turn it over above the sink'))

# --- waves of matter L5: a rope shaken into a long regular wave
b = rect(0, 470, 800, 130, '#e3c9a0', 0) + ln(0, 470, 800, 470, INK, 4)
xs = list(range(120, 761, 4)); amp = 70
wave = lambda x: 280 - amp * math.sin(2 * math.pi * (x - 120) / 320 + math.pi / 2 * 0 + 0)
b += rect(60, 200, 40, 270, '#a0693a', 4, 4) + circ(100, 280, 8, INK, 2)
for k in range(2):
    xc = 120 + 80 + k * 320; b += ln(xc, 280 - amp - 22, xc, 280 + amp + 22, '#7a7f95', 2, '5 5')
b += pth('M' + ' L'.join(f'{x},{wave(x):.1f}' for x in xs), 'none', 12, INK) + pth('M' + ' L'.join(f'{x},{wave(x):.1f}' for x in xs), 'none', 6, '#e8793b')
for x in (200, 520): b += circ(x, wave(x), 9, RED, 3)
b += txt(200, 150, 'crest', 24, RED, w=700) + txt(520, 150, 'crest', 24, RED, w=700) + darrow(200, 186, 520, 186, INK, 3) + txt(360, 170, 'one wavelength', 20)
b += txt(80, 500, 'post', 20) + txt(400, 540, 'the rope, shaken steadily', 22)
put('sci.the-very-small.waves-of-matter.L5', 'setup.a2.1', b + title('A long, regular wave'))

# --- weather L3: a ruler in each jar (14 mm and 18 mm of water left)
def jar_body(x, wtr_h, funnel=False, mm=10):
    base = 470; w = 150
    b = f'<path d="M{x-w/2},{base-300} v300 q0,10 10,10 h{w-20} q10,0 10,-10 v-300" fill="#eaf6fc" fill-opacity=".6" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    b += rect(x - w / 2 + 3, base - wtr_h, w - 6, wtr_h - 1, '#7fb7e6', 0, 0, 'fill-opacity=".85"') + ln(x - w / 2 + 3, base - wtr_h, x + w / 2 - 3, base - wtr_h, '#1f5f99', 3)
    if funnel: b += poly([(x - 100, base - 360), (x + 100, base - 360), (x + 14, base - 270), (x - 14, base - 270)], '#f6c744', 4) + rect(x - 14, base - 275, 28, 44, '#f6c744', 4)
    return b
def ruler_v(x, y0, mm, scale=10):
    b = rect(x, y0 - mm * scale - 14, 34, mm * scale + 14, '#f6e2a0', 3.5, 2)
    for k in range(mm + 1): b += ln(x, y0 - k * scale, x + (20 if k % 5 == 0 else 11), y0 - k * scale, INK, 2)
    for k in range(0, mm + 1, 5):
        if k: b += f'<text x="{x+24}" y="{y0-k*scale+5}" style="font:700 13px sans-serif;fill:{INK}">{k}</text>'
    return b
b = rect(0, 475, 800, 125, '#e3c9a0', 0) + ln(0, 475, 800, 475, INK, 4)
b += jar_body(210, 140) + ruler_v(236, 470, 25) + jar_body(590, 180, True) + ruler_v(616, 470, 25)
b += circ(236, 470 - 140, 5, RED, 1) + circ(616, 470 - 180, 5, RED, 1)
b += txt(210, 130, 'plain jar', 24, w=700) + txt(210, 555, '14 mm of water left', 24, '#2a6eaf', w=700) + txt(590, 85, 'jar with a funnel', 24, w=700) + txt(590, 555, '18 mm of water left', 24, '#2a6eaf', w=700)
put('sci.weather.weather.L3', 'setup.c2.2', b + title('A ruler in each jar'))

# --- weather L4: the Drying Diary kit
b = rect(40, 80, 720, 440, '#e3c9a0', 5, 14)
b += poly([(70, 140), (270, 130), (285, 290), (80, 300)], '#d7e8f4', 4) + ''.join(ln(82 + k * 6, 150 + k * 14, 270 + k * 3, 142 + k * 14, '#b6cfe3', 2) for k in range(0))
b += circ(178, 215, 30, '#8fc1e6', 3) + pth('M178,185 q4,-4 8,0', 'none', 2, '#fff')
b += pth('M120,380 q70,-10 140,10', 'none', 9, STEEL2) + elp(280, 392, 30, 18, STEEL, 4, -10) + pth('M120,380 q70,-10 140,10', 'none', 5, STEEL)
b += drop(270, 366, .8) + txt(180, 330, 'wet cloth', 22) + txt(190, 440, '1 teaspoon of water', 20)
b += clockface(400, 160, 64, 4, 30) + txt(400, 262, 'write the time', 20)
tb = rect(480, 300, 250, 190, W, 4) + rect(480, 300, 250, 44, '#dfe9f7', 4) + ln(580, 300, 580, 490, INK, 3) + ln(640, 300, 640, 490, INK, 3)
for r_ in range(1, 4): tb += ln(480, 300 + 44 + r_ * 36, 730, 300 + 44 + r_ * 36, INK, 3)
tb += txt(530, 329, 'Day', 19, w=700) + txt(610, 329, 'start', 19, w=700) + txt(685, 329, 'dry (min)', 17, w=700)
b += tb + txt(605, 520 - 6, 'a table with columns', 18)
put('sci.weather.weather.L4', 'setup.p1.1', b + title('Wet the cloth, note the time'))

# --- air L3: water poured into a dry plant pot, bubbles rise
b = rect(0, 490, 800, 110, '#e3c9a0', 0) + ln(0, 490, 800, 490, INK, 4)
b += poly([(260, 300), (540, 300), (500, 490), (300, 490)], '#c0584a', 4.5) + rect(246, 270, 308, 40, '#c8665a', 4.5, 8) + elp(400, 290, 130, 20, '#6b4a2c', 4)
b += ''.join(bubble(x, y, r) for x, y, r in ((330, 270, 10), (370, 250, 14), (440, 262, 9), (470, 235, 12), (410, 215, 8), (350, 205, 7), (500, 285, 7)))
jug = '<g transform="translate(451 168) rotate(-110)">' + f'<path d="M-55,0 L-72,-10 L-55,14 L-55,140 q0,12 12,12 h86 q12,0 12,-12 V0z" fill="#7fb7e6" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + rect(55, 24, 26, 84, 'none', 5, 12) + '</g>'
b += jug + pth('M470,222 q4,30 -20,58', 'none', 9, WATER) + pth('M470,222 q4,30 -20,58', 'none', 2.5, INK, 'stroke-dasharray="1 12"')
b += txt(400, 540, 'dry soil, water poured on top', 22) + txt(160, 340, 'bubbles rise', 22) + arrow([(190, 322), (260, 270)], INK, 3)
put('sci.air.air-around-us.L3', 'spot.6', b + title('Bubbles from a watered plant pot'))

# --- pets and birds L2: a care chart with minutes
b = notebook(40, 70, 480, 470) + txt(280, 125, 'Care chart: jobs and minutes', 22, w=700)
for k, (j, m) in enumerate((('walk', '30 minutes'), ('meals', '10 minutes'), ('brushing', '10 minutes'), ('fresh water', '5 minutes'))):
    yy = 190 + k * 70
    b += txt(70, yy, j, 26, a='start') + txt(500, yy, m, 24, a='end', w=700) + ln(70, yy + 14, 500, yy + 14, '#c9d8ee', 2, '2 6')
b += clockface(660, 220, 90, 3, 0) + txt(660, 350, 'time for each job', 20)
put('sci.animals.pets-and-birds.L2', 'setup.p2.1', b + title('A list of jobs and a clock'))

# --- growing old L5: two moong packets with different dates
def packet(x, y, label, date, col):
    return (f'<g transform="rotate(-2 {x} {y})">' + poly([(x - 90, y), (x + 90, y), (x + 90, y + 200), (x - 90, y + 200)], col, 4.5) + ''.join(ln(x - 90 + k * 6, y, x - 90 + k * 6, y + 10, INK, 2) for k in range(0, 30, 1)) + ln(x - 90, y + 12, x + 90, y + 12, INK, 3)
            + circ(x, y + 70, 26, '#8fbf5a', 3) + circ(x - 6, y + 66, 5, '#6f9a3c', 1) + circ(x + 8, y + 76, 5, '#6f9a3c', 1)
            + txt(x, y + 130, label, 30, w=700) + rect(x - 80, y + 148, 160, 38, '#fffdf5', 3, 4) + txt(x, y + 172, date, 15) + '</g>')
b = rect(0, 450, 800, 150, '#e3c9a0', 0) + rect(40, 440, 720, 22, '#a0693a', 4.5, 3) + ln(0, 440, 800, 440, INK, 0)
b += packet(230, 220, 'moong', 'best before 03 / 2026', '#f2c7d3') + packet(570, 220, 'moong', 'best before 09 / 2027', '#c8e3a8')
b += txt(230, 500, 'older packet', 22) + txt(570, 500, 'fresher packet', 22) + txt(400, 565, 'a kitchen shelf', 20)
put('sci.body.growing-old.L5', 'spot.3', b + title('Two packets, two dates'))

# --- gut and bladder health L4: sabja seeds with jelly coats in a glass of sherbet
b = rect(0, 500, 800, 100, '#e3c9a0', 0) + ln(0, 500, 800, 500, INK, 4)
b += f'<path d="M280,90 h240 l-24,400 q-2,10 -12,10 h-168 q-10,0 -12,-10z" fill="#eaf6fc" fill-opacity=".7" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M286,150 h228 l-20,336 q-2,8 -10,8 h-168 q-8,0 -10,-8z" fill="#f2a0b8" fill-opacity=".85"/>' + ln(286, 150, 514, 150, '#d9708f', 4)
import random
SEEDS = ((350, 230), (440, 260), (390, 320), (470, 350), (340, 400), (420, 430), (360, 290), (460, 200), (310, 340), (400, 220), (480, 430), (320, 450))
for x, y in SEEDS:
    b += f'<ellipse cx="{x}" cy="{y}" rx="17" ry="14" fill="#f9e3ea" stroke="#ffffff" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="7" ry="5.5" fill="#2b2430" stroke="{INK}" stroke-width="1.5"/>'
b += ln(298, 130, 302, 470, '#ffffff', 5) + txt(550, 240, 'clear jelly coat', 22, a='start') + arrow([(545, 246), (488, 262)], INK, 3) + txt(550, 420, 'dark seed inside', 22, a='start') + arrow([(545, 414), (484, 354)], INK, 3)
b += txt(400, 560, 'sabja seeds in a glass of sherbet', 22)
put('sci.body.gut-and-bladder-health.L4', 'spot.0', b + title('Sabja seeds in sherbet'))

# --- heart blood breath L3: oxygen cylinder inside an open ambulance (seen from behind)
b = rect(0, 520, 800, 80, '#9aa0b4', 0) + ln(0, 520, 800, 520, INK, 4)
b += poly([(190, 100), (80, 150), (80, 480), (190, 500)], '#f0f2f8', 5) + poly([(610, 100), (720, 150), (720, 480), (610, 500)], '#f0f2f8', 5)
b += rect(190, 90, 420, 420, W, 5, 20) + rect(225, 125, 350, 350, '#4a4e66', 4, 8) + rect(225, 440, 350, 35, '#7a7f95', 4)
b += rect(205, 515, 60, 30, INK, 3, 8) + rect(535, 515, 60, 30, INK, 3, 8)
b += rect(345, 190, 110, 250, '#2e9d5c', 4.5, 40) + rect(380, 150, 40, 50, '#8d8a86', 4.5, 6) + rect(368, 132, 64, 24, '#c9ced9', 4, 6) + circ(400, 175, 5, INK, 1)
b += rect(335, 260, 130, 16, '#f6c744', 3.5, 4) + rect(335, 360, 130, 16, '#f6c744', 3.5, 4)
b += f'<text x="492" y="258" style="font:600 20px sans-serif;fill:#fff6e0">strap</text>' + arrow([(488, 254), (468, 266)], '#fff6e0', 3) + f'<text x="492" y="330" style="font:600 20px sans-serif;fill:#fff6e0">oxygen</text><text x="492" y="352" style="font:600 20px sans-serif;fill:#fff6e0">cylinder</text>'
b += txt(400, 575, 'the open back of an ambulance', 21)
put('sci.body.heart-blood-breath.L3', 'spot.5', b + title('An oxygen cylinder in an ambulance'))

# --- how babies grow L5: four folded sheets stapled along the fold
b = rect(40, 80, 720, 440, '#e3c9a0', 5, 14)
for k, c_ in enumerate(('#fffdf5', '#f4f1e8', '#fffdf5', '#f4f1e8')): b += rect(330 + k * 6, 200 - k * 6, 260, 220, c_, 4, 2)
b += ln(330, 182, 330, 420, '#9aa0b4', 4)
for yy in (240, 360): b += ln(316, yy, 354, yy, '#5a6070', 8) + ln(316, yy, 354, yy, '#e0e4ee', 3)
b += txt(200, 250, 'fold', 24, w=700) + arrow([(236, 244), (318, 222)], INK, 3) + txt(180, 365, 'two staples', 22) + arrow([(250, 360), (308, 360)], INK, 3)
b += txt(460, 470, 'four sheets, folded once together', 21) + txt(460, 140, 'a small book of 8 pages', 22, w=700)
put('sci.body.how-babies-grow.L5', 'setup.p1.1', b + title('Fold the sheets, staple the fold'))

# --- keeping balance L5: pressure cooker with its weight lifted and a jet of steam
b = rect(0, 500, 800, 100, '#6b6b78', 0) + ln(0, 500, 800, 500, INK, 4)
for x in range(230, 580, 50): b += f'<path d="M{x},500 q-16,-18 0,-40 q16,22 0,40z" fill="#4aa3df" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
b += rect(180, 452, 440, 12, '#4a4e66', 3.5, 3)
b += rect(205, 340, 390, 112, STEEL, 4.5, 16) + rect(195, 316, 410, 30, STEEL2, 4.5, 10) + f'<path d="M230,316 q170,-80 340,0z" fill="{STEEL}" stroke="{INK}" stroke-width="4.5"/>'
b += rect(600, 322, 90, 22, '#4a4e66', 4.5, 8) + rect(110, 322, 90, 22, '#4a4e66', 4.5, 8)
b += rect(384, 258, 32, 34, STEEL2, 4, 4) + rect(368, 196, 64, 34, '#c0584a', 4.5, 8)
b += pth('M436,222 q50,-10 70,-70', 'none', 8, '#c3c9d8') + pth('M436,236 q60,-24 100,-60', 'none', 8, '#c3c9d8') + pth('M432,210 q30,-50 60,-80', 'none', 8, '#c3c9d8')
b += txt(230, 200, 'the weight is lifted', 22) + arrow([(300, 206), (362, 212)], INK, 3) + txt(600, 140, 'a jet of steam', 22) + txt(400, 570, 'a pressure cooker on a gas stove', 21)
put('sci.body.keeping-balance.L5', 'spot.1', b + title('A pressure cooker letting off steam'))

# --- messages in the body L5: tape from the floor to a pencil mark on the wall
b = rect(0, 0, 800, 520, '#f1e6cf', 0) + rect(0, 520, 800, 80, '#e3c9a0', 0) + ln(0, 520, 800, 520, INK, 5)
b += rect(430, 70, 36, 450, '#f0d46a', 3.5, 3)
for k in range(0, 91):
    y = 520 - k * 5; b += ln(430, y, 430 + (22 if k % 10 == 0 else 12 if k % 5 == 0 else 7), y, INK, 1.5)
for k in range(10, 91, 10): b += f'<text x="472" y="{520-k*5+5}" style="font:700 16px sans-serif;fill:{INK}">{k}</text>'
b += ln(250, 205, 340, 205, '#4a4e66', 5) + txt(295, 180, 'pencil mark', 22) + ln(340, 205, 430, 205, INK, 2.5, '6 5')
b += txt(180, 500, 'floor', 22) + txt(180, 330, 'wall', 22) + txt(640, 300, 'tape from', 20, a='start') + txt(640, 326, 'the floor up', 20, a='start') + arrow([(632, 332), (500, 500)], INK, 3)
put('sci.body.messages-in-the-body.L5', 'setup.p1.1', b + title('Floor to pencil mark'))

# --- reversible and irreversible L2: a glass popcorn machine
def popcorn(x, y, s=1):
    return blob([(x, y, 15 * s), (x - 11 * s, y + 8 * s, 11 * s), (x + 11 * s, y + 6 * s, 12 * s), (x + 2 * s, y - 10 * s, 10 * s)], '#fffbe8', 3)
b = rect(0, 540, 800, 60, '#9aa0b4', 0) + ln(0, 540, 800, 540, INK, 4)
b += rect(210, 410, 380, 120, '#c0584a', 4.5, 10) + rect(190, 400, 420, 24, '#8e3d33', 4.5, 8) + rect(240, 330, 320, 80, '#fff6e0', 0)
b += rect(230, 130, 340, 290, '#eaf6fc', 4.5, 14, 'fill-opacity=".55"') + rect(220, 108, 360, 30, '#c0584a', 4.5, 10) + rect(380, 78, 40, 34, '#8e3d33', 4.5, 6)
import random
random.seed(9)
pc = [(250 + random.random() * 300, 150 + random.random() * 255) for _ in range(46)]
pc.sort(key=lambda p: p[1])
b += ''.join(popcorn(x, y, 1.0) for x, y in pc if y > 215)
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="9" fill="#f2c45a" stroke="{INK}" stroke-width="2.5" transform="rotate({r_} {x} {y})"/>' for x, y, r_ in ((290, 445 - 0, 30), (340, 450, -40), (440, 448, 20), (500, 452, -10)) if False)
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="10" fill="#f2c45a" stroke="{INK}" stroke-width="2.5" transform="rotate({r_} {x} {y})"/>' for x, y, r_ in ((300, 380, 30), (350, 395, -40), (450, 385, 20), (505, 395, -10)))
b += ''.join(pth(f'M{x},{y} l{dx},{dy}', 'none', 3, '#e8793b') for x, y, dx, dy in ((330, 205, -12, -12), (330, 205, 12, -12), (330, 205, 0, -16), (470, 190, -12, -12), (470, 190, 12, -12), (470, 190, 0, -16)))
b += txt(400, 480, 'POPCORN', 34, W, w=800).replace('stroke:#fff6e0', 'stroke:#8e3d33')
b += txt(660, 250, 'a few kernels', 21, a='start') + txt(660, 276, 'bursting', 21, a='start') + arrow([(652, 258), (490, 206)], INK, 3) + txt(400, 585, 'a glass popcorn machine', 20)
put('sci.changes.reversible-and-irreversible.L2', 'spot.4', b + title('Popcorn popping'))

# --- reversible and irreversible L5: a sheet divided by a cross into A, B, C, D
b = rect(80, 70, 640, 460, PAPER, 4.5, 6) + ln(400, 70, 400, 530, INK, 7) + ln(80, 300, 720, 300, INK, 7)
for lab, x, y in (('A', 240, 190), ('B', 560, 190), ('C', 240, 420), ('D', 560, 420)): b += f'<text x="{x}" y="{y+30}" text-anchor="middle" style="font:800 100px sans-serif;fill:#2a6eaf">{lab}</text>'
b += pencil(740, 560, -20, 90) if False else ''
put('sci.changes.reversible-and-irreversible.L5', 'setup.g1.0', b + title('A big cross makes four boxes'))

# --- chemistry detectives L3: fireworks over city rooftops
b = rect(0, 0, 800, 600, NIGHT, 0)
random.seed(3)
b += ''.join(circ(random.randint(10, 790), random.randint(60, 400), 1.8, '#fff6e0', 0) for _ in range(40))
def burst(x, y, r, col, n=18):
    b = ''.join(ln(x + math.cos(k * 2 * math.pi / n) * r * .35, y + math.sin(k * 2 * math.pi / n) * r * .35, x + math.cos(k * 2 * math.pi / n) * r, y + math.sin(k * 2 * math.pi / n) * r, col, 6) + circ(x + math.cos(k * 2 * math.pi / n) * r * 1.12, y + math.sin(k * 2 * math.pi / n) * r * 1.12, 4.5, col, 0) for k in range(n))
    return b + circ(x, y, 9, col, 0)
b += burst(200, 200, 88, '#ff5a4a') + burst(560, 150, 100, '#4be07a') + burst(430, 290, 70, '#5aa9ff')
rooftops = [(0, 470, 90, 600), (90, 440, 170, 600), (170, 490, 260, 600), (260, 450, 330, 600), (330, 480, 440, 600), (440, 430, 520, 600), (520, 480, 620, 600), (620, 450, 700, 600), (700, 470, 800, 600)]
for x0, y0, x1, y1 in rooftops: b += rect(x0, y0, x1 - x0, y1 - y0, '#12183a', 3.5)
for x0, y0, x1, y1 in rooftops: b += ''.join(rect(x0 + 14 + k * 24, y0 + 22 + r_ * 30, 10, 14, '#f6c744', 0) for k in range(max(1, (x1 - x0 - 20) // 24)) for r_ in range(2) if (k + r_ + x0) % 3)
b += f'<text x="200" y="330" text-anchor="middle" style="font:700 21px sans-serif;fill:#fff6e0">red</text><text x="560" y="300" text-anchor="middle" style="font:700 21px sans-serif;fill:#fff6e0">green</text><text x="430" y="395" text-anchor="middle" style="font:700 21px sans-serif;fill:#fff6e0">blue</text>'
put('sci.chemistry-detectives.finding-out-whats-inside.L3', 'spot.2', b + title('Deepavali fireworks').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"'))

# --- exploring space L3 and L4: the space station as a bright dot at dusk
def skyline():
    b = rect(0, 0, 800, 200, '#2c2f6b', 0) + rect(0, 200, 800, 120, '#6a4f94', 0) + rect(0, 320, 800, 110, '#d9707a', 0) + rect(0, 430, 800, 170, '#f3a65a', 0)
    random.seed(11)
    b += ''.join(circ(random.randint(10, 790), random.randint(60, 300), 1.8, '#fff6e0', 0) for _ in range(26))
    towers = [(0, 520, 70), (70, 470, 60), (130, 540, 80), (210, 430, 56), (266, 500, 90), (356, 450, 50), (406, 530, 84), (490, 440, 64), (554, 510, 70), (624, 460, 56), (680, 520, 120)]
    for x, y, w in towers: b += rect(x, y, w, 620 - y, '#1b1d3f', 3.5)
    for x, y, w in towers: b += ''.join(rect(x + 9 + k * 17, y + 18 + r_ * 26, 7, 11, '#f6c744', 0) for k in range(max(1, (w - 12) // 17)) for r_ in range(int((600 - y) // 26)) if (k * 3 + r_ + x) % 4 == 0)
    b += rect(440, 390, 4, 60, '#1b1d3f', 0) + circ(442, 388, 4, RED, 0)
    b += pth('M60,290 Q300,120 700,170', 'none', 5, '#fff6e0', 'stroke-dasharray="3 14"') + circ(598, 148, 22, '#fff6e0', 0, 'opacity=".35"') + circ(598, 148, 11, '#ffffff', 2.5)
    b += f'<text x="598" y="106" text-anchor="middle" style="font:700 22px sans-serif;fill:#fff6e0">bright dot</text><text x="230" y="110" text-anchor="middle" style="font:600 20px sans-serif;fill:#fff6e0">dotted line: its path across the sky</text>'
    return b
tt = title('A bright dot at dusk').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2c2f6b"')
put('sci.sky.exploring-space.L3', 'spot.3', skyline() + tt)
put('sci.sky.exploring-space.L4', 'spot.3', skyline() + tt)

# --- exploring space L4: a balloon let go, flying one way while the air streams the other
b = rect(0, 0, 800, 600, '#d7ecf7', 0)
b += poly([(300, 262), (258, 232), (258, 292)], '#e8593b', 4.5) + elp(410, 262, 125, 100, '#e8593b', 5, -8) + pth('M345,200 q-30,22 -34,60', 'none', 7, '#f4a597')
b += pth('M250,250 q-34,-10 -64,6 t-60,0 t-50,6', 'none', 6, '#9aa0b4') + pth('M252,282 q-30,10 -58,-2 t-58,6', 'none', 6, '#9aa0b4')
b += arrow([(150, 440), (60, 440)], '#2a6eaf', 7) + txt(190, 486, 'air rushes out this way', 22, '#2a6eaf', a='start', w=700).replace('x="190"', 'x="60"')
b += arrow([(380, 470), (640, 470)], '#e8793b', 9) + txt(520, 516, 'the balloon flies this way', 24, '#e8793b', w=700)
put('sci.sky.exploring-space.L4', 'spot.5', b + title('A balloon let go'))

# --- more senses L4: a clay matka on a stand, wrapped in wet cloth, tin cup on a chain
b = rect(0, 520, 800, 80, '#e3c9a0', 0) + ln(0, 520, 800, 520, INK, 4)
for x0, x1 in ((290, 250), (510, 550)): b += ln(x0, 380, x1, 520, INK, 9) + ln(x0, 380, x1, 520, '#6b6b78', 4)
b += ln(280, 405, 520, 405, INK, 9) + ln(280, 405, 520, 405, '#6b6b78', 4)
b += f'<path d="M345,120 q-10,16 -6,44 C250,190 240,330 300,395 h200 C560,330 550,190 461,164 q4,-28 -6,-44z" fill="#d98a5a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(400, 120, 56, 12, '#b5693a', 4.5)
b += f'<path d="M262,262 C268,236 300,222 400,222 C500,222 532,236 538,262 L526,352 C500,396 300,396 274,352z" fill="#cfe6f2" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + pth('M270,300 q130,24 260,0', 'none', 3, '#8fc1e6') + pth('M278,340 q122,24 244,0', 'none', 3, '#8fc1e6')
b += drop(300, 420, 1.0) + drop(512, 436, .9) + drop(400, 436, .8)
b += ''.join(elp(520 + k * 14, 405 + (k * 14) ** 1.0 * 0.28 + math.sin(k * 0.6) * 4, 7, 4.5, 'none', 2.5, 10) for k in range(1, 9))
b += rect(606, 440, 74, 66, STEEL, 4.5, 8) + elp(643, 440, 37, 9, STEEL2, 4) + pth('M680,455 q26,10 0,34', 'none', 5, INK)
b += txt(330, 580, 'a matka on a stand, cooled by a wet cloth', 21) + txt(150, 300, 'wet cloth', 22) + arrow([(205, 296), (264, 296)], INK, 3) + txt(660, 548, 'tin cup on a chain', 20) + txt(150, 190, 'clay matka', 22) + arrow([(215, 192), (290, 200)], INK, 3)
put('sci.senses.more-senses.L4', 'spot.4', b + title('The matka by the roadside'))

# --- chemistry bonds L5: an oily steel plate and a clean one
def plate(x, y, rx, ry):
    return elp(x, y + 8, rx, ry, '#8e97ad', 4.5) + elp(x, y, rx, ry, STEEL, 4.5) + elp(x, y, rx * .72, ry * .72, '#dde1ec', 3)
b = rect(0, 380, 800, 220, '#e3c9a0', 0) + ln(0, 380, 800, 380, INK, 4)
b += plate(210, 330, 175, 80) + plate(590, 330, 175, 80)
for x, y, r in ((150, 320, 15), (200, 345, 11), (240, 310, 13), (270, 340, 17), (180, 288, 9), (225, 290, 10), (130, 350, 8), (300, 315, 8), (210, 322, 7)):
    b += circ(x, y, r, '#e8a62e', 3) + circ(x - r * .3, y - r * .3, r * .22, '#fff0b8', 0)
b += pth('M520,320 q50,-24 100,-6', 'none', 5, '#ffffff') + pth('M540,350 q40,10 90,0', 'none', 4, '#ffffff')
b += txt(210, 450, 'oily plate', 28, w=700) + txt(210, 482, 'the oil stays in beads', 20) + txt(590, 450, 'clean plate', 28, w=700) + txt(590, 482, 'no oil left', 20)
b += txt(210, 215, 'with plain water', 20) if False else ''
put('sci.chemistry.bonds.L5', 'spot.4', b + title('Oil on steel plates'))

# --- animals around us L2: water on a feather and on paper
b = rect(40, 80, 720, 440, '#e3c9a0', 5, 14)
b += '<g transform="rotate(-18 230 300)">' + f'<path d="M80,300 C130,200 300,200 380,300 C300,400 130,400 80,300z" fill="#9db7d9" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + ln(70, 300, 400, 300, INK, 4)
b += ''.join(ln(100 + k * 28, 300, 124 + k * 28, 300 + (-1 if True else 1) * (46 - abs(k - 5) * 5), '#6f8cb5', 2.5) + ln(100 + k * 28, 300, 124 + k * 28, 300 - (46 - abs(k - 5) * 5), '#6f8cb5', 2.5) for k in range(10))
b += ''.join(circ(x, y, r, '#e6f3fb', 2.5) + f'<path d="M{x-r*.5},{y-r*.1} a{r*.55},{r*.55} 0 0 1 {r*.5},-{r*.5}" fill="none" stroke="#fff" stroke-width="2"/>' for x, y, r in ((170, 270, 14), (240, 330, 16), (300, 280, 12), (210, 310, 9))) + '</g>'
b += rect(480, 150, 220, 280, '#fffdf5', 4, 4) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#b8cde3" fill-opacity=".8" stroke="#6f8cb5" stroke-width="2.5"/>' for x, y, rx, ry in ((550, 240, 34, 26), (630, 330, 40, 30), (560, 370, 28, 22)))
b += txt(240, 462, 'feather: drops sit round', 22) + txt(590, 462, 'paper: wet patches soak in', 22) if False else txt(230, 470, 'feather: drops stay round', 21) + txt(590, 470, 'paper: wet patches soak in', 21)
put('sci.animals.animals-around-us.L2', 'setup.a5.1', b + title('Drip water on both'))

# --- acids and bases L3: a paan seller's tray with betel leaves and a tin of lime paste
def leaf(x, y, s=1, rot=0, col='#4f9e45'):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + f'<path d="M0,70 C-70,20 -60,-50 0,-30 C60,-50 70,20 0,70z" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + pth('M0,66 L0,-20 M0,40 L-30,10 M0,40 L30,10 M0,14 L-24,-12 M0,14 L24,-12', 'none', 2.5, '#2f6e2c') + '</g>'
b = rect(0, 0, 800, 600, '#e3c9a0', 0) + elp(400, 320, 350, 240, '#9aa0b4', 5) + elp(400, 320, 320, 214, STEEL, 3.5)
b += leaf(230, 300, 1.15, -20) + leaf(300, 330, 1.1, 14, '#5fae4a') + leaf(250, 360, 1.0, 40, '#468a3c') + leaf(330, 300, 1.0, -4, '#4f9e45')
b += elp(570, 420, 70, 26, '#8e97ad', 4) + f'<path d="M500,330 v90 q0,34 70,34 q70,0 70,-34 v-90z" fill="{STEEL}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + elp(570, 330, 70, 26, STEEL2, 4.5) + elp(570, 332, 56, 19, W, 3) + elp(568, 336, 28, 8, '#f1f1ef', 0)
b += txt(280, 450, 'betel leaves', 24, w=700) + txt(570, 498, 'small tin of white lime paste (chuna)', 21).replace('x="570"', 'x="560"') + arrow([(570, 480), (570, 450)], INK, 3) if False else txt(280, 450, 'betel leaves', 24, w=700) + txt(570, 275, 'small tin of', 21) + txt(570, 299, 'white lime paste', 21)
b += txt(400, 585, "a paan seller's tray", 21)
put('sci.chemistry.acids-and-bases.L3', 'spot.4', b + title('Chuna in a small tin'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn diagrams for Science units: sound L4 (doppler and shock, hearing, music, sound moves, sources of sound, waves).
python3 app/build/drawings_py/l45_h526.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title, ground,
                    sc, pol, arc, sine, wl, wv, tube, mic, ear, spoon, clock, tumbler, drop, sun, stars)

out = {}
DOP, HEAR, MUS, MOVE, SRC, WAVE = ('sci.sound.doppler-and-shock.L4', 'sci.sound.hearing.L4', 'sci.sound.music.L4',
                                   'sci.sound.sound-moves.L4', 'sci.sound.sources-of-sound.L4', 'sci.sound.waves.L4')
SKIN, DARK, WOOD, LBLUE = '#e9b48e', '#2a2f45', '#c9a06a', '#cfe9f7'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def lab(s): return T(400, 572, s, 't')
def rings(cx, cy, rs, col=BLUE, w=4): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>' for r in rs)
def arcs(cx, cy, rs, d0, d1, col=BLUE, w=4): return ''.join(arc(cx, cy, r, d0, d1, False).replace('class="o n"', f'class="n" stroke="{col}" stroke-width="{w}" stroke-linecap="round"') for r in rs)
def sx(body, x, y, s=1, f=1): return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}</g>'
def txt(x, y, s, a='middle', rot=0): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" transform="rotate({rot} {x} {y})">{s}</text>'
def ambulance(x, y, s=1, f=1):
    b = rect(-110, -60, 150, 82, '#fff', 8) + path('M40,-40 L85,-40 L112,-6 L112,22 L40,22 Z', '#fff') + poly([(50, -32), (80, -32), (98, -8), (50, -8)], LBLUE)
    b += rect(-110, -8, 222, 12, RED, 0) + rect(-78, -46, 30, 30, RED, 3) + rect(-70, -40, 14, 18, '#fff', 0) + rect(-79, -35, 32, 8, '#fff', 0).replace('fill="#fff"', 'fill="#fff" opacity="0"')
    b += rect(-77, -41, 28, 6 + 0, RED, 0).replace('rx="0"', 'rx="0"') if False else ''
    b += thin(-63, -44, -63, -18, '#fff', 8) + thin(-76, -31, -50, -31, '#fff', 8) + rect(-10, -74, 34, 14, RED, 4) + thin(-22, -80, -34, -90, YEL, 4) + thin(36, -80, 48, -90, YEL, 4)
    b += circ(-60, 24, 20, DARK) + circ(70, 24, 20, DARK) + circ(-60, 24, 8, GREY) + circ(70, 24, 8, GREY)
    return sx(b, x, y, s, f)
def jet(x, y, s=1, f=1, col='#8fa3bf'):
    b = poly([(20, -6), (-34, -70), (-12, -70), (50, -6)], col) + poly([(20, 6), (-34, 70), (-12, 70), (50, 6)], col)
    b += poly([(-60, -4), (-84, -30), (-70, -30), (-42, -4)], col) + poly([(-60, 4), (-84, 30), (-70, 30), (-42, 4)], col)
    b += path('M-90,0 C-90,-14 -40,-16 20,-14 C60,-12 90,-4 104,0 C90,4 60,12 20,14 C-40,16 -90,14 -90,0Z', '#e8ecf3') + el(10, 0, 22, 6, SKY) + circ(-92, 0, 8, ORG)
    return sx(b, x, y, s, f)
def cloud(x, y, s=1, f='#fff'): return sc(el(0, 0, 100, 40, f) + circ(-45, -22, 40, f) + circ(25, -38, 50, f) + circ(70, -8, 38, f) + el(0, 14, 96, 24, f).replace('class="o"', 'class="o" stroke="none"'), x, y, s)
def bell(x, y, s=1, f=RED): return sc(path('M-60,50 L-60,40 A60,60 0 0 1 60,40 L60,50 Z', f) + rect(-70, 48, 140, 14, '#b8452d', 6) + circ(0, -22, 9, STEEL) + circ(0, 74, 12, STEEL), x, y, s)
def whistle(x, y, s=1, rot=0): return g(path('M-70,-22 L70,-22 L70,26 L20,26 A40,40 0 0 1 -60,26 L-70,26Z', STEEL) + rect(-70, -26, 86, 14, '#aab2c0', 4) + circ(-6, 8, 12, DARK) + circ(78, -4, 14, 'none').replace('fill="none"', 'fill="none"') + rect(60, -30, 22, 12, STEEL, 4), x, y, s, rot)
def hbox(x, y, w, h, s=1): return rect(x, y, w, h, '#fff', 8)
def xpick(n, seed=3): return random.Random(seed)

# ---------------------------------------------------------------- doppler and shock
put(DOP, 'term.0', rect(60, 90, 420, 400, '#e9eef7', 0) + rect(60, 490, 680, 30, '#c9b17a', 0) + arcs(270, 250, (100, 140, 180), -70, 70, ORG, 5) + arcs(270, 250, (100, 140, 180), 110, 250, ORG, 5) + arcs(270, 250, (100, 140, 180), -250, -110, ORG, 5).replace('', '') + bell(270, 250, 1.0)
    + rect(530, 110, 160, 70, GREEN, 6) + T(610, 157, 'EXIT', 't') + path('M520,490 L520,440 L580,440 L580,390 L640,390 L640,340 L700,340 L700,490Z', '#b9c0cc') + lab('warning sound'))
put(DOP, 'term.1', ground(430, '#a0a6b4') + ambulance(400, 380, 1.5) + arcs(400, 350, (230, 280, 330), 50, 130, BLUE, 5) + arcs(400, 350, (230, 280, 330), 230, 310, BLUE, 5) + lab('siren'))
put(DOP, 'term.2', rect(-10, -10, 820, 100, '#c9ced8', 0) + thin(0, 90, 800, 90, INK, 5) + '<ellipse class="o" cx="400" cy="140" rx="70" ry="50" fill="#fff"/><ellipse class="o" cx="400" cy="144" rx="38" ry="26" fill="#f4f4f4"/>' + circ(400, 146, 8, RED) + arcs(400, 120, (130, 180, 230, 280), 110, 250, BLUE, 5)
    + wl([(640, 480 - i * 2.2) for i in range(0, 130, 6)], GREY, 0).replace('stroke-width="0"', 'stroke-width="0"') + path('M640,480 C610,440 680,410 645,370 C615,335 675,300 650,270', 'none', 8, '#aeb4c0') + lab('fire alarm'))
# term.4 string
put(DOP, 'term.4', rect(70, 255, 24, 90, WOOD, 4) + rect(706, 255, 24, 90, WOOD, 4)
    + '<path d="M94,300 Q400,200 706,300 Q400,400 706,300Z" fill="#8f8f98" opacity=".35"/>'
    + path('M94,300 Q400,205 706,300', 'none', 4) + path('M94,300 Q400,395 706,300', 'none', 4) + thin(94, 300, 706, 300, GREY, 3)
    + arrow(400, 292, 400, 232) + arrow(400, 308, 400, 368) + T(400, 440, 'to and fro', 's') + lab('vibration'))
# term.5 air dots
def airrow(y, ph=0, x0=50, x1=750):
    xs, x = [], x0
    while x < x1:
        rho = 1 + .6 * math.sin(2 * math.pi * (x - 60) / 300 + ph); xs.append((x, rho)); x += 32 / rho
    return xs
rows = [airrow(y) for y in (260, 310, 360)]
b = ''.join(circ(x, y, 6, '#8fc0e8') for rw, y in zip(rows, (260, 310, 360)) for x, r in rw)
pts = [(x, 150 - 60 * (r - 1) / .6) for x, r in rows[1]]
sq = max(rows[1][:30], key=lambda p: p[1])[0]; st = min(rows[1][8:30], key=lambda p: p[1])[0]
put(DOP, 'term.5', wl(pts, RED, 5) + thin(40, 150, 760, 150, GREY, 2) + b + T(135, 430, 'squeezed', 's') + T(285, 430, 'stretched', 's') + T(585, 430, 'squeezed', 's') + lab('sound wave'))
# term.6
put(DOP, 'term.6', arrow(80, 480, 80, 100) + T(80, 80, 'high pitch', 's') + T(80, 520, 'low pitch', 's') + whistle(250, 160, 1.1) + wl(sine(380, 160, 360, 20, 26, 0, 3), RED, 5)
    + '<ellipse class="o" cx="250" cy="450" rx="100" ry="34" fill="#e8d2a8"/>' + rect(150, 380, 200, 70, RED, 0).replace('rx="0"', 'rx="0"') + '<ellipse class="o" cx="250" cy="380" rx="100" ry="34" fill="#f6e8c4"/>' + wl(sine(380, 420, 360, 36, 170, 0, 4), BLUE, 6))
# term.7
b = thin(100, 300, 700, 300, GREY, 2) + wl(sine(100, 300, 600, 50, 150, 0, 3), BLUE, 6) + thin(100, 300, 100, 340, INK, 3) + thin(700, 300, 700, 340, INK, 3) + arrow(100, 360, 700, 360) + T(400, 395, '1 second', 's')
b += f'<path class="o n" d="M100,235 L100,225 L250,225 L250,235"/>' + T(175, 205, 'one wave', 's') + circ(670, 120, 44, '#fff') + thin(670, 120, 670, 90, INK, 5) + thin(670, 120, 690, 130, INK, 4) + T(670, 190, '1 s', 's')
for k in range(4): b += T(175 + 150 * k, 460, str(k + 1), 't')
put(DOP, 'term.7', b + T(400, 515, 'waves counted in one second', 's') + lab('frequency'))
# term.8 clock + note
b = circ(250, 300, 140, '#fff') + ''.join(thin(*pol(250, 300, 118, a), *pol(250, 300, 132, a), INK, 5) for a in range(0, 360, 30)) + thin(250, 300, 250, 190, RED, 6) + thin(250, 300, 330, 320, INK, 6) + circ(250, 300, 10, INK)
b += rect(470, 190, 230, 220, '#fffbe0', 6) + T(585, 260, '500', 't') + T(585, 300, 'vibrations', 's') + wl(sine(490, 350, 190, 16, 24, 0, 3), BLUE, 4) + T(585, 395, 'in one second', 's')
put(DOP, 'term.8', b + lab('frequency: 500 per second'))
# term.9
def speaker(x, y, w, h):
    return rect(x, y, w, h, '#4a4f66', 10) + circ(x + w / 2, y + h * .35, w * .28, '#8f93a8') + circ(x + w / 2, y + h * .35, w * .1, '#2a2f45') + circ(x + w / 2, y + h * .78, w * .14, '#8f93a8')
put(DOP, 'term.9', rect(30, 440, 740, 40, WOOD, 6) + speaker(60, 320, 90, 120) + wl(sine(180, 380, 190, 10, 60, 0, 3), BLUE, 4) + speaker(400, 240, 140, 200) + wl(sine(570, 340, 200, 60, 60, 0, 3), RED, 7) + T(105, 520, 'soft', 't') + T(470, 520, 'loud', 't'))
# term.13
b = rect(390, 340, 20, 220, '#8f8f98', 3) + circ(400, 300, 44, RED) + path('M400,276 L408,296 L430,298 L413,311 L418,332 L400,320 L382,332 L387,311 L370,298 L392,296Z', YEL, 2) + rings(400, 300, (90, 135, 180, 225), BLUE, 4) + T(540, 150, 'source', 't') + arrow(530, 160, 440, 270)
put(DOP, 'term.13', b)
# term.15
b = ''.join(f'<circle cx="{370 - 30 * k}" cy="330" r="{45 * k}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(1, 5)) + ambulance(400, 335, .55) + arrow(470, 330, 560, 330) + ear(700, 330, .4) + T(540, 220, 'crowded', 's') + arrow(540, 232, 462, 300) + T(150, 140, 'spread out', 's') + T(700, 440, 'higher note', 's')
put(DOP, 'term.15', b + lab('Doppler effect'))
# term.20 ultrasound
b = '<ellipse class="o" cx="240" cy="560" rx="300" ry="270" fill="#f0c4a4"/>' + g(rect(-24, -90, 48, 100, DARK, 10) + rect(-30, 6, 60, 30, '#8f93a8', 6), 240, 255, 1, -15) + path('M215,160 C170,100 120,100 90,60', 'none', 8, DARK)
b += ''.join(thin(*[v for v in (222 + k * 20, 300 + (k % 2) * 6, 202 + k * 24, 360 + (k % 2) * 6)], BLUE, 5) for k in range(-1, 3)) + rect(470, 180, 270, 210, DARK, 10) + '<path d="M605,200 L500,370 Q605,410 710,370Z" fill="#aab0bd"/>' + '<path d="M605,240 L545,340 Q605,365 665,340Z" fill="#7d8393"/>' + circ(605, 300, 16, '#ced2db')
put(DOP, 'term.20', b + lab('ultrasound'))
# term.22 radar
b = rect(-10, 450, 360, 160, '#c9b17a', 0) + rect(340, 460, 480, 150, '#7cc4ee', 0) + poly([(150, 450), (190, 450), (178, 300), (162, 300)], '#8f8f98') + circ(170, 292, 10, DARK)
b += g(path('M10,-60 Q-45,0 10,60 Z', SKY) + thin(10, -60, 10, 60, INK, 4), 170, 270, 1.0, 0) + cloud(620, 170, 1.1, '#e9eef7')
b += arcs(190, 270, (70, 110), 60, 100, BLUE, 4) + arrow(250, 255, 500, 190) + dashed([(500, 215), (270, 290)], RED, 4) + arrow(300, 282, 270, 290)
put(DOP, 'term.22', b + T(400, 195, 'sent', 's') + T(400, 330, 'bounced back', 's') + lab('radar'))
# term.26 / 27
def band(y, shift, op=1, lines=(230, 360, 500), h=80):
    return f'<defs><linearGradient id="r{y}"><stop offset="0" stop-color="#e8321e"/><stop offset=".2" stop-color="#f28c28"/><stop offset=".4" stop-color="#f6e03a"/><stop offset=".6" stop-color="#4ab86a"/><stop offset=".8" stop-color="#3a7bd8"/><stop offset="1" stop-color="#7a3cc0"/></linearGradient></defs>' \
           f'<g opacity="{op}"><rect class="o" x="100" y="{y}" width="600" height="{h}" fill="url(#r{y})"/>' + ''.join(thin(x + shift, y, x + shift, y + h, INK, 6) for x in lines) + '</g>'
def shift_pic(sh, side, name):
    b = band(150, 0, .45) + band(340, sh) + T(60, 200, 'before', 's', 'end').replace('x="60"', 'x="90"') + T(90, 390, 'now', 's', 'end')
    b += ''.join(arrow(x, 460, x + sh, 460) for x in (230, 360, 500)) + T(100, 285, 'red', 's', 'start') + T(700, 285, 'violet', 's', 'end')
    return b + lab(name)
put(DOP, 'term.26', shift_pic(-50, 'r', 'red shift'))
put(DOP, 'term.27', shift_pic(50, 'b', 'blue shift'))
# term.28 prism
cols = ['#e8321e', '#f28c28', '#f6e03a', '#4ab86a', '#4aa3df', '#3a58c8', '#7a3cc0']
b = poly([(330, 150), (220, 380), (440, 380)], '#dff1fb') + thin(60, 255, 263, 292, INK, 12) + thin(60, 255, 263, 292, '#fff', 6) + thin(263, 292, 402, 300, '#fff', 6)
b += ''.join(thin(402, 300, 760, 330 + 20 * i + 0, c, 9) for i, c in enumerate(cols))
b += T(110, 230, 'white light', 's') + T(690, 300, 'red', 's') + T(690, 520, 'violet', 's')
put(DOP, 'term.28', b + lab('spectrum'))
# term.29 supersonic
def cone(nx, ny, half, ks, v, d, L=560):
    b = ''.join(f'<circle cx="{nx - v * k}" cy="{ny}" r="{d * k}" fill="none" stroke="#8fc0e8" stroke-width="4"/>' for k in ks)
    t = math.tan(math.radians(half)); return b, t
b, t = cone(674, 300, 30, range(1, 6), 70, 35)
b += thin(674, 300, 174, 300 - 500 * t, INK, 5) + thin(674, 300, 174, 300 + 500 * t, INK, 5) + jet(580, 300, .9)
put(DOP, 'term.29', b + T(300, 130, 'the waves trail behind', 's') + arrow(620, 520, 720, 520) + lab('supersonic'))
# term.30
b = ''.join(f'<circle cx="{720 - 55 * k}" cy="300" r="{20 * k}" fill="none" stroke="#c9ced8" stroke-width="5"/>' for k in range(1, 7))
t = math.tan(math.radians(20))
b += thin(722, 300, 300, 300 - 422 * t, INK, 8) + thin(722, 300, 300, 300 + 422 * t, INK, 8) + jet(640, 300, .8)
b += rect(500, 410, 250, 130, '#fff', 8) + thin(520, 500, 730, 500, INK, 3) + thin(520, 500, 520, 425, INK, 3) + wl([(520, 485), (610, 485), (610, 440), (730, 440)], RED, 6) + T(625, 525, 'pressure jumps', 's').replace('class="s"', 'class="s" style="font-size:18px"')
put(DOP, 'term.30', b + lab('shock wave'))
# term.32
b = jet(600, 190, 1.0) + T(600, 270, 'Mach 2', 't') + rect(100, 360, 200, 36, BLUE, 4) + T(100, 345, 'sound in one second', 's', 'start') + rect(100, 450, 400, 36, RED, 4) + T(100, 435, 'jet in one second', 's', 'start')
b += ''.join(thin(100 + 100 * k, 500, 100 + 100 * k, 520, INK, 3) for k in range(5)) + thin(100, 500, 500, 500, INK, 3) + T(100, 545, 'twice as far', 's', 'start')
put(DOP, 'term.32', b + lab('Mach 2'))
# term.33
rn = random.Random(5); pts = []
while len(pts) < 150:
    x, y = rn.uniform(100, 700), rn.uniform(170, 430); d = .15 + .85 * math.exp(-((x - 400) / 80) ** 2)
    if rn.random() < d * (1 if len(pts) < 150 else 0): pts.append((x, y))
b = rect(80, 150, 640, 300, '#f4fbff', 8) + ''.join(dot(x, y, 7, '#4a90d6') for x, y in pts) + arrow(380, 300, 250, 300) + arrow(420, 300, 550, 300) + T(400, 125, 'squeezed place: high pressure', 's')
put(DOP, 'term.33', b + T(130, 500, 'spread out: lower pressure', 's', 'start') + lab('pressure'))
# term.34
b = ''.join(f'<polyline points="{640 - 80 * k - 20},{300 - 0} {120 - 80 * k + 100 + 0},{300 - 150 + 10 * k} " fill="none"/>' for k in range(0)) + ''
b = ''
for k in range(4):
    sx0 = 590 - 120 * k; h = 330 - 70 * k * 0 ; tt = math.tan(math.radians(19)); L = sx0 - 40
    b += f'<polyline points="40,{300 - L * tt * 1:.0f} {sx0},300 40,{300 + L * tt:.0f}" fill="none" stroke="#fff" stroke-width="{7 - k}" stroke-linejoin="round" opacity="{1 - .2 * k}"/>'
b += path('M720,300 C690,270 620,262 560,262 C540,262 540,338 560,338 C620,338 690,330 720,300Z', '#f6c744') + el(600, 300, 28, 16, '#fff6e0') + arrow(560, 240, 660, 240)
put(DOP, 'term.34', b + lab('wake'), '#7cc4ee')
# term.35 balance
b = rect(375, 210, 50, 260, '#8f8f98', 4) + rect(300, 470, 200, 30, '#6b4a3a', 6) + circ(400, 205, 16, STEEL)
b += thin(150, 255, 400, 205, INK, 10).replace('', '') + thin(400, 205, 650, 155, INK, 10)
b += poly([(150, 255), (90, 395), (210, 395)], 'none').replace('fill="none"', 'fill="none"') + rect(70, 395, 160, 14, STEEL, 6) + poly([(650, 155), (590, 295), (710, 295)], 'none') + rect(570, 295, 160, 14, STEEL, 6)
b += ambulance(150, 355, .6) + sc(''.join(circ(x, 0, 28, 'none') for x in (-45, 45)) + thin(-45, 0, 0, 0, INK, 4) + thin(0, 0, 45, 0, INK, 4) + thin(0, 0, -15, -35, INK, 4) + thin(-20, -38, 0, -38, INK, 5) + thin(45, 0, 30, -35, INK, 4) + thin(26, -38, 40, -42, INK, 5), 650, 262, 1)
put(DOP, 'term.35', b + T(150, 450, 'ambulance', 's') + T(650, 345, 'bicycle', 's') + lab('more mass'))
# term.36 eardrum
b = rect(60, 190, 520, 220, '#f0c4a4', 30) + rect(60, 250, 500, 100, '#8e5a45', 0) + ''.join(path(f'M{x},265 Q{x + 22},300 {x},335', 'none', 5, BLUE) for x in (110, 190, 270, 350, 430)) + '<ellipse class="o" cx="560" cy="300" rx="12" ry="52" fill="#fbe7a8"/>'
b += path('M540,250 Q570,300 540,350', 'none', 3, GREY).replace('class="o"', 'class="o" stroke-dasharray="6 5"') + path('M580,250 Q550,300 580,350', 'none', 3, GREY).replace('class="o"', 'class="o" stroke-dasharray="6 5"') + arrow(640, 300, 690, 300) + arrow(690, 300, 640, 300).replace('', '') + T(660, 255, 'shakes', 's') + T(300, 150, 'ear canal', 's') + T(560, 450, 'eardrum', 't') + arrow(560, 425, 560, 365)
put(DOP, 'term.36', b)
# term.42
b = '<circle class="o" cx="400" cy="990" r="470" fill="#4a90d6"/>' + path('M250,540 C300,525 350,525 390,535 C380,555 330,560 290,555Z', GREEN, 3) + path('M470,535 C520,525 560,530 590,550 C560,562 500,558 470,535Z', GREEN, 3)
b += dashed([(300, 140), (500, 140)], GREY) + T(520, 148, 'start height', 's', 'start') + sc(spoon(0, 0, .8), 400, 130) + sc(spoon(0, 0, .8), 400, 340).replace('<g ', '<g opacity=".4" ') + arrow(480, 190, 480, 400) + T(570, 470, 'pull of the Earth', 's')
put(DOP, 'term.42', b + T(130, 100, 'gravity', 't'))
# term.43
b = rect(560, 80, 240, 440, '#e9e1cf', 0) + '<polygon points="190,388 560,250 560,450 190,412" fill="#fff3b8" opacity=".6"/>' + '<ellipse cx="560" cy="350" rx="30" ry="100" fill="#fff9d6"/>'
rn = random.Random(2)
for _ in range(40):
    x = rn.uniform(220, 540); half = 12 + (x - 190) / 370 * 90; y = 400 + rn.uniform(-half, half) * .9 - (x - 190) / 370 * 50 * .0; b += dot(x, y, 3, '#fff')
b += g(rect(-60, -22, 100, 44, RED, 8) + rect(30, -30, 40, 60, STEEL, 6) + circ(-20, 0, 6, YEL), 120, 400, 1, 0)
put(DOP, 'term.43', b + T(300, 120, 'a clear beam', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + lab('light').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'), '#2a2f55')

# ---------------------------------------------------------------- hearing
def head_top(cx=400, cy=330, r=95):
    return poly([(cx - 16, cy - r + 6), (cx, cy - r - 30), (cx + 16, cy - r + 6)], SKIN) + circ(cx, cy, r, SKIN) + el(cx - r - 4, cy, 14, 30, SKIN) + el(cx + r + 4, cy, 14, 30, SKIN) + circ(cx - 32, cy - 20, 6, INK) + circ(cx + 32, cy - 20, 6, INK)
def star(x, y, r1, r2, n=10, f=YEL):
    return poly([(x + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n - math.pi / 2), y + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n - math.pi / 2)) for i in range(2 * n)], f)
put(HEAR, 'term.1', head_top() + star(690, 320, 55, 33, 9) + T(690, 328, 'clap', 's') + arrow(630, 330, 530, 330) + curve('M670,262 C640,90 230,90 268,310') + T(560, 420, 'near ear', 's') + T(240, 420, 'far ear', 's') + T(400, 500, 'it reaches the near ear first', 's') + lab('sound arrives at two times'))
put(HEAR, 'term.2', head_top(430) + '<ellipse cx="640" cy="330" rx="110" ry="140" fill="#8f8f98" opacity=".35"/>' + T(655, 335, 'head', 's') + T(655, 362, 'shadow', 's') + whistle(110, 330, .6) + arcs(110, 330, (70, 110, 150), 55, 125, BLUE, 5) + T(110, 410, 'strong', 's') + lab('head shadow'))
b = ''.join(thin(300, y, 400, y, INK, 8) for y in (140, 300, 460))
b = thin(300, 100, 300, 520, INK, 8) + thin(400, 100, 400, 520, INK, 8) + ''.join(thin(300, y, 400, y, INK, 8) for y in (440, 300, 160))
b += T(430, 450, '30 dB  whisper', 's', 'start') + T(430, 310, '60 dB  talking', 's', 'start') + T(430, 170, '90 dB  motorbike', 's', 'start')
b += path('M120,415 h110 a10,10 0 0 1 10,10 v36 a10,10 0 0 1 -10,10 h-90 l-20,18 v-18 h-0 a10,10 0 0 1 -10,-10 v-36 a10,10 0 0 1 10,-10Z', '#fff').replace('h-0', '') + T(180, 453, 'shh', 's')
b += path('M60,265 h120 a12,12 0 0 1 12,12 v40 a12,12 0 0 1 -12,12 h-90 l-22,20 v-20 a12,12 0 0 1 -8,-12 v-40 a12,12 0 0 1 0,-12Z', '#fff') + T(122, 305, 'hello', 's')
b += circ(90, 190, 26, 'none') + circ(190, 190, 26, 'none') + thin(90, 190, 140, 150, INK, 6) + thin(140, 150, 190, 190, INK, 6) + thin(110, 130, 150, 130, INK, 6) + thin(140, 150, 130, 130, INK, 6) + rect(110, 160, 60, 20, RED, 6) + thin(215, 170, 250, 170, GREY, 4) + thin(215, 190, 260, 190, GREY, 4)
put(HEAR, 'term.4', b + ear(700, 300, .45) + T(700, 420, 'quiet to loud', 's') + lab('decibel, dB'))
# term.7 basilar membrane
sp = [(400 + (20 + 11 * t) * math.cos(t * .9), 300 + (20 + 11 * t) * math.sin(t * .9)) for t in [i * .2 for i in range(0, 90)]]
b = wl(sp, '#e6c9d1', 14)
rn = random.Random(1)
b += poly([(90, 285), (710, 220), (710, 380), (90, 315)], '#f4b6c6')
for i in range(14):
    x = 120 + i * 43; top = 285 - (x - 90) / 620 * 65 + 6; bot = 315 + (x - 90) / 620 * 65 - 6
    for fr in (.25, .5, .75):
        y = top + (bot - top) * fr; b += thin(x, y, x, y - 14, '#7a2f4a', 3) + dot(x, y, 4, '#7a2f4a')
b += T(110, 250, 'narrow, stiff', 's', 'start') + T(700, 190, 'wide, soft', 's', 'end') + T(400, 460, 'hair cells in rows along the strip', 's')
put(HEAR, 'term.7', b + lab('basilar membrane'))
# term.8 travelling waves
def env_wave(x0, x1, y, peak, lam, amp, col):
    pts = []
    for x in range(x0, x1 + 1, 3):
        e = amp * ((x - x0) / (peak - x0)) ** 1.5 if x <= peak else amp * math.exp(-((x - peak) / 45) ** 2)
        pts.append((x, y - e * math.sin(2 * math.pi * (x - x0) / lam)))
    return wl(pts, col, 5)
b = thin(70, 190, 730, 190, GREY, 2) + env_wave(70, 730, 190, 190, 28, 45, RED) + T(190, 110, 'high pitch', 's') + thin(70, 340, 730, 340, GREY, 2) + env_wave(70, 730, 340, 560, 64, 50, BLUE) + T(560, 270, 'low pitch', 's')
b += poly([(70, 440), (730, 420), (730, 500), (70, 470)], '#f4b6c6') + T(90, 535, 'narrow end', 's', 'start') + T(710, 535, 'wide end', 's', 'end') + arrow(190, 405, 190, 440) + arrow(560, 395, 560, 430)
put(HEAR, 'term.8', b + lab('travelling wave'))
# term.9 outer hair cells
b = poly([(70, 300), (730, 300), (730, 340), (70, 340)], '#f4b6c6') + wl([(70 + i, 270 - 14 * math.sin(i / 50)) for i in range(0, 661, 5)], BLUE, 4) + T(150, 255, 'small wave', 's') + wl([(70 + i, 130 - 55 * math.sin(i / 50)) for i in range(0, 661, 5)], RED, 6) + T(150, 55, 'bigger wave', 's', 'start').replace('x="150"', 'x="70"')
for i in range(7):
    x = 120 + i * 95; b += rect(x - 22, 370, 44, 90, '#e8a0b4', 16) + thin(x, 370, x, 345, INK, 3) + arrow(x, 365, x, 345).replace('<line class="o"', '<line class="o" style="stroke-width:5"')
put(HEAR, 'term.9', b + T(400, 500, 'hair cells push the strip up', 's') + lab('outer hair cells'))
# term.11 audiogram
b = rect(110, 90, 590, 400, '#fff', 4) + rect(110, 90, 590, 80, '#bfe8c0', 0) + T(610, 140, 'normal hearing', 's')
for i, f in enumerate(('250', '500', '1k', '2k', '4k', '8k')): b += thin(160 + i * 100, 90, 160 + i * 100, 490, '#d6d6de', 2) + T(160 + i * 100, 520, f, 's')
Y = lambda d: 90 + d * 3.4
rv = [10, 10, 15, 20, 30, 40]; lv = [15, 25, 45, 60, 75, 85]
b += wl([(160 + i * 100, Y(d)) for i, d in enumerate(rv)], RED, 5) + ''.join(circ(160 + i * 100, Y(d), 11, '#fff') for i, d in enumerate(rv)) + wl([(160 + i * 100, Y(d)) for i, d in enumerate(lv)], BLUE, 5) + ''.join(thin(150 + i * 100, Y(d) - 10, 170 + i * 100, Y(d) + 10, BLUE, 5) + thin(170 + i * 100, Y(d) - 10, 150 + i * 100, Y(d) + 10, BLUE, 5) for i, d in enumerate(lv))
b += T(300, 390, 'left ear', 's').replace('class="s"', 'class="s" style="fill:#2a6fb0"') + T(560, 245, 'right ear', 's') + T(405, 560, 'pitch (hertz)', 's') + T(60, 135, 'quiet', 's') + T(60, 480, 'loud', 's') 
put(HEAR, 'term.11', b + T(400, 585, '', 's'))

# ---------------------------------------------------------------- music
def note(x, y, col=INK, s=1, flag=True, stem=1):
    b = ''
    if stem: b += thin(x + 16 * s, y - 3 * s, x + 16 * s, y - 80 * s, INK, 5 * s)
    if stem and flag: b += f'<path d="M{x + 16 * s},{y - 80 * s} q{26 * s},{14 * s} {16 * s},{44 * s}" fill="none" stroke="{INK}" stroke-width="{5 * s}" stroke-linecap="round"/>'
    return b + el(x, y, 18 * s, 13 * s, col, -20)
def staff(x0, x1, y0, gap=22): return ''.join(thin(x0, y0 + k * gap, x1, y0 + k * gap, INK, 3) for k in range(5))
def sarrow(x1, y, x2, col=INK):
    d = 14 if x2 > x1 else -14
    return thin(x1, y, x2 - d / 2, y, col, 4) + poly([(x2, y), (x2 - d, y - 8), (x2 - d, y + 8)], col)
def posts(y0, y1, xa=70, xb=730): return rect(xa, y0, 24, y1 - y0, WOOD, 4) + rect(xb - 24, y0, 24, y1 - y0, WOOD, 4)
out[f'{MUS}__term.0'] = out[f'{DOP}__term.4']
put(MUS, 'term.1', posts(255, 345) + path('M94,330 L350,290 L706,330', 'none', 5) + path('M94,330 L350,372 L706,330', 'none', 3, GREY).replace('class="o"', 'class="o" stroke-dasharray="7 6"')
    + g(rect(-18, 0, 36, 120, SKIN, 18), 350, 285, 1, 8) + note(570, 180, RED, 1.2) + arcs(400, 330, (230, 280), -60, -25, BLUE, 5) + arcs(400, 330, (230, 280), 25, 60, BLUE, 5) + T(350, 460, 'pluck', 's') + lab('note'))
# term.2 noise
b = g(rect(-110, -16, 220, 32, '#b9c0cc', 4) + thin(-90, -4, 60, -4, '#fff', 4), 400, 280, 1, -18) + arrow(400, 340, 400, 440)
for (x, y, r) in ((250, 230, 0), (550, 230, 1), (260, 330, 0), (540, 340, 1)):
    b += wl([(x + (0 if r == 0 else 0) + k * 12 * (1 if r else -1), y + (-14 if k % 2 else 14)) for k in range(0, 5)], ORG, 5)
b += T(620, 120, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(620, 400, 'no clear note', 's').replace('620', '660')
put(MUS, 'term.2', b + ground(500, '#c9b17a') + lab('noise'))
def mosquito(x, y, s=1):
    b = ''.join(thin(-6 + k * 7, 8, -20 + k * 14, 40, INK, 3) for k in range(3)) + el(-30, -26, 26, 10, '#dfeaf5', -25) + el(0, 0, 30, 11, '#6b5a4a') + circ(32, -2, 9, '#6b5a4a') + thin(40, 2, 70, 14, INK, 3) + el(-38, 4, 20, 9, '#6b5a4a')
    return sc(b, x, y, s)
b = arrow(200, 480, 200, 120) + arrow(600, 120, 600, 480) + mosquito(250, 300, 1.6) + bell(480, 300, .9, '#d9a520') + T(200, 520, 'high pitch', 't') + T(600, 530, 'low pitch', 't')
put(MUS, 'term.3', b.replace(T(600, 530, 'low pitch', 't'), T(520, 530, 'low pitch', 't')))
# term.4 string with clock
b = posts(255, 345) + '<path d="M94,300 Q400,215 706,300 Q400,385 706,300Z" fill="#8f8f98" opacity=".35"/>' + path('M94,300 Q400,220 706,300', 'none', 4) + path('M94,300 Q400,380 706,300', 'none', 4) + arrow(400, 292, 400, 245) + arrow(400, 308, 400, 355)
b += circ(660, 110, 44, '#fff') + thin(660, 110, 660, 80, INK, 5) + thin(660, 110, 680, 120, INK, 4) + T(660, 180, '1 s', 's') + T(150, 120, '240', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(150, 160, 'to-and-fro', 's') + T(150, 185, 'movements', 's') + T(400, 460, '240 movements in one second', 's')
put(MUS, 'term.4', b + lab('frequency'))
# term.5 dial
b = circ(400, 320, 150, '#fff') + arc(400, 320, 120, -120, 120, False).replace('class="o n"', 'class="n" stroke="#8f8f98" stroke-width="8"')
for v, a in ((0, -120), (200, 0), (400, 120)): b += thin(*pol(400, 320, 105, a), *pol(400, 320, 135, a), INK, 5) + T(pol(400, 320, 178, a)[0], pol(400, 320, 178, a)[1] + 8, str(v), 's')
b += thin(400, 320, *pol(400, 320, 110, 0), RED, 8) + circ(400, 320, 12, INK) + T(400, 400, 'hertz', 't') + wl(sine(300, 70, 200, 18, 50, 0, 3), BLUE, 5)
put(MUS, 'term.5', b + lab('200 hertz'))
# term.8 bridge
b = rect(60, 340, 30, 70, WOOD, 4) + rect(710, 290, 30, 120, WOOD, 4) + poly([(300, 410), (320, 310), (370, 310), (390, 410)], WOOD) + rect(260, 405, 170, 12, '#8a6a43', 3) + thin(90, 355, 330, 310, INK, 5) + thin(330, 310, 710, 310, INK, 5)
b += '<path d="M330,310 Q520,250 710,310 Q520,370 710,310Z" fill="#8f8f98" opacity=".35"/>' + T(190, 290, 'held part', 's') + T(520, 215, 'free to vibrate', 's') + T(345, 460, 'bridge', 't') + arrow(345, 435, 345, 340)
put(MUS, 'term.8', b)
# term.11 octave
b = staff(90, 710, 280) + note(230, 390, BLUE, 1.2) + note(560, 280 - 0, RED, 1.2) + T(230, 470, 'sa', 't') + T(560, 470, 'upper sa', 't') + '<path class="o n" d="M240,200 C320,120 480,120 550,200" marker-end="url(#a)"/>' + T(400, 125, 'octave', 't')
put(MUS, 'term.11', b + T(400, 530, 'same name, higher', 's'))
# term.12 steps
names = ['sa', 'ri', 'ga', 'ma', 'pa', 'dha', 'ni', 'upper sa']
b = ''
for i, n in enumerate(names):
    x = 50 + i * 85; h = 70 + i * 38
    b += rect(x, 500 - h, 85, h, ['#f6c744', '#f28c28'][i % 2], 0) + note(x + 38, 500 - h - 28, INK, .6, False, 0) + (T(x + 42, 500 - h + 30, n, 's') if len(n) < 5 else T(x + 42, 500 - h + 26, 'upper', 's') + T(x + 42, 500 - h + 50, 'sa', 's'))
b += arrow(60, 140, 360, 100) if False else ''
put(MUS, 'term.12', b + arrow(90, 70, 690, 70) + lab('sa to upper sa'))
# term.13 two thirds
b = thin(100, 300, 700, 300, INK, 8) + thin(100, 300, 500, 300, RED, 16) + thin(100, 300, 700, 300, INK, 0) + thin(100, 270, 100, 330, INK, 6) + thin(500, 270, 500, 330, INK, 6) + thin(700, 270, 700, 330, INK, 6)
b += path('M100,345 Q100,365 120,365 L480,365 Q500,365 500,345', 'none') + path('M500,345 Q500,365 520,365 L680,365 Q700,365 700,345', 'none') + T(300, 410, 'two parts: pa', 's') + T(600, 410, 'one part', 's')
put(MUS, 'term.13', b + T(400, 130, 'the string in three equal parts', 's') + lab('pa at two-thirds of the string'))
# term.14 ratio
b = ''.join(rect(100 + i * 150, 180, 150, 80, ['#f6c744', '#f28c28', '#e8593b'][i], 4) for i in range(3)) + ''.join(rect(100 + i * 150, 330, 150, 80, ['#4aa3df', '#7ab648'][i], 4) for i in range(2))
b += T(580, 235, '3', 't') + T(580, 385, '2', 't') + T(640, 310, ':', 't') + T(640, 235, 'units', 's', 'start').replace('x="640"', 'x="620"') if False else ''
b += ''.join(T(175 + i * 150, 232, '1', 't') for i in range(3)) + ''.join(T(175 + i * 150, 382, '1', 't') for i in range(2)) + T(640, 232, '3', 't') + T(640, 382, '2', 't') + T(640, 308, '3 : 2', 't')
put(MUS, 'term.14', b + lab('ratio 3 to 2'))
# term.15 fractions
b = ''
for y, f, c in ((150, 2, RED), (300, 3, ORG), (450, 4, GREEN)):
    b += thin(100, y, 700, y, INK, 8) + thin(100, y, 100 + 600 / f, y, c, 16) + ''.join(thin(100 + 600 * k / f, y - 22, 100 + 600 * k / f, y + 22, INK, 4) for k in range(f + 1)) + T(730, y + 8, '1/' + str(f), 't', 'end').replace('x="730"', 'x="755"')
put(MUS, 'term.15', b.replace('text-anchor="end"', 'text-anchor="end"') + lab('fractions of a string'))
# term.16 overtones
b = ''
for k in range(6):
    y = 470 - k * 62; w = [470, 300, 230, 170, 120, 90][k]; op = 1 - k * .14
    b += f'<rect class="o" x="130" y="{y - 20}" width="{w}" height="26" rx="6" fill="{BLUE}" opacity="{op:.2f}"/>' + T(110, y, ['f', '2f', '3f', '4f', '5f', '6f'][k], 's', 'end') 
put(MUS, 'term.16', b + T(620, 478, 'main note', 's', 'start') + T(560, 190, 'overtones', 't') + lab('overtones'))
# term.17 second harmonic
pts = [(100 + i, 300 - 75 * math.sin(2 * math.pi * i / 600)) for i in range(0, 601, 4)]
b = posts(255, 345, 76, 724) + wl([(x, 600 - y) for x, y in pts], GREY, 4).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="8 7"') + wl(pts, BLUE, 7) + dot(400, 300, 12, RED) + T(400, 400, 'node: touched lightly', 's') + arrow(400, 385, 400, 318).replace('', '')
b += arrow(250, 250, 250, 215) + arrow(550, 350, 550, 385) + T(250, 195, 'up', 's') + T(550, 420, 'down', 's')
put(MUS, 'term.17', b + lab('second harmonic'))
# term.18 veena and flute
vee = rect(-130, -10, 270, 18, '#8a5a2b', 8) + circ(-150, 0, 40, '#c9803a') + circ(150, 0, 28, '#c9803a') + ''.join(thin(-110, k, 150, k, INK, 2) for k in (-6, -2, 2, 5))
flu = rect(-130, -10, 260, 20, '#e8c86a', 8) + ''.join(circ(-60 + k * 35, 0, 5, INK) for k in range(5))
vw = [(60 + i, 160 - 50 * (math.sin(2 * math.pi * i / 90) * .6 + math.sin(2 * math.pi * i / 45) * .4)) for i in range(0, 321, 3)]
fw = [(430 + i, 160 - 50 * math.sin(2 * math.pi * i / 90)) for i in range(0, 321, 3)]
put(MUS, 'term.18', sc(vee, 220, 400, .9) + sc(flu, 590, 400, 1.0) + wl(vw, RED, 5) + wl(fw, BLUE, 5) + T(220, 500, 'veena', 't') + T(590, 500, 'flute', 't') + T(400, 80, 'same height, different shape', 's') + thin(400, 100, 400, 520, '#d6d6de', 3))
# term.27 beats
pts = [(70 + i, 300 - 90 * abs(math.cos(math.pi * 3 * i / 660)) * math.sin(2 * math.pi * i / 16)) for i in range(0, 661, 2)]
env = [(70 + i, 300 - 90 * abs(math.cos(math.pi * 3 * i / 660))) for i in range(0, 661, 4)]
b = wl(pts, BLUE, 3) + wl(env, RED, 4).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="8 7"') + circ(700, 110, 36, '#fff') + thin(700, 110, 700, 84, INK, 5) + thin(700, 110, 716, 118, INK, 4) + T(700, 170, '1 s', 's') + T(400, 440, 'loud, soft, loud, soft: 3 swells', 's')
put(MUS, 'term.27', b + lab('beats, three in a second'))
# term.29 twelve steps
b = ''.join(rect(70 + i * 55, 250, 55, 140, ['#fff', '#f6e7b0'][i % 2], 0) + T(97 + i * 55, 330, str(i + 1), 's') for i in range(12)) + ''.join(f'<path d="M{72 + i * 55},238 v-14 h{51} v14" fill="none" stroke="{INK}" stroke-width="3"/>' for i in range(12))
b += '<path class="o n" d="M110,190 C300,60 500,60 690,130" marker-end="url(#a)"/>'
put(MUS, 'term.29', b + T(400, 450, 'each step the same size', 's') + lab('twelve equal steps'))
# term.33 scale
b = staff(70, 740, 250)
for i, n in enumerate(['sa', 'ri', 'ga', 'ma', 'pa', 'dha', 'ni', 'sa']):
    y = 340 - i * 11; x = 120 + i * 85; b += note(x, y, INK if i < 7 else RED, .9, False, 1) + T(x, 450, n, 's')
put(MUS, 'term.33', b.replace(T(120 + 7 * 85, 450, 'sa', 's'), T(120 + 7 * 85, 450, 'upper sa', 's')) + lab('scale'))
# term.34 consonance
b = note(230, 360, '#a9d6a0', 1.6) + note(570, 280, '#a9c8ef', 1.6) + '<path class="o n" d="M230,420 C320,520 480,520 570,340" style="stroke:#c9a0d6"/>' + wl(sine(250, 160, 300, 30, 100, 0, 3), '#a9d6a0', 5) + wl(sine(250, 160, 300, 30, 100, 0, 3), '#a9c8ef', 5).replace('stroke-width="5"', 'stroke-width="2"')
put(MUS, 'term.34', b + lab('consonance'))
# term.39 atom
rn = random.Random(7); b = ''
for _ in range(260):
    r = abs(rn.gauss(0, 80)); a = rn.uniform(0, 6.28); b += dot(400 + r * math.cos(a), 300 + r * math.sin(a), 3, '#4a90d6')
b += circ(400, 300, 9, RED) + thin(320, 450, 480, 450, INK, 5) + thin(320, 440, 320, 460, INK, 5) + thin(480, 440, 480, 460, INK, 5) + T(400, 490, 'tiny', 's') + T(400, 160, 'cloud', 's') + T(560, 290, 'nucleus', 's', 'start') + arrow(555, 292, 415, 300).replace('', '')
put(MUS, 'term.39', b + T(400, 530, 'not to scale', 's') + lab('atom'))
# term.40 molecule
rn = random.Random(9); b = ''
for _ in range(60): b += dot(rn.uniform(60, 740), rn.uniform(100, 480), 3, '#c9d6e4')
cl = ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="none"/>' for rx, ry in ((0, 0),))
b += '<ellipse cx="400" cy="300" rx="200" ry="120" fill="#bfe3f5" opacity=".6"/>' + thin(350, 290, 450, 290, INK, 6) + thin(350, 300, 450, 300, INK, 6) + thin(350, 310, 450, 310, INK, 6) + circ(340, 300, 46, BLUE) + circ(460, 300, 46, BLUE) + T(340, 308, 'N', 't') + T(460, 308, 'N', 't') + T(400, 460, 'nitrogen', 't') + T(620, 190, 'air around', 's')
put(MUS, 'term.40', b + lab('molecule'))
# term.41 pressure on drum skin
rn = random.Random(4); b = rect(530, 160, 180, 280, '#e8593b', 14) + '<path class="o" d="M530,160 Q560,300 530,440" fill="#f6e8c4"/>'
for _ in range(70): b += circ(rn.uniform(100, 500), rn.uniform(170, 430), 8, '#8fc0e8')
b += ''.join(arrow(300 + 0, y, 515, y).replace('<line class="o"', '<line class="o" style="stroke:#e8593b"') for y in (210, 300, 390)) + dashed([(520, 255), (440, 255)], BLUE, 4) + T(280, 135, 'air pushes the skin', 's') + T(620, 140, 'skin', 's')
put(MUS, 'term.41', b + lab('pressure'))
# term.43 phone spectrum
b = rect(250, 50, 300, 500, DARK, 36) + rect(270, 100, 260, 390, '#e8f6ff', 6) + ''.join(rect(285 + k * 28, 440 - h, 20, h, [RED, ORG, YEL, GREEN, BLUE][k % 5], 3) for k, h in enumerate((300, 250, 170, 120, 90, 60, 45, 30, 22)))
b += sc(mic(0, 0, 1), 400, 520, .35) + T(640, 200, 'tall', 's') + T(640, 440, 'short', 's') + T(160, 440, 'low', 's') 
put(MUS, 'term.43', b.replace(T(640, 200, 'tall', 's'), T(130, 200, 'tall bars', 's')).replace(T(640, 440, 'short', 's'), T(670, 440, 'short bars', 's')).replace(T(160, 440, 'low', 's'), '') + lab('spectrum'))

# ---------------------------------------------------------------- sound moves
out[f'{MOVE}__term.27'] = out[f'{DOP}__term.6']
out[f'{MOVE}__term.28'] = out[f'{DOP}__term.36']
GLASS = '#dff1fb'
def cupf(x, y, s=1, f=1): return sx(path('M-34,-40 L34,-40 L24,40 L-24,40Z', '#fff') + el(0, -40, 34, 8, '#eee'), x, y, s, f)
put(MOVE, 'term.0', arcs(180, 300, (90, 160, 230, 300, 370), 55, 125, BLUE, 7).replace('stroke-width="7"', 'stroke-width="4"') + bell(180, 300, .9, '#d9a520') + ear(690, 300, .55) + lab('sound'))
put(MOVE, 'term.1', rect(60, 200, 60, 200, WOOD, 4) + rect(680, 200, 60, 200, WOOD, 4) + circ(125, 300, 10, STEEL) + circ(675, 300, 10, STEEL) + '<path d="M130,300 Q400,230 670,300 Q400,370 670,300Z" fill="#e8593b" opacity=".3"/>' + path('M130,300 Q400,235 670,300', 'none', 5, RED) + path('M130,300 Q400,365 670,300', 'none', 5, RED) + arrow(400, 292, 400, 250) + arrow(400, 308, 400, 352) + lab('vibration'))
b = rect(40, 80, 720, 420, '#e9eef7', 0) + circ(400, 290, 190, '#fff') + ''.join(circ(235 + k * 66, 290, 18, '#8fc0e8') for k in range(6)) + ''.join(thin(257 + k * 66, 290, 273 + k * 66, 290, INK, 4) + poly([(281 + k * 66, 290), (270 + k * 66, 282), (270 + k * 66, 298)], INK) for k in range(5))
b += T(400, 112, 'air in a room', 's') + circ(120, 440, 16, '#fff').replace('fill="#fff"', 'fill="#fff"') + dashed([(135, 428), (225, 380)], GREY) + dashed([(130, 452), (250, 440)], GREY)
put(MOVE, 'term.2', b + T(400, 510, 'tiny pieces of air push each other', 's') + lab('particles'))
def block(x, y, w, h, s, f='#fff'): return rect(x, y, w, h, f, 12) + T(x + w / 2, y + h / 2 + 8, s, 's')
b = ''.join(block(40 + k * 175, 250, 130, 90, n, c) for k, (n, c) in enumerate((('air', '#e3f1fb'), ('cup', '#fff'), ('string', '#fff6e0'), ('cup', '#fff'))))
b += ''.join(sarrow(172 + k * 175, 295, 213 + k * 175) for k in range(3)) + ear(745, 295, .22) + T(400, 440, 'each part passes the sound on', 's')
put(MOVE, 'term.3', b + lab('medium'))
b = rect(250, 400, 220, 24, '#8f8f98', 6) + path('M270,400 L270,250 Q270,220 300,220 L420,220 Q450,220 450,250 L450,400Z', GLASS) + circ(360, 340, 36, '#fff') + thin(360, 340, 360, 318, INK, 4) + thin(360, 340, 376, 346, INK, 4) + rect(335, 206, 50, 16, '#8f8f98', 4)
b += tube('M360,206 Q360,150 450,150 L580,150 Q640,150 640,230', 12, '#8f8f98') + rect(600, 230, 80, 160, '#c9ced8', 8) + rect(620, 190, 40, 14, '#6b6b78', 3) + thin(640, 204, 640, 260, INK, 8) + rect(630, 395, 20, 0, INK, 0)
b += ''.join(f'<path d="M{190 - k * 45},{300 - 40} q-20,40 0,80" fill="none" stroke="{BLUE}" stroke-width="5" opacity="{1 - k * .3:.1f}"/>' for k in range(3)) + ''.join(f'<path d="M{240 - k * 28},{330 - 30} q-12,30 0,60" fill="none" stroke="{BLUE}" stroke-width="4" opacity="{.9 - k * .35:.1f}" stroke-dasharray="{4 + k * 6} 6"/>' for k in range(0))
b += T(130, 380, 'sound fades', 's') + T(560, 300, 'pump', 's').replace('560', '540') + arrow(540, 150, 540, 150).replace('', '') + T(360, 480, 'air goes out', 's')
put(MOVE, 'term.4', b + lab('no air, no sound'))
b = ground(420, '#c9b17a') + bell(110, 330, .5, '#d9a520') + ''.join(thin(60 + k * 100, 420, 60 + k * 100, 445, INK, 4) + T(60 + k * 100, 475, str(k), 's') for k in range(8)) + T(760, 475, 'm', 's').replace('x="760"', 'x="760"')
b += ''.join(f'<path d="M{190 + k * 80},{300} q18,40 0,80" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(7)) + arrow(200, 270, 600, 270) + ear(700, 330, .35) + circ(640, 330, 28, '#fff') + thin(640, 330, 640, 308, INK, 4) + thin(640, 330, 654, 338, INK, 4) + T(400, 240, 'sound travels along', 's') + T(400, 505, 'distance over time', 's')
put(MOVE, 'term.5', b.replace(T(760, 475, 'm', 's'), '') + lab('speed of sound'))
b = ground(470, '#c9b17a') + path('M250,230 L550,230 L520,470 L280,470Z', STEEL) + '<ellipse class="o" cx="400" cy="232" rx="150" ry="26" fill="#7cc4ee"/>' + ''.join(f'<ellipse cx="400" cy="232" rx="{rx}" ry="{rx * .17:.0f}" fill="none" stroke="#fff" stroke-width="3"/>' for rx in (30, 70, 110)) + T(400, 330, 'water', 't') + lab('liquid')
put(MOVE, 'term.7', b)
rn = random.Random(11); b = circ(400, 260, 200, '#f4a6b8') + path('M385,462 L415,462 L400,488 Z', '#f4a6b8')
for _ in range(36):
    x, y = rn.uniform(250, 550), rn.uniform(120, 400)
    if (x - 400) ** 2 + (y - 260) ** 2 < 170 ** 2: b += dot(x, y, 7, '#6b6b78') + thin(x, y, x + rn.choice((-22, 22)), y + rn.choice((-16, 16)), INK, 2)
put(MOVE, 'term.8', b + T(400, 530, 'particles fill all the space', 's') + lab('gas'))
b = rect(40, 230, 24, 120, GREY, 4) + rect(64, 276, 250, 30, STEEL, 6) + sarrow(400, 291, 326, RED) + T(220, 400, 'stiff', 't') + T(220, 440, 'stays straight', 's')
b += rect(440, 230, 24, 120, GREY, 4) + path('M464,291 C540,291 600,320 640,380', 'none', 12, RED) + sarrow(740, 291, 666, RED) + T(620, 440, 'not stiff', 't') + T(620, 480, 'bends', 's')
b += thin(400, 150, 400, 520, '#d6d6de', 3) + T(400, 160, '', 's')
put(MOVE, 'term.9', b + T(400, 120, 'the same push on each', 's') + lab('stiff, not stiff'))
def balance(l, r, tilt=1):
    dy = 40 * tilt
    return rect(375, 230, 50, 250, '#8f8f98', 4) + rect(300, 480, 200, 30, '#6b4a3a', 6) + thin(150, 230 + dy, 650, 230 - dy, INK, 10) + circ(400, 230, 16, STEEL) + thin(150, 230 + dy, 100, 340 + dy, INK, 4) + thin(150, 230 + dy, 200, 340 + dy, INK, 4) + thin(650, 230 - dy, 600, 340 - dy, INK, 4) + thin(650, 230 - dy, 700, 340 - dy, INK, 4) + rect(80, 340 + dy, 140, 14, STEEL, 6) + rect(580, 340 - dy, 140, 14, STEEL, 6) + sc(l, 150, 340 + dy) + sc(r, 650, 340 - dy)
cubeL = rect(-45, -90, 90, 90, '#6b7385', 6) + T(0, -35, 'lead', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#2a2f45"')
cubeW = rect(-45, -90, 90, 90, '#c9803a', 6) + thin(-30, -70, 20, -20, '#a9652a', 3) + T(0, -35, 'wood', 's')
put(MOVE, 'term.10', balance(cubeL, cubeW, 1) + T(400, 560, 'same size, more mass: lead is dense', 's').replace('560', '545') + lab('dense').replace('572', '580'))
b = rect(380, 100, 40, 330, '#fff', 20) + circ(400, 450, 50, RED) + rect(390, 200, 20, 250, RED, 0).replace('rx="0"', 'rx="0"') + rect(390, 160, 20, 40, '#fff', 0).replace('class="o"', 'class="n"').replace('fill="#fff"', 'fill="#fff"')
b = sun(160, 150, 46) + sc(rect(-14, 0, 28, 190, '#8a5a2b', 6) + ''.join(el(math.cos(a) * 55, -10 + math.sin(a) * 25, 55, 12, '#3a8a3a', a * 57) for a in (-.4, -2.7, -1.2, -1.9, 0.5, 2.7)), 650, 330, 1)
b += rect(370, 80, 60, 360, '#fff', 30) + rect(388, 160, 24, 280, RED, 12) + circ(400, 455, 52, RED) + ''.join(thin(430, 120 + k * 40, 455, 120 + k * 40, INK, 4) + T(470, 128 + k * 40, str(50 - 10 * k), 's', 'start') for k in range(5)) + T(400, 530, '°C', 't')
put(MOVE, 'term.11', b + lab('degrees Celsius'))
b = thin(160, 300, 640, 300, INK, 6) + path('M130,250 L160,250 L160,350 L130,350 Q100,300 130,250Z', '#fff') + path('M670,250 L640,250 L640,350 L670,350 Q700,300 670,250Z', '#fff') + arrow(110, 300, 50, 300) + arrow(690, 300, 750, 300) + T(400, 360, 'pulled tight', 's')
put(MOVE, 'term.13', b + lab('tension'))
b = path('M130,250 L160,250 L160,350 L130,350 Q100,300 130,250Z', '#fff') + path('M670,250 L640,250 L640,350 L670,350 Q700,300 670,250Z', '#fff') + path('M160,300 C300,420 500,420 640,300', 'none', 6) + T(400, 460, 'hangs loose, no pull', 's')
put(MOVE, 'term.14', b + lab('slack'))
pts = [(60 + i, 300 - 110 * math.exp(-i / 250) * math.sin(2 * math.pi * i / 80)) for i in range(0, 681, 3)]
put(MOVE, 'term.15', wl(pts, BLUE, 6) + thin(60, 300, 740, 300, GREY, 2) + T(150, 150, 'big', 's') + T(620, 220, 'smaller', 's') + arrow(220, 500, 600, 500) + T(400, 480, 'time', 's') + lab('damping'))
b = tumbler(300, 230, 200, 230, STEEL) + '<ellipse class="o" cx="400" cy="230" rx="100" ry="16" fill="#e8ecf3"/>' + rect(250, 200, 50, 14, DARK, 4) + rect(500, 200, 50, 14, DARK, 4) + arcs(400, 340, (170, 220, 270), 50, 130, BLUE, 5) + arcs(400, 340, (170, 220, 270), 230, 310, BLUE, 5) + circ(690, 120, 44, '#fff') + thin(690, 120, 690, 92, INK, 5) + thin(690, 120, 706, 128, INK, 4) + T(690, 190, 'short time', 's') + T(150, 160, 'tongs', 's')
put(MOVE, 'term.16', b + lab('ring'))
b = rect(420, 100, 90, 380, '#c97a8a', 14) + ''.join(path(f'M{430 + k * 25},105 q-12,185 0,370', 'none', 3, '#a9566a') for k in range(4)) + ''.join(wl(sine(60, 190 + k * 60, 360 - k * 0, 14, 40, 0, 3), BLUE, 4) .replace('stroke-width="4"', 'stroke-width="4" opacity="0.9"') for k in range(0))
for k in range(4):
    y = 190 + k * 65; b += wl([(60 + i, y + 14 * math.sin(i / 7)) for i in range(0, 361, 4)], BLUE, 4) + wl([(420 + i, y + 14 * math.sin((420 + i) / 7) * max(0, 1 - i / 60)) for i in range(0, 90, 4)], '#9ab7d3', 3)
put(MOVE, 'term.17', b + T(250, 130, 'sound in', 's') + T(620, 280, 'almost none out', 's') + lab('absorption'))
b = rect(560, 80, 70, 420, '#c97a5a', 0) + ''.join(thin(560, 120 + k * 60, 630, 120 + k * 60, INK, 3) for k in range(7)) + star(140, 300, 40, 24, 9) + T(140, 308, 'clap', 's') + arrow(200, 300, 550, 300) + dashed([(550, 330), (220, 380)], BLUE, 5) + arrow(240, 376, 215, 382) + T(400, 270, 'goes', 's') + T(400, 440, 'bounces back', 's')
put(MOVE, 'term.18', b + lab('reflection'))
dfly = el(0, 0, 40, 6, '#2a8a8a') + circ(44, 0, 8, '#2a8a8a') + el(-6, -14, 24, 7, '#cfe9f7', -20) + el(12, -14, 24, 7, '#cfe9f7', 20) + el(-6, 14, 24, 7, '#cfe9f7', 20) + el(12, 14, 24, 7, '#cfe9f7', -20)
b = rect(-10, 300, 820, 320, '#7cc4ee', 0) + thin(0, 300, 800, 300, INK, 6) + sc(dfly, 550, 190, 1.3) + T(150, 200, 'air', 't') + T(150, 440, 'water', 't') + arrow(250, 300, 250, 340).replace('', '') + wl([(40 + i, 300 + 5 * math.sin(i / 18)) for i in range(0, 721, 4)], '#fff', 4)
put(MOVE, 'term.20', b + T(560, 330, 'boundary', 't') if False else b + T(560, 345, 'boundary', 't').replace('class="t"', 'class="t"'))
b = rect(-10, 120, 820, 480, '#7cc4ee', 0) + path('M-10,520 Q200,480 400,520 T820,510 L820,610 L-10,610Z', '#a9794a', 0) + path('M180,120 L440,120 L400,70 L230,70Z', '#fff') + path('M170,120 L450,120 L410,160 L210,160Z', RED).replace('M170,120 L450,120 L410,160 L210,160Z', 'M170,110 L450,110 L410,160 L210,160Z') + rect(270, 30, 60, 44, '#fff', 4) + thin(0, 110, 800, 110, INK, 5)
b += arrow(290, 175, 290, 480) + dashed([(330, 480), (330, 180)], RED, 5) + arrow(330, 220, 330, 190) + T(220, 330, 'ping', 't', 'end') + T(430, 330, 'echo', 't', 'start') + sc(fish_s, 600, 330, 1) if False else ''
fish_s = el(0, 0, 36, 18, '#e0a64a') + poly([(-30, 0), (-58, -16), (-58, 16)], '#e0a64a') + dot(18, -4, 3)
b = rect(-10, 120, 820, 480, '#7cc4ee', 0) + path('M-10,520 Q200,480 400,520 T820,510 L820,610 L-10,610Z', '#a9794a') + thin(0, 120, 800, 120, INK, 5) + path('M150,110 L470,110 L430,165 L190,165Z', RED) + path('M260,110 L260,60 L360,60 L360,110', '#fff') + arrow(290, 175, 290, 485) + dashed([(340, 485), (340, 180)], RED, 5) + arrow(340, 200, 340, 180) + T(250, 330, 'ping', 't', 'end') + T(390, 330, 'echo', 't', 'start') + sc(fish_s, 620, 320, 1.0) + T(600, 575, 'sea bed', 's')
put(MOVE, 'term.21', b)
b = rect(-10, 280, 820, 330, '#a9794a', 0) + ''.join(f'<path d="M{90 + k * 20},{300 + (k % 2) * 4} L{110 + k * 20},{340} ..." />' for k in range(0))
b = rect(-10, 0, 820, 600, '#8fc680', 0) + rings(400, 300, (80, 150, 220, 290), '#c9902a', 5) + path('M360,160 L420,220 L380,280 L440,340 L400,400 L430,450', 'none', 10, '#4a2f1a')
for (x, y) in ((100, 120), (680, 140), (110, 470), (690, 470)): b += rect(x - 28, y - 14, 56, 44, '#fff6e0', 3) + poly([(x - 34, y - 14), (x, y - 44), (x + 34, y - 14)], RED)
put(MOVE, 'term.24', b + T(480, 300, 'crack', 's', 'start').replace('x="480"', 'x="460"') + lab('earthquake'))
b = circ(400, 290, 230, '#8a5a2b') + circ(400, 290, 215, '#f28c28') + circ(400, 290, 130, '#e8593b') + circ(400, 290, 62, '#ffd84a') + T(400, 300, 'inner', 's') + T(400, 322, 'core', 's').replace('', '') + T(400, 195, 'outer core', 's') + T(400, 120, 'mantle', 's') + T(400, 53, 'crust', 's')
put(MOVE, 'term.25', b + lab('core'))
b = rect(120, 160, 560, 280, '#c9a06a', 8) + ''.join(wl([(120 + i, y + 5 * math.sin(i / 60 + k)) for i in range(0, 561, 8)], '#8a6a43', 3) for k, y in enumerate((190, 225, 260, 300, 340, 375, 410))) + arrow(140, 120, 660, 120) + T(400, 100, 'along the grain', 's') + arrow(710, 160, 710, 440) + T(715, 480, 'across', 's')
put(MOVE, 'term.26', b + lab('wood grain'))
b = circ(400, 230, 150, RED) + path('M400,380 L385,408 L415,408Z', RED) + el(350, 170, 30, 50, '#f4a6b8', 35) + path('M400,408 C380,450 420,490 400,540', 'none', 4)
put(MOVE, 'term.30', b + T(560, 230, 'lighter than air', 's', 'start') + lab('helium'))
b = rect(120, 60, 50, 440, '#fff', 25) + rect(133, 220, 24, 280, RED, 12) + circ(145, 500, 40, RED) + circ(145, 505, 30, RED).replace('class="o"', 'class="n"') + ''.join(thin(175, y, 195, y, INK, 4) for y in (100, 200, 440))
b += T(210, 106, '100', 's', 'start') + T(210, 206, '20', 's', 'start').replace('', '') + T(210, 446, '0', 's', 'start')
b = rect(110, 60, 56, 440, '#fff', 28) + rect(128, 398, 20, 102, RED, 10) + circ(138, 505, 40, RED) + ''.join(thin(176, y, 200, y, INK, 4) for y in (110, 398, 470))
b += T(214, 118, '100', 's', 'start') + T(214, 406, '20', 's', 'start') + T(214, 478, '0', 's', 'start')
b += sc(''.join(rect(k * 22, -k * 6, 50, 50, '#cfe9f7', 8) for k in range(1)) + rect(36, 8, 50, 50, '#e3f4fd', 8), 380, 420, 1) + '' + sun(560, 370, 30) + sc(el(0, 0, 40, 18, '#e9eef7') + circ(-14, -14, 18, '#e9eef7') + circ(14, -18, 22, '#e9eef7'), 600, 330, 1) + sc(path('M-50,30 L50,30 L40,80 L-40,80Z', STEEL) + rect(-60, 20, 120, 12, STEEL, 4) + wl([(-30 + i, -10 - 14 * math.sin(i / 8)) for i in range(0, 61, 3)], '#fff', 5) + path('M-20,0 q-10,-30 0,-50 M10,0 q-10,-30 0,-50', 'none', 5, '#c9ced8'), 590, 80, 1.0)
put(MOVE, 'term.31', b + T(460, 500, 'ice', 's') + T(600, 420, 'cool day', 's') + T(590, 190, 'boiling', 's').replace('class="s"', 'class="s"') + lab('degrees Celsius'))
rn = random.Random(8); cup = path('M120,260 L330,260 L310,470 L140,470Z', '#fff6e0') + path('M130,300 L320,300 L310,470 L140,470Z', '#b8733a') + path('M330,300 q60,10 40,60 q-20,40 -50,30', 'none', 12, INK)
b = cup + ''.join(dot(rn.uniform(150, 300), rn.uniform(320, 450), 8, RED) for _ in range(0))
for k in range(8):
    x, y = 160 + (k % 4) * 42, 340 + (k // 4) * 60; b += dot(x, y, 8, RED) + thin(x, y, x + 28, y - 14 + (k % 3) * 14, INK, 3)
b += path('M200,230 q-15,-30 0,-60 q15,-30 0,-60 M260,230 q-15,-30 0,-60 q15,-30 0,-60', 'none', 6, '#c9ced8')
b += path('M470,300 L640,300 L630,470 L480,470Z', '#dff1fb') + path('M476,360 L634,360 L630,470 L480,470Z', '#a9d8f0')
for k in range(6):
    x, y = 505 + (k % 3) * 55, 395 + (k // 3) * 45; b += dot(x, y, 8, BLUE) + thin(x, y, x + 8, y - 4, INK, 3)
put(MOVE, 'term.32', b + T(240, 520, 'hot: fast', 's') + T(555, 520, 'cool: slow', 's') + lab('heat'))
b = '<ellipse class="o" cx="400" cy="460" rx="130" ry="30" fill="#c9ced8"/>' + rect(270, 300, 260, 160, RED, 0) + '<ellipse class="o" cx="400" cy="300" rx="130" ry="30" fill="#f6e8c4"/>' + ''.join(rings(400, 300, (140 + k * 50,), BLUE, [10, 6, 4, 2][k]) for k in range(3))
put(MOVE, 'term.33', b + lab('a loud sound carries more energy'))
b = ground(470, '#c9a06a') + path('M340,210 C340,120 460,120 460,210 C460,250 430,260 430,300 L370,300 C370,260 340,250 340,210Z', '#fff3b8') + rect(370, 300, 60, 40, STEEL, 6) + thin(370, 315, 430, 315, INK, 3) + circ(400, 350, 12, STEEL) + ''.join(thin(*pol(400, 200, 100, a), *pol(400, 200, 130, a), '#f2a516', 5) for a in range(-80, 90, 40))
b += rect(310, 400, 180, 60, '#fff', 6) + T(400, 440, '1 W', 't')
put(MOVE, 'term.35', b.replace(rect(310, 400, 180, 60, '#fff', 6) + T(400, 440, '1 W', 't'), rect(330, 395, 140, 55, '#fff', 6) + T(400, 435, '1 W', 't')) + lab('about one watt'))
b = rect(520, 60, 200, 480, '#c9a06a', 0) + thin(520, 100, 720, 100, INK, 0) + path('M520,300 L550,300', 'none', 8) + ''.join(thin(520, 80 + k * 30, 500, 100 + k * 30, INK, 3) for k in range(15)) + wl([(60 + i, 300 - 60 * math.sin(i / 25) * (1 - i / 700)) for i in range(0, 461, 3)], BLUE, 5) + wl([(60 + i, 300) for i in range(0, 1)], BLUE, 1) + path('M510,260 L510,340', 'none', 12, RED).replace('class="o"', 'class="o" stroke-linecap="butt"')
b += arrow(480, 220, 480, 380).replace('', '') + T(300, 430, 'rubbing at the wall', 's') + T(480, 200, 'rubs', 's').replace('x="480"', 'x="430"')
put(MOVE, 'term.36', b + lab('friction'))
rn = random.Random(5); b = path('M220,140 L520,140 L490,500 L250,500Z', '#dff1fb') + path('M231,230 L509,230 L490,500 L250,500Z', '#a9d8f0')
for _ in range(34): b += dot(rn.uniform(270, 470), rn.uniform(260, 480), 4, '#fff')
b += circ(650, 300, 90, '#fff') + ''.join(circ(650 + dx, 300 + dy, 14, c) for dx, dy, c in ((-35, -20, '#fff'), (30, -25, '#ffd84a'), (-20, 35, '#ffd84a'), (35, 30, '#fff'))) + thin(520, 200, 590, 270, GREY, 3) + T(650, 430, 'salt, minerals', 's')
put(MOVE, 'term.37', b.replace(circ(650, 300, 90, '#fff'), circ(650, 300, 90, '#f4fbff')) + lab('minerals'))

# ---------------------------------------------------------------- waves and sources
def bob(x, y, r=22, f=RED, op=1): return f'<g opacity="{op}">' + thin(x, y - 0, x, y, INK, 0) + circ(x, y, r, f) + '</g>'
def pend(px, py, L, ang, r=22, f=RED, op=1):
    x, y = px + L * math.sin(math.radians(ang)), py + L * math.cos(math.radians(ang))
    return f'<g opacity="{op}">' + thin(px, py, x, y, INK, 4) + circ(x, y, r, f) + '</g>'
b = circ(400, 240, 170, '#fff') + ''.join(thin(*pol(400, 240, 142, a), *pol(400, 240, 160, a), INK, 6 if a % 90 == 0 else 3) for a in range(0, 360, 6)) + thin(400, 240, *pol(400, 240, 135, 12), RED, 5) + circ(400, 240, 10, INK)
b += arc(400, 240, 118, 20, 36, True).replace('class="o n"', 'class="o n" style="stroke:#e8593b"') + T(400, 470, '1 hertz', 't') + T(400, 510, 'one tick each second', 's')
put(WAVE, 'term.1', b)
b = thin(250, 90, 550, 90, INK, 8) + pend(400, 90, 330, -28, 22, RED) + pend(400, 90, 330, 0, 22, GREY, .35) + pend(400, 90, 330, 28, 22, GREY, .35)
xl, xr = 400 + 330 * math.sin(math.radians(-28)), 400 + 330 * math.sin(math.radians(28))
b += f'<path class="o n" d="M{xl:.0f},455 L{xl:.0f},470 L{xr:.0f},470 L{xr:.0f},455"/>' + T(400, 505, 'there and back: 2 seconds', 's') + T(400, 540, 'one period', 't') + curve(f'M{xl + 30:.0f},420 Q400,500 {xr - 30:.0f},420').replace('', '')
put(WAVE, 'term.2', b.replace(curve(f'M{xl + 30:.0f},420 Q400,500 {xr - 30:.0f},420'), ''))
# term.3 three swinging things
sw = thin(80, 140, 80, 400, INK, 8) + thin(300, 140, 300, 400, INK, 8) + thin(60, 140, 320, 140, INK, 10) + thin(150, 140, 135, 330, INK, 3) + thin(230, 140, 215, 330, INK, 3) + rect(120, 330, 120, 16, '#c9803a', 6)
lamp = thin(540, 80, 540, 160, INK, 4) + thin(440, 80, 640, 80, INK, 10) + '<g transform="rotate(14 540 160)">' + thin(540, 160, 540, 260, INK, 4) + path('M500,320 Q500,260 540,260 Q580,260 580,320Z', '#f6c744') + '</g>'
lamp = thin(540, 60, 540, 100, INK, 5) + rect(500, 50, 80, 14, '#8f8f98', 4) + '<g transform="rotate(14 540 100)">' + thin(540, 100, 540, 230, INK, 4) + path('M500,300 Q500,230 540,230 Q580,230 580,300Z', '#f6c744') + '</g>'
clk = rect(660, 100, 110, 360, '#8a5a2b', 10) + circ(715, 170, 38, '#fff') + thin(715, 170, 715, 145, INK, 4) + thin(715, 170, 730, 178, INK, 4) + thin(715, 260, 715, 360, INK, 4) + circ(715, 372, 24, '#f2c14e') + '' 
b = sw + lamp + clk + curve('M120,420 Q190,460 260,420') + curve('M590,330 Q560,350 520,350')
put(WAVE, 'term.3', b + T(190, 500, 'swing', 's') + T(540, 400, 'lamp', 's') + T(715, 520, 'clock', 's') + lab('things that swing'))
# term.4 washer swing in three views
b = ''
for k, (ang, name) in enumerate(((-22, 'start'), (22, 'across'), (-22, 'back'))):
    cx = 130 + k * 270; px, py = cx, 130
    x, y = px + 250 * math.sin(math.radians(ang)), py + 250 * math.cos(math.radians(ang))
    b += rect(cx - 70, 110, 140, 20, WOOD, 4) + thin(px, py, x, y, INK, 3) + circ(x, y, 24, STEEL) + circ(x, y, 10, '#fff6e0') + circ(cx - 100 + 0 * k, 70, 0, 'none') + T(cx, 460, name, 't') + f'<circle cx="{cx}" cy="500" r="20" fill="#fff" stroke="{INK}" stroke-width="3"/>' + T(cx, 508, str(k + 1), 's')
b += sarrow(250, 420, 330, RED).replace('', '') if False else sarrow(190, 440, 260) + sarrow(460, 440, 530)
put(WAVE, 'term.4', b + T(400, 60, 'one swing: start, across, back', 's') + lab('washer on a thread'))
# term.6 wavelength
pts = sine(60, 250, 680, 70, 340, math.pi / 2, 4)
b = wl(pts, BLUE, 7) + dot(230, 180, 11, RED) + dot(570, 180, 11, RED) + thin(230, 150, 570, 150, INK, 4) + poly([(230, 150), (246, 142), (246, 158)], INK) + poly([(570, 150), (554, 142), (554, 158)], INK) + T(400, 128, 'wavelength', 't')
b += rect(60, 400, 680, 50, '#f6e7b0', 4) + ''.join(thin(60 + k * 34, 400, 60 + k * 34, 400 + (26 if k % 5 == 0 else 14), INK, 3) for k in range(21)) + thin(230, 190, 230, 400, GREY, 2) + thin(570, 190, 570, 400, GREY, 2) + T(400, 490, 'measured from crest to crest', 's')
put(WAVE, 'term.6', b + lab('wavelength'))
# term.8 amplitude
b = ''
for y, A, nm, c in ((170, 35, 'small amplitude', BLUE), (420, 90, 'big amplitude', RED)):
    pts = sine(60, y, 680, A, 160, 0, 4); xp = 60 + 120
    b += thin(60, y, 740, y, GREY, 3).replace('<line', '<line stroke-dasharray="8 7"') + wl(pts, c, 6) + arrow(xp, y, xp, y - A) + T(560, y + A + 40, nm, 's')
put(WAVE, 'term.8', b)
# term.9 spring push wave
b = rect(30, 340, 740, 40, WOOD, 6)
xs, x = [], 60
while x < 740:
    d = abs(x - 430); step = 12 if d < 90 else 30; xs.append(x); x += step
b += ''.join(f'<ellipse class="o" cx="{x}" cy="310" rx="9" ry="40" fill="none" style="stroke:#8f8f98;stroke-width:5"/>' for x in xs)
b += thin(60, 310, 740, 310, GREY, 3) + sarrow(120, 440, 700, RED) + T(430, 230, 'squeezed coils', 's') + T(400, 485, 'the squeeze travels to the right', 's')
put(WAVE, 'term.9', b + lab('push wave'))
# term.10 shake wave
pts = [(130 + i, 300 - 90 * math.exp(-((i - 270) / 70) ** 2)) for i in range(0, 541, 4)]
b = rect(60, 250, 40, 100, WOOD, 6) + rect(700, 250, 40, 100, WOOD, 6) + tube('M100,300 ' + ' '.join(f'L{x:.0f},{y:.0f}' for x, y in pts) + ' L700,300', 16, '#e8593b') + arrow(400, 160, 400, 120) + arrow(400, 215, 400, 255).replace('', '') + sarrow(250, 440, 560, RED) + T(400, 400, 'the bump moves sideways', 's') + T(560, 150, 'cloth moves up and down', 's', 'start').replace('x="560"', 'x="440"')
put(WAVE, 'term.10', b.replace(arrow(400, 160, 400, 120), '') + lab('shake wave'))
# term.11 two pendulums
b = thin(120, 90, 680, 90, INK, 10) + pend(250, 90, 400, -22, 26, BLUE) + pend(250, 90, 400, 0, 26, BLUE, .25) + pend(550, 90, 180, -22, 20, RED) + pend(550, 90, 180, 0, 20, RED, .25)
b += T(250, 540, 'slow beat', 't') + T(550, 340, 'fast beat', 't')
put(WAVE, 'term.11', b)
# term.14 rainbow
cols = ['#e8321e', '#f28c28', '#f6e03a', '#4ab86a', '#4aa3df', '#3a58c8', '#7a3cc0']
b = rect(-10, 400, 820, 210, '#7ab648', 0) + ''.join(f'<path d="M{400 - r},430 A{r},{r} 0 0 1 {400 + r},430" fill="none" stroke="{c}" stroke-width="16"/>' for r, c in zip(range(320, 208, -16), cols))
b += wl(sine(40, 520, 320, 28, 160, 0, 3), '#e8321e', 6) + wl(sine(450, 520, 320, 28, 40, 0, 2), '#7a3cc0', 6) + T(200, 580, 'red: long wave', 's') + T(610, 580, 'violet: short wave', 's')
put(WAVE, 'term.14', b.replace('<text class="s" x="200" y="580"', '<text class="s" x="200" y="580"'))
# term.16 zoom circles
b = ''
for i, cx in enumerate((140, 400, 660)): b += circ(cx, 250, 105, '#fff')
b += rect(60, 235, 160, 30, '#f6e7b0', 3) + ''.join(thin(60 + k * 16, 235, 60 + k * 16, 235 + (18 if k % 5 == 0 else 10), INK, 2) for k in range(11)) + T(140, 400, 'metre stick', 's')
b += rect(300, 235, 200, 30, '#f6e7b0', 3) + thin(340, 160, 340, 340, '#3a2a1a', 6) + thin(340, 160, 340, 340, '#3a2a1a', 6) + T(400, 400, 'a hair across it', 's')
b += thin(560, 250, 760, 250, '#3a2a1a', 40) + wl(sine(575, 250, 170, 12, 40, 0, 3), '#fff', 3) + T(660, 400, 'a tiny wave', 's') + sarrow(250, 250, 295) + sarrow(510, 250, 555)
put(WAVE, 'term.16', b + lab('nanometres'))
# sources term.15
fork = path('M-22,-130 L-22,-20 Q-22,10 0,10 Q22,10 22,-20 L22,-130', 'none', 12, '#8f93a8') + rect(-7, 10, 14, 90, '#8f93a8', 5)
tv = circ(0, 0, 120, '#2a2f45') + circ(0, 0, 80, '#6b6f86') + rect(-14, -170, 28, 54, STEEL, 4)
rn = random.Random(3); jam = [(450 + i, 310 + rn.uniform(-45, 45) * (1 if i % 6 == 0 else .6)) for i in range(0, 291, 7)]
b = thin(400, 90, 400, 540, INK, 4) + sc(fork, 130, 250, 1.1) + wl(sine(220, 280, 150, 40, 100, 0, 3), BLUE, 7) + T(250, 440, 'pure note', 't') + T(250, 480, 'one smooth wave', 's') + sc(tv, 520, 440, .7).replace('', '') + wl(jam, RED, 4) + T(600, 140, 'noise', 't') + T(600, 480, 'many tangled waves', 's')
b = thin(400, 90, 400, 540, INK, 4) + sc(fork, 110, 250, 1.1) + wl(sine(190, 280, 180, 40, 90, 0, 3), BLUE, 7) + T(200, 440, 'pure note', 't') + T(200, 480, 'one smooth wave', 's') + sc(tv, 500, 300, .6) + wl([(570 + i, 300 + rn.uniform(-45, 45)) for i in range(0, 171, 8)], RED, 4) + T(600, 140, 'noise', 't') + T(600, 480, 'many tangled waves', 's') + T(500, 400, 'tyre valve', 's')
put(SRC, 'term.15', b)
# sources term.11 lightning
b = rect(-10, -10, 820, 420, '#4a4f66', 0) + cloud(200, 110, 1.6, '#8f93a8') + cloud(560, 90, 1.7, '#8f93a8') + rings(400, 280, (70, 120, 170, 220), '#fff6e0', 5)
b += poly([(420, 140), (360, 270), (405, 270), (370, 400), (450, 250), (405, 250), (440, 140)], YEL)
b += rect(-10, 400, 820, 210, '#6b4a3a', 0) + poly([(540, 400), (560, 340), (700, 340), (730, 400)], '#c9502f') + rect(570, 400, 130, 60, '#e9d9b0', 0) + rect(615, 420, 40, 40, '#6b4a3a', 0) + rect(100, 410, 120, 50, '#e9d9b0', 0) + poly([(80, 410), (110, 360), (210, 360), (240, 410)], '#c9502f')
put(SRC, 'term.11', b + lab('shock wave'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
